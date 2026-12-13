# St4lex/rukopys-rf-detr-small-1536

## Resumen

Rukopys RF-DETR Small 1536 es un modelo de deteccion de objetos especializado en el analisis de maquetacion de paginas manuscritas en ucraniano. Lo desarrollan Oleh Hutsuliak y Oleksandr Stadnik en el marco de un proyecto de curso de IA en la Ukrainian Catholic University, y se publica bajo el identificador St4lex/rukopys-rf-detr-small-1536. El modelo detecta siete tipos de region en una imagen de pagina: texto manuscrito, texto impreso, formulas, tablas, anotaciones, imagenes y graficos.

Tecnicamente es un fine-tuning de Roboflow/rf-detr-small, un detector basado en la familia RF-DETR (Real-Time Detection Transformer) con 31,8 millones de parametros. Se entrena a resolucion de 1536 x 1536 pixeles sobre 1.197 paginas anotadas manualmente del corpus RUKOPYS v2.2 y se evalua sobre el split de test de RUKOPYS v3.0. Su relevancia radica en que actua como primera etapa de una pipeline de lectura de paginas manuscritas: la deteccion de regiones alimenta despues un modulo de reconocimiento optico de escritura a mano.

El interes practico esta en que combina un detector transformer en tiempo real con un caso de uso muy concreto (documentos manuscritos ucranianos) y publica resultados medibles, incluido el impacto aguas abajo en el error de reconocimiento de caracteres (CER) de la pipeline completa. La licencia Apache 2.0 y el formato estandar de transformers facilitan su integracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), fine-tuning de Roboflow/rf-detr-small |
| Parametros totales | 31.808.938 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 1536 x 1536) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos basado en transformer de la familia RF-DETR, inicializado desde Roboflow/rf-detr-small (revision 3bdc4650). RF-DETR es una arquitectura de deteccion en tiempo real que combina un backbone con un decoder transformer para predecir cajas y clases directamente, sin necesidad de anchors ni de supresion no maxima obligatoria en el modelo (aunque la model card recomienda aplicar NMS por clase en post-procesado). El fine-tuning se realiza a resolucion de 1536 x 1536 pixeles, lo que permite detectar lineas de texto y regiones pequenas en paginas completas.

El entrenamiento usa 1.197 paginas anotadas manualmente del dataset RUKOPYS v2.2, con semilla 42, optimizador AdamW, batch efectivo de 8 y pesos EMA. El checkpoint publicado corresponde a la epoca 17, seleccionada por el AP de la clase handwriting sobre 133 paginas de validacion. La evaluacion se hace sobre el split de test de RUKOPYS v3.0, con 382 paginas. No se documenta en la informacion disponible el numero de tokens ni detalles adicionales del dataset de preentrenamiento del modelo base.

## Capacidades

- Deteccion de objetos en imagenes de paginas: localiza cajas delimitadoras para siete clases de region (handwritten, printed, formula, table, annotation, image, graph).
- Analisis de maquetacion documental: identifica la estructura de una pagina manuscrita o mixta.
- Deteccion de escritura a mano: la clase handwriting es la de mejor rendimiento (AP 0.6988) y la que guia la seleccion del checkpoint.
- Integracion con pipelines de OCR/HWR: las regiones detectadas se pueden recortar y enviar a un modulo de reconocimiento (la model card cita un adaptador Qwen3.5-4B y TrOCR).
- Post-procesado configurable: umbral de score 0.35, NMS por clase a IoU 0.50 y ordenacion de lectura de arriba a abajo.
- Entrada de imagen RGB a resolucion variable con redimensionado interno a 1536 x 1536.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Digitalizacion de archivos manuscritos ucranianos: el modelo segmenta cada pagina en regiones (texto manuscrito, impreso, tablas, formulas) antes de pasarlas a un OCR, lo que permite aplicar el reconocedor adecuado a cada tipo de contenido y mejorar el CER de la pipeline completa.
- Pipeline de lectura de documentos historicos: al detectar lineas manuscritas con una cobertura del 89,28% a IoU 0.50, sirve como etapa de preprocesado para proyectos de transcripcion masiva de fondos documentales.
- Extraccion de tablas y formulas en documentos cientificos o administrativos: aunque con menor fiabilidad, permite aislar regiones de tabla y formula para enviarlas a modulos especializados.
- Analisis de maquetacion para preservacion digital: genera metadatos estructurales (tipo y posicion de cada region) utiles en bibliotecas digitales y archivos.
- Preprocesado para modelos de vision-lenguaje: las cajas detectadas permiten recortar regiones y alimentar un VLM con contexto espacial, reduciendo el ruido de la pagina completa.
- Investigacion en HWR (handwriting recognition): sirve como baseline reproducible para experimentos de deteccion de lineas manuscritas, con codigo y resultados publicos en el repositorio del proyecto.
- Control de calidad en digitalizacion: la deteccion de regiones permite verificar automaticamente que una pagina escaneada contiene las zonas esperadas y marcar paginas anomalas.

## Benchmarks y rendimiento

Resultados sobre el test de RUKOPYS v3.0 (382 paginas), segun la model card:

| Metrica | Valor |
|---|---:|
| mAP a IoU 0.50-0.95 | 0.4914 |
| AP de handwriting | 0.6988 |
| Macro-F1 por tipo de region | 0.8855 |
| Cobertura de lineas manuscritas a IoU 0.50 | 89,28% |

Rendimiento aguas abajo de la pipeline completa (CER en paginas manuscritas):

| Reconocedor | CER |
|---|---:|
| Adaptador Qwen3.5-4B | 15,78% |
| TrOCR | 17,84% |

No se han publicado en la informacion disponible resultados comparativos frente a otros detectores de maquetacion (por ejemplo, LayoutLMv3 o Detectron2) ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 31,8 millones de parametros en fp32, los pesos ocupan aproximadamente 127 MB; el consumo real depende del backbone y de la resolucion de entrada (1536 x 1536), que eleva el uso de memoria de activaciones.
- GPU recomendadas: no documentadas. Por tamano, una GPU consumer con 8-12 GB deberia ser suficiente para inferencia en fp32 o fp16; para entrenamiento o lotes grandes se recomienda una GPU de datacenter (A100, H100) o una RTX 4090.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas (RTX 3060/4060 en adelante), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: transformers (AutoImageProcessor y AutoModelForObjectDetection, segun el ejemplo de la model card); el tag endpoints_compatible sugiere compatibilidad con Inference Endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rukopys RF-DETR Small 1536 | 31,8 M | Detector RF-DETR | Imagen 1536 x 1536 | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-small (base) | no disponible | Detector RF-DETR | no disponible | no disponible | Hugging Face |
| Detectores de maquetacion genericos (p. ej. LayoutLMv3, Detectron2) | no disponible | Deteccion/maquetacion | no disponible | no disponible | no disponible |

No se han publicado comparaciones directas con otros detectores de maquetacion en la informacion disponible.

## Limitaciones y advertencias

- Pierde aproximadamente una de cada diez lineas manuscritas (cobertura del 89,28% a IoU 0.50).
- Las clases table, graph e image son raras en los datos de entrenamiento, por lo que su deteccion es menos fiable.
- El orden de lectura es una simple ordenacion de arriba a abajo; puede mezclar lineas en paginas inclinadas o con multiples columnas.
- Entrenado exclusivamente con documentos en ucraniano; no hay evidencia de generalizacion a otros idiomas o alfabetos.
- Riesgo de falsos positivos y negativos en paginas con maquetaciones atipicas; se recomienda validar el umbral de score (0,35) y el NMS (IoU 0,50) en el dominio de destino.
- Licencia Apache 2.0 para los pesos, lo que permite uso comercial; los datos de entrenamiento (RUKOPYS) estan bajo CC BY 4.0 y requieren atribucion a la Ukrainian Catholic University.
- El modelo es solo un detector: no transcribe texto ni interpreta contenido, por lo que cualquier flujo de produccion debe combinarlo con un reconocedor.
- No se documentan sesgos especificos mas alla de la limitacion de dominio (documentos ucranianos manuscritos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/St4lex/rukopys-rf-detr-small-1536
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- Dataset RUKOPYS: https://huggingface.co/datasets/UkrainianCatholicUniversity/rukopys
- Codigo y resultados completos: https://github.com/intersect1on/pandemonium-rukopys
