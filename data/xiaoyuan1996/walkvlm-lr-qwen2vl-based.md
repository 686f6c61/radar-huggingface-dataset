# xiaoyuan1996/WalkVLM-LR-qwen2vl-based

## Resumen

WalkVLM-LR (variante basada en Qwen2-VL-2B) es un modelo de vision-lenguaje especializado en generar avisos de navegacion concisos y accionables a partir de un fotograma de una escena peatonal. Lo desarrolla xiaoyuan1996 (Chongyang Li, Zhiqiang Yuan, Hanbo Bi, Zexi Jia y Jinchao Zhang) y se presenta en el articulo *Less Redundancy: Boosting Practicality of Vision Language Model in Walking Assistants* (ICASSP 2026). El objetivo es asistir a personas ciegas o con baja vision con recordatorios breves sobre obstaculos, peatones, vehiculos y puntos de referencia.

El modelo parte de Qwen/Qwen2-VL-2B-Instruct (2,2 mil millones de parametros) y se ajusta en dos fases: un SFT sobre 8.578 recordatorios de navegacion del dataset WalkAwareDataset (WAD) y un posterior entrenamiento con GRPO y una bateria de recompensas normalizadas que penaliza la redundancia. La relevancia actual radica en que demuestra que es posible reducir la verbosidad de un VLM generalista de 2B sin sacrificar precision, algo critico en interfaces de audio para asistencia a la movilidad.

El modelo se publica con licencia Apache 2.0, en formato safetensors y con soporte para la libreria transformers (clase Qwen2VLForConditionalGeneration). El repositorio ocupa 4,4 GB y esta etiquetado solo para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen2-VL (vision-lenguaje), ajuste sobre Qwen2-VL-2B-Instruct |
| Parametros totales | 2.208.985.600 (2,2 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2-VL: un transformer multimodal que combina un encoder de vision con un decoder de lenguaje, aqui en su variante de 2B parametros. El pipeline declarado es `image-text-to-text` y la implementacion usa `Qwen2VLForConditionalGeneration` de la libreria transformers. En inferencia se fija `max_pixels=262144` (y `min_pixels=3136`) en el procesador de imagen.

El entrenamiento consta de dos fases ejecutadas en 8xA100 con DDP y bf16. La primera es un SFT de 1 epoca (268 pasos de optimizador), lr `1e-5`, schedule coseno, `gradient_accumulation_steps=4` y gradient checkpointing, sobre `train_withkey.json` (8.578 recordatorios usables, fotograma 8 de cada clip). La segunda es un GRPO inicializado desde el checkpoint SFT: 1 epoca (1.073 pasos), lr `1e-6`, `num_generations=4`, `max_completion_length=64`. La innovacion tecnica principal es la suite de recompensas normalizadas a `[0, 1]` con pesos `simplicity 0.3 / fluency 0.1 / accuracy 0.5 / keywords 0.1`: simplicidad como `clamp(1 - ((L - 20) / 20)^2, 0, 1)`, fluidez calibrada con `(0.7·D1 + 0.3·D2) · (0.9·sigmoid(-1e-4·PPL) + 0.1)`, precision como media de coseno truncado y exactitud posicional de palabras, y cobertura de keywords mediante CLIP con penalizacion de redundancia `0.1 · max(0, total_hits - #keywords)`. El autor menciona ablaciones equivalentes (recompensas v1 con pesos iguales y GRPO directo sin SFT) en el repositorio.

## Capacidades

- Generacion de texto a partir de imagen (image-text-to-text) con foco en descripciones de escenas peatonales.
- Produccion de recordatorios de navegacion concisos y accionables: identifica obstaculos, puntos de referencia, peatones y vehiculos, y sugiere acciones seguras.
- Instrucciones de direccion claras y descripcion de detalles relevantes para la movilidad.
- Ajuste especifico para reducir redundancia y longitud (objetivo de simplicidad en torno a 20 palabras via recompensa).
- Capacidades generales de Qwen2-VL-2B-Instruct subyacentes (conversacion multimodal), aunque el ajuste esta orientado a la tarea de recordatorios.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, modo thinking, audio ni razonamiento multi-paso especificas del ajuste.

## Casos de uso

- Asistencia a la movilidad para personas ciegas o con baja vision: el modelo recibe un fotograma y devuelve una frase breve con obstaculos y accion sugerida; la concision (frases cercanas a 20 palabras) es adecuada para sintesis de voz en tiempo real.
- Integracion en gafas o bastones inteligentes con camara: inferencia sobre fotograma 8 de cada clip, compatible con el formato de datos de entrenamiento (WAD) y con `max_new_tokens=64`, lo que reduce coste por consulta.
- Aplicaciones moviles de navegacion peatonal: el modelo de 2,2B en bf16 es ligero comparado con VLMs de 7B o mayores y puede servir como componente de vision en un asistente de movilidad.
- Evaluacion y replicacion cientifica: los scripts de evaluacion y el split `test_alter.json` (1.007 muestras) permiten reproducir las metricas ROUGE y la densidad de keywords reportadas.
- Generacion de subtitulos accionables para contenido de video peatonal: aplicado a fotogramas clave (por ejemplo, el fotograma 8 de cada clip) para producir avisos sincronizados.
- Investigacion en alineacion con RL para VLMs: la suite de recompensas normalizadas (simplicity, fluency, accuracy, keywords) sirve de referencia para experimentos de GRPO en tareas de generacion concisa.
- Sistemas de seguridad basica en entornos controlados: deteccion de peatones y vehiculos con sugerencia de accion en escenas de paseo, como componente previo a revision humana o a sistemas de mayor criticidad.

## Benchmarks y rendimiento

Evaluacion sobre WAD `test_alter.json` (1.007 muestras), segun la model card:

| Metrica | Valor |
|---|---|
| ROUGE-1 (F1) | 0.44739 |
| ROUGE-2 (F1) | 0.30226 |
| ROUGE-L (F1) | 0.40628 |
| Keyword Density (CLIP cosine >= 0.9) | 0.60364 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas numericas con modelos similares.

## Requisitos de hardware

- Parametros: 2,2B, por lo que en bf16 los pesos ocupan aproximadamente 4,4 GB (coincide con el tamano del repo).
- VRAM estimada en inferencia: en bf16, en torno a 5-6 GB contando activaciones con `max_pixels=262144`; en cuantizacion de 8 bits o 4 bits (no publicada oficialmente, pero realizable con herramientas estandar) seria inferior, aunque el autor no proporciona cuantizaciones oficiales.
- GPU recomendadas: el entrenamiento se realizo en 8xA100; para inferencia basta una GPU con 6-8 GB o mas (por ejemplo, RTX 3060/3070/4090, A10, A100, H100).
- Cabe en GPU de consumo (RTX 3060 de 12 GB, RTX 4090) en bf16 si se controla el tamano de imagen a `max_pixels=262144`.
- Opciones de despliegue: transformers (`Qwen2VLForConditionalGeneration`), text-generation-inference y endpoints compatibles segun los tags del Hub; no se documentan recetas para vLLM, llama.cpp ni Ollama con pesos GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. En generacion se usa `max_new_tokens=64` y decodificacion greedy (`do_sample=False`), lo que limita el coste por consulta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WalkVLM-LR (este modelo) | 2,2 B | no disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes a fecha de creacion) | Ajuste especifico para recordatorios de navegacion en WAD; entrenamiento SFT + GRPO con recompensas normalizadas |
| Qwen/Qwen2-VL-2B-Instruct | 2,2 B | no disponible en esta ficha | Apache 2.0 (modelo base) | Ampliamente disponible en Hugging Face | Modelo base generalista de vision-lenguaje; no optimizado para brevedad en recordatorios de movilidad |
| Ablaciones WalkVLM-LR (recompensas v1 / GRPO directo sin SFT) | 2,2 B | no disponible | Apache 2.0 | Repositorio del proyecto (segun model card) | Variantes del mismo estudio para comparar recetas de entrenamiento |

No se dispone de datos numericos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero al ser un ajuste sobre Qwen2-VL-2B-Instruct hereda los sesgos del modelo base y del dataset WAD.
- Riesgo de alucinacion: al tratarse de un VLM entrenado para describir escenas, puede omitir o inventar obstaculos; no es un sistema de seguridad certificado para uso real sin validacion adicional.
- Limitaciones de idioma: el modelo se etiqueta unicamente como ingles; su rendimiento en castellano no esta documentado.
- Limitaciones de contexto: no se publica la longitud de contexto en la ficha; las respuestas estan acotadas a 64 tokens de generacion.
- Restricciones de licencia: Apache 2.0 permite uso comercial con obligaciones de atribucion y conservacion de avisos; el codigo del proyecto y los datos (WAD) pueden tener terminos adicionales no detallados en la informacion.
- Caveats de produccion: el modelo esta disenado para el fotograma 8 de cada clip del dataset, por lo que puede degradarse con otras frecuencias de muestreo; el uso en asistencia real requiere pruebas, limites de seguridad y posible supervision humana. Ademas, la insignia indica `safety` como tag, pero no se proporciona documentacion sobre modos de fallo.
- En la model card, el `model_id` del ejemplo de uso aparece con una errata ("WalkvVLM-LR-qwen2vl-based"); el ID correcto del repositorio es `xiaoyuan1996/WalkVLM-LR-qwen2vl-based`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaoyuan1996/WalkVLM-LR-qwen2vl-based
- Repositorio del proyecto (codigo, ayuda de datos y scripts de evaluacion): https://github.com/xiaoyuan1996/walkvlm
- Dataset WAD: https://huggingface.co/datasets/xiaoyuan1996/WalkAwareDataset
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-2B-Instruct
- Articulo (referencia de la model card): Li, Yuan, Bi, Jia, Zhang, *Less Redundancy: Boosting Practicality of Vision Language Model in Walking Assistants*, ICASSP 2026, pp. 8387-8391, DOI 10.1109/ICASSP55912.2026.11464758.
