# Solstice-AI/Qwopus3.8-27B-Flash-mlx-oQ4e-1M

## Resumen

Qwopus3.8-27B-Flash-mlx-oQ4e-1M es una cuantizacion oficial en formato MLX (oQ4e, precision mixta de 4 bits con atencion y proyecciones en BF16) del modelo Jackrong/Qwopus3.8-27B-Flash, publicada por Solstice-AI. El modelo base deriva de la familia Qwen3.5 y combina generacion condicional con vision multimodal; esta version anade una ventana de contexto nativa de 1.048.576 tokens (1M) mediante escalado YaRN y esta disenada especificamente para ejecutarse en Macs con Apple Silicon y memoria unificada a traves de MLX y mlx-lm.

El modelo resuelve el problema de desplegar un LLM multimodal de 27.781 millones de parametros con contexto extremadamente largo en hardware de consumo Apple, sin necesidad de flags de configuracion adicionales en el comando de ejecucion. Su relevancia actual reside en la combinacion de tres factores poco frecuentes en modelos abiertos de este tamano: contexto de 1M tokens con recuperacion exacta declarada, soporte de imagen-texto y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

La ficha se centra en la version cuantizada MLX; los datos de arquitectura y entrenamiento del modelo original no estan detallados en la informacion disponible y se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 / Qwopus Conditional Generation con vision multimodal |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens (1M, YaRN) |
| Tipos de cuantizacion | oQ4e (MLX, precision mixta 4 bits con atencion y proyecciones en BF16); el modelo base admite otras cuantizaciones no detalladas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 17,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible describe la arquitectura como Qwen3.5 / Qwopus Conditional Generation con vision multimodal, e incluye un componente mmproj para el proyector de imagenes. No se detalla el numero de capas, dimensiones ocultas, tipo de atencion ni si emplea mezcla de expertos. La ventana de contexto de 1M tokens se obtiene mediante escalado YaRN sobre el modelo base, y la cuantizacion oQ4e mantiene atencion y proyecciones en BF16 mientras reduce el resto de pesos a 4 bits, lo que preserva calidad en las partes mas sensibles del calculo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones de decodificacion. La model card solo indica que se trata de una cuantizacion oficial con contexto de 1M "nativo" y sin necesidad de flags adicionales en el comando de ejecucion.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento cientifico y resolucion de problemas algoritmicos, segun los benchmarks declarados (ARC-C, LiveCodeBench v6).
- Ingenieria de software agéntica: el modelo declara resultados en SWE-bench Pro y QwenSWEBench, orientados a refactorizacion de arquitecturas complejas.
- Vision multimodal: pipeline image-text-to-text con proyector mmproj, lo que permite entrada de imagenes junto con texto.
- Recuperacion en contexto largo: needle test declarado con 100% de exactitud entre 256K y 1M tokens.
- Automatizacion de escritorio y sistemas operativos (OSWorld-Verified), lo que implica capacidad de interaccion con entornos y herramientas.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Analisis de repositorios completos: con 1M tokens de contexto, el modelo puede ingerir una base de codigo de gran tamano y responder preguntas sobre arquitectura, dependencias o deuda tecnica sin fragmentar el codigo en trozos.
- Refactorizacion agéntica en CI/CD: los resultados declarados en SWE-bench Pro (61,7%) y QwenSWEBench (79,0%) lo hacen adecuado para tareas de modificacion de codigo multi-archivo supervisadas por pipelines automatizados.
- Automatizacion de escritorio y pruebas end-to-end: el rendimiento declarado en OSWorld-Verified (84,3%) sugiere uso en agentes que operan interfaces graficas o entornos de sistema para validacion de aplicaciones.
- Asistencia sobre documentacion tecnica extensa: manuales, normativas o expedientes de cientos de miles de tokens pueden procesarse en una sola pasada, con recuperacion exacta de datos concretos.
- Procesamiento de imagenes con contexto textual largo: al ser image-text-to-text, permite combinar capturas, diagramas o documentos escaneados con grandes volumenes de texto de referencia, por ejemplo en auditoria documental.
- Desarrollo local en Mac: al estar cuantizado en MLX oQ4e, permite ejecutar un modelo de 27,8B parametros con vision y contexto largo en un Mac con memoria unificada, sin GPU dedicada ni servicios en la nube.
- Prototipado de agentes de investigacion: la combinacion de razonamiento cientifico (ARC-C declarado en 719 en 4 bits) y contexto de 1M facilita tareas de sintesis sobre corpus amplios.

## Benchmarks y rendimiento

Resultados declarados en la model card. No se especifica el arnes de evaluacion ni la version exacta del modelo base empleada en cada prueba.

| Benchmark | Disciplina | Qwopus3.8-27B-Flash (1M) | Claude Opus 4.6 Max | GPT-4o |
|---|---|---|---|---|
| SWE-bench Pro | Ingenieria de software agéntica | 61,7% | 53,4% | 48,9% |
| LiveCodeBench v6 | Problemas algoritmicos | 90,3% | 88,8% | 72,8% |
| QwenSWEBench | Refactorizacion de arquitecturas complejas | 79,0% | 63,8% | 61,2% |
| OSWorld-Verified | Automatizacion de escritorio y SO | 84,3% | 72,7% | 58,7% |
| ARC-C (Challenge) | Razonamiento cientifico | 735 (8 bits) / 719 (4 bits) | ~710-720 | 63,8% |
| Long-Context Needle | Recuperacion de 256K a 1M tokens | 100% (exacto a nivel de bit) | Pass | Pass |

Nota: los valores de ARC-C se expresan en escala absoluta mientras que los de GPT-4o se expresan en porcentaje; no son directamente comparables sin conocer la escala del arnes. Los resultados de Claude Opus 4.6 Max y GPT-4o proceden de la propia model card y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 17,0 GB en formato MLX oQ4e; se necesita al menos esa cantidad de memoria unificada mas margen para el contexto KV. Con 1M tokens de contexto, la cache KV puede crecer de forma significativa y requerir memoria adicional no cuantificada en la informacion disponible.
- Plataforma: exclusivamente Apple Silicon (M-series) con memoria unificada; no es compatible con CUDA ni con GPUs NVIDIA.
- GPU recomendadas: no aplica en el sentido tradicional; se requiere un Mac con suficiente memoria unificada. Para contexto de 1M conviene un equipo con 32 GB o mas; la informacion disponible no especifica un minimo oficial.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Macs de consumo con memoria unificada suficiente; no cabe en GPUs NVIDIA de consumo por incompatibilidad de formato.
- Despliegue: MLX y mlx-lm. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwopus3.8-27B-Flash-mlx-oQ4e-1M | 27,8B | 1M | Si | Apache 2.0 | Apple Silicon (MLX) |
| Jackrong/Qwopus3.8-27B-Flash (base) | 27,8B | no disponible | Si | Apache 2.0 | Multiples (pesos originales) |
| Claude Opus 4.6 Max | no disponible | no disponible | no disponible | Propietaria | API |
| GPT-4o | no disponible | no disponible | Si | Propietaria | API |

La comparativa con modelos abiertos de tamano similar no esta disponible en la informacion proporcionada. Las alternativas propietarias se incluyen solo porque aparecen en los benchmarks de la model card.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta validado y probablemente sea inferior.
- Contexto de 1M: aunque el needle test declara recuperacion exacta, el coste de memoria de la cache KV a esa longitud puede ser prohibitivo en equipos con menos de 32-64 GB de memoria unificada.
- Dependencia de plataforma: el formato MLX limita el uso a Apple Silicon; no es desplegable en servidores con GPUs NVIDIA sin reconvertir los pesos.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier LLM, debe validarse la salida en produccion.
- Sesgos: no documentados en la model card.
- Benchmarks: los resultados declarados por el autor no se han verificado de forma independiente y las comparaciones con modelos propietarios pueden no ser homogeneas.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Jackrong/Qwopus3.8-27B-Flash y de Qwen para confirmar el cumplimiento.
- Madurez: el modelo tiene pocas descargas (174) y likes (2) en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstice-AI/Qwopus3.8-27B-Flash-mlx-oQ4e-1M
- Modelo base: https://huggingface.co/Jackrong/Qwopus3.8-27B-Flash
- Organizacion Solstice-AI: https://huggingface.co/Solstice-AI
- Qwen AI: https://huggingface.co/Qwen
