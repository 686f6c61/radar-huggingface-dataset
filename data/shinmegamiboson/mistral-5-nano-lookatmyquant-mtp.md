# shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp

## Resumen
Mistral-5-Nano-LookAtMyQuant-mtp es una cabecera de prediccion multi-token (MTP, multi-token prediction) publicada por el usuario shinmegamiboson dentro de la coleccion LookAtMyQuant, que adapta el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview a formatos cuantizados y con presupuestos de memoria reducidos (38 GB, 32 GB y 24 GB).

El repositorio concreto contiene unicamente la draft head nativa de MTP de Mistral 5 Nano, no el modelo completo, y se ofrece en dos variantes: una compuerta Row Trellis (`mtp_rtr2`) de 0,88 GB y la version original (`mtp_stock`) de 1,80 GB. Su proposito es la decodificacion especulativa: proponer tres tokens draft por paso y verificar las cuatro posiciones en una sola pasada, lo que permite acelerar la decodificacion autoregresiva sin cambiar la salida greedy.

Es relevante porque la decodificacion especulativa con una draft head dedidcada es una de las tecnicas mas efectivas para mejorar el throughput de inferencia de modelos MoE de gran tamano en una sola secuencia, y aqui se publica con mediciones concretas en Apple Silicon y en GPUs NVIDIA. El modelo base es un MoE de 95B parametros totales y 7B activos, si bien el repositorio solo aporta la cabeza de prediccion y las herramientas del runtime `lamq` (LookAtMyQuant).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft head de prediccion multi-token (MTP) sobre base MoE; sin detalle de la arquitectura interna del modelo base |
| Parametros totales | No disponible para la draft head (tamano en disco: 0,88 GB variante Row Trellis y 1,80 GB variante original) |
| Parametros activos | No disponible para la draft head (el modelo base es MoE 95B-A7B segun su identificador) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Formato propietario LookAtMyQuant (`mtp_rtr2` Row Trellis y `mtp_stock`); no se especifican metodos de cuantizacion adicionales |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `license: other` en Hugging Face) |
| Formato de pesos | Formato propietario de LookAtMyQuant, consumido por el runtime `lamq` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento
La pieza publicada es la draft head nativa de MTP del modelo Mistral 5 Nano. En decodificacion especulativa, esta cabeza propone tres tokens candidatos por paso de generacion y el modelo principal verifica las cuatro posiciones resultantes en una unica pasada, conservando la distribucion greedy. Se ofrecen dos variantes con la misma funcion: la compuerta Row Trellis (`mtp_rtr2`, 0,88 GB), optimizada en tamano, y la version original (`mtp_stock`, 1,80 GB).

El modelo base indicado es mistralai/NemoChonk-Nano-95B-A7B-Preview, de arquitectura MoE con 95B parametros totales y 7B activos. No se dispone en la informacion proporcionada de detalles sobre el corpus de entrenamiento, el numero de tokens vistos, si hubo RLHF o DPO, ni sobre la innovacion interna de la draft head mas alla de la descripcion de verificacion multi-posicion en una sola pasada. El runtime LookAtMyQuant (version 0.8.8 o superior para los modelos de 24 GB y su preset de 12 GB) gestiona la carga, el streaming de expertos desde disco o memoria host y la seleccion de la draft head mediante `--drafter auto`.

## Capacidades
- Decodificacion especulativa con tres tokens draft por paso y verificacion de cuatro posiciones en una pasada con el modelo principal.
- Aceleracion del throughput en decodificacion de un solo flujo (single-stream) en Apple Silicon y GPU NVIDIA, segun mediciones del autor.
- Funcionamiento con `--drafter auto`, que descarga automaticamente la draft head Row Trellis de 0,88 GB.
- Integracion con el runtime `lamq` en modo generacion (`lamq generate`) y servicio (`lamq serve --port 8080`).
- Compatibilidad con los tres modelos de texto de la coleccion LookAtMyQuant (38 GB, 32 GB y 24 GB).
- Capacidades del modelo base (lenguaje, codigo, matematicas, vision con los encoders Pixtral, tool calling, etc.) no estan documentadas en la informacion proporcionada para este repositorio.

## Casos de uso
- Acelerar la inferencia de un modelo MoE de 95B-A7B en Apple Silicon: con el preset 24gb_mac y `--drafter auto`, el runtime reemplaza o mejora la decodificacion autoregresiva con la draft head de 0,88 GB; en el modelo de 32 GB, el autor reporta 61,53 tokens/s frente a 59,41 tokens/s en decodificacion caliente de un flujo, con salida greedy identica token a token.
- Servicios de generacion interactiva de baja latencia: en un servidor `lamq serve`, el modelo principal y la draft head se cargan de forma también gestionada y se puede reducir el tiempo por token, util en asistentes por streaming aunque el beneficio dependa del modelo y de la GPU.
- Evaluacion de decodificacion especulativa en GPUs de centro de datos: comparar la linea base sin draft frente a las variantes `mtp_stock` y `mtp_rtr2` en H100 y B200 para decidir la configuracion por carga (en el modelo de 38 GB, por ejemplo, la original llega a 43,55 tokens/s en B200 frente a 40,47 sin draft, mientras que la Row Trellis baja a 34,53).
- Despliegues con presupuesto de memoria limitado: combinar los presets de 12 GB, 16 GB o 24 GB del runtime con streaming de expertos desde host memory y decidir si el coste de la draft head se justifica en latencia (en el modelo de 24 GB sobre H100 el single-stream sin draft es 46,66 tokens/s frente a 32,14 con draft Row Trellis).
- Investigacion sobre prediccion multi-token y decodificacion especulativa: usar las dos variantes de la draft head como referencia reproducible para medir tasas de aceptacion, exactitud greedy y coste computacional en una arquitectura MoE 95B-A7B.
- Integracion de prototipos de generacion de codigo o matematicas en local: el modelo base recibe prompts de tipo "Why is 1 not prime?" o "What is 17 times 23?" desde la CLI de `lamq`, lo que permite construir un asistente local en equipos Apple Silicon de 128 GB de memoria unificada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo proporciona mediciones internas de throughput en tokens/s con la draft head; se reproducen a continuacion tal cual.

Apple M5 Max, 128 GB de memoria unificada, modelo de 32 GB, decodificacion caliente single-stream:

| Configuracion | Throughput (tokens/s) |
|---|---|
| Sin draft | 59,41 |
| Draft Row Trellis 0,88 GB | 61,53 |

NVIDIA, decodificacion single-stream con todos los expertos en GPU (prompt de 22 tokens, builds ajustados a escala):

| Modelo de texto | GPU | Sin draft | Draft original | Draft Row Trellis |
|---|---|---:|---:|---:|
| 38 GB | B200 | 40,47 | 43,55 | 34,53 |
| 38 GB | H100 | 40,45 | 40,11 | 35,47 |
| 32 GB | B200 | 40,67 | 40,99 | 36,87 |
| 32 GB | H100 | 40,26 | 37,05 | 36,78 |

Modelo de 24 GB en NVIDIA (single-stream, mejor de dos ejecuciones fria y caliente; batch rate es el total de 8 streams):

| GPU | 1 stream | Batch de 8 | 1 stream a 32.768 tokens | Draft Row Trellis | Draft original |
|---|---:|---:|---:|---:|---:|
| H100 | 46,66 | 151,60 | 43,55 | 32,14 | 24,83 |
| B200 | 50,31 | 162,60 | 46,69 | 35,52 | 30,81 |

## Requisitos de hardware
- Tamano de la draft head: 0,88 GB (Row Trellis) y 1,80 GB (original), adicionales al espacio del modelo de texto principal.
- Modelo principal de la coleccion: variantes de 38 GB, 32 GB y 24 GB; el preset de 12 GB requiere la version 0.8.8 o superior del runtime. El preset de Mac realiza streaming de expertos desde disco.
- VRAM estimada: la draft head ocupa menos de 2 GB en GPU; el presupuesto total depende del modelo principal (24-38 GB de pesos, mas cache de expertos y activaciones). En macOS se configura con `--cache-gb` en GB decimales.
- GPUs recomendadas como referencia: NVIDIA H100 y B200 (datos de throughput del autor); Apple M5 Max con 128 GB de memoria unificada. No se aportan datos para GPUs consumer.
- Opciones de despliegue: runtime `lamq` (LookAtMyQuant) en modo `generate` o `serve --port 8080`, con `--device cuda` para NVIDIA y presets de memoria (12gb, 16gb, 24gb; 24gb_mac en Apple Silicon). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ver tablas de benchmarks; destaca 46,66-50,31 tokens/s single-stream en el modelo de 24 GB sobre H100 y B200 sin draft, y 151,60-162,60 tokens/s totales en batch de 8.

## Comparativa con modelos similares

| Modelo | Relacion | Tamano en disco | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-LookAtMyQuant-mtp (este repo) | Draft head MTP, variantes Row Trellis y original | 0,88 GB / 1,80 GB | Tabla mediante decodificacion especulativa sobre Mistral 5 Nano | mistral-5-ecosystem-open-weight-license | HF, via shinmegamiboson |
| Mistral-5-Nano-LookAtMyQuant-38GB | Modelo completo cuantizado | 38 GB | Generacion de texto | misma licencia | HF |
| Mistral-5-Nano-LookAtMyQuant-32GB | Modelo completo cuantizado | 32 GB | Generacion de texto | misma licencia | HF |
| Mistral-5-Nano-LookAtMyQuant-24GB | Modelo completo cuantizado | 24 GB | Generacion de texto | misma licencia | HF |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | Modelo base original | no disponible | Generacion de texto, MoE 95B-A7B | no disponible en la informacion | HF |

No se dispone de datos sobre parametros, contexto ni rendimiento de calidad de los modelos comparables mas alla de lo indicado; la comparativa es, por tanto, de disponibilidad y funcion.

## Limitaciones y advertencias
- El repositorio no contiene un modelo generativo completo, sino una draft head de prediccion multi-token; no puede usarse de forma autonoma sin el modelo principal y el runtime `lamq`.
- No se dispone de datos de contexto, parametros exactos de la draft head, idiomas soportados ni sesgos conocidos.
- Riesgo de desajuste de version: el preset de 12 GB necesita `lookatmyquant` 0.8.8 o superior.
- El rendimiento de la decodificacion especulativa depende fuertemente del hardware y del modelo: en el modelo de 24 GB sobre H100 y B200 ambas draft heads reducen el throughput single-stream (de 46,66 a 32,14-24,83 tokens/s en H100, y de 50,31 a 35,52-30,81 en B200); en el de 38 GB sobre H100 la draft original tambien queda por debajo de la linea base (40,11 frente a 40,45).
- Los datos de throughput de NVIDIA proceden de builds ajustados a escala con el mismo layout empaquetado que los pesos publicados, no de mediciones sobre los pesos finales; ademas, en el modelo de 32 GB sobre Apple Silicon el beneficio medido es pequeno (59,41 a 61,53 tokens/s).
- La licencia es la Mistral 5 Ecosystem Open-Weight License y no una licencia permisiva tipo Apache 2.0 o MIT; deben revisarse sus condiciones reales antes de cualquier uso comercial.
- El autor del repositorio es un usuario individual (shinmegamiboson) y no Mistral AI; conviene verificar la trazabilidad y reproducibilidad de las conversiones frente al modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Coleccion completa: https://huggingface.co/collections/shinmegamiboson/mistral-5-nano-lookatmyquant-6b24b44f638d3be5618e99c8
- Modelo de 38 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-38GB
- Modelo de 32 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-32GB
- Modelo de 24 GB: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-24GB
- Encoders de imagen Pixtral: https://huggingface.co/shinmegamiboson/Mistral-5-Nano-LookAtMyQuant-vision
- Licencia: LICENSE.md dentro del repositorio (Mistral 5 Ecosystem Open-Weight License)
