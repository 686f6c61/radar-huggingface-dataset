# tysirai/ABINet-Synth-STR

## Resumen

ABINet-Synth-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Se trata de una reconstruccion (rebuild) del conocido ABINet, una arquitectura de reconocimiento de texto basada en un enfoque de vision-language con iteracion bidireccional entre un modelo de lenguaje visual y un modelo de lenguaje. El modelo esta disenado para la tarea image-to-text: recibe una imagen recortada de una palabra o linea de texto y devuelve la transcripcion correspondiente.

El modelo se ha entrenado sobre los datasets sinteticos MJSynth y SynthText, habitualmente complementados con datos reales, y su model card referencia WikiText-103 como fuente del componente linguistico. La relevancia de esta ficha radica en que agrupa resultados de evaluacion en un amplio conjunto de benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los subconjuntos de Union14M-L), lo que permite evaluar su comportamiento en condiciones controladas y en escenarios dificiles.

La informacion disponible sobre arquitectura interna, numero de parametros y contexto es limitada: la model card no detalla el tamano del modelo ni la longitud de secuencia soportada. La licencia figura como "unknown", lo que supone una advertencia importante para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ABINet (vision-language con iteracion bidireccional); reconstruccion no verificada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, orientados a texto latino) |
| Licencia | unknown |
| Formato de pesos | no disponible (repo de 0.0 GB, sin pesos publicados visibles) |
| Tarea | image-to-text (reconocimiento de texto en escena) |
| Libreria | tysirai |
| Descargas | 216 |
| Likes | 0 |

## Arquitectura y entrenamiento

ABINet, el modelo de referencia que da nombre a esta reconstruccion, combina un backbone visual (tipicamente ResNet) con un modulo de atencion y un modelo de lenguaje que opera de forma iterativa: el modelo de lenguaje corrige las predicciones visuales y la rama visual refina la representacion a partir del contexto linguistico. Esta iteracion bidireccional es la innovacion principal frente a los reconocedores puramente visuales o puramente secuenciales. No obstante, la model card de esta reconstruccion no confirma que se haya replicado exactamente esa arquitectura ni detalla el backbone concreto.

El entrenamiento declarado utiliza MJSynth y SynthText, dos corpus sinteticos generados por composicion de texto sobre fondos naturales, que son el estandar de facto para preentrenar reconocedores STR. La referencia a WikiText-103 sugiere el uso de un corpus linguistico para el componente de lenguaje. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO (poco habituales en STR). Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto en escena a partir de imagenes recortadas de palabras o lineas (image-to-text).
- Transcripcion de texto en condiciones controladas: alta precision en benchmarks de texto regular (IIIT5K, SVT, IC03, IC13).
- Manejo de texto irregular con degradacion moderada (SVTP, CUTE80, TextZoom).
- Capacidad limitada en texto muy deformado, multi-orientado o artistico, segun los resultados de Union14M-L.
- No se documenta soporte de tool calling, function calling ni capacidades de agente.
- No se documenta modo thinking, vision general (mas alla del recorte de texto), audio ni otras modalidades.
- Capacidades multilingues: no disponibles; el entrenamiento con MJSynth y SynthText esta orientado a caracteres latinos.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede transcribir recortes de palabras o lineas en facturas, formularios y documentos administrativos, con alta precision en texto impreso regular (96,4 % de word accuracy en IIIT5K).
- Lectura de matriculas y senalizacion: adecuado para texto corto en imagenes de camara, aunque su rendimiento cae en texto multi-orientado (14,1 % en el subconjunto multi-oriented de Union14M-L), por lo que requeriria preprocesado de orientacion.
- Extraccion de texto en capturas de pantalla y UI: util para pipelines de accesibilidad o automatizacion de pruebas que necesitan leer etiquetas de interfaz, siempre que el texto sea horizontal y legible.
- Analisis de imagenes de productos y comercio: transcripcion de etiquetas, precios y nombres de producto en fotos de catalogo, apoyandose en su buen comportamiento en TextZoom (89,8 %).
- Procesamiento por lotes de recortes de texto en pipelines OCR: integrable como etapa de reconocimiento tras un detector de texto, con la salvedad de que no se publican pesos ni formato de despliegue.
- Investigacion y evaluacion comparativa: util como referencia en experimentos de STR gracias a la bateria de benchmarks publicada en la model card, aunque la falta de pesos verificables limita su reproducibilidad.
- Moderacion de contenido basada en texto en imagen: deteccion de palabras clave en imagenes, con la advertencia de que el rendimiento en texto artistico (47,56 %) y curvo (60,92 %) es bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`). Se muestran las dos metricas publicadas: word accuracy y 1 - NED (normalized edit distance invertida).

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 96,40 | 98,85 |
| SVT | test | 94,44 | 98,12 |
| IC03 | test | 92,61 | 95,06 |
| IC13 | test | 93,52 | 95,82 |
| IC15 | test | 82,09 | 91,61 |
| SVTP | test | 89,30 | 94,56 |
| CUTE80 | test | 89,58 | 95,59 |
| SVHN | test | 62,28 | 63,34 |
| COCO-Text-V2 | valid | 65,44 | 79,29 |
| TextZoom | test | 89,80 | 94,69 |
| Union14M-L curve | benchmark_curve | 60,92 | 84,53 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 14,10 | 32,66 |
| Union14M-L artistic | benchmark_artistic | 47,56 | no disponible en el extracto |

No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos, ni datos de MMLU, HumanEval o GSM8K (no aplicables a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamano del backbone y del modulo de lenguaje, que no se documentan.
- GPU recomendadas: no disponible. Por la naturaleza de la tarea (reconocimiento de recortes de texto), es probable que quepa en GPU consumer, pero no hay datos que lo confirmen.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. El repo figura con 0.0 GB, por lo que no se confirma la publicacion de pesos utilizables.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/ABINet-Synth-STR | STR (image-to-text) | no disponible | no disponible | 96,40 (declarado) | unknown | repo de 0.0 GB, pesos no confirmados |
| ABINet original (Fang et al., 2021) | STR (vision-language) | no disponible en esta ficha | no disponible | no disponible en esta ficha | codigo y pesos publicados por los autores originales | disponible en el repositorio oficial del paper |
| TrOCR (Microsoft) | STR (transformer encoder-decoder) | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | MIT (según publicacion original) | disponible en Hugging Face |

La comparacion cuantitativa con alternativas no es posible con la informacion proporcionada, ya que no se incluyen resultados de otros modelos en la model card. Se recomienda contrastar los valores declarados con las cifras oficiales de ABINet y TrOCR antes de tomar decisiones.

## Limitaciones y advertencias

- Licencia "unknown": no se especifican condiciones de uso comercial ni de redistribucion. No debe usarse en produccion sin aclarar la licencia.
- Resultados no verificados: todas las metricas del model-index tienen `verified: false` y proceden de un leaderboard propio del autor, no de una evaluacion independiente.
- Pesos no confirmados: el repositorio figura con 0.0 GB, por lo que no esta claro que los pesos esten publicados y sean descargables.
- Rendimiento muy bajo en texto multi-orientado (14,1 % de word accuracy) y bajo en texto artistico (47,56 %) y curvo (60,92 %).
- Rendimiento limitado en SVHN (62,28 %) y COCO-Text-V2 (65,44 %), lo que sugiere dificultades con texto en escenas naturales no recortadas o con numeros.
- Sesgos conocidos: no documentados; al entrenarse con datos sinteticos, puede presentar sesgos hacia tipografias y estilos presentes en MJSynth y SynthText.
- Riesgo de alucinacion: en STR, el modulo de lenguaje puede "corregir" palabras hacia formas mas probables, produciendo transcripciones plausibles pero incorrectas en texto atipico.
- Limitaciones de idioma: no se documentan idiomas soportados; el entrenamiento sintetico esta orientado a caracteres latinos.
- Sin informacion sobre cuantizacion, formato de pesos ni herramientas de despliegue, lo que dificulta la integracion en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ABINet-Synth-STR
- Resultados del leaderboard del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia ABINet (arXiv:2103.06495): https://arxiv.org/abs/2103.06495
