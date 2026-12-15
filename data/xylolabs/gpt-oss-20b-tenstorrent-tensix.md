# Xylolabs/gpt-oss-20b-Tenstorrent-Tensix

## Resumen

`Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` es una cuantizacion especifica de `openai/gpt-oss-20b` para las NPU Tensix de Tenstorrent (Wormhole y Blackhole), publicada por Xylolabs. El modelo base es un transformer MoE de 21B parametros totales con 3.6B activos, disenado por OpenAI para razonamiento, tareas agenticas y casos de uso locales o especializados con baja latencia. Esta variante reempaqueta los pesos en tiles Tensix y aplica cuantizacion en bloque (block floating point) en dos formatos: BFP4 y BFP8.

La relevancia de esta ficha radica en que permite ejecutar un modelo open-weight de OpenAI sobre hardware alternativo a GPU (aceleradores Tenstorrent), con licencia Apache 2.0 y un formato de pesos optimizado para TT-NN. El repo ocupa 34.2 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` y `bfp8-packed/`), con tamanos de 13.246 GB y 22.802 GB respectivamente, y una divergencia KL respecto a BF16 de 0.0636 y 0.0488 sobre 8.188 posiciones de texto en ingles y coreano.

No es un modelo nuevo: hereda las capacidades, el formato de respuesta harmony y el esquema de razonamiento configurable del `gpt-oss-20b` original, pero anade una capa de cuantizacion y empaquetado especifica para Tensix que requiere herramientas propias (`tensix-runner` y `tensix-bfp-gptq`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) |
| Parametros totales | 21B (modelo base `openai/gpt-oss-20b`) |
| Parametros activos | 3.6B |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en expertos enrutados, bfloat8_b en atencion y LM head, resto bf16); BFP8 (bfloat8_b en atencion, expertos enrutados y LM head, resto bf16); empaquetado como tiles Tensix |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 (con USAGE_POLICY del modelo base) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`tensix_pack.json`, `quant4.json`) |
| Tamano del repo | 34.2 GB |
| Carpeta BFP4 (`bfp4-packed/`) | 13.246 GB empaquetados, KL medio 0.0636 frente a BF16 |
| Carpeta BFP8 (`bfp8-packed/`) | 22.802 GB empaquetados, KL medio 0.0488 frente a BF16 |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Modelo base | `openai/gpt-oss-20b` |

## Arquitectura y entrenamiento

El modelo base `gpt-oss-20b` es un transformer con arquitectura de mezcla de expertos (MoE) de 21B parametros totales y 3.6B activos, entrenado por OpenAI y publicado bajo licencia Apache 2.0. Fue post-entrenado con cuantizacion MXFP4 de los pesos MoE, lo que permite ejecutar el modelo en torno a 16 GB de memoria en su formato original. El modelo se entrena y utiliza con el formato de respuesta harmony, y no funciona correctamente si se emplea otro formato de prompt.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantizacion en bloque (block floating point) y empaquetado en tiles Tensix sobre los pesos del modelo base. En la carpeta BFP4, los expertos enrutados usan `bfloat4_b`, la atencion y el LM head usan `bfloat8_b` y el resto de capas permanece en `bf16`. En la carpeta BFP8, atencion, expertos enrutados y LM head usan `bfloat8_b`, con el resto en `bf16`. La divergencia KL media frente a BF16 se midio sobre 8.188 posiciones de texto plano en ingles (WikiText-2 test) y coreano (Wikipedia en coreano). No se especifica en la informacion disponible el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto con razonamiento configurable en tres niveles de esfuerzo (low, medium, high).
- Cadena de pensamiento completa accesible para depuracion (no pensada para mostrarse al usuario final).
- Capacidades agenticas: function calling, navegacion web y ejecucion de codigo Python.
- Salidas estructuradas (Structured Outputs).
- Soporte de fine-tuning sobre el modelo base.
- Multiples idiomas: la evaluacion KL de esta variante cubre ingles y coreano; el conjunto completo de idiomas soportados no esta disponible en la informacion proporcionada.
- Formato de respuesta harmony obligatorio para un funcionamiento correcto.
- Capacidades de vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Razonamiento local de baja latencia: el modelo activa solo 3.6B de parametros por token, lo que reduce el coste computacional frente a un modelo denso de 21B y lo hace adecuado para despliegues en el borde o en entornos con presupuesto de memoria ajustado (16 GB en el formato original).
- Agentes autonomos con tool calling: el soporte nativo de function calling, navegacion web y ejecucion de Python permite construir agentes multi-paso que consultan APIs, ejecutan codigo y sintetizan resultados.
- Generacion de codigo asistida: el modelo puede integrarse en pipelines de desarrollo para autocompletado, generacion de tests o refactorizacion, con salidas estructuradas para encajar en herramientas de CI/CD.
- Atencion al cliente automatizada: con razonamiento configurable y salidas estructuradas, puede gestionar conversaciones multi-turno y derivar a acciones concretas (creacion de tickets, consultas a bases de datos) mediante function calling.
- Evaluacion y depuracion de razonamiento: al exponer la cadena de pensamiento completa, es util en entornos de investigacion para analizar como llega el modelo a una respuesta y detectar fallos logicos.
- Despliegue sobre aceleradores Tenstorrent: en entornos con NPU Wormhole o Blackhole, esta variante empaquetada permite ejecutar el modelo sin GPU NVIDIA, usando `tensix-runner` como runtime.
- Prototipado de aplicaciones con salidas estructuradas: el soporte de Structured Outputs facilita generar JSON validado para integraciones con sistemas externos.

## Benchmarks y rendimiento

La informacion proporcionada incluye unicamente metricas de fidelidad de cuantizacion (divergencia KL frente a BF16), no benchmarks de tareas:

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---|---|
| Tamano empaquetado (GB) | 13.246 | 22.802 |
| KL medio frente a BF16 | 0.0636 | 0.0488 |
| Posiciones evaluadas | 8.188 | 8.188 |
| Corpus de evaluacion | WikiText-2 test (ingles) y Wikipedia en coreano | WikiText-2 test (ingles) y Wikipedia en coreano |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante. La model card indica que no hay resultados destacados en Blackhole (TT-QuietBox 2) y remite a `BENCHMARKS.md` para el detalle completo.

## Requisitos de hardware

- VRAM/memoria estimada: 13.246 GB para la carpeta BFP4 empaquetada y 22.802 GB para BFP8. El modelo base en su formato original (MXFP4) se ejecuta en torno a 16 GB de memoria.
- GPU recomendadas: no aplica directamente, ya que esta variante esta pensada para NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo base `gpt-oss-20b` esta disenado para ejecutarse en un unico GPU de 80 GB en el caso del 120b; el 20b cabe en 16 GB.
- Cabe en consumer GPU: el modelo base si (16 GB en MXFP4); esta variante empaquetada esta orientada a Tensix, no a GPU consumer.
- Opciones de despliegue: `tensix-runner` (version `e4361257` o superior) para ejecucion directa; `tensix-bfp-gptq` para desempaquetar a BF16. Para el modelo base, Transformers con el chat template de harmony.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Hardware objetivo | Notas |
|---|---|---|---|---|---|
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (BFP4) | 21B / 3.6B | no disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) | 13.246 GB empaquetados, KL 0.0636 |
| `Xylolabs/gpt-oss-20b-Tenstorrent-Tensix` (BFP8) | 21B / 3.6B | no disponible | Apache 2.0 | Tenstorrent Tensix (Wormhole, Blackhole) | 22.802 GB empaquetados, KL 0.0488 |
| `openai/gpt-oss-20b` (base) | 21B / 3.6B | no disponible | Apache 2.0 | GPU (16 GB en MXFP4) | Modelo original sin cuantizacion Tensix |
| `openai/gpt-oss-120b` | 117B / 5.1B | no disponible | Apache 2.0 | GPU 80 GB (H100, MI300X) | Version mayor para produccion y razonamiento alto |

No se dispone en la informacion proporcionada de comparativas de rendimiento en tareas frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Requiere el formato de respuesta harmony; usarlo con otro formato produce resultados incorrectos.
- La cadena de pensamiento completa no debe mostrarse al usuario final.
- La cuantizacion BFP4 introduce una divergencia KL de 0.0636 frente a BF16, mayor que la de BFP8 (0.0488); en tareas sensibles a precision puede ser preferible BFP8.
- No hay resultados destacados en Blackhole (TT-QuietBox 2) segun la model card; el rendimiento en esa plataforma no esta validado.
- Requiere `tensix-runner` version `e4361257` o superior; versiones anteriores no son compatibles.
- La licencia Apache 2.0 incluye el `USAGE_POLICY` del modelo base; es necesario revisarlo antes de uso comercial.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada; se heredan los del modelo base `gpt-oss-20b`.
- Idiomas soportados: no disponibles; la evaluacion KL solo cubre ingles y coreano.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El tamano del repo (34.2 GB) incluye ambas carpetas empaquetadas; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base (120b): https://huggingface.co/openai/gpt-oss-120b
- Repositorio `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Repositorio `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://arxiv.org/abs/2508.10925
- Blog de OpenAI: https://openai.com/index/introducing-gpt-oss/
- Formato harmony: https://github.com/openai/harmony
- Guias de gpt-oss: https://cookbook.openai.com/topic/gpt-oss
- Sitio de gpt-oss: https://gpt-oss.com
- Repositorio gpt-oss: https://github.com/openai/gpt-oss
- Benchmarks de la variante: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
