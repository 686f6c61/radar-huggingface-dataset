# penfever/Kimi-K3.1-Pro-REAP50

## Resumen

Kimi-K3.1-Pro-REAP50 es un artefacto de investigación derivado de moonshotai/Kimi-K3.1-Pro (revisión `c51ef0766d2cef8b78c972f97710245f9866c939`), publicado por el usuario penfever. Se trata de una poda estructurada del modelo original: de los 896 expertos enrutados de cada una de sus 92 capas MoE se conservan 448 (el 50 %), seleccionados mediante la métrica de saliencia REAP (arXiv 2510.13999), calibrada sobre la distribución de tareas propia de Marin.

El modelo mantiene intacta la arquitectura MoE del checkpoint upstream y todos los tensores de los expertos conservados son byte-idénticos a los originales; solo se eliminan filas de expertos y se renumera. El repositorio ocupa 370,8 GB en formato safetensors con código personalizado (`kimi_k31`) y se distribuye bajo la licencia Kimi K3.1 Pro, heredada sin cambios del modelo fuente.

Su relevancia es doble: por un lado, demuestra una técnica de compresión de modelos MoE de gran escala (reducción del 50 % de expertos por capa) con resultados medidos en benchmarks; por otro, el propio autor lo etiqueta como artefacto de investigación sin evaluar adecuadamente y no necesariamente seguro para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (92 capas MoE, 448 de 896 expertos enrutados por capa tras poda REAP) |
| Parametros totales | no disponible (el repo pesa 370,8 GB en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en los tensores de expertos (`weight_packed` y `weight_scale` para `w1`, `w2` y `w3`) |
| Idiomas soportados | no disponible |
| Licencia | Kimi K3.1 Pro (`license: other`, `license_name: kimi-k3.1-pro`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una versión podada de Kimi-K3.1-Pro, un transformer con mezcla de expertos (MoE) de 92 capas. Cada capa conserva 448 de los 896 expertos enrutados originales, seleccionados con el criterio REAP: para cada experto se calcula la media, sobre los tokens enrutados a él, del producto entre el valor de la puerta del router (top-k renormalizado a suma uno) y la norma L2 de la salida latente del experto. Los expertos conservados se renumeran en orden ascendente de origen y sus tensores MXFP4 (`weight_packed`, `weight_scale`) son byte-idénticos al checkpoint upstream; `gate.weight` y `gate.e_score_correction_bias` conservan las filas correspondientes y `num_experts` pasa a 448. El archivo `reap_manifest.json` registra por capa qué expertos upstream se mantuvieron, lo que permite recortar otra ratio de retención sin recalcular la saliencia.

La calibración se realizó con prompts del pool de tareas semilla de Marin (68 fuentes, con peso hacia las familias del mix de RL rollout: SWE-rebench, CLI-Gym, FACET-Terminal, ProgramGym, SiliconGym, EnigmaDecrypt, TaskTrove, Nemotron-RL, instruction following, tool scale, When2Call, AdvancedIF), renderizados con la plantilla del tokenizador del checkpoint, 256 tokens por secuencia. La pasada de puntuación capturó el enrutamiento y el latente de cada bloque MoE desde una instancia servida del modelo completo (expert parallelism sobre 16 GPU GB200) y los reprodujo offline contra los expertos empaquetados. Se midieron 75.026 de 83.328 celdas (capa, experto), con una mediana de 60 tokens enrutados por experto; los expertos sin tokens capturados no tienen medición y los tokens cuyos valores de puerta seleccionados se desbordaban a cero se descartaron en lugar de puntuarse como infinitamente salientes.

## Capacidades

- Generación de texto autoregresiva mediante la librería `transformers` con código personalizado (`kimi_k31`).
- Razonamiento y matemáticas: el modelo obtiene 0,9713 en math500 y 0,9350 en gsm8k según las mediciones del autor.
- Conocimiento general: 0,8339 en mmlu, 0,8808 en boolq, 0,8551 en arc-easy, 0,8050 en piqa y 0,8291 en winogrande.
- Generación de código: 0,4512 en humaneval, un resultado bajo para un modelo de este tamaño.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado en el repositorio).
- Tool calling, agentes y razonamiento multi-paso: no documentados en la model card, aunque la calibración de la poda se hizo sobre familias de tareas que incluyen tool scale, When2Call y instruction following.
- Modo de razonamiento extendido (etiquetas think): no documentado en el repositorio.

## Casos de uso

- Investigación sobre compresión de MoE: el modelo sirve como caso de estudio reproducible de poda REAP al 50 % sobre un MoE de 92 capas, con manifiesto de expertos conservados y métricas de calibración publicadas.
- Evaluación comparativa de poda: permite medir la degradación entre el modelo completo y su versión podada usando los mismos benchmarks (mmlu, gsm8k, math500, humaneval) para estudiar qué capacidades resisten mejor el recorte de expertos.
- Servido con vLLM en clústeres de GPU: el autor indica que vLLM 0.36.0rc1.dev373+g4bbd03628 soporta la arquitectura `kimi_k3` sin cambios para la forma podada, ya que el runner MoE lee `num_experts` y los mismos nombres de tensor por experto; es adecuado para experimentos de serving con TP4 x PP2 sobre nodos GB200.
- Exploración de ratios de retención alternativos: a partir de `reap_manifest.json` se pueden derivar variantes con otra fracción de expertos sin repetir la pasada de saliencia, útil para estudiar la curva calidad-tamaño.
- Generación de texto y respuesta a preguntas en pipelines de investigación: con los resultados en mmlu, boolq y winogrande, el modelo puede emplearse en tareas de comprensión y QA dentro de entornos de laboratorio, siempre con validación propia.
- Razonamiento matemático en entornos controlados: gsm8k (0,9350) y math500 (0,9713) lo hacen apto para prototipos de resolución de problemas aritméticos y matemáticos, aunque el autor advierte que el modelo no está probado para producción.

## Benchmarks y rendimiento

Medidos por el autor sobre el checkpoint podado, servido con TP4 x PP2 en dos nodos GB200 con vLLM `0.36.0rc1.dev373+g4bbd03628`. Los números se recalcularon a partir de los veredictos por ítem del harness de evaluación.

| Benchmark | Ítems evaluados | Precisión |
|---|---|---|
| mmlu | 64.327 | 0,8339 |
| hellaswag | 45.247 | 0,6853 |
| boolq | 12.467 | 0,8808 |
| gsm8k | 6.234 | 0,9350 |
| arc-easy | 9.314 | 0,8551 |
| arc-challenge | 4.404 | 0,6748 |
| piqa | 4.892 | 0,8050 |
| winogrande | 3.622 | 0,8291 |
| math500 | 1.882 | 0,9713 |
| humaneval | 441 | 0,4512 |
| truthfulqa | 2.447 | 0,3412 (no fiable) |
| openbookqa | 1.448 | 0,3522 (no fiable) |
| lambada | 0 de 17.666 evaluados | no informado (no fiable) |

El autor advierte que truthfulqa, openbookqa y lambada no son fiables tal como se publican: los dos primeros están cerca del azar y discrepan de la convención de corrección del harness, y el tercero no produjo un formato de veredicto reconocible. No se han publicado resultados de benchmarks frente al modelo upstream completo en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 370,8 GB en safetensors, lo que implica requisitos de memoria muy elevados para cargar el modelo completo.
- Inferencia completa: el autor midió el checkpoint podado con TP4 x PP2 sobre dos nodos GB200 (16 GPU GB200 para la pasada de calibración del modelo completo con expert parallelism).
- GPU recomendadas: GB200 para el tamaño completo; no se dispone de estimaciones para configuraciones menores.
- GPU de consumo: no disponible; el tamaño del checkpoint hace inviable su carga en GPU de consumo sin cuantización adicional no documentada.
- Despliegue: vLLM (versión 0.36.0rc1.dev373+g4bbd03628 o posterior con soporte `kimi_k3`); no se documentan opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-REAP50 | no disponible (370,8 GB en safetensors; 448 de 896 expertos por capa) | no disponible | mmlu 0,8339; gsm8k 0,9350; humaneval 0,4512 | Kimi K3.1 Pro | Hugging Face (penfever) |
| moonshotai/Kimi-K3.1-Pro | no disponible | no disponible | no disponible en la información proporcionada | Kimi K3.1 Pro | Hugging Face (moonshotai) |
| Otras variantes podadas de MoE con REAP | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible es con el modelo upstream Kimi-K3.1-Pro, del que este repositorio es una poda al 50 % de expertos por capa; no hay datos de rendimiento del upstream en la información proporcionada para cuantificar la pérdida.

## Limitaciones y advertencias

- El autor declara explícitamente que es un artefacto de investigación no probado ni evaluado adecuadamente y que no es necesariamente seguro; su uso en producción es bajo responsabilidad del usuario.
- Riesgo de alucinación: no cuantificado; truthfulqa (0,3412) y openbookqa (0,3522) se publican como no fiables y cercanos al azar, lo que impide extraer conclusiones sobre veracidad.
- Resultados de lambada ausentes: 0 de 17.666 ítems evaluados, sin veredicto reconocible.
- humaneval en 0,4512 indica una capacidad de código limitada en esta versión podada.
- Cobertura de calibración incompleta: 75.026 de 83.328 celdas (capa, experto) medidas; los expertos sin tokens capturados no tienen medición y su retención o descarte no está respaldada por datos.
- Licencia restrictiva: Kimi K3.1 Pro (`license: other`), heredada sin cambios; deben revisarse sus términos antes de cualquier uso comercial.
- Idiomas soportados no documentados, lo que impide garantizar cobertura multilingüe.
- Longitud de contexto no documentada.
- La configuración de generación se reescribió según la convención de publicación de Marin (`do_sample`, `temperature` 0,6, `top_p` 0,95, lista `eos_token_id` con el token de fin de turno), distinta de la del upstream.
- Los agregados de la ejecución de evaluación estaban vacíos en los registros originales (marin#13698); los números publicados se recalcularon desde veredictos por ítem.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/penfever/Kimi-K3.1-Pro-REAP50
- Modelo upstream: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Paper REAP: arXiv 2510.13999
- Issue de Marin sobre los agregados de evaluación: https://github.com/marin-community/marin/issues/13698
