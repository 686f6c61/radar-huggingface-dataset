# WildanFrananda/kinetix-category-suggest-lgb

## Resumen

Kinetix Product Category Suggestion (`WildanFrananda/kinetix-category-suggest-lgb`) es un clasificador de texto multiclase de 12 categorias construido con LightGBM para sugerir la categoria canonica de un producto de comercio electronico a partir de su titulo, descripcion, pistas de cantidad y dimensiones opcionales. Lo desarrolla WildanFrananda como componente del servicio `kinetix-insight-service`, y esta pensado para asistir al comerciante en formularios de alta de producto, nunca para asignar categorias de forma silenciosa.

El modelo no es una red neuronal ni un transformer: es un booster LightGBM nativo entrenado en R puro sobre el catalogo Amazon Berkeley Objects (ABO). El artefacto pesa 3,0 MB y combina 12 caracteristicas densas con 8.192 cubos de texto hasheados mediante FNV-1a. Su relevancia practica esta en que ofrece una linea base muy ligera y desplegable en entornos R sin dependencias de serializacion `.rds`, con una precision top-1 del 91,08% en el conjunto de test retenido.

La taxonomia cubre 12 clases: `apparel`, `footwear`, `accessories`, `electronics`, `home-furniture`, `kitchen-dining`, `grocery-beverages`, `beauty-personal-care`, `bags-luggage`, `sports-outdoors`, `books-stationery` y `toys-baby`. El modelo esta pensado para ingles e indonesio, aunque el entrenamiento es predominantemente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LightGBM (gradient boosting sobre arboles de decision), objetivo `multiclass`, `num_class = 12` |
| Parametros totales | no disponible (modelo de arboles; no aplica el concepto de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; usa 8.192 cubos de texto hasheados) |
| Tipos de cuantizacion | no disponible (no aplica a LightGBM) |
| Idiomas soportados | en, id |
| Licencia | CC BY 4.0 |
| Formato de pesos | `category_lgb.txt` (booster nativo de LightGBM, 3,0 MB) + `manifest.json` + `eval_report.json`; sin `.rds` |

## Arquitectura y entrenamiento

El modelo es un clasificador LightGBM multiclase con 12 clases. La entrada se construye a partir de 12 caracteristicas densas y 8.192 cubos de texto hasheados con FNV-1a, generados por codigo R compartido en `R/domain/product_text_features.R`. El artefacto se distribuye como booster nativo de LightGBM (`category_lgb.txt`) para evitar riesgos de deserializacion de R asociados a `.rds` (menciona `CVE-2024-27322`). El `manifest.json` documenta las 12 caracteristicas densas, el numero de cubos, la tabla clase-ID a slug/nombre, la version de R (4.6.1) y la marca temporal UTC de entrenamiento (2026-12-08T04:04:41Z).

El entrenamiento se realizo en R puro sobre 122.139 listados ABO mapeados, con 7.909 para validacion y 3.666 para test retenido. Se aplico una division estricta por grupos de marca y prefijo de titulo para evitar fuga de SKU casi duplicados entre particiones. No se documenta uso de RLHF, DPO ni tecnicas de alineacion, algo coherente con un modelo de arboles supervisado clasico.

## Capacidades

- Clasificacion de texto multiclase en 12 categorias canonicas de comercio electronico.
- Sugerencia top-k (el autor destaca top-3) de categoria a partir de titulo, descripcion, pistas de cantidad y dimensiones opcionales.
- Manejo de caracteristicas numericas densas (dimensiones en milimetros) junto con texto hasheado.
- Soporte de dos idiomas declarados: ingles e indonesio, con dominio practico del ingles.
- Integracion en pipelines R puros mediante `lightgbm::lgb.load` y la funcion `build_product_sparse_matrix`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Asistencia en el alta de productos: el modelo sugiere las tres categorias mas probables en el formulario de creacion de producto y el comerciante confirma o corrige, manteniendo siempre el humano en el bucle.
- Normalizacion de catalogos heredados: clasificar titulos y descripciones existentes para mapearlos a la taxonomia canonica de 12 clases antes de migrar a una nueva plataforma.
- Enrutamiento previo a revision manual: usar la sugerencia top-3 para dirigir cada producto a la cola de revision del equipo correspondiente, reduciendo el tiempo de triaje.
- Clasificacion por lotes en entornos R: al ser un booster de 3,0 MB cargable con `lightgbm::lgb.load`, se puede ejecutar en el mismo proceso R del servicio sin servidor de inferencia dedicado.
- Filtrado y busqueda facetada: asignar categoria sugerida a productos sin categoria para habilitar facetas de navegacion y filtros en el storefront.
- Deteccion de discrepancias: comparar la categoria declarada por el comerciante con la sugerida por el modelo para marcar posibles errores de catalogacion.
- Linea base de evaluacion: servir como referencia ligera frente a la que comparar futuros modelos (v2 afinado con datos reales de comerciantes indonesios).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el test retenido de ABO (3.666 listados):

| Modelo | Muestras test | Top-1 accuracy | Top-3 accuracy | Macro F1 |
|---|---:|---:|---:|---:|
| Baseline de reglas por palabras clave | 3.666 | 48,25% | 76,98% | 0,4154 |
| LightGBM multiclase | 3.666 | 91,08% | 95,23% | 0,5175 |

F1 por clase en el test retenido (3.666 listados):

| Categoria | Soporte | F1 baseline | F1 LightGBM |
|---|---:|---:|---:|
| `footwear` | 1.731 | 0,6805 | 0,9914 |
| `accessories` | 582 | 0,7670 | 0,9826 |
| `home-furniture` | 621 | 0,5532 | 0,8904 |
| `grocery-beverages` | 316 | 0,3709 | 0,8390 |
| `beauty-personal-care` | 199 | 0,3175 | 0,7034 |
| `bags-luggage` | 43 | 0,6747 | 0,5079 |
| `electronics` | 14 | 0,2353 | 0,3750 |
| `kitchen-dining` | 7 | 0,0667 | 0,3333 |
| `books-stationery` | 9 | 0,1053 | 0,2000 |
| `sports-outdoors` | 15 | 0,6667 | 0,1818 |
| `toys-baby` | 35 | 0,4583 | 0,1176 |
| `apparel` | 94 | 0,0891 | 0,0870 |

## Requisitos de hardware

- Inferencia en CPU: el booster de 3,0 MB se ejecuta en CPU sin GPU; no requiere VRAM.
- VRAM estimada: no aplica (modelo de arboles LightGBM).
- GPU recomendadas: no aplica; no se documenta soporte GPU para este artefacto.
- Cabe en cualquier equipo consumer: el unico requisito es un entorno R con el paquete `lightgbm`.
- Opciones de despliegue: R puro con `lightgbm::lgb.load` y `stats::predict`; integrable en el servicio `kinetix-insight-service`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kinetix category-suggest-lgb | LightGBM multiclase | no aplica (3,0 MB) | no aplica | CC BY 4.0 | Hugging Face |
| Baseline de reglas por palabras clave (mismo autor) | Reglas | no aplica | no aplica | no disponible | Referencia en la model card |
| Clasificadores transformer zero-shot (p. ej. BART-MNLI) | Transformer | cientos de millones | cientos de tokens | varía | Hugging Face |

No se dispone de comparaciones publicadas con otros modelos de clasificacion de categorias de comercio electronico en la informacion proporcionada. El unico punto de comparacion documentado es el baseline de reglas por palabras clave del mismo autor, superado en top-1 (91,08% frente a 48,25%) y top-3 (95,23% frente a 76,98%).

## Limitaciones y advertencias

- Fuerte desbalance de clases en ABO: el modelo rinde muy bien en `footwear`, `accessories`, `home-furniture`, `grocery-beverages` y `beauty-personal-care`, pero tiene recall bajo en `electronics`, `kitchen-dining`, `books-stationery`, `sports-outdoors`, `toys-baby` y `apparel` no de marca blanca.
- El macro F1 global es 0,5175 pese al 91,08% de top-1, lo que refleja el mal rendimiento en clases minoritarias.
- Texto de entrenamiento predominantemente en ingles: titulos en indonesio sin marcas o tokens internacionales pueden clasificarse erroneamente en las clases dominantes de ABO hasta una v2 afinada con catalogos reales de comerciantes indonesios.
- El autor advierte explicitamente de no asignar categorias de forma automatica y silenciosa: debe mantenerse confirmacion humana.
- Algunas clases tienen soporte de test muy bajo (7 a 15 muestras en `kitchen-dining`, `books-stationery`, `electronics` y `sports-outdoors`), por lo que sus metricas tienen alta varianza.
- Licencia CC BY 4.0: permite uso comercial con atribucion; el modelo deriva de ABO (tambien CC BY 4.0, copyright Amazon), cuya atribucion debe conservarse.
- No es un modelo generativo: no produce texto, no razona y no soporta instrucciones en lenguaje natural; solo devuelve probabilidades sobre 12 clases.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WildanFrananda/kinetix-category-suggest-lgb
- Codigo de entrenamiento y servicio: https://github.com/WildanFrananda/kinetix-insight-service
- Codigo de taxonomia: https://github.com/WildanFrananda/kinetix-insight-service/blob/development/R/domain/kinetix_categories.R
- Codigo de caracteristicas de texto: https://github.com/WildanFrananda/kinetix-insight-service/blob/development/R/domain/product_text_features.R
- Dataset Amazon Berkeley Objects (ABO): https://amazon-berkeley-objects.s3.amazonaws.com/index.html
