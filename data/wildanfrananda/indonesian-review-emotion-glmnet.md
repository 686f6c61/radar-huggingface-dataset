# WildanFrananda/indonesian-review-emotion-glmnet

## Resumen

`indonesian-review-emotion-glmnet` es un clasificador de emociones en resenas de productos de comercio electronico en indonesio, desarrollado por WildanFrananda. A diferencia de los modelos neuronales habituales, no es una red profunda: es una regresion logistica multinomial con regularizacion L2 (via `glmnet`) sobre caracteristicas TF-IDF de n-gramas de palabras (1-2) y de caracteres (3-5). El artefacto publicado pesa solo 649 KB y se sirve como JSON puro, sin ficheros `.rds` de R.

El modelo resuelve un problema muy concreto: clasificar resenas de Tokopedia en cinco emociones (`anger`, `fear`, `happy`, `love`, `sadness`) con un coste de inferencia minimo (del orden de 1 ms por resena y menos de 5 MB de RAM), lo que lo hace adecuado como capa de triaje en CPU dentro de un servicio mayor. Se entrena sobre el dataset PRDECT-ID (Sutoyo et al., 2022), con 5.400 resenas que, tras deduplicacion, quedan en 5.274 unicas.

Es relevante ahora por su enfoque de ingenieria: artefacto JSON sin dependencias de serializacion binaria (evita el CVE-2024-27322 de R), inferencia en R base mas `jsonlite`, y una comparacion honesta contra un companero neuronal IndoBERT que documenta explicitamente donde el modelo lineal se queda corto (recall bajo en `anger` y `fear`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial con regularizacion L2 (`glmnet`) sobre TF-IDF (palabras 1-2 gramos + caracteres 3-5 gramos) |
| Parametros totales | 12.000 terminos de vocabulario + vector IDF + 5 interceptos de clase + pesos lineales (no es un modelo neuronal; no aplica recuento de parametros en sentido estricto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo bag-of-n-grams, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (artefacto JSON de 649 KB, sin cuantizacion) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | JSON (`glmnet_emotion.json`, `format: "glmnet_linear_json"`); sin `.rds` |

## Arquitectura y entrenamiento

El modelo es un clasificador lineal: se extraen caracteristicas TF-IDF de n-gramas de palabras (1-2) y de caracteres (3-5), se aplica una regresion logistica multinomial con penalizacion L2 mediante `glmnet`, y se obtienen probabilidades por clase. El artefacto exportado contiene el vocabulario exacto de 12.000 terminos, un vector IDF suavizado, cinco interceptos de clase y los pesos lineales. No hay capas ocultas ni mecanismos de atencion; por tanto, el modelo no captura composicionalidad ni negacion compleja.

El entrenamiento se realiza en R puro sobre el dataset PRDECT-ID de resenas de Tokopedia. Las 5.400 resenas originales se deduplican por texto normalizado (5.274 unicas) y se dividen de forma estratificada en 3.692 de entrenamiento, 791 de validacion y 791 de test. El codigo de entrenamiento y servicio esta en el repositorio `kinetix-insight-service` (commit fijado `2c6382d58e282043e89dea4c884ba761e7d00056`). No se documenta uso de RLHF, DPO ni ajuste fino adicional. La innovacion tecnica destacable es el formato de artefacto: JSON plano en lugar de `.rds`, lo que elimina la superficie de ataque asociada a la deserializacion de R.

## Capacidades

- Clasificacion de texto en cinco emociones: `anger`, `fear`, `happy`, `love`, `sadness`.
- Mapeo a sentimiento binario: `positive` (`happy`, `love`) y `negative` (`anger`, `fear`, `sadness`).
- Inferencia en CPU con R base mas `jsonlite`, sin dependencias de `torch` ni GPU.
- Latencia aproximada de 1 ms por resena y consumo inferior a 5 MB de RAM.
- Capacidad multilingue: no, solo indonesio.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Modo thinking, vision o audio: no soportado.

## Casos de uso

- Triaje de resenas en colas de atencion: el modelo puntua cada resena entrante y permite priorizar las marcadas como `anger` o `fear` para revision humana, con un coste de CPU despreciable dentro del servicio `kinetix-insight-service`.
- Cuadros de mando agregados de sentimiento por comerciante: al clasificar en cinco emociones y mapear a positivo/negativo, permite construir metricas agregadas de satisfaccion por vendedor o categoria de producto.
- Shadow scoring en produccion: sirve como segunda opinion barata junto al modelo IndoBERT, de modo que se detecten discrepancias entre ambos clasificadores para auditoria.
- Filtrado previo en pipelines de moderacion: descarta o etiqueta resenas claramente positivas (`happy` con F1 0.7889) antes de pasarlas a un modelo mas caro.
- Entornos con restricciones de memoria o sin GPU: al caber en menos de 5 MB de RAM y ejecutarse en R base, es desplegable en contenedores minimos o funciones serverless.
- Prototipado rapido de analitica de opiniones: para equipos que ya trabajan en R, permite incorporar clasificacion emocional sin introducir un stack de Python ni dependencias de serializacion binaria.

## Benchmarks y rendimiento

Evaluacion sobre el test held-out de PRDECT-ID (791 resenas deduplicadas):

| Modelo | Tamano del artefacto | Accuracy en test | Macro F1 en test |
|---|---:|---:|---:|
| TF-IDF + `glmnet` JSON | 649 KB | 63,08 % | 0,5755 |
| IndoBERT puro en R (`torch`) | 475 MB | 71,18 % | 0,6845 |

F1 por emocion en el test held-out:

| Emocion | Mapeo de sentimiento | Soporte | Precision | Recall | F1 |
|---|---|---:|---:|---:|---:|
| `anger` | `negative` | 101 | 0,5738 | 0,3465 | 0,4321 |
| `fear` | `negative` | 134 | 0,4375 | 0,3657 | 0,3984 |
| `happy` | `positive` | 261 | 0,7192 | 0,8736 | 0,7889 |
| `love` | `positive` | 118 | 0,7619 | 0,5424 | 0,6337 |
| `sadness` | `negative` | 177 | 0,5668 | 0,6949 | 0,6244 |

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (inferencia en CPU).
- RAM estimada: menos de 5 MB para el artefacto y el proceso de puntuacion.
- GPU recomendadas: ninguna; no requiere GPU.
- Cabe en GPU consumer: no aplica (no usa GPU).
- Opciones de despliegue: R base con `jsonlite`; el codigo de normalizacion y puntuacion esta en `R/domain/review_text_features.R` del repositorio `kinetix-insight-service`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 1 ms por resena segun la model card; el throughput no se especifica numericamente.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Accuracy en test | Macro F1 en test | Licencia | Requiere GPU |
|---|---|---:|---:|---:|---|---|
| `indonesian-review-emotion-glmnet` | Lineal TF-IDF + `glmnet` | 649 KB | 63,08 % | 0,5755 | CC BY 4.0 | No |
| `indonesian-review-emotion-indobert` (mismo autor) | Transformer IndoBERT en R (`torch`) | 475 MB | 71,18 % | 0,6845 | no disponible en la informacion | Si (torch/GPU segun model card) |

No se dispone de datos de otros clasificadores de emociones en indonesio en la informacion proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Recall bajo en `anger` (0,3465) y `fear` (0,3657): los modelos de bolsa de n-gramas no capturan negacion composicional ni sarcasmo.
- Sesgo de dominio: entrenado solo con resenas de productos de Tokopedia; el rendimiento se degrada fuera de comercio electronico.
- Solo indonesio; no soporta otros idiomas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en resenas ambiguas o ironicas.
- Licencia CC BY 4.0: permite uso comercial con atribucion; es necesario citar PRDECT-ID (Sutoyo et al., 2022) y respetar la atribucion incluida en `LICENSES/ATTRIBUTION.txt`.
- No usar como unico clasificador en decisiones sensibles; la propia model card recomienda el companero IndoBERT cuando se requiere mayor precision en quejas matizadas.
- El artefacto depende de un vocabulario fijo de 12.000 terminos; terminos fuera de vocabulario no aportan senal.

## Enlaces

- Hugging Face: https://huggingface.co/WildanFrananda/indonesian-review-emotion-glmnet
- Companero neuronal IndoBERT: https://huggingface.co/WildanFrananda/indonesian-review-emotion-indobert
- Codigo de entrenamiento y servicio: https://github.com/WildanFrananda/kinetix-insight-service
- Codigo de normalizacion y puntuacion: https://github.com/WildanFrananda/kinetix-insight-service/blob/development/R/domain/review_text_features.R
- Dataset PRDECT-ID: https://data.mendeley.com/datasets/574v66hf2v/1
- Paper PRDECT-ID (Sutoyo et al., 2022, *Data in Brief*): DOI 10.1016/j.dib.2022.108554
