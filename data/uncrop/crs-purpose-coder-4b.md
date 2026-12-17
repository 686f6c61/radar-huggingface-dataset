# uncrop/crs-purpose-coder-4b

## Resumen

CRS Purpose Coder 4B es un adaptador LoRA publicado por el usuario uncrop sobre el modelo base Qwen/Qwen3.5-4B. Su tarea es sugerir codigos de proposito de cinco digitos del sistema CRS (Creditor Reporting System) del CAD de la OCDE, que los analistas de ayuda al desarrollo utilizan para clasificar proyectos de cooperacion internacional. El adaptador resuelve un problema de clasificacion muy especifico: dado un texto de descripcion de proyecto, proponer el codigo sectorial y de proposito correctos, algo que un clasificador basado en palabras clave no resuelve con suficiente precision.

El modelo se presenta como un adaptador PEFT (LoRA) de aproximadamente 0,2 GB, entrenado sobre los datasets uncrop/crs-purpose-coder-data y alex-miller/oecd-dac-crs. Segun la model card, alcanza un 60,2 % de acierto sectorial (primeros tres digitos) y un 41,9 % de acierto exacto de proposito (cinco digitos) sobre un conjunto de test sellado de 2.400 proyectos procedentes de 20 donantes no vistos durante el desarrollo. Es relevante porque demuestra que un ajuste fino ligero sobre un modelo de 4B puede superar a un clasificador de palabras clave en una tarea de dominio muy tecnico y con vocabulario especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-4B, transformer decoder-only |
| Parametros totales | No disponible (adaptador de ~0,2 GB; el modelo base Qwen3.5-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles, frances, espanol |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre Qwen/Qwen3.5-4B, un modelo transformer decoder-only de 4.000 millones de parametros. El adaptador se distribuye en formato PEFT con pesos safetensors y ocupa aproximadamente 0,2 GB, lo que indica que solo se almacenan las matrices de bajo rango anadidas al modelo base. La model card no detalla el rango del LoRA, la tasa de aprendizaje ni el numero de pasos de entrenamiento.

El entrenamiento se realizo sobre los datasets uncrop/crs-purpose-coder-data y alex-miller/oecd-dac-crs, orientados a la clasificacion de proyectos de ayuda al desarrollo segun los codigos CRS de la OCDE. La evaluacion se hizo con un protocolo de test sellado: 2.400 proyectos de 20 donantes no vistos, 120 proyectos por donante, con la huella de texto verificada contra el registro de puntuacion para garantizar que ningun proyecto de test influyo en la seleccion del modelo. La model card menciona tambien un ajuste de prompt con lista completa de codigos oficiales y ejemplos resueltos para comparar contra el modelo base sin entrenar.

## Capacidades

- Clasificacion de texto especializada en codigos CRS de la OCDE (sector de tres digitos y proposito de cinco digitos).
- Generacion de texto conversacional en ingles, frances y espanol.
- Sugerencia de codigos de proposito a partir de descripciones de proyectos de ayuda al desarrollo.
- Capacidad de funcionar como componente en un flujo de analisis donde el analista compara la sugerencia con el proposito reportado.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio en la informacion disponible.
- No se documenta modo de pensamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Clasificacion automatica de proyectos de cooperacion: el adaptador recibe la descripcion de un proyecto (ventana de unos 700 caracteres segun la model card) y devuelve un codigo CRS de cinco digitos, lo que permite preclasificar carteras de proyectos antes de la revision humana.
- Control de calidad de informes de donantes: un analista compara el codigo sugerido por el adaptador con el proposito reportado por el donante; las discrepancias senalan proyectos que requieren revision contra las definiciones oficiales de la OCDE.
- Sistema de recomendacion de dos candidatos: la model card documenta una regla donde se combina la primera opcion de un clasificador de palabras clave con el codigo del adaptador; esta combinacion acierta el codigo exacto el 56,0 % de las veces frente al 50,7 % de las dos primeras opciones del clasificador, lo que la hace util como herramienta de shortlist para analistas.
- Analisis de carteras por sector: al clasificar grandes volumenes de proyectos, el adaptador permite agregar actividades por sector (primeros tres digitos) con un 60,2 % de acierto, suficiente para estudios exploratorios que luego se refinan manualmente.
- Procesamiento multilingue de descripciones: al soportar ingles, frances y espanol, puede aplicarse a proyectos de donantes que reportan en cualquiera de esos idiomas sin traduccion previa.
- Integracion en pipelines de datos de ayuda al desarrollo: el adaptador puede cargarse con PEFT sobre Qwen3.5-4B y ejecutarse en lote sobre ficheros de proyectos para generar codigos candidatos que alimenten bases de datos de seguimiento.
- Evaluacion comparativa de sistemas de clasificacion: la model card y el notebook de Kaggle permiten reproducir la comparacion entre el adaptador y un clasificador de palabras clave, util para equipos que quieran validar su propio enfoque.

## Benchmarks y rendimiento

Los datos de la model card corresponden a un test sellado de 2.400 proyectos de 20 donantes no vistos (120 proyectos por donante). La comparacion es contra un clasificador de palabras clave.

| Medida | Clasificador de palabras | CRS Purpose Coder | Coincidencias adicionales |
|---|---:|---:|---:|
| Sector (primeros tres digitos) | 52,9 % (1.270) | 60,2 % (1.445) | 175 |
| Proposito (cinco digitos) | 36,0 % (865) | 41,9 % (1.005) | 140 |

La ganancia exacta de proposito es de +5,83 puntos porcentuales, con intervalo de confianza del 95 % emparejado de +3,88 a +7,79 al remuestrear proyectos, y de +3,08 a +8,63 al remuestrear donantes completos (4.000 remuestreos, semilla 0). Ambos metodos coinciden en 637 codigos; el adaptador acierta solo en 368, el clasificador solo en 228 y ambos fallan en 1.167.

Resultados de la regla de dos sugerencias:

| Codigo correcto entre las dos sugerencias | Donantes de validacion (3.750) | Donantes de test sellado (2.400) |
|---|---:|---:|
| Clasificador, dos primeras opciones | 50,7 % | 50,7 % |
| Clasificador primera opcion + adaptador | 56,9 % | 56,0 % (1.343 proyectos) |
| Ganancia, IC 95 % (proyectos) | +6,2 [+5,1, +7,2] | +5,2 [+3,8, +6,6] |
| Ganancia, IC 95 % (donantes completos) | [+3,9, +9,1] | [+3,6, +6,9] |
| Donantes con ventaja | 18 de 20 (1 empate) | 19 de 20 |

Comparacion frente al modelo base sin entrenar con prompt completo (lista de 235 codigos oficiales, ocho ejemplos resueltos, ventana de 700 caracteres, decodificacion greedy): el Qwen3.5-4B sin ajustar alcanzo 35,8 % de acierto exacto en 400 proyectos sellados, frente al 44,8 % del adaptador en los mismos proyectos (+9,0 puntos, IC 95 % +3,8 a +14,3), con un prompt unas 25 veces mas corto (hasta ~200 tokens frente a ~4.900 del prompt completo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, un modelo base de 4B en precision completa requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. La model card menciona ejecucion en Kaggle, lo que sugiere que el flujo completo cabe en GPU de consumo o en el entorno gratuito de Kaggle.
- Cabe en GPU de consumo: no confirmado explicitamente; el adaptador ocupa ~0,2 GB y el modelo base es de 4B, por lo que es plausible en GPUs de consumo con cuantizacion, pero no hay dato en la informacion disponible.
- Opciones de despliegue: PEFT sobre Qwen3.5-4B; la model card enlaza un notebook de Kaggle y un Space de Hugging Face. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRS Purpose Coder 4B (este) | 4B (base) + adaptador LoRA | No disponible | 60,2 % sector; 41,9 % proposito exacto | Apache 2.0 | Hugging Face, Kaggle, Space |
| Clasificador de palabras clave (referencia de la model card) | No aplica | No aplica | 52,9 % sector; 36,0 % proposito exacto | No disponible | No disponible |
| Qwen3.5-4B sin ajustar con prompt completo | 4B | No disponible | 35,8 % proposito exacto en 400 proyectos sellados | Apache 2.0 (base) | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables especificos para codigos CRS en la informacion proporcionada.

## Limitaciones y advertencias

- El acierto exacto de proposito es del 41,9 %, por lo que mas de la mitad de las sugerencias no coinciden con el codigo reportado; el modelo no debe usarse como clasificador automatico sin revision humana.
- La model card advierte de que una discrepancia entre el codigo sugerido y el proposito reportado no establece un error de reporte; puede reflejar ambiguedad en la descripcion o en la propia codificacion.
- Los proyectos de un mismo donante suelen compartir idioma, lo que introduce correlacion en las metricas; la model card reporta intervalos de confianza tanto por proyecto como por donante completo para reflejarlo.
- La regla de dos sugerencias se anadio despues de seleccionar el modelo y se presenta como analisis secundario, no como resultado principal pre-registrado.
- El modelo solo cubre ingles, frances y espanol; proyectos en otros idiomas no estan soportados segun la informacion disponible.
- La ventana de proyecto evaluada es de unos 700 caracteres; no hay datos sobre el comportamiento con descripciones mas largas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uncrop/crs-purpose-coder-4b
- Space de revision de proyectos: https://huggingface.co/spaces/uncrop/crs-purpose-coder
- Dataset de datos y predicciones: https://huggingface.co/datasets/uncrop/crs-purpose-coder-data
- Notebook de reproduccion en Kaggle: https://www.kaggle.com/code/automationbyrajeev/crs-purpose-coder-repro
- Modelo en Kaggle: https://www.kaggle.com/models/automationbyrajeev/crs-purpose-coder
- Lista oficial de codigos CRS de la OCDE: https://development-finance-codelists.oecd.org/CodesList.aspx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
