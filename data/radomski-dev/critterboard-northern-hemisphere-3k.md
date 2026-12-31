# radomski-dev/critterboard-northern-hemisphere-3k

## Resumen

Critterboard Northern Hemisphere 3k es un clasificador de imágenes de insectos, arácnidos, babosas y caracoles desarrollado por radomski-dev para Critterboard, una aplicación móvil de código abierto de colección de insectos que funciona sin conexión. Se trata de un ViT-S/16 de 22 millones de parámetros con entrada de 256×256 píxeles, fine-tuneado a partir de `radomski-dev/critterboard-northern-hemisphere`, que reconocía 1.949 especies y que esta versión amplía en 1.514 especies adicionales.

El modelo cubre 3.463 especies y 14 grupos taxonómicos (nombrados en latín) más la clase "No animal", entrenado con 1.063.074 fotografías de iNaturalist y de la colección danesa Arter a través de GBIF, todas con licencia CC0 o CC BY 4.0. Su relevancia radica en ser un clasificador de biodiversidad pequeño, desplegable en dispositivo (exportado a ExecuTorch en formato int8 dinámico de 25 MB) y bajo licencia Apache 2.0, lo que permite integraciones comerciales con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer pequeño (ViT-S/16) |
| Parametros totales | 23.027.734 (según metadatos del Hub; la model card indica 22M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (clasificación de imágenes, entrada 256×256) |
| Tipos de cuantizacion | Int8 dinámico (XNNPACK, para ExecuTorch); pesos safetensors en precisión completa |
| Idiomas soportados | No disponible (nombres de clase en latín) |
| Licencia | Apache 2.0 con atribución obligatoria |
| Formato de pesos | safetensors (timm) y `.pte` (ExecuTorch) |

## Arquitectura y entrenamiento

El modelo es un ViT-S/16 estándar de la librería `timm`, con parche de 16×16 píxeles y resolución de entrada de 256×256. Se obtiene mediante fine-tuning del modelo base `radomski-dev/critterboard-northern-hemisphere` (1.949 especies); las clases antiguas conservan su índice, las 1.514 nuevas se añaden a continuación y la clase "No animal" pasa del índice 1963 al 3477. El conjunto de entrenamiento y test suma 1.063.074 fotografías, todas de iNaturalist y de la colección danesa Arter vía GBIF, con licencias CC0 o CC BY 4.0.

La exportación para móvil se realiza con `executorch==1.0.1` usando XNNPACK y cuantización int8 dinámica de pesos, generando un archivo `.pte` de 25 MB con entrada float 1×3×256×256 normalizada con media y desviación estándar de ImageNet y salida en logits sin normalizar. El modelo trabaja mejor con recortes cuadrados en los que el animal ocupa una porción sustancial del encuadre; el transform de `timm` deforma la imagen a 256×256, por lo que las fotos de móvil con insectos pequeños rinden peor.

## Capacidades

- Clasificación de imágenes de fauna invertebrada (insectos, arañas, babosas, caracoles) en 3.463 especies y 14 grupos (pulgones, trips, etc.) más "No animal".
- Inferencia en dispositivo sin conexión mediante ExecuTorch, con un modelo int8 de 25 MB.
- Integración con tablas de distribución geográfica (`regions.csv`) para ajustar las probabilidades según continente (Europa o Norteamérica), reescalando a 0,05 las especies nunca registradas en la región.
- Soporte de tablas de cuadrícula de 2,5° para priorizar especies registradas localmente, como en los region packs de la app.
- Suma de clases relacionadas para obtener identificaciones a nivel de grupo cuando el modelo es débil a ese nivel (por ejemplo, pulgones).
- Salida en bruto de logits más top-k con nombres latinos vía `label_names` de `pretrained_cfg`.
- Acompañamiento de archivos de metadatos: `labels.csv`, `species.csv` (orden y familia), `regions.csv`, `report.json` y ficheros de créditos.

## Casos de uso

- Identificación de fauna en aplicaciones de ciencia ciudadana: el modelo clasifica insectos y otros invertebrados a partir de una foto en el móvil sin conexión, usando el `.pte` de 25 MB con ExecuTorch y las tablas de región para reducir falsos positivos fuera de rango.
- Juegos y gamificación de biodiversidad: integración directa en aplicaciones tipo Critterboard que registran hallazgos y premian colecciones de especies, aprovechando etiquetas en latín y agrupaciones taxonómicas.
- Monitorización de plagas y fauna auxiliar en jardines o invernaderos: combinación del clasificador con tablas geográficas para filtrar especies no presentes en la zona y priorizar detectores regionales.
- Clasificación en edge para trampas de cámaras o sensores de campo: el formato int8 dinámico permite ejecutar en dispositivos con recursos limitados y sin conectividad, reduciendo el consumo de ancho de banda en entornos rurales.
- Limpieza y enriquecimiento de conjuntos de datos de biodiversidad: etiquetado automático de imágenes con confianza de top-1 y top-3 (81,6 % y 92,1 % en test sin ubicación) para filtrar y priorizar revisiones humanas en colecciones como iNaturalist o GBIF.
- Educación entomológica en colegios y museos: aplicación de escritorio o móvil que sugiere especie o grupo con nombre latino, orden y familia, con un umbral de confianza del 80 % por encima del cual la precisión observada es muy alta.
- Integración en pipelines de análisis ecológico: API Python de `timm` con salida de logits para combinar con modelos de detección de objetos, segmentación o modelos de series temporales de capturas.

## Benchmarks y rendimiento

| Fotos | Fotos | Primer acierto | En los tres primeros |
|---|---|---|---|
| Test, sin ubicación | 84.198 | 81,6 % | 92,1 % |
| Validación, con continente | 51.658 | 83,3 % | No disponible |
| Validación, con tabla de cuadrícula de la app | 51.658 | 85,7 % | No disponible |

Rendimiento del escaneo completo en la app (varios recortes, mirada cercana ante incertidumbre y tabla de cuadrícula):

| Condición | Fotos | Primer acierto | En los tres primeros |
|---|---|---|---|
| Especies conocidas por el modelo anterior | 5.000 | 90,9 % | 97,3 % |
| Especies nuevas | 4.990 | 89,3 % | 96,7 % |
| Fotos danesas no procedentes de iNaturalist | 1.981 | 93,2 % | 97,3 % |
| Disparo de móvil simulado, insecto grande | 500 | 85,6 % | 93,8 % |
| Disparo de móvil simulado, insecto pequeño | 500 | 59,8 % | 68,0 % |

Los disparos simulados pegan fotos de test sobre fondos de plantas y usan el mismo generador que en entrenamiento, por lo que estas cifras son optimistas. No hay evaluación sobre un conjunto etiquetado de fotos reales de móvil.

Calibración: en el escaneo de la app, una especie con puntuación de 80 % o superior acertó al menos el 99 % de las veces, lo que ocurre en aproximadamente 4 de cada 10 fotos. Los animales sin clase en el modelo obtuvieron esa puntuación en el 2,0 % de los casos (2,9 % tras tocar el insecto), y las plantas sin animal en 2 de 386.

## Requisitos de hardware

- VRAM estimada en inferencia: aproximadamente 0,1 GB para pesos float32 (22 M de parámetros) y alrededor de 25-30 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM para safetensors; no requiere GPU dedicada para el `.pte` en móvil, que se ejecuta en CPU (XNNPACK).
- Cabe en cualquier GPU consumer actual (RTX 30/40, incluso integradas modernas) y en móviles iOS/Android mediante ExecuTorch.
- Opciones de despliegue: `timm` (PyTorch) para servidor, ExecuTorch 1.0.1 con XNNPACK para móvil, y exportación a otros runtimes no indicada en la documentación. No hay referencias a vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible. No se publican mediciones de tiempo por inferencia ni de imágenes por segundo en ninguno de los formatos.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Critterboard Northern Hemisphere 3k | 23 M (ViT-S/16) | 3.463 especies + 14 grupos + No animal | 256×256 | Apache 2.0 con atribución | Hugging Face + `.pte` móvil |
| critterboard-northern-hemisphere (base) | No disponible | 1.949 especies | 256×256 | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas generales de clasificación (ImageNet) | 22-90 M típicos | 1.000 clases genéricas | 224-384 px | Apache 2.0 o MIT | Amplia |

No se han identificado modelos comparable específicos de identificación de invertebrados europeos y norteamericanos de este tamaño en la información disponible; los modelos ImageNet estándar no cubren las 3.463 especies y no cumplen la misma tarea. El único comparador directo documentado es su propio modelo base, que reconoce 1.514 especies menos.

## Limitaciones y advertencias

- Nombra animales que no conoce: la clase "No animal" solo cubre fotos sin animal. Una especie fuera del listado puede recibir el nombre de un pariente; los autores recomiendan tratar las puntuaciones inferiores al 80 % como "no seguro".
- Confusión entre especies parecidas, en especial hormigas de los géneros *Formica*, *Camponotus* y *Lasius*, saltacercas *Pyrgus*, mariposas *Plebejus*, caballitos *Calopteryx* y avispas *Vespula*.
- Grupos débiles: el grupo de pulgones nunca fue la primera respuesta en 20 fotos de test; conviene sumar clases relacionadas si se necesita el grupo.
- Rendimiento pobre en fotos de móvil con insectos pequeños o sin recorte cuadrado: 59,8 % de acierto en primer intento en el escenario simulado con insectos pequeños, frente a 85,6 % con insectos grandes.
- Evaluación de móvil simulada: los datos de "disparo de móvil simulado" provienen de un generador también usado en entrenamiento, por lo que no representan fotos reales; no hay validación en un conjunto etiquetado de fotos reales de teléfono.
- Restricción de licencia: Apache 2.0 con atribución obligatoria según los archivos `NOTICE` y `ATTRIBUTION.md`; hay que conservar los créditos de las fotos de entrenamiento, test y fondos.
- Idiomas: los nombres de clase están en latín y no hay información sobre soporte multilingüe.
- Sin datos de rendimiento en hardware, latencia ni throughput, por lo que la planificación de producción requiere medir directamente.

## Enlaces

- Hugging Face: https://huggingface.co/radomski-dev/critterboard-northern-hemisphere-3k
- Modelo base: https://huggingface.co/radomski-dev/critterboard-northern-hemisphere
- Aplicación: https://critterboard.app
- Repositorio: https://github.com/krzysztofradomski/critterboard
- Region packs: https://github.com/krzysztofradomski/critterboard/tree/main/packs/v2
- `place_table.py`: https://github.com/krzysztofradomski/critterboard/blob/main/training/vision/place_table.py
