# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de NousResearch/Arete-27B (a su vez un ajuste fino supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). El modelo se distribuye como tiles Tensix empaquetados en formatos de coma flotante por bloques (block floating point): `bfloat4_b` para atencion, DeltaNet y MLP, `bfloat8_b` para la cabeza LM y `bf16` para el resto.

La relevancia de esta publicacion es de infraestructura mas que de modelado: ofrece una ruta de despliegue de un LLM de 27B en NPUs de Tenstorrent con metricas de rendimiento y consumo energetico medidas, en lugar de GPUs NVIDIA. La carpeta `bfp4-packed/` ocupa 18,572 GB empaquetados y presenta una divergencia media de KL de 0,02909 frente a BF16; la variante `bfp8-packed/` ocupa 31,927 GB con KL de 0,00071.

El repo pesa 47,0 GB e incluye ambas carpetas. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida atencion/DeltaNet, segun la model card) |
| Parametros totales | 27B (segun nombre del modelo y modelo base; no verificado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (safetensors); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste fino supervisado de Qwen/Qwen3.8-27B. La model card menciona explicitamente capas de atencion, DeltaNet y MLP, lo que indica una arquitectura hibrida que combina atencion clasica con DeltaNet (familia de modelos de estado recurrente lineal). No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base y no estan en la informacion disponible.

La innovacion tecnica de esta publicacion es la cuantizacion con block floating point orientada al hardware Tensix: los pesos se empaquetan como tiles nativos de la NPU con una precision por carpeta. La cuantizacion se genero con `tensix-bfp-gptq`, que tambien permite desempaquetar a BF16. Segun la model card, la decodificacion greedy-32 coincide con transformers (32/32) y la PCC por capa es >= 0,999975 en todas las filas evaluadas.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`).
- Razonamiento y conversacion mediante plantilla de chat (la evaluacion de KL incluye modo chat-templated).
- Capacidades heredadas de Qwen3.8-27B y del ajuste de NousResearch: no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la evaluacion de KL cubre WikiText-2 y Wikipedia en coreano, lo que sugiere cobertura al menos de ingles y coreano; el listado oficial de idiomas no esta disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en NPUs Tenstorrent: despliegue de un LLM de 27B en Wormhole o Blackhole sin GPUs NVIDIA, usando `tensix-runner` y las carpetas empaquetadas. Es el caso de uso principal y el unico documentado por el autor.
- Servicio de chat de baja potencia: con `bfp4-packed/` en un Blackhole p300c (limite de placa de 180 W) se miden 21,09 tok/s de decodificacion con 1 chip y 84,9 W, lo que da 3,877 J/token; util en entornos con restriccion termica o electrica.
- Escalado multi-chip: con 4 chips Blackhole se alcanzan 2.176,26 tok/s de prefill (pp512) y 49,41 tok/s de decodificacion (tg128), adecuado para servir varios usuarios concurrentes en un TT-QuietBox 2.
- Evaluacion de calidad de cuantizacion: la metrica de KL frente a BF16 (0,02909 en BFP4, 0,00071 en BFP8) permite decidir entre ambas variantes segun la tolerancia a degradacion en tareas de generacion.
- Investigacion en formatos block floating point: el par de carpetas BFP4/BFP8 con KL medido sirve como referencia reproducible para estudiar el impacto de la precision en modelos de 27B.
- Reempaquetado y portabilidad: mediante `tensix-bfp-gptq unpack` se puede recuperar BF16 y reutilizar los pesos en otros runtimes, por ejemplo para comparar contra la ejecucion nativa en Tensix.
- Generacion de codigo y matematicas: no hay evidencia especifica en la informacion disponible sobre el rendimiento en estas tareas tras la cuantizacion.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2), batch 1, decodificacion trazada sin MTP, placa p300c con limite de 180 W:

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 1.019,00 | 21,09 | 20,58 | 21,91 | 84,9 | 3,877 |
| `bfp4-packed/` | 2 | 1.601,08 | 31,90 | 31,38 | 33,60 | 143,4 | 4,267 |
| `bfp4-packed/` | 4 | 2.176,26 | 49,41 | 48,67 | 52,75 | 262,2 | 4,971 |
| `bfp8-packed/` | 2 | 1.345,92 | 22,67 | 22,31 | 23,96 | 147,1 | 6,139 |
| `bfp8-packed/` | 4 | 1.530,87 | 36,57 | 36,53 | 40,00 | 281,6 | 7,040 |

Calidad de cuantizacion (KL medio frente a BF16 sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en modo plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---:|---:|
| `bfp4-packed/` | Atencion, DeltaNet y MLP `bfloat4_b`; LM head `bfloat8_b`; resto `bf16` | 18,572 | 0,02909 |
| `bfp8-packed/` | Atencion, DeltaNet y MLP `bfloat8_b`; resto `bf16` | 31,927 | 0,00071 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se indica que la decodificacion greedy-32 coincide con transformers (32/32) y que la PCC por capa es >= 0,999975.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole (por ejemplo, TT-QuietBox 2 con Blackhole p300c).
- VRAM: no disponible (no es un modelo orientado a GPU; los pesos se empaquetan como tiles Tensix).
- Huella en disco: 18,572 GB para `bfp4-packed/` y 31,927 GB para `bfp8-packed/`; el repo completo ocupa 47,0 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole. Con 1 chip y BFP4 se obtienen 21,09 tok/s de decodificacion; con 4 chips, 49,41 tok/s.
- Consumo: de 84,9 W (1 chip, BFP4) a 281,6 W (4 chips, BFP8), con limite de placa de 180 W por dispositivo.
- Despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con `tensix-kernels` sobre TT-NN 0.83.0. La model card incluye comandos de descarga con `hf download` y ejecucion con `tensix-runner run`.
- Desempaquetado a BF16: `python -m tensix_bfp.packed unpack` desde `tensix-bfp-gptq`.
- Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: los valores de la tabla de benchmarks son las unicas cifras publicadas; no se proporcionan latencias por token individuales.

## Comparativa con modelos similares

La comparativa natural es entre las dos variantes publicadas del mismo modelo, ya que no se ofrecen datos de modelos rivales en la informacion disponible (la model card remite a BENCHMARKS.md para "rivals", no incluido).

| Variante | Precision | Tamano empaquetado (GB) | KL medio a BF16 | Decode tg128, 2 chips (tok/s) | Energia, 2 chips (J/tok) |
|---|---|---:|---:|---:|---:|
| Arete-27B Tensix BFP4 | `bfloat4_b` + `bfloat8_b` | 18,572 | 0,02909 | 31,90 | 4,267 |
| Arete-27B Tensix BFP8 | `bfloat8_b` | 31,927 | 0,00071 | 22,67 | 6,139 |

Frente a otros modelos de 27B (por ejemplo, la familia Qwen3.8-27B original): no disponible, al no haber datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia medible frente a BF16 (KL medio de 0,02909, unas 41 veces mayor que BFP8). Para tareas sensibles a la precision conviene evaluar BFP8 o desempaquetar a BF16.
- Solo se distribuyen pesos empaquetados para Tensix; no son directamente cargables en transformers sin desempaquetar. La libreria declarada es `transformers`, pero el autor documenta el uso con `tensix-runner`.
- El modelo esta atado al ecosistema TT-NN 0.83.0 y a versiones concretas de `tensix-runner` y `tensix-kernels` (fuentes del 15 y 17 de diciembre de 2026); cambios de version pueden romper la ejecucion.
- El rendimiento publicado es con batch 1 y decodificacion sin MTP; no hay datos de concurrencia alta ni de latencias bajo carga.
- No se dispone de listado de idiomas ni de evaluaciones de sesgo, alucinacion o seguridad en la informacion proporcionada.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base NousResearch/Arete-27B y de Qwen/Qwen3.8-27B.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de ejecucion en el Model Zoo: https://modelzoo.xylolabs.com/m/arete-27b-tenstorrent-tensix/
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md en el repositorio del modelo
