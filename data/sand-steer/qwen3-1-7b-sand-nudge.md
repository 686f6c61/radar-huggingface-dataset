# sand-steer/qwen3-1.7b-sand-nudge

## Resumen

`qwen3-1.7b-sand-nudge` es un artefacto de vector de direccionamiento de activaciones (steering vector) publicado por el usuario sand-steer, no un modelo de lenguaje completo. Se asocia al modelo base `mlx-community/Qwen3-1.7B-bf16` (Qwen3 de 1.700 millones de parametros en formato MLX bf16) y contiene el "thinking nudge" que emplea el metodo SAND (Steerable Activation Nudge Decoding) descrito en el articulo arXiv:2612.35187.

SAND aborda el coste computacional de los modelos de razonamiento hibrido: en lugar de generar siempre una traza de razonamiento larga (thinking-on), decodifica dos borradores en modo thinking-off —uno plano y otro con un vector sumado una sola vez en el token de inicio de respuesta— y solo recurre al modo thinking-on cuando ambos borradores discrepan. El vector se obtiene de forma cerrada como diferencia de medias entre activaciones thinking-off y thinking-on sobre un pequeno conjunto de ajuste de GSM8K, sin entrenamiento por gradientes ni modificacion de pesos.

Su relevancia es metodologica: demuestra que un desplazamiento de 2.048 dimensiones en la salida de la capa 11 del decodificador puede reducir el numero de tokens generados entre un 29% y un 41% manteniendo la precision en tareas aritmeticas, lo que resulta util para evaluar tecnicas de test-time compute en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo: vector de direccionamiento de activaciones (float32, 2.048 valores) aplicado sobre el modelo base Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible para el artefacto; el modelo base Qwen3-1.7B tiene 1.700 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible; el checkpoint base referenciado es bf16 |
| Idiomas soportados | No disponibles |
| Licencia | EPL-2.0 (el modelo base conserva su propia licencia) |
| Formato de pesos | `nudge.npz` (NPZ con un vector float32) y `manifest.json` (formato `sand-nudge/1`); el modelo base en formato MLX |

## Arquitectura y entrenamiento

El artefacto no entrena pesos: el vector se calcula en forma cerrada como la diferencia de medias entre activaciones thinking-off y thinking-on sobre preguntas dificiles del conjunto de ajuste de GSM8K, en la salida de la capa 11 del decodificador. La seleccion del vector se realiza sobre el conjunto de validacion de GSM8K; segun la model card, no se ajusto ni selecciono nada sobre MATH-500.

En inferencia, SAND anade el vector una unica vez en el token de inicio de respuesta del borrador con nudge: `h_L <- h_L + alpha * vector`, con L = 11 y alpha = 1 (el vector en bruto). El manifiesto registra modelo, checkpoint, capa, fuerza, alpha y el hash del vector (`vec_sha`), que el paquete verifica al cargar. El metodo no requiere entrenamiento basado en gradientes ni cambios en los pesos del modelo base.

## Capacidades

- Generacion de texto y razonamiento aritmetico heredados del modelo base Qwen3-1.7B.
- Decodificacion con test-time compute adaptativo: decide cuando activar el modo thinking-on segun la coincidencia entre dos borradores thinking-off.
- Reduccion del numero de tokens generados respecto a thinking-on puro (59% en GSM8K y 71% en MATH-500 niveles 1-4, segun la model card).
- Integracion con la libreria MLX de Apple Silicon mediante el paquete `sand-steer`.
- Soporte de verificacion de integridad del vector mediante hash al cargar.
- No se documentan capacidades de tool calling, agentes, vision ni audio para este artefacto.

## Casos de uso

- Evaluacion de tecnicas de test-time compute: el vector permite reproducir las filas QuickSAND del articulo sobre GSM8K y MATH-500 sin reentrenar, util para comparar estrategias de decodificacion adaptativa.
- Razonamiento aritmetico con presupuesto de tokens ajustado: en entornos donde el coste por token importa, SAND reduce la generacion media de 2.269 a 1.336 tokens en GSM8K manteniendo precision cercana a thinking-on.
- Investigacion en direccionamiento de activaciones: sirve como caso reproducible de vector obtenido por diferencia de medias en una capa concreta (capa 11) y con un alpha fijo.
- Prototipado en Apple Silicon: el flujo `sand-chat` con `--nudge-from-hub` permite probar el metodo en un equipo M2 Pro con 16 GB de memoria unificada.
- Reproducibilidad de resultados publicados: los comandos `sand-test` y `sand-eval-math500` permiten verificar las cifras del articulo con el mismo vector y los mismos identificadores de pregunta.
- Docencia y formacion: ilustra de forma concreta la diferencia entre modificar pesos y modificar activaciones en un modelo de razonamiento hibrido.

## Benchmarks y rendimiento

Datos de la model card (un seed, Apple M2 Pro con 16 GB; los tokens son la media de tokens generados por pregunta):

| Benchmark | Thinking-off | Thinking-on | SAND | Tokens SAND vs thinking-on |
|---|---|---|---|---|
| GSM8K test (300 preguntas) | 83,0% | 90,7% | 89,7% | 1.336 vs 2.269 (59%) |
| MATH-500 niveles 1-4 (213 preguntas) | 77,5% | 89,7% | 90,1% | 2.817 vs 3.955 (71%) |

La model card indica ademas que la precision QuickSAND del articulo es del 91,0% en GSM8K y del 88,7% en MATH-500 niveles 1-4, y advierte de que una decodificacion nueva puede diferir ligeramente por empates cercanos. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni otros benchmarks.

## Requisitos de hardware

- El artefacto en si ocupa 0,0 GB en el repositorio; el coste real lo determina el modelo base Qwen3-1.7B.
- La model card reporta ejecucion en Apple M2 Pro con 16 GB de memoria unificada, unico entorno documentado.
- No se proporcionan estimaciones de VRAM para GPU NVIDIA ni recomendaciones de A100, H100 o RTX 4090.
- El despliegue documentado es mediante MLX (`sand-chat`, `sand-test`, `sand-eval-math500`) con el paquete `sand-steer[mlx,ui]`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- No se publican datos de latencia ni throughput mas alla del recuento medio de tokens por pregunta.

## Comparativa con modelos similares

| Modelo / metodo | Parametros | Contexto | Precision GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B + SAND nudge | 1.700 M (base) | No disponible | 89,7% (test, 300 preguntas) | EPL-2.0 (artefacto) | Hugging Face, MLX |
| Qwen3-1.7B thinking-on | 1.700 M | No disponible | 90,7% (test, 300 preguntas) | Licencia del modelo base | Hugging Face |
| Qwen3-1.7B thinking-off | 1.700 M | No disponible | 83,0% (test, 300 preguntas) | Licencia del modelo base | Hugging Face |

No se dispone de datos en la informacion proporcionada para comparar con otros metodos de direccionamiento de activaciones o con modelos de razonamiento de tamano similar.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base `mlx-community/Qwen3-1.7B-bf16` y el paquete `sand-steer` para funcionar.
- Los resultados proceden de un unico seed y de un unico entorno hardware (Apple M2 Pro, 16 GB); no hay validacion multi-seed ni en GPU.
- La decodificacion puede variar ligeramente entre ejecuciones por empates cercanos en la comparacion de borradores.
- El vector se ajusto y selecciono exclusivamente sobre GSM8K; su comportamiento fuera de tareas aritmeticas o en otros dominios no esta documentado.
- No se especifican sesgos conocidos ni riesgo de alucinacion del artefacto; estos dependen del modelo base.
- La licencia EPL-2.0 del artefacto no sustituye a la licencia del modelo base, que debe respetarse por separado.
- No se documentan idiomas soportados ni longitud de contexto; ambos dependen del modelo base.
- El repositorio registra 0 descargas y 1 like en el momento de la consulta, sin senales de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sand-steer/qwen3-1.7b-sand-nudge
- Modelo base: https://huggingface.co/mlx-community/Qwen3-1.7B-bf16
- Articulo: https://arxiv.org/abs/2612.35187
- Codigo: https://github.com/johnhalloran321/sand-steer
- Coleccion de nudges: https://huggingface.co/collections/sand-steer/sand-nudges
- Dataset: https://huggingface.co/datasets/openai/gsm8k
