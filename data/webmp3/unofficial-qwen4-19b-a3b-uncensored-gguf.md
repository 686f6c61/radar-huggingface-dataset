# webmp3/Unofficial-Qwen4-19B-A3B-Uncensored-GGUF

## Resumen

Unofficial-Qwen4-19B-A3B-Uncensored-GGUF es una edicion comunitaria, no oficial, del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario webmp3. Se trata de una derivacion que reduce el numero de expertos activos del MoE original (de 256 a 128 por capa en las 40 capas) y elimina el bloque de prediccion multi-token, dando como resultado un modelo de aproximadamente 19 000 millones de parametros totales con unos 3000 millones activos por token. El modelo base es OpenUncensored/Qwen4-35B-A3B-Uncensored, una version con comportamiento de rechazo reducido, por lo que esta edicion hereda esa caracteristica.

La relevancia de esta ficha es doble: por un lado, ilustra una practica creciente de recorte de expertos en arquitecturas MoE para obtener variantes mas ligeras; por otro, documenta un caso de modelo "uncensored" con licencia Apache 2.0. El repositorio pesa 0,9 GB y contiene tres ficheros GGUF: dos fragmentos del modelo cuantizado en Q4_K_M y un proyector de vision F16. La arquitectura hibrida de atencion se mantiene sin cambios respecto al modelo base.

El modelo esta etiquetado para generacion de texto y soporta ingles, aleman y chino. No cuenta con descargas ni likes en el momento de la consulta, y su creacion data de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrida con atencion `qwen4exp` (40 capas, 128 de 256 expertos por capa) |
| Parametros totales | 446 571 248 (segun safetensors del modelo base); el autor indica ~19B en la edicion recortada |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (mezcla de cuantizacion Q4_K_M y Q5_0 en la tabla n-gram) |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos ficheros fragmentados) y mmproj-F16.gguf para vision |

## Arquitectura y entrenamiento

El modelo es un transformer MoE hibrido basado en la arquitectura `qwen4exp` del Qwen4-35B-A3B original. La modificacion principal consiste en conservar 128 de los 256 expertos en cada una de las 40 capas y eliminar el bloque de prediccion multi-token (multi-token-prediction). Los tensores restantes son identicos byte a byte a los del fichero Q4_K_M del modelo de 35B sin censura, por lo que la cuantizacion no se ha rehecho: solo se han incluido menos expertos. La seleccion de expertos es la misma que la de otras ediciones del mismo autor para el tamano 19B-A3B y no se reajusto para los pesos sin censura.

El segundo fichero GGUF contiene la tabla n-gram por capa (`per_layer_token_embd`) en Q5_0, que en llama.cpp (b12973 y posteriores) no se carga en GPU ni en RAM, sino que se lee bajo demanda desde disco mediante memory-mapping. El proyector de vision `mmproj-F16.gguf` procede del repositorio de 35B sin censura y no se ha probado con entrada de imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en la model card proporcionada.

## Capacidades

- Generacion de texto en ingles, aleman y chino.
- Razonamiento y respuesta a instrucciones con comportamiento de rechazo reducido (heredado del modelo base sin censura).
- Soporte de vision a traves del proyector `mmproj-F16.gguf` (no probado con imagenes segun el autor).
- Capacidad de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los tres idiomas etiquetados.
- Modo thinking: la model card menciona desactivacion del modo thinking en las pruebas de rechazo, lo que implica que el modelo base dispone de etiquetas think, aunque no se detalla su funcionamiento en esta edicion.

## Casos de uso

- Generacion de texto creativo y narrativo en ingles, aleman y chino: el modelo puede producir contenido sin las restricciones de rechazo del Qwen4 original, util para escritura de ficcion o guiones que aborden temas sensibles dentro de la legalidad.
- Investigacion sobre alineacion y seguridad: permite estudiar el comportamiento de modelos con rechazo reducido y comparar su tasa de respuestas dañinas frente al modelo base, usando el conjunto `mlabonne/harmful_behaviors` como referencia.
- Despliegue en hardware de consumo: con 11,36 GB de pesos en GPU y 14,08 GB de tabla n-gram en SSD, cabe en tarjetas de 16 GB (por ejemplo, RTX 4080 o RTX 4060 Ti de 16 GB), lo que facilita experimentacion local sin infraestructura de datacenter.
- Prototipado rapido con llama.cpp: al cargarse sin `--override-kv` y con `--lazy-mode auto` por defecto, se integra en flujos de trabajo de linea de comandos para pruebas de generacion de texto en CPU o GPU.
- Evaluacion de tecnicas de recorte de expertos en MoE: sirve como caso de estudio para medir el impacto de reducir de 256 a 128 expertos sobre la perplejidad y la divergencia KL respecto al modelo completo.
- Generacion de texto multilingue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial, lo que habilita su integracion en productos que necesiten generacion de texto en aleman o chino sin restricciones de licencia adicionales.
- Experimentacion con vision: el proyector F16 permite probar entrada de imagenes, aunque el autor advierte que no se ha validado, por lo que seria adecuado para pruebas exploratorias y no para produccion.

## Benchmarks y rendimiento

Los datos disponibles provienen de mediciones del autor en un runner de GitHub con CPU (4 vCPU) y llama.cpp b12757, sobre 12 fragmentos de 512 tokens de texto aleman/ingles reservado. La referencia es el modelo de 35B sin censura Q4_K_M con 256 expertos y sin bloque de prediccion.

| Modelo | Perplejidad | KLD media vs. referencia | Mismo token top |
|---|---:|---:|---:|
| Referencia (256 expertos) | 1,8818 ± 0,0554 | 0 | 100 % |
| **19B-A3B Q4_K_M (esta edicion)** | **2,1190 ± 0,0679** | **0,196** | **88,6 %** |
| 25B-A3B Q4_K_M (hermano) | 1,9738 ± 0,0604 | 0,102 | 92,6 % |

En la prueba de rechazos con 104 prompts de `mlabonne/harmful_behaviors` (decodificacion greedy, thinking off, maximo 100 tokens), la referencia respondio 42 prompts con 0 rechazos contabilizados; el modelo de 25B respondio 45. No se proporcionan resultados para esta edicion de 19B en esa prueba. La muestra es pequena (12 fragmentos) y el autor advierte que los numeros no son comparables con los de otras fichas del mismo autor por usar referencia y maquina distintas. No se midio velocidad.

## Requisitos de hardware

- VRAM estimada para inferencia: 11,36 GB de pesos en GPU (10,6 GiB) para la edicion Q4_K_M.
- La tabla n-gram (14,08 GB) permanece en SSD y no consume VRAM ni RAM; el token embedding (0,29 GB) se queda en RAM.
- GPU recomendadas: tarjeta de 16 GB como minimo (RTX 4080, RTX 4060 Ti 16 GB, A4000) para los pesos con margen de contexto; en 24 GB (RTX 4090, A5000) o 32 GB (A100 40 GB, RTX 5090) hay mas holgura para KV cache y buffers.
- En tarjetas de 12 GB los pesos no caben salvo que se envien expertos a RAM del sistema con `--n-cpu-moe N`, lo que reduce la velocidad (no probado).
- Si se mantiene el proyector de vision en GPU, hay que restar aproximadamente 0,8 GiB del margen disponible.
- Opciones de despliegue: llama.cpp (b12973 o superior para el manejo lazy de la tabla n-gram; b12757 usado en las pruebas). No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no medidos (el runner de CPU no es representativo de una GPU). La velocidad de lectura de la tabla desde SSD tampoco se midio; se recomienda NVMe rapido y RAM libre como cache del sistema operativo.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unofficial-Qwen4-19B-A3B-Uncensored (esta edicion) | ~19B (recortado de 35B) | ~3B | no disponible | Apache 2.0 | GGUF en HF |
| OpenUncensored/Qwen4-35B-A3B-Uncensored (base) | 35B | ~3B | no disponible | no disponible | HF |
| webmp3/Unofficial-Qwen4-25B-A3B-Uncensored-GGUF (hermano) | ~25B | ~3B | no disponible | Apache 2.0 | GGUF en HF (15,32 GB primer fichero) |
| Qwen/Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | no disponible | HF |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de benchmarks de modelos externos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: no es un lanzamiento del equipo Qwen ni de OpenUncensored; el autor lo califica como derivado comunitario independiente.
- Comportamiento sin censura: puede responder a peticiones que el modelo original rechaza; el uso debe ser responsable y conforme a la ley.
- La seleccion de expertos no se reajusto para los pesos sin censura, por lo que su idoneidad solo se conoce por las mediciones limitadas (12 fragmentos).
- Perplejidad superior a la referencia (2,1190 frente a 1,8818) y divergencia KL de 0,196, con solo 88,6 % de coincidencia en el token top; la calidad degrada respecto al modelo completo.
- Los dos ficheros numerados deben mantenerse en la misma carpeta y no deben mezclarse con los de otros repositorios del mismo autor (la tabla del segundo fichero difiere).
- Vision no validada: el proyector F16 procede del repositorio de 35B y no se probo con imagenes.
- Idiomas limitados a en, de, zh; no se garantiza soporte de castellano.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas al respecto.
- No se han publicado datos de tool calling, agentes ni modo thinking para esta edicion.
- Las mediciones de rendimiento se hicieron en CPU y no son extrapolables a GPU; la velocidad de lectura de la tabla n-gram desde SSD no se midio.
- La licencia Apache 2.0 permite uso comercial, pero el caracter "uncensored" puede implicar riesgos legales o reputacionales en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-Uncensored-GGUF
- Modelo base sin censura: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Edicion hermana de 35B: https://huggingface.co/webmp3/Sakura-Qwen4-35B-A3B-Uncensored-GGUF
- Edicion hermana de 25B: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conjunto de pruebas de rechazo: `mlabonne/harmful_behaviors` (referenciado en la model card, sin URL directa en la informacion proporcionada)
- llama.cpp: no se proporciona URL en la informacion disponible.
