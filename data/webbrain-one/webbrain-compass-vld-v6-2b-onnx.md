# webbrain-one/webbrain-compass-vld-v6-2b-onnx

## Resumen

WebBrain Compass VLD v6 (2B) ONNX es una distribucion optimizada para navegador del modelo multimodal `webbrain-one/webbrain-compass-vld-v6-2b`, publicado por el proyecto WebBrain, un agente de navegador de codigo abierto. El modelo original se construye sobre la familia LFM3 (Liquid AI) y esta especializado en tareas de decision visual-lenguaje (VLD, vision-language decision), es decir, clasificar o decidir a partir de una imagen y una instruccion de texto. Esta variante ONNX empaqueta los pesos en formato q8f16 y q4f16 para ejecucion en el navegador mediante Transformers.js y ONNX Runtime Web con aceleracion WebGPU.

La relevancia de esta ficha esta en que permite ejecutar inferencia multimodal local en el cliente sin backend, algo poco habitual en modelos de 2B parametros con vision. Incluye ademas un script JavaScript de sonda de decision sensible al coste, orientado a tareas de agente de navegador donde la latencia y el coste computacional importan. El repositorio ocupa 3,7 GB e incluye el codificador de vision en fp16 y dos variantes del decodificador cuantizadas.

La informacion publica es escasa: no hay idiomas declarados, no hay benchmarks del modelo base en la model card y la licencia es lfm1.0 (etiquetada como "other"). Esto limita las conclusiones sobre calidad y sobre uso comercial, que conviene revisar antes de integrarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3 VL: codificador de vision + decodificador de lenguaje), segun tags `lfm3_vl` y `liquid` |
| Parametros totales | 2B (segun nombre del modelo y modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8f16 (decoder, 1,9 GB), q4f16 (decoder, 1,3 GB), fp16 (vision encoder, 362 MB) |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (etiquetada como `other`) |
| Formato de pesos | ONNX (con ficheros `.onnx_data` externos) |
| Tamano del repo | 3,7 GB |
| Pipeline | image-text-to-text |
| Libreria | onnx |
| Modelo base | webbrain-one/webbrain-compass-vld-v6-2b |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia LFM3 VL de Liquid AI, un modelo multimodal compuesto por un codificador de vision y un decodificador de lenguaje de tipo transformer. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco especifica innovaciones de atencion o decodificacion mas alla de la integracion con ONNX Runtime Web y WebGPU.

Lo que si documenta el autor es el proceso de exportacion: el decodificador se ofrece en dos variantes cuantizadas (q8f16 y q4f16) y el codificador de vision en fp16, con ficheros de datos externos para cada uno. Se incluye una carpeta `validation/` con verificacion de paridad CPU de ORT, configuraciones JSON de las sondas y metricas d1. El script `runtime/lfm3-decision-probe-cs.js` implementa una sonda de decision sensible al coste que combina el estado oculto de decision con la diferencia entre los logits de "Yes" y "No", y segun el autor alcanza 122/126 en `final_test` con 0/48 falsos completados. No se aportan detalles sobre como se entreno esa cabeza de decision ni sobre el dataset de evaluacion.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Decision binaria o clasificacion guiada mediante sondas de decision (script `lfm3-decision-probe-cs.js`), con salida tipo `[decision_hidden, logit("Yes") - logit("No")]`.
- Ejecucion en navegador con WebGPU a traves de Transformers.js y ONNX Runtime Web.
- Dos niveles de cuantizacion para equilibrar memoria y calidad (q8f16 y q4f16).
- Capacidades conversacionales (tag `conversational`).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes multi-paso: no documentado explicitamente, aunque el modelo se enmarca en un agente de navegador (WebBrain).
- Capacidades multilingues: no disponibles.
- Modo thinking: no disponible.

## Casos de uso

- Agente de navegador en el cliente: el modelo puede ejecutarse dentro del navegador con WebGPU para decidir acciones sobre la pagina (por ejemplo, aceptar o rechazar un paso) sin enviar imagenes a un servidor, lo que reduce latencia y mejora la privacidad.
- Clasificacion de capturas de pantalla: dado un screenshot y una instruccion, usar la sonda de decision para determinar si la pagina cumple un criterio (login exitoso, formulario completado, error visible).
- Automatizacion de tareas web con coste controlado: la sonda sensible al coste permite umbralizar decisiones y evitar ejecuciones erroneas (el autor reporta 0/48 falsos completados en su test), util en pipelines de automatizacion donde un falso positivo es caro.
- Asistente de lectura de PDF y paginas: con el pipeline image-text-to-text se puede extraer informacion de documentos renderizados y responder preguntas sobre ellos en local.
- Extension de navegador sin backend: al estar en ONNX y pesar entre 1,3 y 1,9 GB el decodificador, se puede distribuir como recurso descargable de una extension y ejecutar en el dispositivo del usuario.
- Prototipado de agentes multimodales: sirve como banco de pruebas para integrar vision-lenguaje en entornos JS/TS sin infraestructura GPU dedicada, usando las variantes q4f16 para equipos modestos.
- Verificacion de paridad y validacion: la carpeta `validation/` permite comprobar que la inferencia ONNX coincide con la del modelo original en CPU, util para equipos que necesitan trazabilidad antes de desplegar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento aportado por el autor es el de la sonda de decision: 122/126 en `final_test` y 0/48 falsos completados, sin detalle del conjunto de evaluacion ni comparacion con otros modelos.

## Requisitos de hardware

- VRAM estimada: el decodificador q4f16 ocupa 1,3 GB y el q8f16 1,9 GB; el codificador de vision fp16 anade 362 MB. En total, entre aproximadamente 1,7 GB (q4f16) y 2,3 GB (q8f16) de pesos, mas overhead de activaciones y buffers de WebGPU.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU estable; en el navegador, GPUs de escritorio recientes funcionan mejor. Para servidor, se puede usar ONNX Runtime con CUDA o TensorRT, aunque el autor no documenta esa ruta.
- Cabe en GPU de consumo: si, previsiblemente en la mayoria de GPUs de consumo modernas con al menos 4 GB de memoria disponible para el navegador, aunque no se aportan cifras oficiales.
- Opciones de despliegue: Transformers.js, ONNX Runtime Web (WebGPU), ONNX Runtime CPU para validacion de paridad. No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| WebBrain Compass VLD v6 2B ONNX | 2B | no disponible | ONNX (q8f16, q4f16, fp16 vision) | lfm1.0 | Ejecucion en navegador via WebGPU, sonda de decision incluida |
| webbrain-one/webbrain-compass-vld-v6-2b (base) | 2B | no disponible | safetensors (presumiblemente) | lfm1.0 | Version original, sin optimizar para navegador |
| Otros modelos LFM3 VL de Liquid AI | no disponible | no disponible | no disponible | lfm1.0 | Familia base sobre la que se construye este modelo |
| Alternativas multimodales de ~2B para navegador | no disponible | no disponible | ONNX/WebGPU | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluacion previa.
- No hay benchmarks publicados del modelo base ni de esta variante, por lo que la calidad en tareas generales es desconocida.
- Riesgo de alucinacion inherente a modelos generativos de 2B; el autor solo reporta metricas de la sonda de decision, no de generacion abierta.
- La licencia es lfm1.0, etiquetada como `other`; es imprescindible revisar los terminos de la licencia LFM de Liquid AI antes de cualquier uso comercial.
- El modelo esta disenado y validado para ejecucion en navegador con WebGPU; el soporte en otros runtimes (vLLM, llama.cpp) no esta documentado.
- La sonda de decision y sus metricas (122/126, 0/48) provienen del autor y no han sido verificadas de forma independiente.
- El repositorio ocupa 3,7 GB; la descarga inicial en el cliente puede ser costosa y conviene cachearla.
- No se documenta el contexto maximo, lo que limita el diseno de conversaciones largas o documentos extensos.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b-onnx
- Modelo base: https://huggingface.co/webbrain-one/webbrain-compass-vld-v6-2b
- WebBrain (sitio del proyecto): https://webbrain.one/
- Repositorio WebBrain en GitHub: https://github.com/webbrain-one/webbrain
- Transformers.js: https://github.com/huggingface/transformers.js
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
