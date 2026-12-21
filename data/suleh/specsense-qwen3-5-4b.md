# suleh/specsense-qwen3.5-4b

## Resumen

SpecSense v3 es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario suleh para la Adaptive Intelligence Challenge (HackCulture x Adaption Labs, diciembre de 2026). Su proposito es interpretar consultas de compradores B2B y de comercio electronico —a menudo breves, ruidosas o en Hinglish— y devolver un objeto JSON estructurado con el producto, su categoria hoja y cada especificacion extraida ordenada por prioridad de compra (`must` > `near` > `prefer`), cada una bajo un nombre canonico.

El modelo resuelve un problema concreto de los motores de busqueda de marketplace: una consulta como `6w red syska led bulb` es puntuada igual por un buscador por palabras clave que otra como `9w green led bulb`, cuando el comprador no esta dispuesto a renunciar al color. SpecSense etiqueta el color como `must`, la potencia como `near` y la marca como `prefer`, permitiendo que el motor de busqueda filtre, amplie o refuerce resultados en consecuencia. Ademas, el scorer publicado asigna a cada parte de la respuesta una confianza derivada de las probabilidades de token del propio modelo.

El adaptador se entrena con Adaption AutoScientist a partir de datos sinteticos generados y etiquetados con Adaption Adaptive Data, y es el resultado de 24 ejecuciones de entrenamiento documentadas publicamente (v1 = run C, v2 = run N, v3 = run W). El repositorio ocupa 4,1 GB y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) e hindi (hi), incluyendo Hinglish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

SpecSense v3 no es un modelo entrenado desde cero, sino un adaptador LoRA acoplado a Qwen/Qwen3.5-4B mediante la libreria PEFT. La tarea es de extraccion de atributos y comprension de consultas con salida JSON estructurada: el modelo recibe una consulta de comprador y devuelve producto, categoria hoja y especificaciones con nombre canonico y nivel de prioridad (`must`, `near`, `prefer`).

El entrenamiento se realizo con Adaption AutoScientist en 24 ejecuciones (20 sobre el modelo de 4B, 2 sobre 2B y 2 sobre 9B), cada una cambiando un unico factor respecto a su ejecucion padre (datos, formato de salida, epocas, tasa de aprendizaje o tamano de modelo) y evaluada con el mismo codigo sobre los mismos conjuntos de test retenidos. Los datos de entrenamiento se generaron y etiquetaron con Adaption Adaptive Data (Invent a Dataset + Blueprint). Entre los hallazgos documentados: los datos amplios entre 35 industrias fueron la palanca mas importante (+14 en el test amplio), y el formato compacto con un nombre por especificacion y sinonimos de un registro redujo un 40% los tokens de salida y mejoro +1,5 puntos. Los runs iniciales solo con datos sinteticos (run A) aprendian el formato pero inventaban valores en consultas reales (18% no fundamentados).

## Capacidades

- Extraccion de especificaciones de producto a partir de consultas de comprador, con salida JSON estructurada.
- Comprension de consultas ruidosas, abreviadas o estilo WhatsApp, incluyendo Hinglish y texto en hindi.
- Clasificacion de especificaciones por prioridad de compra en tres niveles: `must`, `near` y `prefer`.
- Normalizacion de nombres de especificacion a un nombre canonico unico mediante registro de sinonimos.
- Asignacion de confianza por parte de la respuesta a partir de las probabilidades de token del modelo (scorer publicado).
- Generacion de texto conversacional (pipeline `text-generation`).
- No se documentan capacidades de tool calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Busqueda en marketplace con filtrado por prioridad: el motor recibe el JSON con niveles `must`/`near`/`prefer` y puede filtrar estrictamente por los `must`, ampliar por los `near` y reforzar por los `prefer`, evitando que una consulta como `6w red syska led bulb` devuelva un bulbo verde de 6 W.
- Atencion al cliente en comercio electronico: interpretar mensajes de compradores en lenguaje natural o Hinglish y convertirlos en atributos estructurados para consultar el catalogo o recomendar alternativas.
- Enriquecimiento de catalogo B2B: extraer especificaciones canonicas de titulos y consultas para normalizar fichas de producto entre industrias (el entrenamiento cubre 35 industrias).
- Sistemas de recomendacion con explicabilidad: usar las probabilidades de confianza del scorer para decidir cuando pedir aclaracion al usuario o cuando aplicar una regla de negocio automatica.
- Analitica de demanda: agregar las especificaciones `must` mas frecuentes por categoria para detectar que atributos son innegociables en cada segmento.
- Integracion en pipelines de busqueda existentes: el adaptador es un LoRA sobre Qwen3.5-4B, por lo que puede servirse con el stack habitual de transformers/PEFT y combinarse con un motor de busqueda que consuma el JSON de salida.

## Benchmarks y rendimiento

Los resultados publicados corresponden a la metrica Value F1 (porcentaje de valores de especificacion encontrados, con conciencia de unidades) sobre distintos conjuntos de test. La tabla siguiente recoge los runs documentados en la model card:

| Run | Base | Filas | Epocas | Cambio | All 1,378 | Universe | Universe 2 | Amazon | All 2,204 |
|---|---|---|---|---|---|---|---|---|---|
| A | 4B | 3.900 | 4 | Solo 3,9k filas sinteticas (26 tipos de producto) | 70,9 | – | – | – | – |
| B | 4B | 4.893 | 4 | + 993 consultas reales de motores etiquetadas con Adaptive Data | 70,6 | – | – | – | – |
| C (v1) | 4B | 4.893 | 4 | Datos de B con lr 1e-4 | 78,5 | 68,0 | 66,5 | 57,6 | 73,1 |
| D | 4B | 6.896 | 4 | + 3,4k consultas inventadas en 35 industrias | 83,9 | – | – | – | – |
| E | 4B | 8.883 | 4 | D + 2k titulos de producto de un marketplace | 83,6 | – | – | – | – |
| G | 4B | 6.896 | 4 | Datos de D en formato compacto (un nombre por spec) | 85,9 | – | – | – | – |

Los runs N (v2) y W (v3) no aparecen con sus cifras completas en la informacion disponible. La model card indica que v3 se elige sobre el conjunto All 2,204 (siete tests core) y que Universe 2 se reporta por separado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 4,1 GB; el modelo base Qwen3.5-4B en precision completa (bf16) requiere aproximadamente 8-9 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2,5-3 GB, mas el pequeno adaptador LoRA.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona ejecucion en GPU gratuita mediante notebooks de Colab o Kaggle.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por tamano del modelo base (4B), es previsible que quepa en GPU de consumo de gama alta, pero no se documenta.
- Opciones de despliegue: la libreria declarada es PEFT, por lo que el despliegue natural es transformers + PEFT. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a modelos alternativos de extraccion de atributos o comprension de consultas en la informacion proporcionada. Dentro del propio proyecto, la comparativa disponible es entre los runs del mismo adaptador sobre Qwen3.5-4B, 2B y 9B (ver seccion de benchmarks), pero los resultados de los runs sobre 2B y 9B no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- Los runs iniciales solo con datos sinteticos (run A) mostraban un 18% de valores no fundamentados en consultas reales; el riesgo de alucinacion de especificaciones existe si el modelo se usa fuera de la distribucion de entrenamiento.
- El modelo esta especializado en consultas de comprador de comercio electronico y B2B; no es un modelo de proposito general.
- Idiomas soportados limitados a ingles e hindi (incluido Hinglish); no se documenta soporte para castellano ni otros idiomas.
- El rendimiento en industrias no cubiertas por los datos de entrenamiento (35 industrias) puede degradarse; la model card reporta 71 en consultas de otras industrias para el run C frente a 78,5 en su dominio.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con consultas muy largas.
- El adaptador requiere cargar el modelo base Qwen/Qwen3.5-4B; la licencia Apache 2.0 del adaptador no exime de verificar la licencia del modelo base para uso comercial.
- La confianza devuelta por el scorer deriva de probabilidades de token y no debe interpretarse como una probabilidad calibrada de acierto sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suleh/specsense-qwen3.5-4b
- Dataset: https://huggingface.co/datasets/suleh/specsense-buyer-queries
- Space explorador: https://huggingface.co/spaces/suleh/specsense-explorer
- Notebook de prueba: https://colab.research.google.com/github/paras-lehana/specsense/blob/main/notebooks/try_specsense.ipynb
- Repositorio de codigo: https://github.com/paras-lehana/specsense
- Pagina de todos los runs: https://github.com/paras-lehana/specsense/blob/main/results/runs/README.md
- Modelo en Kaggle: https://www.kaggle.com/models/paraslehana/specsense
