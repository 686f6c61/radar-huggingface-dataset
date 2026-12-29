# Neptunevg/medgemma-2-e4b-bone-marrow-lora

## Resumen

MedGemma 2 E4B bone marrow LoRA es un adaptador LoRA publicado por el usuario Neptunevg sobre el modelo base google/medgemma-2-E4B-it. Su única finalidad es clasificar el tipo celular presente en una imagen de microscopio de una célula individual de médula ósea, eligiendo entre 21 categorías (desde neutrófilos segmentados hasta eosinófilos anómalos) y respondiendo con el formato de opción múltiple con el que fue entrenado (`A: abnormal eosinophil` hasta `U: promyelocyte`).

El adaptador tiene 39 millones de parámetros entrenables sobre los aproximadamente 8.000 millones del modelo base, ocupa 158 MB en el repositorio y se distribuye como pesos PEFT en safetensors. Según la model card, con el adaptador el modelo acierta el 81,0 % en una muestra de 1.000 imágenes del split de test del dataset ekim15/bone_marrow_cell_dataset, frente al 14,5 % del modelo base sin adaptador; en el test completo (17.135 imágenes) alcanza un 80,8 % de exactitud.

Es relevante como ejemplo de especialización médica de bajo coste sobre un modelo multimodal de Google, pero el propio autor lo califica como experimento no validado clínicamente y con sesgos documentados (clases raras sin recall, fuga de pacientes entre train y test y caída al 68,0 % en imágenes de otro hospital).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal (visión + lenguaje) google/medgemma-2-E4B-it |
| Parametros totales | 39 millones entrenables en el adaptador; modelo base de aproximadamente 8.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el adaptador se carga junto a los pesos base en 16 bits sin fusionar |
| Idiomas soportados | Inglés (en) |
| Licencia | health-ai-developer-foundations (HAI-DEF Terms of Use, sección 3.2 de restricciones) |
| Formato de pesos | Safetensors (PEFT), repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/medgemma-2-E4B-it, un modelo multimodal de visión y lenguaje de Google, mediante LoRA con rango 16, alpha 16 y dropout 0,05 en todas las capas lineales del modelo de lenguaje y del codificador de visión. El modelo base permanece congelado en precisión de 16 bits y el adaptador no se fusiona en los pesos; la inferencia requiere cargar ambos.

Los datos de entrenamiento proceden del split de train de ekim15/bone_marrow_cell_dataset, con un máximo de 2.000 imágenes por clase (submuestreo que penaliza las clases mayoritarias y deja las minoritarias con muy pocos ejemplos), sumando 29.042 imágenes de 250 x 250 píxeles. El autor documenta un único entrenamiento con una única semilla, sin datos sobre RLHF, DPO ni número total de tokens procesados. El prompt de entrenamiento incluye la imagen, la pregunta "What is the most likely cell type shown in the bone marrow smear image?" y las 21 opciones etiquetadas de A a U.

## Capacidades

- Clasificación de imágenes de microscopio de células individuales de médula ósea en 21 tipos celulares, con salida en formato de opción múltiple (`letra: nombre de clase`).
- Generación de texto multimodal condicionada a la imagen, heredada del modelo base MedGemma 2 E4B.
- Razonamiento visual sobre imágenes médicas de microscopía óptica en el dominio específico del adaptador.
- Soporte de tool calling y function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales: modo de pensamiento, visión o audio adicionales al pipeline image-text-to-text: no disponible en la información.

## Casos de uso

- Preclasificación de extendidos de médula ósea en laboratorios de hematología: el modelo propone una de 21 categorías para cada recorte celular, lo que permite priorizar la revisión manual del citólogo en lugar de clasificarla desde cero; es adecuado porque reduce a un clic la etiqueta inicial sobre un flujo de 17.135 imágenes de test.
- Detección de blastos y promielocitos como triaje de alerta: con recall de 0,70 para blastos y 0,75 para promielocitos en el test, el modelo puede marcar recortes candidatos para revisión urgente, siempre con confirmación humana por su naturaleza experimental.
- Herramienta docente y de formación: permite mostrar a estudiantes la lógica de clasificación de estadios de maduración leucocitaria, indicando también por qué ciertas clases contiguas se confunden.
- Generación de datos etiquetados asistida: el adaptador puede usarse para preetiquetar nuevos recortes de microscopía y acelerar el etiquetado humano en un repositorio propio, con doble revisión obligatoria.
- Investigación comparativa sobre adaptación por LoRA de modelos médicos multimodales: el repositorio y su código de evaluación sirven de plantilla reproducible (evaluate.py, un único seed, resultados por clase).
- Evaluación de cambio de dominio entre hospitales: con una caída al 68,0 % en el dataset PBC de otro hospital, el adaptador también es útil como caso de estudio metodológico sobre el impacto de la variabilidad de tinción y preparación en modelos de patología digital.
- Control de calidad de pipelines de secuenciación/archivo en un servicio de anatomía patológica: usar la clase "Artefact" (recall 0,83, precisión 0,89) como filtro previo para descartar imágenes no válidas antes de pasar a clasificadores posteriores.

## Benchmarks y rendimiento

| Test | Imagenes | Modelo base sin adaptador | Con este adaptador |
|---|---:|---:|---:|
| Muestra del test del mismo dataset | 1.000 | 14,5 % de exactitud | 81,0 % de exactitud |
| Test completo del mismo dataset | 17.135 | No ejecutado | 80,8 % de exactitud |
| Otro hospital (PBC, frotis de sangre) | 2.000 | 6,9 % de exactitud | 68,0 % de exactitud |

En el test completo: F1 ponderado 0,816 y F1 macro sobre las 21 clases 0,541.

Recall y precisión por clase en el test completo (las clases con 2.000 imágenes de entrenamiento son las mayoritarias; las clases raras tienen menos):

| Clase | Imagenes de entrenamiento | Imagenes de test | Recall | Precision |
|---|---:|---:|---:|---:|
| Segmented neutrophil | 2.000 | 2.942 | 0,84 | 0,93 |
| Erythroblast | 2.000 | 2.739 | 0,90 | 0,95 |
| Lymphocyte | 2.000 | 2.624 | 0,80 | 0,91 |
| Artefact | 2.000 | 1.963 | 0,83 | 0,89 |
| Promyelocyte | 2.000 | 1.199 | 0,75 | 0,82 |
| Blast | 2.000 | 1.197 | 0,70 | 0,76 |
| Band neutrophil | 2.000 | 997 | 0,73 | 0,64 |
| Plasma cell | 2.000 | 763 | 0,85 | 0,82 |
| Myelocyte | 2.000 | 656 | 0,69 | 0,62 |
| Eosinophil | 2.000 | 588 | 0,98 | 0,95 |
| Monocyte | 2.000 | 404 | 0,78 | 0,56 |
| Not identifiable | 2.000 | 354 | 0,57 | 0,35 |
| Metamyelocyte | 2.000 | 305 | 0,71 | 0,42 |
| Proerythroblast | 2.000 | 274 | 0,90 | 0,55 |
| Basophil | 352 | 44 | 0,43 | 0,25 |
| Hairy cell | 327 | 41 | 0,46 | 0,28 |
| Other cell | 235 | 29 | 0,28 | 0,22 |
| Immature lymphocyte | 52 | 6 | 0,00 | 0,00 |
| Faggot cell | 37 | 5 | 0,00 | 0,00 |
| Smudge cell | 33 | 4 | 0,00 | 0,00 |
| Abnormal eosinophil | 6 | 1 | 0,00 | 0,00 |

No se han publicado resultados de otros benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 20 GB para cargar el adaptador junto a los pesos base de 16 bits (dato del autor para evaluate.py sobre 1.000 imágenes).
- GPU recomendadas: no especificadas; por memoria encajan GPU de 24 GB como RTX 4090, L40S o A10G/RTX 3090, y las A100/H100 de 40/80 GB con holgura.
- ¿Cabe en GPU de consumo?: sí, en tarjetas de 24 GB (RTX 4090) en precisión 16 bits; en tarjetas de 12-16 GB requeriría cuantizar el modelo base, extremo no documentado por el autor.
- Opciones de despliegue: transformers + peft (flujo recomendado por el autor, con evaluate.py y carga del adaptador sin fusionar). No hay documentación de soporte para vLLM, llama.cpp, Ollama o TGI, y la cuantización a 4/8 bits no está documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B + LoRA bone marrow (este) | 39 M adaptador sobre ~8 B | No disponible | 80,8 % exactitud en test (17.135 imágenes) | HAI-DEF | Hugging Face (adaptador) + MedGemma gateado |
| google/medgemma-2-E4B-it (sin adaptador) | ~8 B | No disponible | 14,5 % en 1.000 imágenes del mismo test; 6,9 % en PBC | HAI-DEF | Hugging Face, acceso gateado |
| Clasificadores CNN específicos de frotis/médula ósea | No disponible | No aplicable | No disponible en la información | Variable | Variable |

No se dispone de cifras de benchmarks publicadas para alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: no está validado para uso clínico y no debe emplearse para diagnosticar ni tratar a ninguna persona.
- Fuga de datos: el test proviene de los mismos pacientes que el entrenamiento (split aleatorio del dataset sin identificadores de paciente), por lo que el 80,8 % sobreestima el rendimiento en pacientes nuevos.
- Clases raras sin recall: con 235-352 imágenes de entrenamiento el recall queda en 0,28-0,46; las cuatro clases con 52 imágenes o menos no acertaron ninguna de sus 16 imágenes de test (recall 0,00).
- Caída en cambio de dominio: en el dataset PBC de otro hospital la exactitud baja al 68,0 % y el recall de linfocitos a 0,16; neutrófilos en banda se confunden con segmentados y promielocitos con mielocitos.
- Sesgo hacia clases mayoritarias: precisión baja (0,35-0,56) en "not identifiable", metamyelocyte, proerythroblast y monocyte, que se predichas más de lo que ocurren.
- Ambiguedad intrínseca: las 21 categorías son estadios contiguos de maduración celular y los expertos discrepan sobre los límites entre clases.
- Licencia restrictiva: HAI-DEF Terms of Use, incluida la prohibición de usos del HAI-DEF Prohibited Use Policy, de cualquier uso que podría hacer que una autoridad sanitaria considere a Google fabricante de un dispositivo médico y de usos que infrinjan leyes aplicables.
- Dependencia de acceso gateado: MedGemma exige aceptar los términos de uso en Hugging Face antes de descargarse.
- Formato estricto del prompt: el adaptador solo clasifica correctamente con la pregunta de entrenamiento y las 21 opciones de "A: abnormal eosinophil" a "U: promyelocyte"; el modelo no está entrenado para responder otra cosa.
- Reproducibilidad limitada: un único entrenamiento, una única semilla; el autor no informa de varianza entre semillas.

## Enlaces

- [Hugging Face: Neptunevg/medgemma-2-e4b-bone-marrow-lora](https://huggingface.co/Neptunevg/medgemma-2-e4b-bone-marrow-lora)
- [Modelo base google/medgemma-2-E4B-it](https://huggingface.co/google/medgemma-2-E4B-it)
- [Dataset ekim15/bone_marrow_cell_dataset](https://huggingface.co/datasets/ekim15/bone_marrow_cell_dataset)
- [Dataset PBC (chehablab/PBC)](https://huggingface.co/datasets/chehablab/PBC)
- [Repositorio de código y evaluación: github.com/Varun1722/bone-marrow-gemma](https://github.com/Varun1722/bone-marrow-gemma)
- [HAI-DEF Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms)
- [HAI-DEF Prohibited Use Policy](https://developers.google.com/health-ai-developer-foundations/prohibited-use-policy)
