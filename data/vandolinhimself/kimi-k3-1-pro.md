# VandolinHimself/Kimi-K3.1-Pro

## Resumen

Kimi K3.1 Pro es un modelo multimodal nativo de pesos abiertos desarrollado por Moonshot AI, presentado como el primer miembro de la serie K3.1 y post-entrenado a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios. Se trata de un transformer de arquitectura Mixture-of-Experts (MoE) con 2,8 billones de parametros totales y 104.000 millones activos por token, disenado para cargas agenticas que combinan razonamiento, codigo, creacion 3D e investigacion financiera.

Su relevancia inmediata radica en la combinacion de una ventana de contexto de 1 millon de tokens con una arquitectura de atencion hibrida poco habitual: 69 capas KDA y 24 capas Gated DSA sobre un total de 93 capas, con una dimension de atencion de 7168 y 96 cabezas. El modelo se distribuye con el pipeline `image-text-to-text`, lo que confirma su caracter multimodal entrada/salida texto-imagen.

La ficha que sigue se basa en la informacion disponible en el repositorio de Hugging Face `VandolinHimself/Kimi-K3.1-Pro`, un espejo comunitario del modelo de Moonshot AI, y en la model card asociada. No se han publicado en la informacion disponible resultados de benchmarks, datos de entrenamiento detallados ni especificaciones de cuantizacion mas alla de la etiqueta `8-bit` y `compressed-tensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida KDA + Gated DSA |
| Parametros totales | 2,8 billones (2.8T) |
| Parametros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 8-bit (etiqueta `compressed-tensors`); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | `kimi-k3.1-pro` (etiqueta `license: other`) |
| Formato de pesos | safetensors |
| Capas totales | 93 (1 capa densa) |
| Composicion de capas de atencion | 69 KDA + 24 Gated DSA |
| Dimension oculta de atencion | 7168 |
| Numero de cabezas de atencion | 96 |
| Dimension de cabeza del indice DSA | 128 |
| Numero de cabezas del indice DSA | 32 |
| Top-K del indice DSA | 2048 |
| Dimension latente MoE | 3584 |
| Dimension oculta MoE por experto | 3072 |
| Numero de expertos | 896 |
| Expertos seleccionados por token | 16 |
| Expertos compartidos | 2 |
| Tamano del vocabulario | 160K |
| Tamano del repositorio | 1561,4 GB |
| Libreria | transformers |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

Kimi K3.1 Pro emplea una arquitectura Mixture-of-Experts con 93 capas, de las cuales solo una es densa. El bloque de atencion es hibrido: 69 capas usan KDA (atencion lineal de tipo kernelizado) y 24 capas usan Gated DSA (atencion dispersa con compuerta e indice), con una dimension de atencion de 7168 y 96 cabezas. Las capas Gated DSA incorporan un indice con 32 cabezas de dimension 128 y un Top-K de 2048, lo que permite seleccionar un subconjunto disperso de posiciones clave y sostener ventanas de 1 millon de tokens con un coste de atencion subcuadratico.

En la parte MoE, el modelo dispone de 896 expertos con dimension oculta de 3072 cada uno, seleccionando 16 expertos por token mas 2 expertos compartidos, sobre una dimension latente de 3584. El vocabulario es de 160K tokens. El post-entrenamiento se realizo a partir de Kimi K3 mediante aprendizaje por refuerzo conjunto a gran escala en cientos de dominios downstream, segun la model card. No se especifican en la informacion disponible el numero de tokens de preentrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno con ventana de 1 millon de tokens.
- Razonamiento agentico y descomposicion de tareas en multiples pasos.
- Generacion y edicion de codigo, con mejoras declaradas en tareas de programacion.
- Creacion 3D, segun la model card.
- Investigacion financiera y analisis de documentos extensos.
- Procesamiento multimodal texto-imagen (pipeline `image-text-to-text`).
- Mejora declarada en precision factual.
- Soporte de tool calling y function calling: no se detalla explicitamente en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento extendido (thinking): no se menciona en la informacion disponible.

## Casos de uso

- Analisis de codigo en repositorios grandes: con 1 millon de tokens de contexto, el modelo puede ingerir un monorepo completo o varios modulos relacionados y responder preguntas de arquitectura, detectar dependencias circulares o proponer refactorizaciones sin trocear el codigo en fragmentos que pierdan contexto entre si.
- Agentes autonomos de larga duracion: el modelo esta post-entrenado con RL conjunto en dominios agenticos, lo que lo hace adecuado para bucles de planificacion-ejecucion-verificacion que requieren mantener estado durante decenas de pasos y consultar herramientas externas.
- Investigacion financiera sobre documentacion extensa: analisis de informes anuales, prospectos y transcripciones de resultados, donde la ventana de 1 millon de tokens permite comparar varios ejercicios sin resumen intermedio que introduzca perdida de informacion.
- Generacion y edicion de activos 3D: la model card declara mejoras especificas en creacion 3D, por lo que el modelo puede usarse en pipelines de prototipado de escenas o mallas a partir de descripciones textuales e imagenes de referencia.
- Asistentes multimodales sobre documentos tecnicos: al aceptar entrada de imagen y texto, puede procesar diagramas, capturas de pantalla de interfaces o graficos junto con el texto que los acompana en una misma conversacion.
- Revision de contratos y documentacion legal: la combinacion de contexto largo y precision factual declarada permite contrastar clausulas entre documentos extensos y senalar inconsistencias entre versiones.
- Sistemas de atencion al cliente de alta complejidad: conversaciones multi-turno con historial extenso e integracion de imagenes adjuntas por el usuario, como capturas de error o fotografias de productos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia estructural, el repositorio ocupa 1561,4 GB y la etiqueta `8-bit` sugiere pesos cuantizados a 8 bits, pero no se confirma el tamano exacto de los ficheros ni el regimen de cuantizacion por capa.
- GPU recomendadas: no disponible. Por el volumen de parametros (2,8T totales, 104B activos), el despliegue en precision completa exige clusters multi-nodo con GPUs de centro de datos (H100, H200, B200 o equivalentes); no se detalla configuracion concreta.
- Cabe en GPU de consumo: no disponible; el tamano del repositorio hace inviable el despliegue completo en una GPU de consumo.
- Opciones de despliegue: el modelo usa `transformers` con `custom_code` y `compressed-tensors`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi K3.1 Pro | 2,8T | 104B | 1.000.000 tokens | `kimi-k3.1-pro` (other) | Pesos abiertos en Hugging Face |
| Kimi K3 | no disponible | no disponible | no disponible | no disponible | Modelo base del que deriva K3.1 Pro |
| Alternativas de clase 3T | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para comparar con modelos concretos de la misma categoria (parametros, contexto, rendimiento, licencia y disponibilidad). La unica referencia interna es Kimi K3, del que K3.1 Pro es post-entrenado, pero no se detallan sus especificaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; la model card declara mejoras en precision factual, pero no aporta metricas que las respalden.
- Limitaciones de contexto o idioma: la ventana es de 1 millon de tokens, pero no se especifica el rendimiento real en el extremo de esa ventana ni la lista de idiomas soportados.
- Restricciones de licencia: la licencia se identifica como `kimi-k3.1-pro` con etiqueta `other`; no se detallan en la informacion disponible las condiciones de uso comercial, atribucion ni restricciones de redistribucion. Es necesario consultar el fichero LICENSE del repositorio antes de cualquier uso en produccion.
- Caveat de distribucion: el repositorio consultado (`VandolinHimself/Kimi-K3.1-Pro`) es un espejo comunitario con 0 descargas y 0 likes, no el repositorio oficial de Moonshot AI. Para uso en produccion conviene verificar la procedencia de los pesos frente al repositorio oficial.
- Caveat de despliegue: el modelo requiere `custom_code` y `compressed-tensors`, lo que implica dependencias especificas de version de `transformers` y posibles incompatibilidades con motores de inferencia estandar.
- Caveat de hardware: con 1561,4 GB de repositorio, el despliegue exige infraestructura de centro de datos; no es viable en entornos de consumo.
- Parametros sin verificar: la informacion de Hugging Face indica que el recuento de parametros no esta verificado y que no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VandolinHimself/Kimi-K3.1-Pro
- Repositorio oficial de Moonshot AI en Hugging Face: https://huggingface.co/moonshotai
- Fichero de licencia del modelo oficial: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Blog tecnico: https://www.kimi.ai/blog/kimi-k3-1-pro
- Documentacion de la API (quickstart): https://platform.kimi.ai/docs/guide/kimi-k3-1-pro-quickstart
- Sitio de chat: https://www.kimi.ai
- Pagina corporativa de Moonshot AI: https://www.moonshot.ai
- Perfil en X: https://twitter.com/kimi_moonshot
- Discord: https://discord.gg/TYU2fdJykW
- ModelScope: https://modelscope.cn/organization/moonshotai
