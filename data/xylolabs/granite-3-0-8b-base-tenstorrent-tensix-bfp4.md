# Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4

## Resumen
Granite 3.0 8B Base Tenstorrent Tensix BFP4 es una adaptacion cuantizada del modelo base ibm-granite/granite-3.0-8b-base publicada por Xylolabs. El paquete proporciona pesos preempaquetados para hardware Tenstorrent (Wormhole y Blackhole) y se ejecuta mediante la herramienta tensix-runner, que en versiones 0.4.0 o posteriores permite lanzar la inferencia directamente sobre el repositorio. La cuantizacion se hace con formatos block-floating-point bfloat4_b (BFP4) y bfloat8_b (BFP8), manteniendo el resto de capas en bf16 o float32.

Se trata de un modelo de generacion de texto en ingles orientado a la infraestructura Tensix mediante tt-metal y TT-NN. El repositorio ocupa 14.2 GB y contiene dos carpetas empaquetadas en formato de tiles Tensix: bfp4-packed (5.694 GB) y bfp8-packed (9.679 GB). El objetivo es poner un modelo de 8B en aceleradores Tenstorrent reduciendo memoria y consumo energetico sin salir del ecosistema Apache 2.0.

La relevancia actual reside en que extensiones de cuantizacion BFP para ASICs Tensix son escasas: la ficha del modelo reporta una calidad de reconstruccion medida como KL media respecto a BF16 (0.05162 para BFP4 y 0.00090 para BFP8 sobre 8,184 posiciones en ingles y coreano). El modelo base tiene 8B parametros y una ventana de contexto no especificada en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de ibm-granite/granite-3.0-8b-base, según modelo base; detalles de capas no disponibles) |
| Parametros totales | 8B (según nombre y modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP), BFP8 (bfloat8_b en atencion y MLP), resto bf16/float32 |
| Idiomas soportados | Ingles (tag en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como tiles Tensix (bfp4-packed/, bfp8-packed/); unpack a BF16 mediante python -m tensix_bfp.packed unpack |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento del modelo base Granite 3.0 8B Base de IBM, aplicada con la libreria tensix-bfp-gptq de Xylolabs. Las capas de atencion y MLP se representan como block-floating-point bfloat4_b o bfloat8_b; el resto de tensores permanecen en bf16 o float32. Los pesos no se distribuyen en formato generico sino organizados como tiles Tensix compatibles con TT-NN y tt-metal, orientados a Wormhole y Blackhole.

La model card no documenta los datos de entrenamiento originales del modelo base ni procesos RLHF/DPO. La unica informacion de evaluacion proporcionada es la divergencia KL media frente a la implementacion BF16 sobre 8,184 posiciones en ingles y coreano: 0.05162 para BFP4 y 0.00090 para BFP8. La decodificacion greedy-32 coincide con Transformers (32/32), lo que indica fidelidad suficiente para cargas de generacion de texto.

## Capacidades
- Generacion de texto en ingles.
- Inferencia de baja precision (BFP4 y BFP8) en hardware Tenstorrent Tensix (Wormhole y Blackhole).
- Ejecucion via tensix-runner con trazas y compilacion JIT de kernels TT-NN.
- Verificacion de fidelidad respecto a Transformers en decodificacion greedy.
- Exportacion/desempaquetado a BF16 mediante tensix-bfp-gptq.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo pensamiento en la informacion disponible.
- No se documenta soporte multilingue mas alla del tag en (ingles), aunque la evaluacion KL cubre posiciones en coreano.

## Casos de uso
- Servicio de generacion de texto en ingles sobre Blackhole p300c: el modelo reporta 28.98 tok/s sostenidos con 67.3 W y 2.32 J/tok en BFP4, lo que lo hace adecuado para despliegues con presupuesto energetico estricto.
- Prellenado de prompts largos en contextos de 512 tokens: 4,158 tok/s en pp512 en BFP4, util para aplicaciones donde la fase de prompt domina (por ejemplo, resumenes de documentos).
- Inferencia en redes de un solo chip con Wormhole o Blackhole: los pesos estan empaquetados como tiles Tensix y se cargan directamente con tensix-runner sin conversion previa.
- Investigacion en cuantizacion block-floating-point: el par BFP4/BFP8 con KL medido permite estudiar el compromiso entre precision (0.05162 vs 0.00090) y huella de memoria (5.694 GB vs 9.679 GB).
- Evaluacion de fidelidad numerica en decodificacion: la coincidencia greedy-32 frente a Transformers sirve como prueba de regresion para kernels TT-NN.
- Puesta en marcha de demostraciones locales sobre TT-QuietBox 2: el flujo de Slowstart permite descargar solo bfp8-packed y ejecutar prompt de ejemplo en pocos pasos.
- Pipelines de validacion en CI para kernels Tenstorrent: el modelo puede fijarse como caso de prueba determinista por su coincidencia greedy documentada.

## Benchmarks y rendimiento
Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c, 125 W TDP, batch 1, TT-NN 0.83.0, tensix-runner de 2026-12-12):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) | KL media vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4,158 | 29.2 | 27.2 | 28.98 | 67.3 | 2.32 | 0.05162 |
| bfp8-packed | 1 | 4,163 | 28.4 | 26.9 | 28.28 | 71.4 | 2.52 | 0.00090 |

La KL media se calcula sobre 8,184 posiciones en ingles y coreano. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- Hardware objetivo: Tenstorrent Wormhole y Blackhole. Las mediciones se han realizado en un chip Blackhole p300c con TDP de 125 W en TT-QuietBox 2.
- Memoria de dispositivo: no se especifica en la ficha; los paquetes ocupan 5.694 GB (BFP4) y 9.679 GB (BFP8) en disco, lo que orienta el requisito de memoria.
- No esta orientado a GPU NVIDIA/AMD: los pesos son tiles Tensix y la carga se realiza con tensix-runner o tensix-bfp-gptq.
- Despliegue: tensix-runner (v0.4.0 o posterior) sobre TT-NN/tt-metal; el primer arranque compila kernels y tarda mas.
- Desempaquetado a BF16 posible con python -m tensix_bfp.packed unpack, aunque la ficha no documenta throughput en ese formato.
- Throughput y latencia medidos: ver tabla anterior (pp512, tg128 y sostenido en un chip).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Precision | Hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4 | 8B (sin verificar) | no disponible | BFP4/BFP8 | Tenstorrent Tensix | Apache 2.0 | Hugging Face |
| ibm-granite/granite-3.0-8b-base | 8B | no disponible en esta ficha | BF16/FP16 | GPU/CPU generico | Apache 2.0 | Hugging Face |
| Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix (BFP8, si se usa la carpeta bfp8-packed) | 8B (sin verificar) | no disponible | BFP8 | Tenstorrent Tensix | Apache 2.0 | Mismo repositorio |

No se dispone de comparativas con otros modelos cuantizados para hardware Tensix en la informacion proporcionada.

## Limitaciones y advertencias
- Cuantizacion BFP4 introduce una divergencia media de KL 0.05162 frente a BF16 sobre 8,184 posiciones; BFP8 reduce a 0.00090. Elige BFP8 si la fidelidad es critica.
- Solo se declara soporte de ingles en language; la evaluacion KL incluye coreano pero no se documenta rendimiento de generacion en coreano.
- Longitud de contexto y comportamiento fuera de la ventana evaluada no disponibles.
- Riesgo de alucinacion: al ser un modelo base (sin alineacion RLHF/DPO documentada), puede generar texto plausible sin verificacion factual.
- Requiere ecosistema Tenstorrent (tt-metal, TT-NN, tensix-runner >= 0.4.0); no es un artefacto portable a otros aceleradores sin desempaquetado a BF16.
- El primer arranque es lento por compilacion de kernels JIT.
- Proyecto comunitario independiente: no esta afiliado ni patrocinado por Tenstorrent Inc.; las marcas mencionadas pertenecen a Tenstorrent Inc.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de ese dato.
- Licencia Apache 2.0 con cambios registrados en NOTICE; revisar obligaciones de atribucion al redistribuir.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/granite-3.0-8b-base-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Resultados de benchmarks: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
- Cambios respecto al modelo base: https://huggingface.co/Xylolabs/granite-3.0-8b-base-Tenstorrent-Tensix-BFP4/blob/main/NOTICE
