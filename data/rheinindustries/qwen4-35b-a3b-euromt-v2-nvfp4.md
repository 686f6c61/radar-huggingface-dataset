# RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4

## Resumen

Qwen4-35B-A3B-EuroMT-v2-NVFP4 es una cuantizacion NVFP4 (FP4 de 4 bits con escala por bloque) del especialista en traduccion europea Qwen4-35B-A3B-EuroMT-v2, desarrollada por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B. El objetivo es desplegar un modelo MoE de gran tamano en una unica GPU de consumo NVIDIA RTX 5090 (32 GB GDDR7, arquitectura Blackwell sm_120a), manteniendo la calidad del especialista original. La tecnica de construccion es una "fusion quirurgica": se injertan los adaptadores rsLoRA del especialista sobre los pesos ya cuantizados del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, preservando byte a byte (SHA-256 verificado) los shards NVFP4 de los expertos MoE enrutados y la tabla FP8 de 20.5B parametros de la capa 1 PLE.

El modelo cubre 12 idiomas europeos (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano) y esta especializado en dos tareas: traduccion automatica en 66 pares (132 direcciones) y correccion gramatical con salida JSON explicada. Segun el autor, conserva ademas capacidades generales de codigo, conocimiento factual, logica y matematicas con un 97.5% de acierto en un conjunto de retencion de 40 preguntas.

Es relevante ahora porque demuestra que un MoE de 56.8B parametros totales (con 3B activos) puede servirse en una sola GPU de consumo con decodificacion especulativa MTP3 NEXTN y alcanzar 294.8 tok/s en generacion de correccion gramatical, un regimen de rendimiento poco habitual para modelos de este tamano en hardware no profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con capas Mamba SSM y mecanismo PLE (N-gram embedding) en capa 1; tipo `qwen4_moe` / `qwen4_exp` |
| Parametros totales | 56.823.261.843 (56.8B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 8.192 tokens (configuracion de servicio verificada en SGLang) |
| Tipos de cuantizacion | NVFP4 (expertos MoE enrutados), FP8 (tabla PLE de 20.5B), BF16 (matrices rsLoRA y modulos Mamba SSM) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46.9 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) que incorpora capas de espacio de estados (Mamba SSM) en lugar de atencion clasica en parte de la red, y una tabla PLE (N-gram embedding) de 20.5B parametros en la capa 1. El checkpoint aqui publicado es una cuantizacion NVFP4 del especialista EuroMT-v2, no un entrenamiento nuevo: RheinIndustries parte del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4 y le aplica una fusion quirurgica de los 134 adaptadores rsLoRA y 62 modulos BF16 del especialista, con un `mean_rel_delta_norm` de 0.058605. Los shards NVFP4 de los expertos MoE y la tabla FP8 PLE se preservan identicos (6 de 11 shards verificados con SHA-256), de modo que el autor declara 0% de error de cuantizacion en esas partes.

El especialista EuroMT-v2 se entreno sobre el dataset RheinIndustries/EuroMT-Clean-12L para traduccion en 66 pares de idiomas y sobre RheinIndustries/EuroGEC-Real-12L para correccion gramatical. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se uso RLHF o DPO; esos datos no estan disponibles. La innovacion tecnica destacable es la receta de servicio: decodificacion especulativa MTP3 NEXTN con KV en BF16 y Mamba SSM en BF16, que el autor presenta como la unica configuracion "lossless" verificada en RTX 5090.

## Capacidades

- Traduccion automatica en 66 pares (132 direcciones) entre 12 idiomas europeos, incluidos pares directos no ingleses (por ejemplo, de aleman a polaco sin pasar por ingles).
- Correccion gramatical multilingue con salida JSON explicada (lista de ediciones con justificacion), ademas de correccion en texto plano.
- Generacion de texto general, razonamiento logico, conocimiento factual y matematicas, segun el conjunto de retencion del autor.
- Generacion de codigo y respuesta a preguntas tecnicas, con retencion declarada del 97.5% en el conjunto de 40 preguntas.
- Capacidades multimodales (pipeline `image-text-to-text`), heredadas del modelo base Qwen4.
- Modo de razonamiento extendido con etiquetas think, segun la nomenclatura del modelo base.
- Soporte de decodificacion especulativa MTP3 NEXTN en SGLang.
- No se documenta en la informacion disponible soporte explicito de tool calling o function calling, ni de agentes multi-paso.

## Casos de uso

- Traduccion profesional europea en produccion: el modelo cubre 66 pares directos con un chrF++ medio de 62.77 en el conjunto EuroMT-Clean-12L, lo que permite sustituir pipelines en cascada (via ingles) por traduccion directa X↔Y con chrF++ de 61.46, reduciendo errores de pivotaje en pares como checo-ucraniano o sueco-polaco.
- Localizacion de documentacion tecnica y legal en 12 idiomas: con contexto de 8.192 tokens se pueden procesar secciones completas manteniendo coherencia terminologica, y la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales.
- Correccion gramatical integrada en editores y correctores: con un F0.5 de 0.6993 y una tasa de sobre-edicion del 3.33% en texto limpio, el modelo es adecuado para sugerencias de correccion en produccion donde los falsos positivos son costosos.
- Correccion con explicacion estructurada: la salida JSON explicada (F0.5 de 0.4938, 47.5% de JSON valido) sirve para herramientas de ensenanza de idiomas o revision asistida donde el usuario necesita saber por que se propone cada cambio.
- Servicio en una sola RTX 5090: con 29.67 GiB de VRAM y offload del PLE a memoria fijada del host, un solo equipo de consumo puede servir traduccion y correccion a 294.8 tok/s en GEC y 256.5 tok/s en traduccion con concurrencia 1, y 178.7 tok/s agregados con 16 peticiones concurrentes.
- Traduccion de atencion al cliente multilingue: el modelo puede gestionar conversaciones multi-turno en los 12 idiomas soportados dentro de la ventana de 8.192 tokens, con latencia baja gracias a la decodificacion especulativa NEXTN.
- Procesamiento de documentos con imagenes: al heredar el pipeline image-text-to-text, puede extraer y traducir texto de capturas o documentos escaneados en los idiomas europeos cubiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, marcados como `verified: false` en el model-index):

| Benchmark | Metrica | Valor |
|---|---|---|
| EuroGEC-Real-12L (480 filas, 12 idiomas) | Edit F0.5 | 0.6993 |
| EuroGEC-Real-12L | Precision | 0.8009 |
| EuroGEC-Real-12L | Recall | 0.4638 |
| EuroGEC-Real-12L | Exact Match | 0.625 |
| EuroGEC-Real-12L (180 filas limpias) | Clean Over-Edit Rate | 0.0333 |
| Explained JSON GEC (120 filas) | F0.5 | 0.4938 |
| Explained JSON GEC | JSON valido | 0.475 |
| EuroMT-Clean-12L (396 filas) | 66-Pair chrF++ | 62.77 |
| EuroMT-Clean-12L | Direct Non-English X↔Y chrF++ | 61.46 |
| EuroMT-Clean-12L | EN↔X chrF++ | 69.61 |
| General Retention 40 (Code/Fact/Logic/Math) | Accuracy | 0.975 |

Rendimiento de servicio verificado por el autor en 1× RTX 5090 (32 GB GDDR7, sm_120a, ~29.67 GiB VRAM, PLE offload a memoria fijada):

| Configuracion | Throughput |
|---|---|
| GEC, concurrencia 1 | 294.8 tok/s (p50 291.0) |
| Traduccion, concurrencia 1 | 256.5 tok/s |
| Agregado, concurrencia 16 | 178.7 tok/s |

El autor advierte de dos configuraciones no lossless: FP8 KV cache degrada el F0.5 en 1.09 puntos, y el desenrollado PLE+NGRAM produce solo un 58.3% de paridad con decodificacion greedy por desincronizacion del historial de anillo PLE ante tokens borrador rechazados.

## Requisitos de hardware

- VRAM estimada: ~29.67 GiB en la configuracion verificada, con el PLE de 20.5B parametros en FP8 offloaded a memoria del host (backend `pinned`).
- GPU verificada: 1× NVIDIA GeForce RTX 5090 (32 GB GDDR7, sm_120a). Requiere arquitectura Blackwell para las instrucciones NVFP4.
- No cabe en GPUs consumer anteriores (RTX 4090, 24 GB) por el tamano del checkpoint cuantizado y el PLE; se desconoce si otras GPUs Blackwell de menor VRAM son viables.
- Despliegue verificado: SGLang (`main`) con `--tp-size 1`, FlashInfer >= 0.7.5.post1, transformers >= 5.26.0 y `--trust-remote-code`. El autor proporciona el comando completo de lanzamiento en la model card.
- Ajuste critico: en hosts con 128 GB de RAM o menos, exportar `MAX_JOBS=4` y `FLASHINFER_JIT_MAX_JOBS=4` para evitar el OOM killer durante la compilacion JIT de CUTLASS `fused_moe_120`.
- Latencia y throughput: 294.8 tok/s (GEC, C=1), 256.5 tok/s (traduccion, C=1), 178.7 tok/s agregados (C=16).
- No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa numerica fiable. Como referencia estructural:

| Modelo | Parametros totales | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Qwen4-35B-A3B-EuroMT-v2-NVFP4 | 56.8B (3B activos) | 8.192 | Apache 2.0 | 1× RTX 5090 (NVFP4) |
| Qwen4-35B-A3B (base) | 56.8B (3B activos) | no disponible | Apache 2.0 | multi-GPU o cuantizacion |
| RheinIndustries/Qwen4-35B-A3B-EuroMT-v2 (BF16) | 56.8B (3B activos) | no disponible | Apache 2.0 | no cabe en GPU consumer |

Los datos de rendimiento de los modelos comparables no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks del model-index estan marcados como no verificados (`verified: false`); son resultados declarados por el autor y no han sido reproducidos de forma independiente.
- El recall en correccion gramatical es bajo (46.4%): el modelo prioriza precision (80.1%) y tiende a omitir errores antes que a introducir correcciones incorrectas.
- La salida JSON explicada solo es valida en el 47.5% de los casos, con un F0.5 de 0.4938; no es adecuada para pipelines que exijan JSON estricto sin validacion posterior.
- Ventana de contexto limitada a 8.192 tokens en la configuracion de servicio verificada; no se documenta soporte para contextos mayores.
- Requiere hardware Blackwell (sm_120a) por las instrucciones NVFP4; no es desplegable en GPUs Ampere o Ada sin reconversion.
- Dependencia de versiones concretas (SGLang `main`, FlashInfer >= 0.7.5.post1, transformers >= 5.26.0) y de ajustes de compilacion JIT; la configuracion de servicio es fragil y el autor documenta dos recetas no lossless que degradan la calidad.
- Riesgo de alucinacion y sesgos: la model card no documenta evaluaciones de sesgo ni de tasas de alucinacion; al ser un especialista en traduccion y correccion, su comportamiento fuera de dominio depende de la retencion de capacidades generales (97.5% en solo 40 preguntas).
- El modelo base es Qwen4-35B-A3B, por lo que hereda los sesgos y limitaciones de sus datos de entrenamiento, no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y del checkpoint RadixArk del que deriva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2-NVFP4
- Modelo especialista base (BF16): https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de partida: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset de traduccion: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Dataset de correccion gramatical: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Repositorio del estudio tecnico (logs, parches, benchmarks): https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo del estudio: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
