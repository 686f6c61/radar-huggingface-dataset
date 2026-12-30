# open-athena/Snowball-67B-A2B-Math-RL-E6-Step20-Repaired

## Resumen

Snowball-67B-A2B-Math-RL-E6-Step20-Repaired es un checkpoint de investigación publicado por open-athena (Marin), resultado del experimento de refuerzo en matemáticas "Snowball 67B-A2B" del brazo E6, en el paso 20. Se trata de un modelo de arquitectura MoE (denominada `grug_moe` en los metadatos) con un tamaño nominal de 67B parámetros totales y 2B activos, según indica el propio nombre del artefacto; el recuento exacto no está verificado en la información disponible.

La relevancia de este artefacto es que se ha reparado la bias del router tras el SFT, de modo que es el estado exactamente evaluado que corresponde a la fila reportada en la campaña. El autor advierte explícitamente de que repositorios con nombres parecidos (`laion/rl-snowball-*`) pueden contener exportaciones con routers mutables sin reparar que colapsan en inferencia. Es, en cualquier caso, un artefacto de investigación, no un release de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `grug_moe` (marin), transformer según famila de nombres del artefacto |
| Parametros totales | 67B (según el nombre del artefacto; recuento no verificado) |
| Parametros activos | 2B (según el nombre del artefacto; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (indexado por `model.safetensors.index.json`) |
| Tamano del repositorio | 134.2 GB |
| Pasos de RL | paso 20, brazo E6 (original) |
| Dataset de lectura | en.properties/pipeline: reinforcement-learning |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE etiquetada como `grug_moe` dentro del ecosistema Marin, con aproximadamente 67B parámetros totales y 2B activos por token según la convención del nombre. No se han publicado en la información disponible el número de expertos, el tipo de atención, la longitud de contexto ni los detalles del dataset de entrenamiento.

El artefacto proviene de un experimento de reinforcement learning para matemáticas. El autor indica que la reparación aplicada consiste en corregir la bias del router tras el SFT y congelar la integridad del mismo, para evitar el colapso de los routers mutables observado en exportaciones de la misma campaña. Las puntuaciones held-out reportadas para este checkpoint son: AIME24 26.00, MATH-500 76.80 y OlympiadBench 22.67 (en la escala habitual de esos benchmarks; el autor remite a `MATH_EVALS.md` en el archivo de evidencia para las advertencias de evaluación). No se especifica si el modelo recibió RLHF/DPO adicional ni los hiperparámetros del RL.

## Capacidades

- Generación de texto y razonamiento matemático intensivo en el dominio del RL entrenado (razonamiento multi-paso tipo AIME/MATH/Olympiad).
- Resolución de problemas matemáticos formales (competición, álgebra, geometría, combinatoria, inversiones).
- No hay información sobre tool calling o function calling.
- No hay información sobre uso como agente o razonamiento multi-turno.
- No hay información sobre capacidad multilingüe; idiomas soportados no disponibles.
- No hay información sobre visión, audio u otras modalidades.
- Se cita un modo de evaluación experimental (AIME24, MATH-500, OlympiadBench) pero no se documenta un modo de "thinking" explícito.

## Casos de uso

- Evaluación de investigación en RL para matemáticas: reproducción del experimento E6 y comparación con el resto de brazos de la campaña, usando el checkpoint exactamente evaluado.
- Generación de soluciones de problemas de competición matemática: el modelo fue entrenado en ese dominio y reporta 76.80 en MATH-500, lo que lo hace adecuado como baseline de referencia dentro del laboratorio.
- Destilación hacia modelos más pequeños: al ser un MoE con 2B activos, puede servir como teacher en pipelines de entrenamiento de modelos de razonamiento matemático, siempre que se valide el comportamiento de su router.
- Análisis de ablaciones de router-bias: sirve como punto de comparación para estudiar qué causó el colapso de los routers sin reparar en las exportaciones `laion/rl-snowball-*`.
- Replicación científica del entrenamiento: el repositorio conserva `config.json`, tokenizer y shards de forma íntegrum, lo que permite reproducir el checkpoint exacto en un clúster de investigación.
- Evaluación y depuración de pipelines de inferencia MoE: útil para probar herramientas como vLLM o SGLang con modelos MoE de gran tamaño y 2B activos, donde la estabilidad del router es crítica.

## Benchmarks y rendimiento

| Benchmark | Snowball-67B-A2B-Math-RL-E6-Step20-Repaired |
|---|---|
| AIME24 (held-out) | 26.00 |
| MATH-500 (held-out) | 76.80 |
| OlympiadBench (held-out) | 22.67 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) ni comparativas oficiales entre este checkpoint y modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (suponiendo ~2 bytes por parámetro en bf16): ~134 GB solo de pesos, lo que excluye cualquier GPU de consumo y requiere al menos un nodo multi-GPU o una GPU con 140+ GB.
- Con cuantización 4-bit (si estuviera disponible; el autor no la documenta): ~35 GB de pesos, aún por encima de una RTX 4090 de 24 GB y de una A6000 de 48 GB, pero viable en una A100 80GB / H100 80GB o dos H100.
- GPU recomendadas: A100 80GB, H100 80GB o nodos multi-GPU (4x o 8x) para el checkpoint en bf16. No cabe en GPU de consumo.
- Opciones de despliegue: el repositorio está en safetensors con índice; vLLM, TGI o SGLang son las vías esperables para un MoE de este tamaño (no confirmadas en la model card). No se ofrecen GGUF ni cuantizaciones GGUF.
- Latencia y throughput: no disponibles. El autor no publica números y advierte de que el checkpoint no ha sido probado a fondo.
- Nota importante: el propio autor recomienda preservar `config.json`, tokenizer y todos los shards juntos; una descarga parcial o la sustitución por checkpoints `laion/rl-snowball-*` sin reparar puede provocar colapso de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas formales en la información disponible. En el propio ecosistema Marin existen otros checkpoints de la campaña Snowball (por ejemplo, exportaciones `laion/rl-snowball-*` y otros brazos/step), pero el autor no proporciona una tabla comparativa y solo advierte de que esos otros artefactos pueden no ser equivalentes. Otros MoE de razonamiento matemático de tamaño comparable (por ejemplo, DeepSeek-R1-Distill o Qwen3-MoE) no aparecen en la información disponible, por lo que la comparativa queda como no disponible.

## Limitaciones y advertencias

- Artefacto de investigación: el autor indica explícitamente que no ha sido debidamente probado ni evaluado y que no es necesariamente seguro; uso bajo responsabilidad propia.
- Riesgo de colapso del router: los checkpoints de la misma campaña sin reparación de la bias del router pueden colapsar en inferencia; no sustituir este artefacto por `laion/rl-snowball-*` sin verificar el router.
- Licencia `openmdw-1.1`: es una licencia abierta, pero sus condiciones específicas de uso comercial no están detalladas en la información disponible; revisar el texto de la licencia antes de usos productivos.
- Sesgos: no se han documentado sesgos conocidos en la información disponible.
- Idiomas: no se especifican; no se puede asumir multilingüismo.
- Contexto y calidad en producción: no se documenta la longitud de contexto, el throughput ni la estabilidad fuera del dominio matemático.
- Los benchmarks reportados (26.00 / 76.80 / 22.67) provienen de evaluación held-out de la campaña y deben interpretarse con las advertencias de `MATH_EVALS.md`; no son comparables sin contexto de metodología.
- El recuento de parámetros (67B/A2B) proviene del nombre del artefacto y no está verificado; no inferir tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/open-athena/Snowball-67B-A2B-Math-RL-E6-Step20-Repaired
- Issue del experimento (marin-community): https://github.com/marin-community/marin/issues/7786
- Archivo de evidencia / artefactos: https://huggingface.co/datasets/penfever/snowball-67b-a2b-math-rl-artifacts
- Origen de datos: `s3://marin-us-east-02a/marin/diagnostics/snowball-bias-transplant-20260805/e6-s20-sftbias/policy/`
