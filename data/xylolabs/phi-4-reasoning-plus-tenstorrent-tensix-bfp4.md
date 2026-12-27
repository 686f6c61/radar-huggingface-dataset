# Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 es una cuantizacion comunitaria del modelo de razonamiento Phi-4-reasoning-plus de Microsoft, publicada por Xylolabs con el objetivo de ejecutarlo sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo nuevo: los pesos derivan del checkpoint original de Microsoft y se han reempaquetado en tiles Tensix con formato de punto flotante por bloques (BFP4/BFP8), de modo que la inferencia se realiza directamente con el stack tt-metal/ttnn en lugar de una GPU convencional.

El modelo base Phi-4-reasoning-plus es un transformer denso especializado en razonamiento de un solo turno con cadenas de pensamiento extensas, orientado a tareas de matematicas, codigo y logica. Su interes actual es que permite desplegar ese comportamiento de razonamiento en hardware de inferencia alternativo a NVIDIA, con mediciones de rendimiento y consumo energetico publicadas por el propio autor (por ejemplo, 41,10 tok/s de decodificacion en un unico Blackhole p300c con 85,5 W).

El repositorio ocupa 11,0 GB e incluye los pesos empaquetados en `bfp4-packed/` junto con herramientas de desempaquetado a BF16. La licencia MIT coincide con la del modelo original. El soporte de idiomas declarado es unicamente ingles (`en`), aunque los datos de calibracion de la cuantizacion mencionan texto de referencia en ingles y coreano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso del modelo base Phi-4-reasoning-plus; pesos empaquetados como tiles Tensix en formatos BFP4/BFP8/BF16 |
| Parametros totales | No disponible en la informacion proporcionada (el recuento de parametros de Hugging Face no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Punto flotante por bloques: MLP en `bfloat4_b`, atencion en `bfloat8_b`, resto de capas en `bf16`; carpeta empaquetada `bfp4-packed/` |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`); desempaquetado posible a BF16 con `tensix-bfp-gptq` |
| Tamano del repositorio | 11,0 GB |
| Modelo base | microsoft/Phi-4-reasoning-plus |
| Biblioteca declarada | transformers |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal/ttnn |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del transformer denso de Phi-4-reasoning-plus de Microsoft, disenado para razonamiento con cadenas de pensamiento largas. Xylolabs no ha reentrenado el modelo: realiza una cuantizacion post-entrenamiento con precision mixta en formato de punto flotante por bloques, asignando `bfloat4_b` a las capas MLP, `bfloat8_b` a la atencion y manteniendo el resto en `bf16`. Los pesos se reagrupan en tiles Tensix para que tt-metal/ttnn los utilice sin conversiones en tiempo de ejecucion.

La fidelidad de la cuantizacion se mide con divergencia KL respecto al modelo en BF16: 0,02118 de media sobre 14.528 posiciones de texto de referencia en ingles y coreano. Segun la model card, la decodificacion voraz de 32 tokens coincide con la salida de transformers (32/32) y la correlacion del coeficiente de Pearson por capa es igual o superior a 0,999993. No se detallan en la informacion disponible los datos de entrenamiento, el volumen de tokens ni si el modelo base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo de razonamiento implicito (cadenas de pensamiento extendidas propias de Phi-4-reasoning-plus).
- Razonamiento matematico y de logica de multiples pasos.
- Generacion y analisis de codigo fuente.
- Decodificacion por lotes de tamano 1 (batch 1) con decodificacion trazada (*plain traced decode*) y sin decodificacion especulativa (MTP desactivado) en las mediciones publicadas.
- Inferencia distribuida en paralelismo de tensor (TP2, TP4) sobre varios chips Blackhole mediante tensix-runner.
- Compatibilidad de salida con transformers para verificacion numerica (greedy-32 identico).
- No se declaran capacidades de vision, audio ni soporte de tool calling en la informacion disponible.

## Casos de uso

- Inferencia de razonamiento en aceleradores Tenstorrent: servir Phi-4-reasoning-plus sobre Wormhole o Blackhole cuando no se dispone de GPU NVIDIA, usando tensix-runner como motor de ejecucion.
- Despliegue en infraestructura con limites de consumo energetico: el autor mide 1,951 J/token con un solo Blackhole p300c a 85,5 W, lo que permite dimensionar costes energeticos por token en entornos con presupuesto termico restringido.
- Escalado horizontal con paralelismo de tensor: las cifras de TP2 (68,55 tok/s de decodificacion) y TP4 (79,44 tok/s) permiten planificar configuraciones multichip para mayor throughput manteniendo batch 1.
- Evaluacion e investigacion de cuantizacion BFP4: el repositorio incluye datos de divergencia KL y scripts de empaquetado/desempaquetado (`tensix-bfp-gptq`) utiles para estudiar precision de formatos por bloques en modelos de razonamiento.
- Reproducibilidad de resultados frente a transformers: la verificacion greedy-32 con PCC por capa >= 0,999993 sirve como referencia para validar portes o kernels nuevos.
- Prototipado en entornos de desarrollo con agentes de codigo: la model card facilita un flujo de inicio rapido (descarga via `hf download` y ejecucion con `tensix-runner run`) para pruebas locales.
- Analisis de texto y generacion en ingles: al estar limitado a `en`, es adecuado para tareas de generacion y razonamiento en ingles, no para escenarios multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K u otras tareas. Los unicos datos numericos publicados se refieren a fidelidad de cuantizacion y rendimiento en hardware Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada, MTP desactivado):

| Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2.360,40 | 41,10 | 38,03 | 43,80 | 85,5 | 1,951 |
| 2 (TP2) | 3.514,14 | 68,55 | 61,74 | 71,73 | 167,2 | 2,331 |
| 4 (TP4) | 4.210,72 | 79,44 | 65,80 | 84,38 | 263,4 | 3,122 |

| Metrica de fidelidad | Valor |
|---|---|
| Tamano empaquetado | 11,042 GB |
| Divergencia KL media frente a BF16 | 0,02118 |
| Posiciones de referencia | 14.528 (ingles y coreano) |
| Coincidencia greedy-32 con transformers | 32/32 |
| PCC por capa | >= 0,999993 |

Las mediciones se realizaron con tensix-runner (codigo del 15 y 16 de diciembre de 2026), tensix-kernels (14 de diciembre de 2026) y TT-NN 0.83.0.

## Requisitos de hardware

- Aceleradores: Tenstorrent Blackhole (mediciones sobre p300c/TT-QuietBox 2) y Wormhole, segun la model card. No es un formato utilizable directamente en GPU NVIDIA o en CPU con llama.cpp/Ollama.
- Memoria: el repositorio empaquetado ocupa 11,042 GB; el tamanio de memoria por dispositivo requerido en Tensix no esta detallado en la informacion proporcionada.
- Consumo medido: 85,5 W con 1 chip, 167,2 W con 2 chips y 263,4 W con 4 chips (Blackhole p300c con limite de placa de 180 W).
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels`, sobre tt-metal/ttnn 0.83.0. Desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Throughput: 41,10 tok/s de decodificacion (tg128) con 1 chip; hasta 79,44 tok/s con 4 chips en TP4. Prefill de 2.360,40 tok/s (pp512) con 1 chip.
- No cabe en GPU de consumo: el formato esta empaquetado para tiles Tensix y no se declara soporte para CUDA, ROCm ni CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Hardware objetivo | Datos de rendimiento |
|---|---|---|---|---|---|
| Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4 (este) | Cuantizacion BFP4/BFP8 | No disponible | MIT | Tenstorrent Tensix | 41,10 tok/s tg128 (1 chip); KL 0,02118 |
| microsoft/Phi-4-reasoning-plus | Modelo original (BF16) | No disponible | MIT | GPU/CPU convencionales | Referencia de fidelidad; no se publican cifras aqui |
| Otras cuantizaciones de Phi-4-reasoning-plus | No disponible | No disponible | No disponible | No disponible | La model card menciona "rivals" en BENCHMARKS.md, sin cifras en la informacion disponible |

## Limitaciones y advertencias

- Idioma: el tag de idioma es unicamente `en`; el rendimiento fuera del ingles no esta garantizado aunque la calibracion use texto coreano.
- Alcance de la cuantizacion: es una cuantizacion de bajo rango de bits (BFP4 en MLP); la divergencia KL media de 0,02118 implica desviaciones respecto al BF16 en generaciones largas, no verificadas mas alla de greedy-32.
- Hardware muy especifico: no se puede ejecutar en GPU NVIDIA, AMD o CPU con los formatos publicados; requiere Tenstorrent Wormhole/Blackhole y el stack tt-metal/ttnn en la version indicada (0.83.0).
- Despliegue poco maduro: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; las herramientas (tensix-runner, tensix-kernels) son de desarrollo activo con versiones fechadas en diciembre de 2026.
- Benchmarks ausentes: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad en la informacion disponible, por lo que no se puede comparar calidad frente a otras cuantizaciones.
- Riesgo de alucinacion: inherente al modelo base en tareas de razonamiento extenso; no se han publicado evaluaciones especificas para esta version cuantizada.
- Licencia MIT: permite uso comercial, pero se recomienda conservar `NOTICE` y citar microsoft/Phi-4-reasoning-plus segun indica la model card.
- Marcas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; el proyecto no cuenta con su respaldo.
- Repositorio con 31 descargas y 0 likes: adopcion muy baja, sin validacion externa publicada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-reasoning-plus
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/phi-4-reasoning-plus-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Phi-4-reasoning-plus-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
