# SicoreAI/Qwen3.8-27B-NVFP4

## Resumen

SicoreAI/Qwen3.8-27B-NVFP4 es una version cuantizada en NVFP4 del modelo Qwen/Qwen3.8-27B, publicada por SicoreAI. Se trata de una conversion de precision reducida (8 bits segun los tags, formato NVFP4) pensada especificamente para su despliegue sobre NVIDIA Jetson Thor T5000 mediante TensorRT-Edge-LLM. El objetivo no es ofrecer un modelo de proposito general, sino un artefacto listo para ejecutar inferencia optimizada en hardware de borde con aceleracion de NVIDIA.

El repositorio pesa 18,9 GB y los pesos en safetensors suman 14.557.547.760 parametros. La model card advierte de forma explicita de que vLLM puede no cargar este modelo, lo que lo convierte en un artefacto de despliegue muy especifico: la ruta prevista es el contenedor TensorRT-Edge-LLM 0.10.1 con compilacion de motor TensorRT y cache persistente.

La relevancia actual viene de la combinacion de un modelo de la familia Qwen3 con un formato de cuantizacion de cuarta generacion (NVFP4) y un runtime de borde. Segun la model card, el modelo soporta tool calling, parser de razonamiento qwen3, decodificacion especulativa con MTP y entrada de imagenes, lo que sugiere capacidades multimodales en el modelo base. No obstante, la ficha del autor no documenta arquitectura interna, composicion del dataset ni resultados de benchmarks mas alla de una captura de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta qwen3_5; el modelo base es Qwen/Qwen3.8-27B) |
| Parametros totales | 14.557.547.760 |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32.768 tokens de entrada segun la configuracion de ejemplo (--max-input-len 32768); capacidad nativa del modelo base no disponible |
| Tipos de cuantizacion | NVFP4 (8 bits segun tags; cuantizacion de 4 bits de coma flotante con escalas, segun el formato NVFP4) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, optimizado para TensorRT-Edge-LLM (motor TensorRT compilado en destino) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la informacion proporcionada. La etiqueta de la libreria es qwen3_5, lo que apunta a la familia Qwen3, pero no se detalla si se trata de un transformer denso, un MoE o una arquitectura hibrida. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Lo que si describe la model card es el proceso de cuantizacion y despliegue: el modelo se ha convertido a NVFP4 y se ejecuta mediante TensorRT-Edge-LLM, que compila un motor TensorRT la primera vez y lo reutiliza desde cache en arranques posteriores. La configuracion de ejemplo habilita decodificacion especulativa con el metodo MTP (multi-token prediction), con 5 tokens especulativos, tamanos de arbol de verificacion y borrador de 6, y un lote maximo de 4. Tambien se habilita batching y una capacidad de cache KV de 65.536 tokens. Estos parametros indican que el artefacto esta afinado para latencia baja en un dispositivo con recursos limitados, no para maximizar throughput en servidor.

## Capacidades

- Generacion de texto conversacional multi-turno mediante una API compatible con OpenAI (chat completions).
- Razonamiento con parser dedicado qwen3, segun el flag --reasoning-parser qwen3 de la configuracion de ejemplo. La model card menciona etiquetas think en el flujo de respuesta.
- Tool calling y function calling: la configuracion incluye --enable-auto-tool-choice y --tool-call-parser auto.
- Procesamiento de imagenes: la model card incluye un ejemplo de inferencia con imagen codificada en base64 y una peticion de OCR, lo que implica soporte de vision en el modelo base.
- Decodificacion especulativa con MTP para acelerar la generacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el tool calling y el parser de razonamiento son compatibles con flujos de agente.

## Casos de uso

- Inferencia en dispositivo de borde con Jetson Thor T5000: el modelo esta empaquetado para ejecutarse en el hardware de NVIDIA con TensorRT-Edge-LLM, de modo que se puede desplegar un asistente local sin depender de la nube. Es adecuado porque el artefacto ya incluye el motor compilado y la cache de ejecucion.
- OCR y extraccion de texto de imagenes en local: el ejemplo de la model card envia una imagen en base64 y solicita OCR. Encaja en escenarios de digitalizacion de documentos en entornos con conectividad limitada o requisitos de privacidad.
- Asistente conversacional con tool calling: gracias a --enable-auto-tool-choice y al parser automatico, se puede conectar a funciones externas (consultas a bases de datos, APIs internas) en un flujo de chat.
- Razonamiento asistido con modo de pensamiento: el parser qwen3 permite separar el razonamiento del texto final, util para tareas de analisis donde se quiere auditar el proceso.
- Prototipado rapido de aplicaciones con API compatible con OpenAI: el contenedor expone un endpoint /v1 que permite reutilizar clientes existentes (por ejemplo, la libreria openai de Python) sin cambios.
- Despliegue en robots o sistemas embebidos con NVIDIA: al ejecutarse sobre Jetson, sirve para interacciones por voz o texto en dispositivos fisicos con presupuesto energetico y de memoria acotado.
- Evaluacion de cuantizacion NVFP4 en hardware de borde: util para equipos que quieran medir la perdida de calidad frente al modelo base en FP16/BF16 antes de adoptar el formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una captura de pantalla de una prueba de rendimiento, pero no se proporcionan los valores numericos en texto, por lo que no se pueden reproducir en esta ficha.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 18,9 GB, por lo que se necesita al menos esa cantidad de memoria para los pesos, mas la cache KV. La configuracion de ejemplo reserva una capacidad de cache KV de 65.536 tokens, lo que incrementa el consumo.
- GPU recomendadas: NVIDIA Jetson Thor T5000, segun la model card. El tag T5000 y la mencion a Jetson confirman que el destino es esa plataforma.
- GPU de consumo: no hay informacion que confirme compatibilidad con GPUs de consumo tipo RTX 4090. El formato NVFP4 y el runtime TensorRT-Edge-LLM estan orientados a hardware de borde de NVIDIA.
- Opciones de despliegue: TensorRT-Edge-LLM 0.10.1 mediante contenedor Docker (imagen harbor.sicoreai.com:12802/thor/tensorrt-edge-llm:0.10.1). La model card advierte de que vLLM puede no cargar el modelo. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La configuracion usa lote maximo de 4 y decodificacion especulativa con 5 tokens, lo que sugiere un enfoque en latencia interactiva mas que en throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SicoreAI/Qwen3.8-27B-NVFP4 | 14.557.547.760 | hasta 32.768 tokens de entrada en la config de ejemplo | NVFP4 | MIT | Hugging Face, 31 descargas |
| Qwen/Qwen3.8-27B (modelo base) | no disponible en la informacion | no disponible | original (probablemente BF16/FP16) | no disponible | Hugging Face |
| Alternativas de borde de NVIDIA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible. La comparacion mas directa es con el propio modelo base sin cuantizar, que ofreceria mayor fidelidad numerica pero mayor huella de memoria y sin el motor TensorRT precompilado.

## Limitaciones y advertencias

- El modelo esta pensado exclusivamente para TensorRT-Edge-LLM sobre NVIDIA Jetson Thor T5000. La model card advierte de que vLLM puede no cargarlo, por lo que no es un artefacto portable a otros runtimes sin conversion adicional.
- La cuantizacion NVFP4 introduce perdida de precision respecto al modelo base; no se documenta la degradacion en tareas de razonamiento, codigo o vision.
- No se documentan sesgos conocidos, pero al ser una cuantizacion de un modelo base no auditado en esta ficha, los sesgos del original se heredan sin cuantificar.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles; no se puede garantizar calidad multilingue.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, que no se detallan en la informacion proporcionada.
- El contexto de 32.768 tokens corresponde a la configuracion de ejemplo, no necesariamente al maximo nativo del modelo base.
- El repositorio tiene solo 31 descargas y 2 likes, lo que indica una validacion comunitaria muy limitada.
- La fecha de creacion indicada (2026-09-09) y la de actualizacion (2026-12-09) deben tomarse con cautela, ya que no se han podido contrastar con otras fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SicoreAI/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Imagen de contenedor: harbor.sicoreai.com:12802/thor/tensorrt-edge-llm:0.10.1
- Captura de rendimiento: https://cdn-uploads.huggingface.co/production/uploads/6aa13f41d7bb14ed26fcdb83/QpHXZB78JO99RNymc3STj.png
