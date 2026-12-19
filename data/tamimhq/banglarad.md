# TamimHq/banglarad

## Resumen

BanglaRAD es un modelo de generacion de informes radiologicos de torax a partir de estudios de rayos X (vista frontal y lateral), desarrollado por Md Tamim Haque. Incluye dos variantes: una que redacta la seccion de hallazgos en bengali (`bn_head_s42`) y otra en ingles (`en_head_s42`). El modelo combina un codificador DenseNet-121 con una cabeza de 14 hallazgos clinicos y un decodificador Transformer de 3 capas y 512 dimensiones, con un total de 20,5 millones de parametros.

El proyecto aborda la escasez de herramientas de generacion de informes radiologicos en bengali, un idioma con recursos limitados en el ambito medico. Para ello, parte del dataset IU X-ray (3.199 estudios) y traduce los informes al bengali mediante un pipeline NLLB-200 con lexico especializado y memoria de traduccion.

Es relevante como prototipo de investigacion reproducible (semilla fijada de antemano, evaluacion con multiples semillas y revision medica del conjunto de prueba en bengali), aunque el propio autor advierte de que no es un dispositivo medico y no debe usarse para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DenseNet-121 (codificador, 2 vistas, rejilla 7x7 = 98 caracteristicas) + cabeza de 14 hallazgos + Transformer de 3 capas (d = 512) |
| Parametros totales | 20,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 (pesos ONNX almacenados en fp16, computo en fp32) |
| Idiomas soportados | bengali (bn), ingles (en) |
| Licencia | research-only-iu-xray-derived (solo investigacion y educacion; codigo MIT) |
| Formato de pesos | PyTorch checkpoints y ONNX (aproximadamente 43 MB por idioma) |

## Arquitectura y entrenamiento

El modelo procesa dos vistas (frontal y lateral) con un DenseNet-121 inicializado con pesos de ImageNet, extrayendo 98 caracteristicas regionales (rejilla 7x7 por vista). Una cabeza de clasificacion predice 14 hallazgos a partir de la imagen; sus probabilidades se convierten en 14 tokens adicionales que el decodificador atiende junto con las caracteristicas visuales. El decodificador es un Transformer de 3 capas con d = 512, embeddings compartidos y vocabulario a nivel de palabra. La decodificacion usa beam search de tamano 3 con bloqueo de trigramas. La seleccion de epoca se hizo sobre validacion combinando CIDEr y F1 clinico con suavizado de 3 epocas.

Los datos de entrenamiento son el dataset IU X-ray (Indiana University / Open-i): 3.199 estudios divididos por paciente en 2.239 / 320 / 640; 2.943 estudios (92%) tienen vista lateral y en los 256 restantes se usa la frontal como ambas vistas. Los informes en bengali se obtuvieron por traduccion automatica oracion a oracion con NLLB-200 600M, apoyada en un lexico radiologico de 255 terminos, una memoria de traduccion de 138 entradas (96 revisadas por un medico) y controles automaticos de calidad; el 90,1% de los informes supero los controles. El conjunto de prueba en bengali consta de 100 informes corregidos por la Dra. Tamanna Haque (98 utilizables); de 360 oraciones traducidas evaluadas, el 4,2% presentaba errores graves.

## Capacidades

- Generacion de texto: redaccion de la seccion de hallazgos de un informe radiologico de torax a partir de dos vistas.
- Clasificacion implicita de 14 hallazgos clinicos mediante la cabeza auxiliar.
- Generacion en dos idiomas: bengali y ingles, con modelos separados por idioma.
- Procesamiento multimodal imagen-texto (pipeline image-to-text).
- Inferencia en navegador mediante exportacion ONNX.
- No dispone de tool calling, modo de razonamiento extendido, soporte de audio ni capacidades de agente.

## Casos de uso

- Investigacion en generacion de informes radiologicos: punto de partida reproducible para comparar estrategias de traduccion frente a entrenamiento directo en bengali, con semillas y evaluacion publicadas.
- Docencia y formacion en radiologia: generar borradores de hallazgos en bengali o ingles para discutir con estudiantes las diferencias frente a informes reales, siempre con revision humana.
- Desarrollo de pipelines de traduccion medica: el proyecto demuestra que traducir los informes del modelo en ingles con NLLB-200 y controles de calidad supera al modelo entrenado directamente en bengali (F1 clinico 0,224 frente a 0,115), util como referencia metodologica.
- Demostracion en navegador: la variante ONNX (unos 43 MB por idioma) permite ejecutar el modelo en el cliente para prototipos y pruebas de interfaz sin infraestructura GPU.
- Estudio de sesgos y errores en IA medica: el sesgo hacia informes "normales" y la baja sensibilidad clinica lo convierten en un caso de analisis para investigacion sobre seguridad de sistemas medicos.
- Comparacion de arquitecturas ligeras: con 20,5 M de parametros sirve como linea base de bajo coste frente a modelos de vision-lenguaje de mayor tamano en tareas de generacion de informes.

## Benchmarks y rendimiento

Resultados en el conjunto de prueba (semilla 42):

| Modelo | BLEU-4 | CIDEr | Precision clinica | Recall clinico | F1 clinico |
|---|---|---|---|---|---|
| `en_head_s42` | 0,129 | 0,463 | 0,448 | 0,203 | 0,280 |
| `bn_head_s42` | 0,154 | 0,577 | 0,190 | 0,063 | 0,095 |

Las metricas clinicas comparan los 14 hallazgos presentes en el informe generado y en la referencia (etiquetador bilingue por reglas) sobre los 98 estudios revisados por un medico.

Otros datos publicados:

- En 3 semillas, la cabeza de hallazgos mejoro el F1 clinico en ingles de 0,132 a 0,250 (+0,118; IC 95% +0,038 a +0,195; P = 0,002). En bengali la mejora (+0,015) no fue significativa (P = 0,28).
- Traducir los informes del modelo en ingles con el pipeline NLLB-200 del proyecto alcanza F1 clinico en bengali de 0,224 (3 semillas) frente a 0,115 del modelo directo en bengali (P < 0,001).
- La busqueda por oraciones en el demo (1.542 oraciones; cobertura del 96,5% en estudios no vistos) obtiene F1 clinico de 0,265 frente a 0,095 de `bn_head_s42`.

## Requisitos de hardware

- VRAM estimada: muy baja; con 20,5 M de parametros la inferencia cabe en CPU. Los ONNX ocupan unos 43 MB por idioma.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es mas que suficiente.
- Cabe en cualquier GPU consumer y en CPU.
- Opciones de despliegue: script `model/predict.py` con PyTorch, exportacion ONNX para navegador (`model/export_onnx.py`), y el Space de demostracion.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BanglaRAD | 20,5 M | no disponible | DenseNet-121 + Transformer ligero, 2 vistas, bn/en | solo investigacion (derivada de IU X-ray) | Hugging Face y GitHub |
| Modelos de vision-lenguaje generalistas (por ejemplo, familia LLaVA) | miles de millones | decenas de miles de tokens | VLM generico, sin entrenamiento especifico en rayos X | variable | amplia |
| Sistemas de generacion de informes sobre IU X-ray (lineas base tipo R2Gen) | no disponible | no disponible | Transformer encoder-decoder sobre caracteristicas visuales | variable | publicaciones y repos |

No se dispone de cifras comparativas directas con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Prototipo de investigacion, no dispositivo medico: los informes pueden ser fluidos y clinicamente incorrectos; no debe usarse para diagnostico ni atencion al paciente.
- Dataset pequeno (unos 2.200 estudios de entrenamiento) y procedente de una unica red hospitalaria de EE. UU.; el comportamiento con imagenes de hospitales de Bangladesh es desconocido.
- Recall clinico bajo: los modelos omiten la mayoria de hallazgos anormales y tienden a informes "normales". El modelo en bengali es claramente inferior al ingles.
- El texto de entrenamiento en bengali es traduccion automatica, por lo que sus errores pueden ser aprendidos por el modelo.
- El modelo genera un informe para cualquier imagen, incluso si no es una radiografia de torax.
- Licencia restringida a investigacion y educacion por los terminos del dataset IU X-ray; el codigo es MIT, pero los pesos no son de uso comercial.
- Sesgos concretos no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TamimHq/banglarad
- Repositorio GitHub (codigo, pipeline de datos, evaluacion e informe tecnico): https://github.com/TamimHq/BanglaRAD
- Demo en navegador: BanglaRAD Space (mencionado en la model card, sin URL directa disponible)
