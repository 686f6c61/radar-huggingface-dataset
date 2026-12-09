# stratus-labs/nocturne-v1-teacher

## Resumen

Nocturne v1.1 (Teacher) es un clasificador bioacústico de especies desarrollado por Stratus Labs, centrado en taxones no aviares: insectos, anfibios, mamíferos no voladores y reptiles. El modelo parte del backbone Audio Spectrogram Transformer (AST) preentrenado en AudioSet y añade una cabeza lineal sobre un vocabulario de 2.182 especies, con salida multi-etiqueta. Resuelve un hueco concreto en el monitoreo acústico pasivo: los modelos de referencia como BirdNET y Perch están optimizados para aves y rinden mal fuera de ese grupo.

La relevancia del modelo es operativa: en una comparación directa sobre 300 clips no aviares, BirdNET v2.4 obtiene un 6,7 % de top-1 y Nocturne v1.1 alcanza el 76,7 %, una mejora de 11,5 veces. Con unos 87,9 millones de parámetros y entradas de 10 segundos a 16 kHz, es un modelo pequeño que puede ejecutarse en local sin infraestructura pesada.

El autor advierte de que existe una revisión posterior, Nocturne v1.2d, con mejor macro-F1 calibrado (0,1511 frente a 0,1488) y mejor mAP (0,1541 frente a 0,1498), pero con un rendimiento mucho peor en anuros sobre un sitio de monitoreo no visto (top-1 de 0,138 frente a 0,544). Para despliegues en localizaciones nuevas con anfibios, esta v1 puede seguir siendo preferible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio Spectrogram Transformer (AST), inicializado desde `MIT/ast-finetuned-audioset-10-10-0.4593`; cabeza lineal multi-etiqueta |
| Parametros totales | 87.892.886 (~86M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de 10 s de audio mono a 16 kHz convertida a log-mel de 128 bandas |
| Tipos de cuantizacion | no disponible en la model card; pesos en safetensors, precision bf16 para entrenamiento e inferencia |
| Idiomas soportados | en (etiquetas y documentacion; la tarea es clasificacion acustica, no linguistica) |
| Licencia | CC-BY-4.0 para los pesos; Apache-2.0 para el codigo |
| Formato de pesos | safetensors (`model.safetensors`), libreria transformers |

## Arquitectura y entrenamiento

El modelo es un transformer sobre espectrogramas: convierte una forma de onda mono de 10 segundos a 16 kHz en un log-mel de 128 bandas y aplica el backbone AST de aproximadamente 86M de parametros, preentrenado en AudioSet. Sobre la representacion del backbone se monta una cabeza lineal con 2.182 salidas y perdida BCE multi-etiqueta, lo que permite detectar varias especies simultaneamente en una misma ventana acustica.

El entrenamiento combina tres fuentes: InsectSet459 (26.298 archivos, 459 especies, CC-BY-4.0) para el ajuste fino de la cabeza de insectos; el subconjunto no aviar de iNat Sounds 2024 (25.983 archivos, 1.723 especies, MIT) para la cabeza multi-taxon; y el subconjunto de aves de iNat Sounds 2024 (111.029 archivos, 3.846 especies, MIT), usado solo como exposicion del backbone y excluido del vocabulario de salida. La exposicion total anotada es de unas 42.000 grabaciones no aviares repartidas en 2.182 especies. La revision v1.1 usa una tasa de aprendizaje 3 veces mayor que v1 durante el ajuste fino del backbone; ambas tasas plateauaron en torno a macro-F1 de 0,10 y v1.1 mejoro aproximadamente un 3 %. El entrenamiento se realizo en una NVIDIA GB10 (DGX Spark) con 128 GB de memoria unificada, en bf16. No se documenta en la informacion disponible el uso de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Clasificacion acustica multi-etiqueta de 2.182 especies en cuatro clases taxonomicas: Insecta (745 de iNat mas 459 de InsectSet459), Amphibia (650), Mammalia (296) y Reptilia (32).
- Deteccion simultanea de varias especies en una misma ventana de 10 segundos, gracias a la formulacion multi-etiqueta con BCE.
- Separacion de senal aviar y no aviar, aunque sin identificacion a nivel de especie para aves.
- Umbrales por clase calibrados sobre validacion, distribuidos como `thresholds.json` (mediana 0,30; rango 0,02-0,94).
- Uso en pipelines de monitoreo acustico pasivo con `transformers` y pesos safetensors.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio generativo ni modo de razonamiento extendido; es exclusivamente un clasificador.

## Casos de uso

- Monitoreo acustico pasivo de biodiversidad: procesar grabaciones continuas de sensores desplegados en campo y obtener detecciones por especie no aviar, cubriendo el hueco que dejan BirdNET y Perch en el paisaje sonoro nocturno.
- Alerta temprana de plagas agricolas: Orthoptera y Cicadidae estan sobrerrepresentados via InsectSet459, de modo que el modelo puede usarse para detectar actividad de estos grupos en parcelas y activar muestreos o tratamientos dirigidos.
- Censos de anfibios: con 650 especies en el vocabulario y un top-1 de 0,544 en un sitio no visto para anuros, es adecuado para inventarios de presencia en humedales y cursos de agua, siempre con revision humana.
- Investigacion ecologica y estudios de fenologia: el modelo permite generar series temporales de deteccion por especie a partir de archivos historicos, facilitando analisis de estacionalidad y cambios de distribucion.
- Integracion en ciencia ciudadana: clasificar automaticamente grabaciones subidas por voluntarios y priorizar las que contienen detecciones poco frecuentes para validacion experta.
- Filtrado y triaje de archivos: usar la salida multi-etiqueta y el mAP como criterio de ranking para seleccionar los fragmentos mas informativos de un gran archivo de audio antes de un analisis manual costoso.
- Despliegue en borde con el estudiante destilado: para sensores con CPU limitada, el modelo `nocturne-v1-mini` de aproximadamente 9,3M de parametros (EfficientNet-B1) permite inferencia local continua.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los splits retenidos:

| Split | Metrica | Umbral 0,3 (por defecto) | Calibrado por clase |
|---|---|---|---|
| val (13.391 muestras) | macro-F1 | 0,139 | 0,184 |
| val | micro-F1 | 0,525 | 0,485 |
| val | mAP (macro) | 0,152 | 0,152 |
| test (13.710 muestras) | macro-F1 | 0,137 | 0,149 |
| test | micro-F1 | 0,508 | 0,433 |
| test | mAP (macro) | 0,150 | 0,150 |

Comparacion directa en 300 clips de test no aviares (insectos, anfibios, mamiferos, reptiles), top-1 de especie:

| Modelo | Top-1 no aviar |
|---|---|
| BirdNET v2.4 | 6,7 % |
| Nocturne v1.1 teacher | 76,7 % |

Cobertura de clases: 2.182 especies en el vocabulario, 732 con positivos en validacion. La distribucion es de cola larga y muchas especies raras no tienen representacion en test.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,7 GB en el repositorio; en bf16 el modelo de ~86M de parametros ocupa del orden de 0,2 GB de pesos, con overhead de activaciones y del frontend log-mel. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no se especifican requisitos minimos; el entrenamiento se hizo en una NVIDIA GB10 (DGX Spark). Para inferencia, cualquier GPU con soporte bf16 es suficiente, incluidas RTX 3060, RTX 4090, A100 y H100.
- GPU de consumo: si, el modelo completo cabe en GPUs de consumo con 8 GB o menos; el estudiante `nocturne-v1-mini` esta pensado para CPU y borde.
- Opciones de despliegue: `transformers` con pesos safetensors; el pipeline declarado es `audio-classification`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de audio de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de entrada | Top-1 no aviar | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nocturne v1.1 teacher | ~86M | 10 s de audio a 16 kHz | 76,7 % | CC-BY-4.0 (pesos), Apache-2.0 (codigo) | Hugging Face |
| Nocturne v1.2d teacher | no disponible | 10 s de audio a 16 kHz | no disponible (mejor macro-F1 y mAP en test; peor en anuros en sitio no visto) | CC-BY-4.0 | Hugging Face |
| BirdNET v2.4 | no disponible | no disponible | 6,7 % | no disponible en la informacion | no disponible en la informacion |
| Nocturne v1-mini (estudiante) | ~9,3M | 10 s de audio a 16 kHz | no disponible | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- No detecta ausencia: una prediccion negativa significa "sin deteccion confiable", no "la especie no esta presente". No debe usarse para inferir ausencias.
- No es un modelo para identificacion de aves a nivel de especie; para eso hay que usar BirdNET o Perch. Solo separa senal aviar de no aviar.
- No cubre ecolocalizacion de murcielagos: la mayor parte de esa senal supera los 8 kHz relativos a la frecuencia de muestreo de 16 kHz. Requiere un pipeline ultrasonico dedicado.
- El macro-F1 es bajo en terminos absolutos (0,137 en test con umbral por defecto; 0,149 calibrado), lo que refleja la cola larga del vocabulario. El mAP de 0,150 es la metrica mas honesta para ranking y busqueda por similitud.
- Riesgo de falsos positivos y negativos por clase: los umbrales calibrados varian entre 0,02 y 0,94, por lo que usar un umbral global de 0,5 reduce mucho el recall.
- El modelo declara el idioma `en`; las etiquetas y la documentacion estan en ingles y no hay soporte multilingue documentado.
- Uso comercial permitido bajo CC-BY-4.0 con atribucion; el codigo esta bajo Apache-2.0. Verificar obligaciones de atribucion en productos derivados.
- No debe usarse para determinaciones legales o de conservacion sin revision humana explicita.
- El endpoint hospedado y la demo se retiraron el 2026-09-27; el despliegue debe hacerse en local.
- Para anuros en sitios de monitoreo no vistos, v1.2d rinde mucho peor que esta v1, segun el propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stratus-labs/nocturne-v1-teacher
- Revision posterior v1.2d: https://huggingface.co/stratus-labs/nocturne-v1.2d-teacher
- Estudiante destilado v1-mini: https://huggingface.co/stratus-labs/nocturne-v1-mini
- Backbone de partida: https://huggingface.co/MIT/ast-finetuned-audioset-10-10-0.4593
- InsectSet459 (Zenodo 18554693): https://zenodo.org/records/18554693
- iNat Sounds 2024: https://huggingface.co/datasets?search=iNat+Sounds+2024
