# sprapp/malay35b-pqm

## Resumen

malay35b-pqm es un ajuste fino del modelo MoE Qwen3.6-35B-A3B de Alibaba Cloud, especializado en malayo (ms) mediante continuacion de preentrenamiento y SFT, y empaquetado en el formato propietario `.pqm` para el servidor de inferencia `prism-engine` (Rust/CUDA) desarrollado por BizTransit Sdn Bhd. El modelo base es un MoE de 35.000 millones de parametros con 3.000 millones activos por token, 40 capas (30 de atencion lineal Gated DeltaNet y 10 de atencion completa) y 256 expertos enrutados mas uno compartido con top-8.

La relevancia practica del modelo radica en su doble peculiaridad: por un lado, ofrece un ajuste especifico para malayo sobre una arquitectura hibrida eficiente en computo; por otro, su distribucion esta parcialmente sujeta a una licencia propietaria (BizTransit) que cubre el recipe de entrenamiento, el contenedor `.pqm` y el motor de inferencia, mientras que los pesos derivados del modelo base permanecen bajo Apache-2.0. El repositorio pesa 39,9 GB, con cuantizacion mixta de ~4,56 bits por peso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido Qwen3.6-35B-A3B (30 capas Gated DeltaNet linear-attention + 10 capas full attention) |
| Parametros totales | 35B (35.000 millones, aproximado segun nombre) |
| Parametros activos | 3B (top-8 routing sobre 256 expertos enrutados + 1 compartido) |
| Longitud de contexto | No disponible explicitamente; `--max-seq 8192` recomendado en la configuracion de servicio |
| Tipos de cuantizacion | `.pqm` mixto Marlin-packed: Q4_K (embedding, QKV/attn, expertos enrutados), Q6_K (experto compartido, output), F32 (normas, SSM gates). ~4,56 BPW |
| Idiomas soportados | Malayo (ms), ingles (en) |
| Licencia | BizTransit proprietary (capa `.pqm`, recipe CPT/SFT, `prism-engine`) + Apache-2.0 (pesos base derivados de Qwen3.6-35B-A3B) |
| Formato de pesos | `.pqm` (contenedor propietario); no compatible con vLLM, llama.cpp, Ollama ni transformers |

## Arquitectura y entrenamiento

El modelo parte del backbone MoE de Qwen3.6-35B-A3B, con `hidden_size=2048`, 40 capas, 256 expertos enrutados mas uno compartido y `vocab_size=248077` (243 tokens anadidos al vocabulario base durante el CPT). Las capas hibridas combinan atencion lineal Gated DeltaNet (30 capas) con atencion completa (10 capas), una arquitectura disenada para reducir el coste cuadratico del attention clasico y manejar mejor contextos largos.

El proceso de ajuste incluye continuacion de preentrenamiento (CPT) en malayo seguido de supervisado (SFT), ambos con recipe propietaria de BizTransit. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF/DPO. El modelo conserva capacidades de vision heredadas del tower base mediante un bridge externo (`oaica/qwen36-vision-tower`), aunque el modulo de vision no esta incluido en este repositorio. La inferencia requiere obligatoriamente `prism-engine` y un sidecar de tokenizador (`.tok`) que el propio `.pqm` no embebe.

## Capacidades

- Generacion de texto en malayo e ingles con calidad coherente (verificado en A100 y RTX 4060).
- Razonamiento aritmetico y de logica basica (verificado segun el README).
- Modo de razonamiento siempre activo: el modelo emite primero un bloque think (~100-900 tokens) antes de la respuesta final.
- Soporte de vision mediante el bridge `oaica/qwen36-vision-tower` (no incluido en el repo).
- Compatibilidad OpenAI en endpoints `POST /v1/completions` y `POST /v1/chat/completions`, incluyendo streaming.
- No incluye soporte nativo de tool calling o function calling segun la informacion disponible.
- No se mencionan capacidades de agentes multi-paso ni multilingues mas alla de ms/en.

## Casos de uso

- **Asistente conversacional en malayo**: atender consultas de usuarios malayo-hablantes en entornos empresariales con un modelo afinado especificamente en ese idioma, aprovechando la ventaja del CPT sobre el modelo base.
- **Generacion de documentacion tecnica bilingue**: produccion de documentacion en malayo/ingles para empresas de Malasia y Singapur, con soporte de contexto de hasta 8192 tokens en la configuracion recomendada.
- **Traduccion asistida ms-en**: parafraseo y traduccion entre ambos idiomas en pipelines editoriales o de atencion al cliente.
- **Analisis razonado de texto**: aprovechar el bloque think siempre activo para tareas que requieren razonamiento previo (resumen analitico, extraccion de conclusiones) en documentos en malayo.
- **Procesamiento multimodal**: si se despliega el bridge `qwen36-vision-tower`, uso para descripcion de imagenes o respuestas visuales en entornos donde el malayo es el idioma principal.
- **Procesos batch de generacion**: integracion en pipelines internos sobre GPU consumer (A100 80 GB produce ~40 tok/s con offload de expertos a RAM) para generar catalogos, respuestas estandar o contenido de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El README unicamente reporta verificaciones de arranque (coherencia en ingles y malayo, aritmetica correcta) y mediciones de throughput: ~40 tok/s en A100 80 GB con configuracion de produccion (`--n-cpu-moe 36 --moe-cache-experts 2048`), y ~5,8 GB de VRAM con RTX 4060 Laptop en modo offload.

## Requisitos de hardware

- **VRAM estimada**: ~19 GB para residencia completa en GPU (pesos + scratch de batch). En configuracion de produccion sobre A100 80 GB con offload de expertos: 10,9 GB VRAM + 15,2 GiB de RAM host en page-locked memory.
- **GPU recomendadas**: A100 (sm_80) y Ada/Ampere (sm_86/sm_89). El README valida A100 80 GB como configuracion de produccion.
- **GPU consumer**: si, funciona en RTX 4060 Laptop (8 GB) con `--n-cpu-moe 38 --moe-cache-experts 512`, usando ~5,8 GB VRAM y ~16 GB de RAM host.
- **Opciones de despliegue**: exclusivamente `prism-engine` (propietario, no incluido en el repo). No compatible con vLLM, llama.cpp, Ollama, TGI ni transformers.
- **Latencia y throughput**: ~40 tok/s en A100 80 GB (configuracion de produccion). No hay datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| malay35b-pqm | 35B (3B activos) | 8192 (config recomendada) | BizTransit + Apache-2.0 | Solo via `prism-engine` | Formato `.pqm` propietario; tokenizador sidecar |
| Qwen/Qwen3.6-35B-A3B | 35B (3B activos) | No disponible | Apache-2.0 | Abierta (Hugging Face) | Modelo base; estandares GGUF/safetensors |
| Otros modelos malayos MoE | No disponible | No disponible | No disponible | No disponible | No hay alternativas comparables identificadas en la informacion proporcionada |

## Limitaciones y advertencias

- **`temperature=0` puede colapsar**: la decodificacion greedy provoca repeticiones y tokens basura en esta pila de servicio; se recomienda `temperature >= 0.15`.
- **Caida o duplicacion intermitente de sub-tokens** en algunas entradas de codigo y aritmetica (issue abierta segun el README). El JSON estricto puede salir mal formado; validar siempre la salida estructurada.
- **Modo think obligatorio**: el modelo razona siempre antes de responder; con `PRISMX_STRIP_THINK_OPENAI=1` el bloque se oculta, pero si `max_tokens` es insuficiente la respuesta llega vacia con `finish_reason: "length"` (usar >=1000 para prosa/malayo, >=2000 con imagenes).
- **Dependencia total de `prism-engine`**: el formato `.pqm` es propietario y no legible por herramientas estandar; no hay alternativa de despliegue abierta.
- **Tokenizador externo obligatorio**: el `.pqm` no embebe tokenizador; hay que pasar `.tok` via `PRISMX_TOKENIZER`.
- **Vision no incluida por defecto**: requiere el bridge `oaica/qwen36-vision-tower` y activar funcionalidad adicional.
- **Licencia compuesta**: el uso comercial de los pesos base se rige por Apache-2.0, pero el contenedor `.pqm`, el recipe y el motor requieren licencia separada de BizTransit Sdn Bhd. Revisar el archivo NOTICE antes de produccion.
- **Idiomas limitados**: solo malayo e ingles; no hay datos de rendimiento en otros idiomas.
- **Argumentos posicionales del servidor**: el primer argumento posicional es la ruta del modelo y el segundo la direccion de bind; invertirlos rompe el arranque silenciosamente (el servidor bindea 0.0.0.0:8080 por defecto).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sprapp/malay35b-pqm
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Archivo NOTICE y licencia: https://huggingface.co/oaica/oaica-35b-malay-260827/blob/main/NOTICE
- Bridge de vision: `oaica/qwen36-vision-tower` (no incluido en este repositorio)
- Contacto para acceso a `prism-engine`: sprappcom (via Hugging Face)
