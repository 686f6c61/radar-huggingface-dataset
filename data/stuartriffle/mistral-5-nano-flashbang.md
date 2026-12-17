# StuartRiffle/Mistral-5-Nano-Flashbang

## Resumen

Mistral-5-Nano-Flashbang es un paquete de pesos redistribuido por StuartRiffle a partir del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview`, empaquetado especificamente para Flashbang, un servidor de modelos local compatible con la API de OpenAI y orientado a NVIDIA GPUs con alta concurrencia de agentes. No se trata de un GGUF convencional: cada paquete es un ZIP sin compresion que contiene los bytes de los tensores tal cual, la capa MTP (no ejecutada aun), el codificador de vision, el tokenizador y la plantilla de chat.

El modelo base es un Mixture-of-Experts de 95.000 millones de parametros totales con 7.000 millones activos por token, segun la nomenclatura del identificador. El paquete incorpora ademas una abliteracion comunitaria de OpenUncensored aplicada como ediciones de pocos MB junto a los pesos originales, que se activa o desactiva mediante el ajuste `abliterated` de Flashbang (desactivado por defecto).

Su relevancia radica en que no existia ningun GGUF de este modelo y este empaquetado permite ejecutarlo en Flashbang con tres niveles de cuantizacion (Q2, Q3 y Q4/MXFP4), manteniendo los expertos enrutados en MXFP4 en el nivel Q4 y requantizandolos a Q3_K y Q2_K en los demas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), segun la nomenclatura del modelo base; detalles de capas no disponibles |
| Parametros totales | 95B (segun el identificador `95B-A7B`) |
| Parametros activos | 7B (segun el identificador `95B-A7B`) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2 (Q2_K), Q3 (Q3_K), Q4 (MXFP4 para expertos enrutados; matrices FP8 redondeadas a E4M3 y almacenadas como Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight (etiqueta `other` en Hugging Face) |
| Formato de pesos | Paquete ZIP propietario de Flashbang (no GGUF); contiene tensores, capa MTP, codificador de vision, tokenizador y plantilla de chat |

## Arquitectura y entrenamiento

La arquitectura del modelo base no se detalla en la informacion disponible mas alla de lo implicito en su identificador: un Mixture-of-Experts de 95B parametros totales con 7B activos. El paquete incluye una capa MTP (multi-token prediction) que, segun la model card, no se ejecuta todavia, y un codificador de vision, lo que indica capacidades multimodales en el modelo base.

El proceso de empaquetado convirtio el checkpoint de Mistral (revision `9cd610c3`) mediante la herramienta `tool/m5n_pack.py` de Flashbang. Los expertos enrutados permanecen en MXFP4 en la variante Q4 y se requantizan a Q3_K y Q2_K en las otras dos; las matrices FP8 se redondean a E4M3 como hace el serving de Mistral y se almacenan como Q8_0; el resto de tensores se conserva sin cambios. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La abliteracion comunitaria de OpenUncensored aplica una base de rechazo de rango 2 por bloque, proyectada fuera de la salida del mixer y del FFN (proyeccion up del experto compartido y de los expertos enrutados) en los bloques 8 a 35, dejando los expertos intactos. Flashbang aplica estas ediciones en tiempo de ejecucion cuando el ajuste `abliterated` esta activo.

## Capacidades

- Generacion de texto y razonamiento, inferidos de la categoria del modelo base.
- Capacidades de vision, segun la presencia del codificador de vision en el paquete.
- Soporte de tool calling y function calling, por la orientacion del servidor Flashbang a agentes y su compatibilidad con la API de OpenAI.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo abliterado opcional que elimina las barreras de rechazo del modelo original (el autor de la abliteracion reporta 3 rechazos de 100 peticiones daninas frente a 98 del modelo original).
- Capa MTP presente en el paquete pero no ejecutada, por lo que no aporta decodificacion especulativa en la version actual.

## Casos de uso

- Orquestacion de agentes concurrentes en local: Flashbang esta disenado para throughput con muchos agentes simultaneos sobre NVIDIA GPUs, y un MoE de 7B parametros activos permite servir multiples sesiones con un coste computacional por token reducido.
- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos, siempre que se despliegue con el modo abliterado desactivado y moderacion propia.
- Generacion de codigo asistida en IDE: la compatibilidad con la API de OpenAI permite conectar el servidor a extensiones y pipelines existentes sin adaptadores propietarios.
- Procesamiento de documentos con vision: el codificador de vision incluido en el paquete habilita tareas de extraccion de informacion de imagenes y documentos escaneados.
- Evaluacion de modelos sin censura en investigacion: la variante abliterada sirve para estudiar comportamientos de rechazo y seguridad en entornos controlados con moderacion externa.
- Despliegue en estaciones de trabajo con GPU consumer de gama alta: las variantes Q2 y Q3 reducen el peso del paquete (el repo completo ocupa 296,5 GB) para ajustarse a memorias de 24-48 GB, aunque la viabilidad exacta depende de la VRAM disponible.
- Prototipado rapido de aplicaciones compatibles con OpenAI: al exponer una API compatible, se puede sustituir por un endpoint remoto en desarrollo sin cambiar el codigo cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repo completo ocupa 296,5 GB, pero cada paquete ZIP corresponde a una cuantizacion concreta (Q2, Q3 o Q4); el tamano individual de cada paquete no se detalla en la informacion proporcionada.
- GPU recomendadas: NVIDIA GPUs, requisito explicito de Flashbang; modelos concretos no disponibles.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; depende del tamano de cada paquete cuantizado.
- Opciones de despliegue: exclusivamente Flashbang (servidor local compatible con OpenAI para NVIDIA GPUs, con instalador en Windows y pagina de releases). llama.cpp y otros motores no pueden cargar estos paquetes, ya que no son GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-Flashbang | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight | ZIP propietario de Flashbang | Hugging Face (0 descargas, 0 likes) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | no disponible | checkpoint original | Hugging Face |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B totales / 7B activos | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base y a la abliteracion de la que deriva, ya que no se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los paquetes solo funcionan con Flashbang; llama.cpp, Ollama, vLLM y otros motores no pueden cargarlos.
- La capa MTP esta incluida pero no se ejecuta, por lo que no se aprovecha la decodificacion especulativa.
- El modo abliterado elimina las barreras de seguridad del modelo original: con el activado, el modelo responde a la mayoria de peticiones que el original rechaza. Solo debe usarse con moderacion propia.
- El modelo base tiene licencia `mistral-5-ecosystem-open-weight` (etiqueta `other`); deben revisarse los terminos del fichero LICENSE antes de cualquier uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El repositorio no tiene descargas ni likes y fue creado y actualizado el mismo dia (17 de diciembre de 2026), por lo que no hay evidencia de uso en produccion.
- El proceso de requantizacion (expertos a Q3_K y Q2_K, matrices FP8 a Q8_0) puede introducir perdida de calidad frente al checkpoint original, especialmente en Q2.

## Enlaces

- Hugging Face: https://huggingface.co/StuartRiffle/Mistral-5-Nano-Flashbang
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Abliteracion comunitaria: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Repositorio de Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
