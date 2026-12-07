# reaperdoesntknow/DualMinded-Qwen3-1.7B

## Resumen

DualMinded-Qwen3-1.7B es un modelo de generacion de texto de 1.700 millones de parametros (2.031.739.904 reales segun safetensors) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC, Research Division. Se construye sobre la arquitectura Qwen3 y se presenta como un modelo de "doble cognicion" que ejecuta un bucle en tres fases: exploracion libre, autocritica adversarial y sintesis de respuesta final. El modelo deriva de un proceso de destilacion en cuatro etapas a partir de Qwen3-30B-A3B (en variantes Instruct, Thinking y Coder) y un ajuste supervisado final sobre trazas de razonamiento de Opus 4.6.

La propuesta tecnica principal es trasladar la dinamica de un "array de colision multi-modelo" a una unica arquitectura mediante generacion condicionada por rol sobre pesos compartidos: sin parametros adicionales ni enrutamiento, los mismos pesos adoptan modos cognitivos distintos segun la etiqueta de fase. El modelo esta etiquetado exclusivamente para ingles, con licencia Apache 2.0, y se distribuye en safetensors y GGUF (F16, Q8_0, Q5_K_M, Q4_K_M), lo que lo hace desplegable en hardware de consumo.

Su relevancia actual reside en la combinacion de un tamano reducido (apto para edge) con un pipeline de destilacion poco convencional (DISC y TKD con teoria de variacion acotada) y una estructura de razonamiento explicita y auditable. No obstante, las afirmaciones de la model card sobre "ghost imprinting" y capacidades emergentes carecen de validacion independiente en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basada en Qwen3 con generacion condicionada por rol (fases explore/examine/response) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (max seq length de entrenamiento: 2048) |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M (GGUF); BF16 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de tipo denso derivado de Qwen3-1.7B. Su rasgo diferencial no es la arquitectura de red sino el esquema de generacion: mediante etiquetas de fase (explore, examine, response) el modelo alterna razonamiento libre, autocritica adversarial y sintesis final sobre los mismos pesos, sin modulos de enrutamiento ni cabezas adicionales. El pipeline de entrenamiento consta de cuatro etapas: (1) destilacion multi-profesor desde Qwen3-30B-A3B Instruct, Thinking y Coder hacia Qwen3-1.7B con knowledge distillation ponderada por prueba y amplificacion de perdida de 2,25x en tokens de razonamiento; (2) refinamiento DISC (Discrepancy Calculus) para preservar fronteras estructurales en la distribucion del profesor; (3) destilacion topologica (TKD) en flujo continuo desde Qwen3-30B-A3B-Thinking, con descomposicion de variacion acotada (componente suave, saltos y deriva de Cantor), amplificacion de posiciones de salto a 3 sigma y curriculum de cuatro fases de facil a dificil; y (4) SFT sobre el dataset Opus-4.6-Reasoning-3000x-filtered, donde la columna `thinking` se mapea directamente a la fase de exploracion y la columna `solution` se divide en examen y respuesta.

La configuracion de entrenamiento reportada es: checkpoint base TKD-512, longitud maxima de secuencia 2048, batch efectivo de 16 (2 x 8 de acumulacion), learning rate 5e-6 con decaimiento coseno, 32 pasos de warmup, 1024 pasos maximos, precision BF16 y hardware NVIDIA H100. El autor describe efectos de "ghost imprinting" atribuidos a la destilacion secuencial de multiples profesores, que supuestamente generan capacidades residuales no presentes en ningun profesor individual; esta afirmacion no cuenta con evidencia publicada en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles con estructura de razonamiento en tres fases explicitas (exploracion, autocritica, respuesta).
- Razonamiento extendido y derivacion creativa, segun el autor, gracias al SFT sobre trazas de Opus 4.6.
- Razonamiento formal y pruebas estructuradas en la variante hermana DualMind (entrenada con LogicInference_OA); el modelo DualMinded prioriza razonamiento extendido y derivacion creativa.
- Autocritica y deteccion de errores dentro del propio bucle de generacion (fase examine).
- Generacion de codigo heredada de la destilacion desde Qwen3-30B-A3B-Coder.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el bucle explore/examine/response puede interpretarse como razonamiento multi-paso interno, pero no se especifica integracion con frameworks de agentes.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: modo de razonamiento estructurado con etiquetas de fase; no se documentan vision ni audio.

## Casos de uso

- Razonamiento matematico y demostraciones: el modelo acepta un prompt con la etiqueta de exploracion abierta y produce derivaciones paso a paso seguidas de autocritica; adecuado para problemas donde interesa auditar el proceso, no solo el resultado.
- Generacion de codigo asistida: la destilacion desde Qwen3-30B-A3B-Coder le permite producir fragmentos de codigo; util en entornos de desarrollo local con recursos limitados gracias a su tamano de 1,7B y cuantizacion GGUF.
- Despliegue en edge y dispositivos de consumo: con cuantizacion Q4_K_M cabe en GPUs consumer de 8 GB o menos y en CPU via llama.cpp u Ollama, lo que permite asistentes locales sin conexion.
- Prototipado rapido de pipelines de razonamiento: investigadores pueden experimentar con el esquema explore/examine/response en una unica GPU para estudiar dinamicas de autocritica sin coste de modelos grandes.
- Educacion y tutoria: el modelo puede explicar pasos intermedios y revisar sus propios errores, lo que resulta util en entornos de aprendizaje donde se valora la transparencia del razonamiento.
- Filtrado y refinamiento de respuestas: la fase de examen puede emplearse como paso de verificacion sobre borradores generados por el propio modelo u otros modelos, en pipelines de post-procesado.
- Experimentacion en destilacion: sirve como caso de estudio reproducible del pipeline DISC/TKD descrito en los papers del autor, para quienes investigan tecnicas de destilacion alternativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB en BF16/F16 (2.031.739.904 parametros x 2 bytes); unos 1,8 GB en Q8_0; alrededor de 1,2 GB en Q4_K_M.
- GPU recomendadas: NVIDIA H100 fue usada para entrenamiento; para inferencia basta una RTX 3060 12 GB, RTX 4060 Ti 16 GB o cualquier GPU con 4 GB o mas en cuantizacion.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4-8 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: transformers (BF16), llama.cpp, Ollama (`ollama run reaperdoesntrun/DualMinded-1.7B`), y en principio vLLM o TGI con los pesos safetensors.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| DualMinded-Qwen3-1.7B | 2,03B | no disponible (entrenamiento 2048) | Apache 2.0 | en | Razonamiento en tres fases, destilado de Qwen3-30B-A3B y Opus 4.6 |
| Qwen3-1.7B (base) | 1,7B | 32K (segun Qwen3) | Apache 2.0 | multilingue | Modelo original de Alibaba; contexto y benchmarks publicos |
| DualMind (variante hermana) | ~1,7B | no disponible | Apache 2.0 | en | Entrenado con LogicInference_OA; enfocado a logica formal |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32K | MIT | multilingue | Destilado de razonamiento, ampliamente evaluado en benchmarks |

La comparativa con Qwen3-1.7B y DeepSeek-R1-Distill-Qwen-1.5B se ofrece como referencia de categoria; no se dispone de resultados comparativos de rendimiento para DualMinded en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3 y de trazas de Opus 4.6, puede heredar sesgos de ambos, pero no hay evaluacion publicada.
- Riesgo de alucinacion: inherente a modelos de este tamano; la fase de autocritica puede reducir pero no elimina errores, y no hay validacion independiente de su eficacia.
- Limitaciones de contexto: la longitud de contexto no esta declarada; el entrenamiento uso secuencias de 2048 tokens, por lo que ventanas mayores pueden degradar el rendimiento.
- Limitaciones de idioma: solo ingles declarado; el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3 (Apache 2.0) y de datos de Opus 4.6 cuya procedencia y terminos de uso no se detallan; conviene revisar la cadena de licencias antes de produccion.
- Afirmaciones no verificadas: "ghost imprinting" y capacidades emergentes descritas por el autor sin evidencia publicada; tratar como hipotesis.
- Madurez: 5 likes y 1.878 descargas en el momento de la consulta; ecosistema pequeno y sin evaluaciones de terceros.
- Formato de prompt especifico: requiere el esquema `##USER:` y etiquetas de fase; no es plug-and-play con plantillas de chat estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- GGUF: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Variante DualMind: https://huggingface.co/reaperdoesntknow/DualMind
- Metodologia: https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper metodologia (DOI): https://doi.org/10.57967/hf/8184
- Paper "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Coleccion DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- Dataset Opus-4.6-Reasoning-3000x-filtered: https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Dataset LongWriter-6k: https://huggingface.co/datasets/zai-org/LongWriter-6k
- Ollama: `ollama run reaperdoesntrun/DualMinded-1.7B`
