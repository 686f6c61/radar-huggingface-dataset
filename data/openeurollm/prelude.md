# openeurollm/prelude

## Resumen

Prelude 9B es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, cofinanciado por la Unión Europea. Se trata del primer modelo de una familia y sigue de cerca la arquitectura de Qwen 3, con 9.093.567.488 parámetros totales y entrenamiento de hasta 10 billones de tokens en el supercomputador Leonardo (CINECA). Su entrenamiento cubre 35 idiomas con un fuerte sesgo europeo, además de conjuntos básicos de código y matemáticas.

El modelo destaca por su carácter completamente abierto: se publican el modelo base, las variantes intermedias (pre-anneal y post-anneal), los datos de entrenamiento, la configuración de entrenamiento y los resultados de evaluación. Utiliza un tokenizador propio SentencePiece BPE de 262.000 tokens diseñado para tokenizar de forma eficiente todas las lenguas oficiales de la UE y otras lenguas europeas. La licencia es Apache 2.0.

La relevancia actual radica en que Prelude 9B es una pieza clave de la soberanía tecnológica europea en IA: un modelo de gran tamaño entrenado íntegramente en infraestructura europea, con datos y metodología transparentes, que busca ofrecer una alternativa abierta y multilingüe a los modelos dominantes. La versión instruct está en desarrollo (WIP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, siguiendo de cerca la arquitectura Qwen 3 |
| Parametros totales | 9.093.567.488 (9B) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | Entrenado para extensión de 4k a 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 35 idiomas (en, es, fr, de, pt, it, pl, el, nl, tr, ro, hu, uk, cs, sv, bg, fi, ca, hr, sk, da, lt, bs, sl, nb, sr, sq, lv, lvs, mk, is, mt, gl, eu, ekk, et, ga, als, nn, ltg) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que sigue de cerca la arquitectura de Qwen 3. Se entrenó en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens, con una mezcla de datos dominada por inglés (80% del mix de entrenamiento, incluyendo matemáticas y código) y un 20% de textos en el resto de idiomas. La mezcla incluye datos web, PDFs extraídos, matemáticas, código, wiki, ciencia y datos traducidos automáticamente de la iniciativa MultiSynt.

Los conjuntos de datos que contribuyen al mix son: DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980 mil millones), Multysint/MT (811 mil millones), FinePDFs-edu (284 mil millones), Starcoder (277 mil millones), Olmo-mix (86 mil millones), MegaMath (37 mil millones) y FineMath (11 mil millones). El modelo fue entrenado para habilitar la extensión de contexto de 4k a 256k tokens. El tokenizador es propio: un SentencePiece BPE de 262.000 tokens diseñado para eficiencia en todas las lenguas oficiales de la UE y otras europeas, con una variante adicional de 131.000 tokens para leyes de escalado. El entrenamiento se realizó de forma abierta, con registros de pérdida y rendimiento en Weights & Biases.

## Capacidades

- Generación de texto en 35 idiomas, con especial cobertura de lenguas europeas.
- Capacidades básicas de código y matemáticas (entrenado con Starcoder, MegaMath y FineMath).
- Extensión de contexto entrenada de 4k a 256k tokens.
- Modelo base: no incluye ajuste por instrucciones ni RLHF (la versión instruct está en desarrollo).
- Capacidades de razonamiento limitadas al ser un modelo base sin post-entrenamiento de instrucciones.
- No dispone de visión, audio ni otras modalidades (modelo solo texto).
- Soporte de tool calling y agentes: no disponible en la versión base.

## Casos de uso

- Investigación en IA abierta: el modelo sirve como base reproducible para estudiar leyes de escalado, dinámicas de entrenamiento y composición de mezclas de datos, ya que se publican checkpoints intermedios y registros completos de entrenamiento.
- Desarrollo de modelos ajustados para lenguas europeas de bajos recursos: al cubrir 35 idiomas con un tokenizador específico, se puede hacer fine-tuning para tareas concretas en lenguas como euskera, gaélico, maltés o letón.
- Generación de texto multilingüe en aplicaciones de contenido: el modelo base puede completar y generar texto coherente en 35 idiomas, útil en pipelines de aumento de datos o generación de borradores.
- Investigación en extensión de contexto: al estar entrenado para pasar de 4k a 256k tokens, sirve para estudiar técnicas de extensión de ventana y su impacto en tareas de contexto largo.
- Base para ajuste de instrucciones: el consorcio planea una versión instruct; la versión base permite a equipos externos aplicar sus propios SFT y DPO para dominios específicos.
- Evaluación comparativa de modelos europeos: con resultados de evaluación públicos (dashboards y scores), se puede usar como referencia en estudios comparativos de rendimiento entre modelos abiertos europeos.
- Experimentación en matemáticas y código básico: la inclusión de MegaMath, FineMath y Starcoder permite evaluar capacidades incipientes en razonamiento numérico y programación antes de aplicar post-entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El consorcio mantiene dashboards de evaluación y un conjunto de datos de scores (enlaces en la sección de enlaces), pero los valores concretos no aparecen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo denso de 9B en FP16 se requieren aproximadamente 18 GB de VRAM; en cuantización de 8 bits, unos 9-10 GB; en 4 bits, unos 5-6 GB (estimaciones estándar, no datos oficiales).
- GPU recomendadas: A100 40GB/80GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para FP16 en una sola GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (FP16) y en GPUs con 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers (formato safetensors). No se especifican opciones oficiales en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prelude 9B | 9B (denso) | 256k (entrenado 4k→256k) | Apache 2.0 | Hugging Face (base, pre-anneal, post-anneal) |
| Qwen 3 8B | ~8B (denso) | 128k | Apache 2.0 | Hugging Face |
| Llama 3.1 8B | 8B (denso) | 128k | Llama 3.1 Community | Hugging Face |
| Gemma 2 9B | 9B (denso) | 8k | Gemma Terms | Hugging Face |

Nota: los datos de contexto y licencia de los modelos comparables son de conocimiento general; el rendimiento comparativo no está disponible en la información proporcionada. Prelude 9B se distingue por su cobertura de 35 idiomas europeos y su transparencia total (datos, checkpoints y logs abiertos), frente a modelos con menos idiomas o licencias más restrictivas.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones multi-turno sin post-entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; mayor en un modelo base sin RLHF.
- Sesgos conocidos: la mezcla de datos está dominada por inglés (80%), lo que puede infrarepresentar matices culturales y lingüísticos de las lenguas europeas minoritarias.
- Limitaciones de idioma: aunque cubre 35 idiomas, el rendimiento en lenguas de bajos recursos (p. ej., euskera, gaélico, maltés) será previsiblemente inferior al inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial sin restricciones significativas, pero el modelo base no está optimizado para producción directa.
- Caveat para producción: la versión instruct está en desarrollo (WIP); para aplicaciones reales se recomienda esperar a esa versión o aplicar un ajuste propio.
- El tamaño del repositorio (9622,2 GB) indica que incluye múltiples checkpoints y artefactos; la descarga completa no es práctica para inferencia, hay que seleccionar los archivos necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude
- Modelo base: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento de progreso OpenEuroLLM: https://huggingface.co/spaces/openeurollm/oellm_progress
- Código y logs de entrenamiento: https://github.com/OpenEuroLLM/oellm-autoexp/
- Ejecución en Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Recolección de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/tree/main/baby
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizaciones de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluación: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Scores de evaluación: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Herramienta de evaluación: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualización de evaluaciones: https://openeurollm.eu/prelude/evals/base
