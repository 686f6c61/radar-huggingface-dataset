# sarissio/Mistral-5-Nano-RAD

## Resumen

Mistral 5 Nano RAD es una distribucion cuantizada en formato `.rad` del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sarissio para su uso con el motor de inferencia Radiance (o con el servidor Sarissio). El modelo base es una arquitectura de mezcla de expertos (MoE) de Mistral disenada para tareas de imagen-texto a texto, con una ventana de contexto declarada de 1 millon de tokens.

Esta build incorpora ademas un drafter de decodificacion especulativa, lo que sugiere que el paquete incluye los pesos tanto del modelo objetivo como del modelo borrador para acelerar la generacion. El repositorio ocupa 59,2 GB, coherente con una cuantizacion de un modelo MoE de gran tamano (95B parametros totales, 7B activos segun el nombre del modelo base).

Es relevante ahora porque representa un ejemplo temprano de cuantizacion de un modelo de vision-lenguaje de gran contexto orientado a un ecosistema de inferencia especifico (Radiance), no a los formatos habituales como GGUF o safetensors estandar. La model card advierte explicitamente de que el modelo no ha sido probado por sus autores, por lo que debe tratarse como una build experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, segun el modelo base |
| Parametros totales | 95B (inferido del nombre del modelo base, no confirmado en la card) |
| Parametros activos | 7B (inferido del nombre del modelo base, no confirmado en la card) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card) |
| Tipos de cuantizacion | No disponible (el tag indica "quantized" sin detallar el esquema) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | `.rad` (formato propietario del motor Radiance) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un "mixture-of-experts model that reads images", es decir, un modelo MoE con capacidad de entrada de imagen y salida de texto. Por el nombre del checkpoint base (NemoChonk-Nano-95B-A7B-Preview) se deduce una configuracion de 95 mil millones de parametros totales con 7 mil millones activos por token, dentro de la familia NemoChonk de Mistral. No se proporcionan detalles sobre el numero de expertos, la estrategia de enrutamiento, la composicion del dataset de entrenamiento ni si hubo etapas de RLHF o DPO.

La build RAD anade un drafter de decodificacion especulativa al paquete, lo que implica que la inferencia combina el modelo objetivo con un modelo mas pequeno que propone tokens candidatos, posteriormente verificados por el modelo grande. El contexto declarado de 1M tokens es la innovacion mas destacable de la ficha, aunque la card no detalla la tecnica (atencion lineal, ventanas deslizantes, etc.) que lo hace viable. La card indica que el modelo no ha sido probado por sus autores.

## Capacidades

- Generacion de texto a partir de entradas que combinan imagen y texto (pipeline `image-text-to-text`).
- Procesamiento multimodal: lectura e interpretacion de imagenes.
- Razonamiento sobre contexto muy largo, hasta 1M tokens.
- Decodificacion especulativa mediante drafter incluido en el paquete, orientada a reducir latencia.
- Integracion con el motor Radiance y el servidor Sarissio mediante `sarissio pull mistral-5-nano`.
- Soporte de tool calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Otras capacidades especiales (thinking mode, audio, etc.): no disponible.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar informes, contratos o articulos escaneados junto con texto de acompanamiento gracias a su ventana de 1M tokens, lo que permite cargar documentos completos sin trocear.
- Revision de capturas de pantalla y diagramas en flujos de soporte tecnico: el modelo recibe una imagen del problema y el historial textual de la conversacion, y genera una respuesta o un diagnostico.
- Generacion de descripciones y metadatos para catalogos de imagenes: entrada imagen-texto, salida texto con etiquetas, descripciones y clasificacion, aprovechando el pipeline `image-text-to-text`.
- Extraccion de informacion estructurada de graficos y tablas en PDF: combinando la lectura de imagen con instrucciones de texto para obtener JSON u otro formato, siempre que se valide la salida (el modelo no ha sido probado por el autor).
- Prototipado de inferencia en el entorno Radiance/Sarissio: el caso mas directo, usar `sarissio pull mistral-5-nano` para desplegar la build y medir rendimiento real de la decodificacion especulativa frente al modelo base.
- Evaluacion comparativa de cuantizaciones `.rad`: al ser una build cuantizada con drafter, sirve para estudiar el compromiso entre tamano en disco (59,2 GB), latencia y calidad frente al checkpoint original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma precisa; el repo ocupa 59,2 GB, por lo que la inferencia requerira al menos esa cantidad de memoria mas los pesos del drafter y el overhead de la KV cache. Con contexto de 1M tokens, la KV cache puede crecer de forma significativa y exigir memoria adicional no cuantificada.
- GPU recomendadas: no disponibles en la documentacion. Por el tamano del paquete, serian necesarias GPU con 80 GB o mas (A100, H100) o configuraciones multi-GPU.
- GPU de consumo (RTX 4090, etc.): no cabe en una GPU de consumo de 24 GB con el tamanio de peso indicado.
- Opciones de despliegue: motor Radiance o servidor Sarissio (`sarissio pull mistral-5-nano`). No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano RAD (este) | 95B / 7B activos (inferido) | 1M | `.rad` (Radiance) | mistral-5-ecosystem-open-weight-license | Hugging Face, experimental |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B activos (inferido) | no disponible | no disponible | no disponible | Hugging Face |
| Otros MoE multimodal de Mistral | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es con el modelo base; no se dispone de datos para modelos alternativos de la misma categoria.

## Limitaciones y advertencias

- La model card afirma explicitamente que el modelo no ha sido probado por sus autores; no hay garantia de calidad ni de funcionamiento correcto de la decodificacion especulativa.
- La licencia Mistral 5 Ecosystem Open-Weight License exige licencia comercial de Mistral para empresas con mas de 1.000 millones de dolares de ingresos anuales y para negocios de modelo como servicio (MaaS).
- Esta build no esta hecha ni respaldada por Mistral; el responsable de la cuantizacion es sarissio.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- El formato `.rad` es propietario del motor Radiance, por lo que el modelo no es portable a otros ecosistemas de inferencia sin conversion.
- El contexto de 1M tokens no esta respaldado por datos sobre memorizacion efectiva ni sobre el coste real de la KV cache.
- El repositorio no tiene descargas ni likes, y se publico el mismo dia de su creacion; la madurez de la build es muy baja.

## Enlaces

- Hugging Face: https://huggingface.co/sarissio/Mistral-5-Nano-RAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Servidor Sarissio: https://sarissio.com
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
