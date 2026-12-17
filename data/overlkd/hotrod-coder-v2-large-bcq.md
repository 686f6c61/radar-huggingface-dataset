# overlkd/HOTROD-CODER-v2-Large-BCQ

## Resumen

HOTROD-CODER v2 Large (BCQ) es una cuantizacion de alta precision del modelo Qwen/Qwen4-35B-A3B, publicada por OVERLKD Studio (usuario overlkd) en Hugging Face. Se trata de un modelo de lenguaje orientado a generacion de codigo y texto general, distribuido en un formato propietario de cuantizacion denominado BCQ que asigna una media de 2,838 bits por peso de experto enrutado y ocupa 12,609 GiB de pesos residentes en memoria.

El modelo parte de la arquitectura MoE de Qwen4-35B-A3B (35.000 millones de parametros totales, con parametros activos no detallados en la model card) y se ha optimizado para ejecucion local en hardware modesto, con una configuracion de referencia basada en una GPU AMD BC-250 con 16 GB de GDDR6 compartida y Vulkan via Mesa RADV en Linux. La cuantizacion BCQ requiere un cargador compatible, el motor HOT ROD, que no es un runtime estandar como llama.cpp o vLLM.

Su relevancia radica en la combinacion de un modelo MoE de gran tamano con una cuantizacion agresiva (menos de 3 bits por peso) que permite ejecutarlo en un unico equipo con 16 GB de memoria grafica compartida, manteniendo una divergencia KL media de 0,0461 frente al modelo BF16 original en posiciones de token de asistente. La model card advierte explicitamente de que esta metrica no demuestra una mejora fiable en precision de tareas de codigo ni en latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K por defecto con MTP; perfiles manuales de 256K, 512K y 1M sin MTP; limite de motor de 1.048.576 posiciones en pruebas de texto y 65.536 en pruebas con imagen |
| Tipos de cuantizacion | BCQ (media de 2,838 bits por peso de experto enrutado) |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (formato propietario, requiere cargador compatible HOT ROD); tabla n-grama separada; proyector de vision F16 GGUF opcional |

Datos adicionales de la model card: el repositorio ocupa 25,7 GB y contiene 50 archivos de modelo que deben descargarse juntos, manteniendo la tabla n-grama junto a los shards de pesos. Se proporciona un archivo SHA256SUMS para verificacion de integridad. El proyector de vision opcional (mmproj-F16.gguf de Unsloth) ocupa 899.283.200 bytes.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE de Qwen/Qwen4-35B-A3B, con 35.000 millones de parametros totales. La model card no detalla el numero de expertos, la composicion del dataset de entrenamiento original ni si hubo fases de RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en esta ficha.

La innovacion tecnica principal de esta version es el esquema de cuantizacion BCQ, que cuantiza unicamente los expertos enrutados con una media de 2,838 bits por peso, manteniendo el resto de componentes en mayor precision. Segun el estudio de cuantizacion v2 del autor, la divergencia KL media frente a Qwen BF16 en posiciones de token de asistente fue de 0,0461 para la variante Large, frente a 0,0521 de la version v2 original, cuando solo se cuantizaban los expertos enrutados. Esta medicion evalua cambios en la distribucion de salida sobre secuencias retenidas, no la precision en tareas de codigo.

El runtime asociado, HOT ROD v1.3.0, soporta decodificacion especulativa mediante MTP (Multi-Token Prediction) en el perfil por defecto de 128K, y perfiles manuales de 256K, 512K y 1M sin MTP. La tabla n-grama se lee desde disco. El motor admite entrada de imagen opcional mediante un proyector de vision F16 suministrado por separado.

## Capacidades

- Generacion de texto general y conversacional en ingles y aleman.
- Generacion de codigo y asistencia de programacion (el modelo esta etiquetado como "coding").
- Razonamiento multi-paso y conversaciones multi-turno, con ventana de contexto configurable de 128K por defecto hasta 1M en perfiles manuales.
- Entrada de imagen opcional mediante proyector de vision F16 externo (mmproj-F16.gguf), con un limite de contexto separado de 65.536 posiciones en las pruebas del autor.
- Decodificacion especulativa con MTP en el perfil de 128K.
- Ejecucion local en GPU AMD mediante Vulkan (Mesa RADV) en Linux, con configuracion de referencia en BC-250 de 16 GB.
- Capacidades de tool calling y agentes: no disponibles de forma explicita en la model card; el autor indica que los permisos y la ejecucion de herramientas los controla el cliente.

## Casos de uso

- Asistencia de programacion local sin conexion: el modelo puede generar y completar codigo en un equipo con 16 GB de memoria grafica compartida gracias a la cuantizacion BCQ de 2,838 bits por peso, lo que permite trabajar con un MoE de 35B en hardware de gama de consumo o semi-profesional.
- Revision y explicacion de codigo en repositorios grandes: con una ventana de 128K por defecto (ampliable a 256K, 512K o 1M sin MTP), el modelo puede ingerir archivos completos o varios modulos en una sola pasada para tareas de analisis y refactorizacion.
- Generacion de documentacion tecnica en ingles y aleman: el soporte bilingue permite redactar documentacion, comentarios y mensajes de commit en ambos idiomas en un mismo flujo de trabajo.
- Prototipado de agentes de codigo en entornos aislados: al ejecutarse localmente con Vulkan y controlar el cliente los permisos de herramientas, es adecuado para pipelines donde no se quiere enviar codigo propietario a APIs externas.
- Analisis de capturas o diagramas tecnicos combinado con texto: con el proyector de vision F16 opcional y un limite de 65.536 posiciones, puede procesar imagenes junto con prompts de texto para tareas como explicar diagramas de arquitectura o extraer texto de capturas.
- Evaluacion e investigacion de tecnicas de cuantizacion: el modelo sirve como caso de estudio reproducible de cuantizacion BCQ con metricas KL publicadas (0,0461 frente a BF16), util para investigadores que comparan esquemas de compresion de MoE.
- Despliegue en entornos con restricciones de memoria: el uso de 12,609 GiB de pesos residentes, mas memoria de contexto, lo hace viable en equipos con 16 GB de VRAM compartida donde un modelo de 35B en BF16 no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica cuantitativa publicada es la divergencia KL media frente a Qwen BF16 en posiciones de token de asistente:

| Metrica | HOTROD-CODER v2 Large (BCQ) | HOTROD-CODER v2 original (BCQ) |
|---|---|---|
| Divergencia KL media vs. Qwen BF16 (solo expertos enrutados cuantizados) | 0,0461 | 0,0521 |
| Pesos residentes | 12,609 GiB | 12,009 GiB |
| Bits medios por peso de experto enrutado | 2,838 | no disponible |

El autor advierte que esta medicion no establece una mejora fiable en precision de tareas de codigo ni en latencia. Las pruebas de sesion en BC-250 cubrieron una sesion de texto creciente con limite de motor de 1.048.576 posiciones y una sesion de imagen y texto con limite separado de 65.536 posiciones; no se publican cifras de throughput ni latencia en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 12,609 GiB de pesos residentes, mas memoria de runtime para contexto y entrada de imagen opcional. El autor no desglosa el consumo adicional por contexto.
- Configuracion de referencia: GPU AMD BC-250 con 16 GB de GDDR6 compartida, Vulkan via Mesa RADV en Linux.
- GPU recomendadas: no se especifican modelos NVIDIA (A100, H100, RTX 4090) en la model card; el unico hardware validado por el autor es la BC-250.
- Compatibilidad con GPU de consumo: si, en equipos con al menos 16 GB de memoria grafica compartida segun la configuracion de referencia; no se confirma compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: exclusivamente el motor HOT ROD v1.3.0 (repositorio overlkd-hot-rod), con cargador compatible BCQ. No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a las mediciones del INSTALL.md del repositorio HOT ROD v1.3.0, sin cifras en la model card.
- Almacenamiento: el repositorio ocupa 25,7 GB; la velocidad de almacenamiento afecta al rendimiento porque la tabla n-grama se lee desde disco.
- Memoria adicional para vision: 899.283.200 bytes para el proyector mmproj-F16.gguf.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| HOTROD-CODER v2 Large (BCQ) | 35B totales (MoE) | 128K por defecto; hasta 1M manual | BCQ, 2,838 bits/peso en expertos | Apache 2.0 | HOT ROD v1.3.0 (Vulkan) |
| HOTROD-CODER v2 original (BCQ) | 35B totales (MoE) | no disponible | BCQ, 12,009 GiB residentes | Apache 2.0 | HOT ROD |
| Qwen/Qwen4-35B-A3B (base) | 35B totales (MoE) | no disponible | BF16 (referencia) | no disponible en la informacion | ecosistema Qwen |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada. Los dos modelos comparables directamente son las dos variantes BCQ del propio autor y el modelo base Qwen4-35B-A3B del que derivan.

## Limitaciones y advertencias

- La metrica de divergencia KL (0,0461) mide cambios en la distribucion de salida, no precision en tareas; el autor indica explicitamente que no demuestra mejora fiable en precision de codigo ni en latencia.
- El formato BCQ es propietario y requiere un cargador compatible (HOT ROD); no es compatible con runtimes estandar como llama.cpp, vLLM u Ollama.
- Los permisos y la ejecucion de herramientas los controla el cliente; el modelo no impone restricciones propias.
- El autor recomienda revisar y probar el codigo generado antes de usarlo.
- Idiomas soportados limitados a ingles y aleman; no hay soporte declarado de castellano.
- El contexto disponible incluye espacio para la salida generada, y los prompts largos pueden tardar mucho en procesarse.
- La memoria de contexto, la configuracion de GPU y la velocidad de almacenamiento condicionan que quepa el modelo y a que velocidad se ejecute.
- No se publican cifras de latencia ni throughput, ni resultados de benchmarks de tareas.
- La licencia Apache 2.0 permite uso comercial, pero el formato de pesos y el runtime propietario pueden condicionar el despliegue en produccion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 16 de diciembre de 2026, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/overlkd/HOTROD-CODER-v2-Large-BCQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- HOTROD-CODER v2 original (BCQ): https://huggingface.co/overlkd/HOTROD-CODER-v2-BCQ
- Guia de instalacion de HOT ROD v1.3.0: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.3.0/INSTALL.md
- Mediciones de velocidad y limitaciones: https://github.com/ronnyplayplace-bot/overlkd-hot-rod/blob/v1.3.0/INSTALL.md#measurements
- Proyector de vision F16 (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/3260a77d6f04ad2a5b227b1915b6a1d148140fad/mmproj-F16.gguf
