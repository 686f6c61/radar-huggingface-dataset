# Sen66/PaddleOCR-VL-1.5

## Resumen

PaddleOCR-VL-1.5 es un modelo de vision-lenguaje (VLM) compacto de aproximadamente 0,9 mil millones de parametros (958.588.736 pesos segun los metadatos del Hub) especializado en el analisis de documentos en condiciones reales. Lo publica el usuario Sen66 en Hugging Face como empaquetado del modelo original de PaddlePaddle, bajo licencia Apache 2.0 y con la libreria PaddleOCR. Su proposito es resolver el problema del parseo documental robusto: extraer texto, estructura de maquetacion, tablas, formulas, graficos y sellos de imagenes de documentos heterogeneos.

El modelo emplea el backbone ERNIE 4.5 combinado con el ecosistema PaddlePaddle, y esta disenado para tareas de image-to-text con soporte conversacional. Frente a los OCR clasicos basados en pipelines de deteccion y reconocimiento, un VLM unificado permite abordar en una sola pasada tareas que antes requeran varios modulos encadenados (deteccion de layout, reconocimiento de texto, reconocimiento de tablas, deteccion de formulas), lo que simplifica el despliegue y reduce la propagacion de errores entre etapas.

Su relevancia actual radica en el tamano reducido (menos de 1000 millones de parametros) frente a VLMs documentales de mayor escala, lo que lo hace candidato a inferencia en hardware modesto y a despliegues de alto volumen. La model card lo presenta como un modelo multi-tarea de 0,9B para parseo documental robusto, e incluye una referencia a una version posterior (PaddleOCR-VL-1.6) como `new_version`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basada en ERNIE 4.5 con PaddlePaddle (detalle de capas no disponible) |
| Parametros totales | 958.588.736 (~0,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (custom_code, libreria PaddleOCR) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo se apoya en el backbone ERNIE 4.5 y en el framework PaddlePaddle, con un pipeline de image-text-to-text. La model card lo describe como un VLM multi-tarea orientado a parseo documental en condiciones reales ("in-the-wild"), lo que sugiere entrenamiento sobre documentos con ruido, variaciones de iluminacion, perspectivas y degradaciones tipicas de capturas moviles o escaneos de baja calidad. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Entre las capacidades tecnicas declaradas por las etiquetas figuran el analisis de layout, tablas, formulas, graficos, sellos y "spotting" (localizacion de texto). El repositorio incluye codigo personalizado (`custom_code`), lo que implica que la carga del modelo requiere confiar en implementacion remota y no solo en arquitecturas estandar del Hub. No se dispone de informacion sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes de documentos, con soporte para texto en ingles, chino y otros idiomas (multilingual).
- Parseo de estructura documental: deteccion y extraccion de layout (bloques, columnas, secciones).
- Reconocimiento y extraccion de tablas.
- Reconocimiento de formulas matematicas.
- Interpretacion de graficos.
- Deteccion de sellos (seal).
- Text spotting: localizacion de texto en la imagen ademas de su transcripcion.
- Interaccion conversacional (etiqueta `conversational`) y pipeline image-text-to-text.
- Capacidad multilingue segun la model card (en, zh, multilingual).
- No se declara soporte explicito de tool calling, function calling ni razonamiento multi-paso en agente en la informacion disponible.

## Casos de uso

- Digitalizacion masiva de facturas y albaranes: el modelo puede extraer texto, tablas de lineas de detalle y sellos de empresa en una sola pasada, lo que reduce la necesidad de encadenar modulos OCR, detectores de tablas y clasificadores. Su tamano de ~0,9B permite procesar lotes grandes en hardware contenido.
- Procesamiento de articulos cientificos y documentacion tecnica: la capacidad de reconocer formulas y graficos lo hace adecuado para convertir PDFs de investigacion en texto estructurado, conservando la notacion matematica que un OCR generico suele degradar.
- Extraccion de datos de formularios y documentos administrativos: con soporte de layout y spotting, puede localizar campos y sus valores en escaneos con perspectiva o baja calidad, escenario tipico de archivos historicos o tramites fotografiados con movil.
- Automatizacion de back-office en banca y seguros: lectura de polizas, extractos y contratos multilingues, con la ventaja de que la licencia Apache 2.0 permite uso comercial sin restricciones de atribucion adicionales mas alla de las habituales.
- Construccion de pipelines RAG sobre documentos: el modelo actua como extractor previo que convierte imagenes de paginas en texto y estructura, alimentando despues un indice vectorial. Su naturaleza VLM permite manejar paginas con maquetacion compleja que rompen los extractores basados solo en texto.
- Digitalizacion de documentacion con sellos y firmas (archivos notariales, certificados): la deteccion especifica de sellos permite separar elementos de validacion visual del texto circundante.
- Procesamiento de documentos en chino e ingles en entornos empresariales internacionales: el soporte declarado de ambos idiomas y la etiqueta multilingual cubren casos de comercio exterior y documentacion bilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~0,9B parametros, en precision fp16 el modelo ocupa aproximadamente 1,9 GB de pesos (coincide con el tamano del repo de 1,9 GB); en fp32 rondaria los 3,8 GB. A ello hay que sumar el coste de activaciones y del procesador de vision, no cuantificado en la informacion disponible.
- GPU recomendadas: por tamano, cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090; para despliegues de alto volumen son adecuadas A100, H100 o L40S, aunque no se dispone de cifras de throughput publicadas.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB de VRAM o mas, dado el tamano de pesos; el consumo real de memoria depende del backend y de la resolucion de imagen de entrada, dato no disponible.
- Opciones de despliegue: la libreria declarada es PaddleOCR, con `custom_code`, por lo que el despliegue natural es el stack de PaddlePaddle. No se confirma en la informacion disponible soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| PaddleOCR-VL-1.5 | ~0,9B | no disponible | Apache 2.0 | VLM documental multi-tarea, backbone ERNIE 4.5 |
| PaddleOCR-VL-1.6 | no disponible | no disponible | no disponible | Version posterior referenciada como `new_version` |
| OCR clasico (p. ej. PaddleOCR PP-OCR) | no disponible | no aplica | Apache 2.0 | Pipeline de deteccion + reconocimiento, sin comprension de layout unificada |
| VLMs documentales de mayor escala | no disponible | no disponible | variable | Mayor coste de inferencia; datos concretos no disponibles en esta ficha |

La comparacion cuantitativa con alternativas concretas no esta disponible en la informacion proporcionada. La ventaja estructural del modelo es la relacion entre tamano (~0,9B) y cobertura de tareas documentales (layout, tablas, formulas, graficos, sellos), frente a pipelines OCR tradicionales que requieren varios modelos especializados.

## Limitaciones y advertencias

- No se han publicado en la informacion disponible datos sobre sesgos, tasas de alucinacion ni evaluaciones de robustez independientes.
- La longitud de contexto no esta documentada, lo que impide planificar el procesamiento de documentos de muchas paginas en una sola llamada; sera necesario trocear por pagina o region.
- El soporte de idiomas se declara como en, zh y multilingual sin lista cerrada; el rendimiento en idiomas distintos del ingles y el chino no esta cuantificado y podria ser inferior.
- El modelo requiere `custom_code` y la libreria PaddleOCR, lo que anade dependencia del ecosistema PaddlePaddle y limita la portabilidad a otros runtimes de inferencia habituales.
- El repositorio es un empaquetado de terceros (autor Sen66) del modelo original de PaddlePaddle; conviene verificar la procedencia de los pesos y comparar con el repositorio oficial antes de usarlo en produccion.
- La model card referencia una version posterior (PaddleOCR-VL-1.6), lo que sugiere que 1.5 puede quedar desactualizado en breve.
- Aunque la licencia Apache 2.0 permite uso comercial, el uso de `custom_code` obliga a auditar el codigo remoto cargado por el Hub por motivos de seguridad.
- No se declaran capacidades de tool calling ni de agente, por lo que no debe asumirse su uso en flujos autonomos sin validacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sen66/PaddleOCR-VL-1.5
- Modelo original en Hugging Face: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.5
- Modelo en ModelScope: https://modelscope.cn/models/PaddlePaddle/PaddleOCR-VL-1.5
- Repositorio GitHub de PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
- Version posterior referenciada: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.6
- Paper (referencia arXiv indicada en las etiquetas): arxiv:2601.21957
