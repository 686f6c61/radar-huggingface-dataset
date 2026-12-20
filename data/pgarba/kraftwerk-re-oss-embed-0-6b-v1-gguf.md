# pgarba/kraftwerk-re-oss-embed-0.6b-v1-gguf

## Resumen

Kraftwerk RE Model B es un encoder de embeddings especializado en ingenieria inversa de binarios, desarrollado por el autor pgarba como parte del proyecto Kraftwerk. Se trata de un fine-tuning mediante LoRA (r=32, alpha=64) sobre el modelo base Qwen3-Embedding-0.6B, entrenado durante una epoca con 54.238 tripletas contrastivas de funciones pseudo-C canonizadas, generadas con distintos compiladores y niveles de optimizacion, usando negativos duros de la misma libreria.

El modelo resuelve un problema concreto: identificar funciones de librerias open source dentro de binarios sin simbolos (stripped), detectar la version exacta de una libreria y localizar vulnerabilidades CVE conocidas incluso cuando el binario ha sido compilado con compiladores u opciones de optimizacion diferentes a los originales. Para ello se distribuye junto a un indice SQLite preconstruido (`oss-index.db`) con 22 librerias, 76 versiones y 61.528 firmas unicas (35.819 discriminantes de version), con embeddings de 1024 dimensiones cuantizados a int8.

Su relevancia actual radica en que mejora de forma sustancial la recuperacion cross-compiler frente al modelo base sin ajustar: en un conjunto held-out de 1.329 funciones de librerias no vistas durante el entrenamiento (cjson, libwebp, zlib), el Recall@1 pasa del 33,8% al 58,4% (+24,6 puntos) y el MRR de 0,427 a 0,677. Se publica bajo licencia Apache 2.0 en formato GGUF Q8_0 (610 MB), lo que permite servirlo localmente con llama-server en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3-Embedding-0.6B) con fine-tuning LoRA r=32, alpha=64 |
| Parametros totales | 595.776.512 (~0,6B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (configuracion de servidor recomendada en la model card) |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado, 610 MB) |
| Idiomas soportados | No disponible (el modelo opera sobre pseudo-C canonizado, no sobre lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo `kraftwerk-re-oss-embed-0.6b-v1-q8_0.gguf`) |
| Dimension de embedding | 1024 (indice int8 en `oss-index.db`) |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Tamano del repositorio | 0,7 GB |
| Pooling | `last` (segun instrucciones de llama-server) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-0.6B, un encoder transformer denso de aproximadamente 596 millones de parametros, y se ajusta mediante LoRA con rango 32 y alpha 64 durante una epoca. El conjunto de entrenamiento consta de 54.238 tripletas contrastivas de funciones pseudo-C canonizadas, agrupadas por longitud (length-bucketed), generadas con multiples compiladores y niveles de optimizacion, e incorporando negativos duros de la misma libreria para forzar al modelo a discriminar funciones muy similares entre si.

La innovacion tecnica principal no esta en la arquitectura sino en la representacion de entrada y en el ecosistema de inferencia: las funciones se canonizan a pseudo-C antes de generar el embedding, de modo que la representacion sea invariante al compilador y al nivel de optimizacion. El modelo se sirve como endpoint de embeddings compatible con la API de OpenAI (`/v1`) mediante llama-server con pooling `last`, y se acompaña de un indice SQLite local (`oss-index.db`, 84,2 MB) con firmas multi-version de 22 librerias open source. El pipeline completo de Kraftwerk combina este encoder con un LLM de nombrado (Model A, Qwen3-8B) y un verificador Z3 para la resolucion de candidatos CVE.

## Capacidades

- Generacion de embeddings de funciones a partir de pseudo-C canonizado, con 1024 dimensiones por vector.
- Identificacion de funciones de librerias open source en binarios sin simbolos (stripped), incluyendo recuperacion cross-compiler y cross-optimizacion.
- Deteccion de version exacta de libreria mediante firmas discriminantes de version (35.819 de las 61.528 firmas totales).
- Matching de CVE en binarios stripped combinando resolucion de candidatos via OssIndex y prueba formal con Z3.
- Recuperacion contrastiva con negativos duros de la misma libreria, lo que mejora la separacion entre funciones de librerias distintas y entre versiones de una misma libreria.
- Integracion con el ecosistema Kraftwerk: escaner de librerias OSS y comprobacion de CVE desde la interfaz Kraftwerk Studio o por CLI.
- Soporte como endpoint de embeddings compatible con la API de OpenAI via llama-server (`--embedding --pooling last`).
- No dispone de capacidades generativas de texto, vision, audio, tool calling ni razonamiento multi-paso: es un encoder de embeddings puro.

## Casos de uso

- Identificacion de librerias en firmware y binarios IoT: dado un binario stripped extraido de un dispositivo, el modelo genera embeddings de sus funciones y los compara contra `oss-index.db` para determinar que librerias y versiones estan embebidas, lo que permite priorizar actualizaciones de seguridad sin acceso al codigo fuente.
- Triaje de vulnerabilidades CVE en software propietario: combinando `cve_match` con la resolucion de candidatos de OssIndex y la prueba Z3, el modelo ayuda a confirmar si un binario contiene la funcion vulnerable de, por ejemplo, OpenSSL 3.0.7 o libwebp 1.3.2, reduciendo falsos positivos frente a un simple escaneo de cadenas.
- Auditoria de cadena de suministro en contenedores y paquetes binarios: el encoder permite verificar si las dependencias declaradas coinciden con lo realmente compilado dentro de una imagen, detectando versiones obsoletas o librerias no declaradas.
- Analisis forense de malware: al identificar funciones de librerias conocidas (zlib, curl, sqlite, lua, etc.) dentro de muestras, el analista puede separar codigo de terceros del codigo malicioso propio y localizar la version exacta de las dependencias para buscar exploits conocidos.
- Deteccion de reutilizacion de codigo y cumplimiento de licencias: el modelo permite localizar funciones copiadas de librerias open source dentro de productos cerrados, aportando evidencia de version y origen para revisiones legales.
- Investigacion en seguridad y docencia: el modelo y el indice preconstruido sirven como banco de pruebas reproducible para experimentar con recuperacion contrastiva cross-compiler, invariabilidad a optimizaciones y tecnicas de matching de binarios sin simbolos.
- Monitorizacion continua de binarios en produccion: integrado en un pipeline de CI/CD o en un cron de escaneo, el endpoint de embeddings en llama-server permite reindexar y comparar nuevas builds contra el indice de firmas para detectar regresiones de version o dependencias no autorizadas.

## Benchmarks y rendimiento

Resultados de recuperacion cross-compiler en conjunto held-out de librerias no vistas durante el entrenamiento (1.329 funciones de cjson, libwebp y zlib):

| Metrica | Qwen3-Embedding-0.6B zero-shot | Model B (LoRA v1) | Delta |
|---|---:|---:|---:|
| Recall@1 | 33,8% | 58,4% | +24,6 pts (1,73x) |
| Recall@5 | 53,0% | 78,2% | +25,2 pts |
| Recall@10 | 58,4% | 85,4% | +27,0 pts |
| MRR | 0,427 | 0,677 | +0,250 |

No se han publicado en la informacion disponible resultados de benchmarks estandar de NLP (MMLU, HumanEval, GSM8K u otros); el modelo es un encoder de embeddings especializado y las unicas metricas publicadas son las de recuperacion anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 pesa 610 MB; con overhead de contexto (hasta 32.768 tokens) y buffers de llama-server, el consumo tipico ronda 1-2 GB de VRAM con todas las capas en GPU (`-ngl 99`).
- GPU recomendadas: cualquier GPU con al menos 2-3 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4060, RTX 4090, A100, H100 y tambien en GPUs integradas o CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna; tambien es viable en CPU con llama.cpp, aunque con mayor latencia por funcion.
- Opciones de despliegue: llama-server (recomendado en la model card, con `--embedding --pooling last`), llama.cpp en general, y cualquier runtime compatible con GGUF que soporte embeddings. El backend Vulkan se menciona en la model card (`GGML_VK_VISIBLE_DEVICES`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El indice `oss-index.db` contiene 61.528 firmas de 1024 dimensiones en int8, lo que ocupa 84,2 MB y permite busqueda por similitud local sin red.
- Almacenamiento: 610 MB para el GGUF y 84,2 MB para `oss-index.db` (ruta recomendada `~/.cache/kraftwerk/oss-index.db`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kraftwerk RE Model B (este) | ~0,6B | 32.768 tokens | Embeddings de funciones pseudo-C para RE de binarios | Apache 2.0 | GGUF en Hugging Face + indice SQLite |
| Qwen/Qwen3-Embedding-0.6B | ~0,6B | No disponible en la informacion | Embeddings generales de texto multilingue | Apache 2.0 | Hugging Face (safetensors y GGUF de terceros) |
| Kraftwerk RE Model A (Qwen3-8B) | ~8B | No disponible en la informacion | LLM de nombrado de funciones en RE de binarios | No disponible en la informacion | GGUF en Hugging Face (`pgarba/kraftwerk-re-qwen3-8b-v1-gguf`) |
| Kraftwerk Bolt-E4B | No disponible | No disponible | Companion de nombrado por lotes | No disponible en la informacion | GGUF en Hugging Face (`pgarba/kraftwerk-re-bolt-e4b-v1-gguf`) |

Frente al modelo base Qwen3-Embedding-0.6B, este fine-tuning mejora el Recall@1 en 24,6 puntos en recuperacion cross-compiler de librerias no vistas, a costa de especializarse en pseudo-C canonizado y perder utilidad como encoder de texto general. Frente a Model A y Bolt-E4B, Model B no genera texto: su funcion es producir embeddings para busqueda y matching, y se usa en combinacion con ellos dentro de Kraftwerk.

## Limitaciones y advertencias

- Es un encoder de embeddings, no un modelo generativo: no produce texto, codigo ni razonamiento; cualquier uso que requiera generacion debe combinarse con otro modelo.
- El dominio es estrecho: solo funciona bien con funciones pseudo-C canonizadas generadas por el pipeline de Kraftwerk; alimentarlo con texto natural, codigo fuente sin canonizar o funciones de otro formato degradara la calidad de los embeddings.
- El indice `oss-index.db` solo cubre 22 librerias y 76 versiones concretas; funciones de librerias fuera de ese catalogo no tendran firma contra la que compararse, aunque el modelo puede usarse para construir un indice nuevo.
- El rendimiento publicado se limita a un conjunto held-out de 1.329 funciones de tres librerias (cjson, libwebp, zlib); no hay evaluacion publicada en la informacion disponible sobre el resto de librerias ni sobre binarios reales de produccion.
- Posibles sesgos derivados de la composicion del dataset de entrenamiento (compiladores, niveles de optimizacion y arquitecturas concretas); el comportamiento frente a compiladores o arquitecturas no representadas no esta documentado.
- Riesgo de falsos positivos en la identificacion de versiones cuando funciones de distintas versiones son casi identicas; la model card recomienda usar la resolucion de candidatos con Z3 para confirmar antes de concluir un CVE.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-0.6B impone sus propios terminos que conviene revisar antes de redistribuir.
- El repositorio tiene 435 descargas y 0 likes en el momento de la consulta; es un proyecto de un autor individual sin validacion externa amplia, por lo que conviene tratarlo con cautela en entornos de produccion criticos.
- La model card no documenta idiomas soportados ni cobertura de arquitecturas de CPU (x86, ARM, MIPS, etc.), datos relevantes si se analizan firmware de dispositivos embebidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pgarba/kraftwerk-re-oss-embed-0.6b-v1-gguf
- Repositorio de codigo y scripts de entrenamiento: https://github.com/pgarba/kraftwerk
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Model A (LLM de nombrado principal): https://huggingface.co/pgarba/kraftwerk-re-qwen3-8b-v1-gguf
- Companion Bolt-E4B (nombrado por lotes): https://huggingface.co/pgarba/kraftwerk-re-bolt-e4b-v1-gguf
