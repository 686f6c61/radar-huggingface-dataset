# openeurollm/prelude

## Resumen

Prelude 9B es un modelo de lenguaje denso de tipo texto desarrollado por el consorcio OpenEuroLLM, cofinanciado por la Unión Europea. Se trata del primer modelo de una familia en desarrollo y sigue de cerca la arquitectura de Qwen 3, con 9.093.567.488 parámetros según los metadatos del Hub. El modelo se ha entrenado en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens procedentes de una mezcla de 35 idiomas, dominada por el inglés, junto con datos básicos de código y matemáticas.

Su relevancia radica en que es un modelo completamente abierto: se publican el modelo base, las variantes de checkpoint, los datos de entrenamiento, la configuración de entrenamiento y los resultados de evaluación bajo licencia Apache 2.0. Además, incorpora un tokenizador propio de 262.000 tokens (SentencePiece BPE) diseñado para los idiomas oficiales de la UE y otras lenguas europeas. El modelo está preparado para extender el contexto de 4.000 a 256.000 tokens mediante entrenamiento adicional, lo que lo hace adecuado para tareas que requieren ventanas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, basado en Qwen 3 |
| Parametros totales | 9.093.567.488 (9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Entrenado para extender de 4k a 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 35 idiomas europeos: albanés, euskera, bosnio, búlgaro, catalán, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, gallego, alemán, griego, húngaro, islandés, irlandés, italiano, letón, lituano, macedonio, maltés, noruego, polaco, portugués, rumano, serbio, eslovaco, esloveno, español, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que sigue la arquitectura de Qwen 3. Se ha entrenado en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens. La mezcla de datos está dominada por inglés (aproximadamente el 80% del mix de nivel superior incluye textos en inglés, matemáticas y código), mientras que el 20% restante corresponde a textos en los otros idiomas europeos. Los conjuntos de datos que contribuyen al mix son: DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980.000 millones), Multysint/MT (811.000 millones), FinePDFs-edu (284.000 millones), Starcoder (277.000 millones), Olmo-mix (86.000 millones), MegaMath (37.000 millones) y FineMath (11.000 millones). El mix incluye datos web, PDFs extraídos, matemáticas, código, wiki, ciencia y datos traducidos automáticamente de la iniciativa MultiSynt.

El modelo utiliza un tokenizador propio de 262.000 tokens (SentencePiece BPE) diseñado para una tokenización eficiente en todos los idiomas oficiales de la UE y otras lenguas europeas; también existe una variante de 131.000 tokens para estudios de leyes de escala. El entrenamiento se ha realizado de forma abierta, con registro de curvas de pérdida y throughput en Weights & Biases. El modelo está diseñado para extender el contexto de 4.000 a 256.000 tokens mediante entrenamiento adicional. No se mencionan en la información disponible detalles sobre RLHF, DPO ni innovaciones técnicas específicas más allá de la extensión de contexto.

## Capacidades

- Generación de texto en 35 idiomas europeos, con especial énfasis en inglés y lenguas de la UE.
- Capacidades básicas de código y matemáticas, según la composición del dataset de entrenamiento.
- Modelo base (no instruido): no se ha publicado todavía la versión instruct (marcada como WIP).
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información proporcionada.
- No se dispone de información sobre capacidades de visión, audio o modo de pensamiento.
- Extensión de contexto planificada hasta 256.000 tokens.

## Casos de uso

- Investigación y desarrollo de modelos: al ser un modelo completamente abierto con datos, configuración y checkpoints intermedios publicados, es adecuado para estudios de leyes de escala, análisis de datos de entrenamiento y experimentos de fine-tuning reproducible.
- Fine-tuning para idiomas europeos de bajos recursos: el modelo cubre 35 idiomas con un tokenizador específico de 262.000 tokens, lo que facilita adaptaciones para tareas en euskera, catalán, gallego, maltés, islandés y otras lenguas con menor representación en modelos comerciales.
- Generación de texto multilingüe en producción: puede integrarse como modelo base para aplicaciones de redacción, resumen y traducción en entornos europeos donde se requiera cumplimiento de licencia Apache 2.0.
- Procesamiento de documentos largos: con la extensión de contexto prevista hasta 256.000 tokens, es apto para tareas de análisis de PDFs extensos, informes legales o documentación técnica, dado que el mix de entrenamiento incluye FinePDFs.
- Desarrollo de asistentes conversacionales mediante fine-tuning: aunque no hay versión instruct publicada, el modelo base puede adaptarse con SFT para atención al cliente o asistentes internos en múltiples idiomas europeos.
- Investigación en tokenización: el tokenizador propio de 262.000 tokens y su variante de 131.000 permiten estudiar el impacto de la tokenización en el rendimiento multilingüe y en las leyes de escala.
- Reproducibilidad y auditoría de modelos: al publicarse los datos de entrenamiento, los logs de W&B y las evaluaciones, es útil para proyectos que necesitan auditar la procedencia de datos y el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona una estimación oficial. Con 9.093 millones de parámetros, en precisión FP16 se requerirían aproximadamente 18 GB de VRAM; en cuantizaciones de 8 bits, alrededor de 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones orientativas no confirmadas por el autor).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada oficialmente; por tamaño, cabría en GPUs de consumo de gama alta con cuantización, pero no hay datos del autor.
- Opciones de despliegue: no disponible en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prelude 9B | 9,09B | 4k a 256k (extensión) | Apache 2.0 | Hugging Face, datos y checkpoints abiertos |
| Qwen 3 (arquitectura de referencia) | No disponible | No disponible | No disponible | No disponible |
| Alternativas de 9B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa rigurosa con modelos concretos de la misma categoría. La arquitectura sigue a Qwen 3, pero no se han facilitado parámetros, contexto ni licencia de esa familia en la información disponible.

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está optimizado para seguir instrucciones ni para conversación directa; la versión instruct está marcada como trabajo en curso.
- Sesgos conocidos: el mix de entrenamiento está dominado por inglés (aproximadamente 80% del mix de nivel superior), lo que puede infrarepresentar idiomas europeos minoritarios en el rendimiento efectivo.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación en la información disponible.
- Limitaciones de contexto: la extensión a 256.000 tokens está planificada mediante entrenamiento adicional; no se confirma que esté completada en la versión publicada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft; no obstante, deben revisarse las licencias de los datasets de entrenamiento subyacentes (DCLM, Nemotron-CC, HPLT, etc.) para usos concretos.
- Caveat para producción: al no existir versión instruct ni benchmarks publicados, no se recomienda su despliegue directo en producción sin fine-tuning y evaluación previa.
- El tamaño del repositorio (9622,2 GB) indica que incluye múltiples checkpoints y artefactos, no solo los pesos finales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento de progreso: https://huggingface.co/spaces/openeurollm/oellm_progress
- Código y logs: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de W&B: https://wandb.ai/openeurollm-project/baby_9b_dense
- Datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizaciones de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluación: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluación: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluación: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualización de evaluaciones: https://openeurollm.eu/prelude/evals/base
