# openeurollm/prelude-base

## Resumen

Prelude 9B base es un modelo de lenguaje denso, solo texto, desarrollado por el consorcio OpenEuroLLM, cofinanciado por la Unión Europea. Se trata del primer miembro de una familia de modelos abiertos que busca ofrecer una alternativa europea con cobertura amplia de lenguas del continente. El modelo sigue de cerca la arquitectura Qwen 3 y ha sido entrenado en el supercomputador Leonardo (CINECA) con hasta 10 billones de tokens procedentes de 35 idiomas, con predominio del inglés, además de datos básicos de código y matemáticas.

Con 9.093.567.488 parámetros (aproximadamente 9B) y una ventana de contexto extendida desde 4k hasta 256k tokens, Prelude 9B base se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones. El proyecto publica de forma totalmente abierta el modelo base, checkpoints intermedios, datos de entrenamiento, configuración de entrenamiento y resultados de evaluación. Su relevancia actual radica en ser una iniciativa de soberanía tecnológica europea con transparencia total en el proceso de entrenamiento, incluyendo el tokenizador propio de 262k de vocabulario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (sigue de cerca Qwen 3) |
| Parametros totales | 9.093.567.488 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Extendido de 4k a 256k tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | 35 idiomas: albanés, vasco, bosnio, búlgaro, catalán, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, gallego, alemán, griego, húngaro, islandés, irlandés, italiano, letón, lituano, macedonio, maltés, noruego, polaco, portugués, rumano, serbio, eslovaco, esloveno, español, sueco, turco y ucraniano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Prelude 9B es un transformer denso que replica de cerca la arquitectura de Qwen 3. El entrenamiento se llevó a cabo en el supercomputador Leonardo (CINECA) durante hasta 10 billones de tokens, con una mezcla de datos dominada por inglés (aproximadamente el 80% del mix incluye textos en inglés, matemáticas y código, mientras que el 20% restante corresponde al resto de idiomas). La composición del dataset incluye DCLM (3,5 billones de tokens), Nemotron-CC (2,5 billones), FinePDFs (1,3 billones), HPLT 3.0 (980 mil millones), Multysint/MT (811 mil millones), FinePDFs-edu (284 mil millones), Starcoder (277 mil millones), Olmo-mix (86 mil millones), MegaMath (37 mil millones) y FineMath (11 mil millones).

El modelo utiliza un tokenizador propio, `openeurollm/tokenizer-256k`, de tipo SentencePiece BPE con un vocabulario de 262k tokens, diseñado para tokenizar de forma eficiente todas las lenguas oficiales de la UE y otras lenguas europeas. Existe también una variante de 131k para estudios de scaling laws. El entrenamiento se estructuró en fases: warmup-stable (pre-annealing) y decay (annealing), con checkpoints intermedios publicados (`pre-anneal` y `post-anneal`). Los logs de entrenamiento, curvas de pérdida y throughput están disponibles en Weights & Biases. No se menciona el uso de RLHF o DPO en la información disponible.

## Capacidades

- Generación de texto en 35 idiomas europeos, con especial énfasis en lenguas de la UE.
- Capacidades básicas de código y matemáticas, entrenadas con datasets como Starcoder, MegaMath y FineMath.
- Ventana de contexto extensible hasta 256k tokens, adecuada para documentos largos.
- Modelo base (no instruct), por lo que no incorpora de forma nativa modos de conversación, tool calling ni razonamiento multi-paso; estas capacidades requerirían fine-tuning posterior (la versión instruct está en desarrollo, `prelude-instruct (WIP)`).
- Tokenizador multilingüe optimizado para lenguas europeas.
- Capacidades de agentes y function calling: no disponible en el modelo base.
- Capacidades de visión o audio: no disponible (modelo solo texto).

## Casos de uso

- **Fine-tuning para dominios específicos europeos**: al ser un modelo base con licencia Apache 2.0 y tokenizador optimizado para 35 lenguas europeas, es adecuado como punto de partida para ajustar modelos especializados en sectores como administración pública, legal o sanidad en idiomas minoritarios (por ejemplo, euskera, gallego, maltés o islandés).
- **Procesamiento de documentos largos**: la ventana de contexto de hasta 256k tokens permite resumir, extraer información o clasificar expedientes, informes técnicos o documentación legal extensa en una sola pasada, sin necesidad de técnicas de chunking.
- **Investigación en scaling laws y transparencia**: al publicarse checkpoints intermedios, datos de entrenamiento y logs completos, es un recurso directo para estudios académicos sobre dinámicas de entrenamiento, mezclas de datos y comportamiento de modelos densos de 9B.
- **Generación de código asistida en pipelines internos**: aunque es un modelo base, sus datos de Starcoder (277 mil millones de tokens) lo hacen útil como base para fine-tuning con instrucciones en tareas de autocompletado o generación de código en entornos corporativos.
- **Traducción automática y multilingüismo**: con cobertura de 35 idiomas y un tokenizador diseñado para lenguas europeas, sirve como base para sistemas de traducción o normalización de texto entre pares de lenguas de la UE.
- **Evaluación comparativa de modelos abiertos**: al ofrecer resultados de evaluación públicos (dashboards, `prelude-base-eval-scores`, JudgeArena), permite a equipos de investigación reproducir y comparar el rendimiento frente a otros modelos abiertos de tamaño similar.
- **Despliegue soberano en infraestructura europea**: para organizaciones que requieren que los modelos se entrenen y operen bajo marcos regulatorios europeos, Prelude ofrece una alternativa con trazabilidad completa del proceso de entrenamiento y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enlaza a dashboards de evaluación (`openeurollm/prelude-evaluations`), al dataset de puntuaciones (`openeurollm/prelude-base-eval-scores`) y a visualizaciones en `openeurollm.eu/prelude/evals/base`, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (FP16/BF16): aproximadamente 18-20 GB para los 9.093 millones de parámetros, más overhead de activaciones y KV cache.
- En cuantización de 8 bits: aproximadamente 9-10 GB de VRAM.
- En cuantización de 4 bits: aproximadamente 5-6 GB de VRAM, lo que permite ejecución en GPUs de consumo como RTX 4080/4090 (16-24 GB) o incluso RTX 3090.
- GPU recomendadas para producción: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia con cuantización.
- Con contexto de 256k tokens, el KV cache incrementa significativamente los requisitos de memoria; se recomienda planificar despliegues con GPUs de 40-80 GB para aprovechar la ventana completa.
- Opciones de despliegue: al usar formato safetensors y arquitectura compatible con Qwen 3, es desplegable con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión). No se especifican opciones concretas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Prelude 9B base | ~9B (denso) | 4k-256k | Apache 2.0 | Hugging Face, checkpoints intermedios, datos y logs abiertos |
| Qwen 3 (variantes ~8-9B) | ~8-9B | Hasta 128k (según variante) | Apache 2.0 (según variante) | Hugging Face |
| Llama 3.1 8B | 8B (denso) | 128k | Llama 3.1 Community License | Hugging Face |
| Gemma 2 9B | 9B (denso) | 8k | Gemma Terms of Use | Hugging Face |

La principal diferencia de Prelude frente a estos modelos es su enfoque en 35 lenguas europeas con un tokenizador específico de 262k tokens, su transparencia total (datos, logs, checkpoints) y su contexto extensible hasta 256k. Qwen 3 y Llama 3.1 ofrecen versiones instruct listas para uso conversacional, mientras que Prelude base requiere fine-tuning para esas tareas (la versión instruct está en desarrollo).

## Limitaciones y advertencias

- Es un modelo base, no instruct: no está alineado para conversación, tool calling ni seguimiento de instrucciones; su uso directo en productos conversacionales producirá resultados pobres sin fine-tuning.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la información disponible.
- El mix de entrenamiento está dominado por inglés (80%), por lo que el rendimiento en lenguas minoritarias europeas puede ser inferior al del inglés, a pesar de la cobertura declarada de 35 idiomas.
- El tamaño del repositorio (9622.2 GB) indica que incluye múltiples checkpoints y artefactos; descargar el repositorio completo no es necesario para usar el modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo no incluye garantías ni soporte.
- No se dispone de datos sobre sesgos específicos, evaluaciones de seguridad o comportamiento en contextos sensibles.
- La ventana de 256k requiere hardware significativo para aprovecharse; en GPUs de consumo habrá que limitar el contexto.
- La versión instruct está marcada como WIP (en desarrollo), por lo que no está disponible para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-base
- Checkpoint pre-anneal: https://huggingface.co/openeurollm/prelude-base/tree/pre-anneal
- Checkpoint post-anneal: https://huggingface.co/openeurollm/prelude-base/tree/post-anneal
- Tokenizador: https://huggingface.co/openeurollm/tokenizer-256k
- Seguimiento de progreso OpenEuroLLM: https://huggingface.co/spaces/openeurollm/oellm_progress
- Código y logs de autoexperimentos: https://github.com/OpenEuroLLM/oellm-autoexp/
- Run de Weights & Biases: https://wandb.ai/openeurollm-project/baby_9b_dense
- Recolección de datos de entrenamiento: https://github.com/OpenEuroLLM/training-data-collection/blob/main/baby/README.md
- Empaquetador de datos: https://github.com/OpenEuroLLM/training-data-packer/
- Visualizaciones de datos: https://openeurollm.eu/prelude/data/collection
- Dashboards de evaluación: https://huggingface.co/spaces/openeurollm/prelude-evaluations
- Puntuaciones de evaluación: https://huggingface.co/datasets/openeurollm/prelude-base-eval-scores
- Framework de evaluación: https://github.com/OpenEuroLLM/oellm-eval/
- JudgeArena: https://github.com/OpenEuroLLM/JudgeArena
- Visualización de evaluaciones base: https://openeurollm.eu/prelude/evals/base
