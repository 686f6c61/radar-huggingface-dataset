# tysirai/InternVL3-8B-Age

## Resumen

`tysirai/InternVL3-8B-Age` es una aplicacion de proposito especifico publicada por TysirAI que adapta el modelo multimodal `OpenGVLab/InternVL3-8B-hf` a la tarea de estimacion de edad facial en imagenes reales, etiquetada como `face/age/real`. No se trata de un entrenamiento nuevo: la model card indica que es un uso zero-shot del checkpoint original de InternVL3-8B cargado desde su repositorio de origen, sin copiar los pesos, y expuesto mediante la libreria `tysirai` con una interfaz de dos salidas: la edad en anos (`age:years`) y una marca booleana de limpieza de texto (`text:clean`).

El modelo base, InternVL3-8B, es un VLM abierto de OpenGVLab descrito en el articulo arXiv:2504.10479 (Zhu et al., 2025), con unos 8.000 millones de parametros y una receta de entrenamiento y test-time que el articulo detalla. La ficha resulta relevante porque ejemplifica una tendencia practica: reutilizar un VLM generalista de ~8B como estimador numerico especializado mediante prompting, publicando a la vez un paquete reproducible (version `v1`, prompt `age_integer_v1`, decodificacion greedy, bfloat16) y resultados comparables en varios conjuntos de edad facial.

La publicacion tiene 1.003 descargas y 0 likes en el momento de la consulta, con tamano de repositorio de 0,0 GB, coherente con el hecho de que los pesos no se alojan aqui sino que se resuelven desde `OpenGVLab/InternVL3-8B-hf` en el commit `259a3b64a14623c0ec91a045cb43f7c5af5fa6af`. La licencia se declara como `other` con nombre `other-qwen-license`, codigo Apache-2.0 y datos de entrenamiento no divulgados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM (modelo de lenguaje multimodal) basado en InternVL3-8B; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 8.000 millones (segun la denominacion 8B del modelo base; cifra exacta no disponible) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la ejecucion de referencia usa pesos bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | `other` (nombre declarado: `other-qwen-license`); codigo Apache-2.0; datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (etiqueta del repositorio); pesos cargados desde `OpenGVLab/InternVL3-8B-hf`, no copiados |

Otros datos tecnicos declarados: tarea `face/age/real`, tipo de modelo `hosted`, version `v1`, libreria `tysirai`, interfaz con entrada `images` de tipo `face` y salidas `age:years` (`Tensor(B) [age.real]`) y `text:clean` (`Tensor(B) bool [text.clean]`).

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de identificarlo como un VLM derivado de InternVL3-8B, citado como `OpenGVLab/InternVL3-8B-hf` en el commit `259a3b64a146`. El articulo de referencia es Zhu et al., "InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models" (arXiv:2504.10479, 2025), que cubre las recetas de entrenamiento y de test-time del modelo base; esta ficha no dispone del detalle de dichas recetas.

No hay evidencia de reentrenamiento ni de ajuste fino por parte de TysirAI: la model card afirma explicitamente que se trata de un uso zero-shot del checkpoint original para estimacion de edad. La inferencia se realiza con el prompt denotado `age_integer_v1`, decodificacion greedy, un maximo de 8 tokens nuevos y pesos en bfloat16; la edad se extrae como el primer entero de la respuesta y una respuesta sin numero se cuenta como fallo. Los datos de entrenamiento se declaran como no divulgados, y no se menciona RLHF, DPO ni ninguna innovacion tecnica adicional.

## Capacidades

- Estimacion de edad numerica en anos a partir de imagenes de rostros reales (`face/age/real`), devuelta en el campo `age:years`.
- Salida auxiliar booleana `text:clean` que indica si el texto generado supera el criterio de limpieza definido por el autor.
- Procesamiento por lotes: la interfaz declara tensores con dimension de lote `B` tanto en la entrada como en las salidas.
- Uso zero-shot del modelo base sin necesidad de ajuste especifico por parte del usuario.
- Cualquier otra capacidad heredada del VLM original (generacion de texto, vision general, tool calling, agentes, capacidades multilingues) no esta documentada en la informacion disponible para este paquete.

## Casos de uso

- Verificacion de edad en procesos de alta con control de mayoria de edad: el modelo recibe una imagen de rostro y devuelve una estimacion numerica; junto con el error medio observado en FG-NET (MAE 4,53 anos) permite fijar umbrales y margenes de revision manual.
- Moderacion de contenido y cumplimiento normativo en plataformas: clasificar imagenes de usuarios por rango de edad estimada para activar flujos restringidos, usando `cs@5` como referencia de acierto en tolerancia de +/-5 anos.
- Analitica de audiencia en retail y carteleria digital: estimar la distribucion de edades de quienes se aproximan a una pantalla, agregando predicciones por lotes con la entrada `Tensor(B)`.
- Control de acceso y antifraude documental: como senal complementaria en la validacion de documentos de identidad, comparando la edad estimada del rostro con la edad declarada y derivando a revision humana las discrepancias superiores al MAE esperado.
- Investigacion en demografia visual: generar etiquetas de edad estimada sobre conjuntos propios para estudios de distribucion por edades, aprovechando la reproducibilidad del paquete (version fijada, prompt fijado, decodificacion greedy).
- Evaluacion comparativa de estimadores de edad: servir como linea base reproducible frente a otros modelos del tablero TysirAI (leaderboard `2026.3`), ya que los resultados estan publicados con el identificador de ejecucion.
- Filtrado de conjuntos de datos para entrenamiento: descartar o etiquetar imagenes de menores en corpus de imagenes antes de usarlos en otras tareas, apoyandose en la salida numerica y en `text:clean` para detectar respuestas anomalas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el `model-index`, correspondientes al tablero "TysirAI age board 2026.3". Metricas: MAE (error absoluto medio en anos), `cs@5` (acierto acumulativo con tolerancia de 5 anos) y `epsilon_error` para APPA-REAL.

| Conjunto | Split | MAE | cs@5 | epsilon_error |
|---|---|---|---|---|
| FG-NET | all | 4,53 | 70,36 | no disponible |
| UTKFace split0 | folder8+folder9 | 4,94 | 66,80 | no disponible |
| UTKFace split1 | folder0+folder1 | 5,09 | 65,53 | no disponible |
| UTKFace split2 | folder2+folder3 | 5,02 | 66,22 | no disponible |
| UTKFace split3 | folder3+folder4 | 5,03 | 65,08 | no disponible |
| UTKFace split4 | folder4+folder5 | 4,96 | 65,70 | no disponible |
| CACD | test | 5,03 | 62,65 | no disponible |
| APPA-REAL | test | 3,97 | 74,72 | 0,30 |
| Media del tablero | - | 4,85 | 66,29 | no disponible |

No hay resultados de benchmarks generales de VLM (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; el tablero solo reporta la tarea `face/age/real`. No se han publicado resultados de benchmarks de modelos de referencia comparables en la informacion proporcionada, por lo que no se incluye tabla comparativa numerica.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Con 8.000 millones de parametros, los pesos en bfloat16 ocupan en torno a 16 GB y en 4 bits en torno a 4-5 GB; estas cifras son estimaciones genericas a partir del tamano, no datos del autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano del modelo base, el despliegue en bfloat16 con la cache de atencion precisa GPUs de clase A100/H100/L40S o similar; para cuantizaciones de 4 bits encajan GPUs de consumo de 8-16 GB, sin confirmacion del autor.
- Opciones de despliegue: el camino documentado es la libreria `tysirai` (`tysirai.load("hf://tysirai/InternVL3-8B-Age@v1")`) sobre los pesos servidos desde `OpenGVLab/InternVL3-8B-hf`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Solo se conocen los parametros de decodificacion (greedy, maximo 8 tokens nuevos, bfloat16).
- Requisito adicional: el grafo descarga el checkpoint externo en el commit indicado, por lo que se necesita acceso de red al repositorio de origen.

## Comparativa con modelos similares

| Aspecto | tysirai/InternVL3-8B-Age | OpenGVLab/InternVL3-8B-hf | Otros estimadores de edad |
|---|---|---|---|
| Parametros | ~8B (heredados) | ~8B | no disponible |
| Contexto | no disponible | no disponible en esta informacion | no disponible |
| Tarea | Edad facial (`face/age/real`) con interfaz fija | VLM generalista | Estimacion de edad |
| Rendimiento publicado | MAE 4,53 en FG-NET; 3,97 en APPA-REAL; media 4,85 | no disponible en esta informacion | no disponible |
| Licencia | other (`other-qwen-license`), codigo Apache-2.0 | other (Qwen license) | no disponible |
| Disponibilidad | HF, 1.003 descargas, repo de 0,0 GB (pesos externos) | HF, checkpoint de origen | no disponible |

La unica comparacion directa bien fundamentada es con el modelo base: `tysirai/InternVL3-8B-Age` no aporta pesos nuevos, sino una interfaz y un procedimiento de prompting que convierten el VLM en un estimador numerico reproducible. No hay datos de modelos comparables de estimacion de edad en la informacion disponible.

## Limitaciones y advertencias

- Resultados no verificados: las metricas del `model-index` figuran con `verified: false`, de modo que proceden de ejecuciones declaradas por el autor y no han sido auditadas.
- Sesgos: no hay informacion sobre sesgos por genero, origen etnico, iluminacion o calidad de imagen; en estimacion de edad facial estos factores suelen afectar gravemente al MAE.
- Riesgo de alucinacion: una respuesta sin numero se trata como fallo, pero no se documenta como se detecta ni como se penaliza en las metricas; la salida `text:clean` es el unico control mencionado y su criterio no se detalla.
- Robustez: la precision depende de la extraccion del primer entero de la respuesta generada, unico procedimiento descrito; no se documentan politicas para respuestas ambiguas o multiples numeros.
- Licencias: los pesos quedan sujetos a la licencia del modelo base (`other`, Qwen license) y a la del repositorio `OpenGVLab/InternVL3-8B-hf`; el codigo se publica como Apache-2.0 y los datos de entrenamiento son no divulgados, lo que complica el analisis de trazabilidad para uso comercial.
- Idiomas y contexto: sin datos declarados; no hay garantia de comportamiento fuera de rostros reales (`face/age/real`).
- Advertencia para produccion: se trata de un paquete `hosted` que carga pesos externos en un commit concreto; una caida o cambio en el repositorio de origen deja el modelo inoperativo.
- Uso sensible: no se documentan salvaguardas para decisiones de alto impacto (recursos humanos, aseguradoras, acceso a servicios), donde una estimacion con MAE cercano a 5 anos no es suficiente por si sola.
- Documentacion escasa: repo de 0,0 GB, 0 likes, sin pipeline declarado y sin detalle de cuantizaciones ni de requisitos de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/InternVL3-8B-Age
- Pesos de origen (InternVL3-8B-hf): https://huggingface.co/OpenGVLab/InternVL3-8B-hf
- Commit fijado del checkpoint: `259a3b64a14623c0ec91a045cb43f7c5af5fa6af`
- Articulo: Zhu et al., InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models, arXiv:2504.10479 (2025)
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.3
- Datasets de evaluacion: `tysirai/FG-NET-Age`, `tysirai/UTKFace-Age`, `tysirai/CACD-Age`, `tysirai/APPA-REAL-Age`
