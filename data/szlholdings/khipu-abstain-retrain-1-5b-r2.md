# SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2

## Resumen

Amawta abstain-retrain-1.5b-r2 (identificador de repositorio `khipu-abstain-retrain-1.5b-r2`) es un adaptador PEFT entrenado mediante QLoRA sobre el modelo base Qwen2.5-1.5B-Instruct, desarrollado por SZL Holdings dentro de su familia denominada Amawta (línea C). El adaptador está diseñado para un comportamiento de "abstención" (*abstain*) en el contexto de agentes gobernados, con una política declarada de "solo propuesta" (*proposal-only*) y uso restringido a investigación. La model card lo etiqueta explícitamente como artefacto no elegible para publicación ni para autonomía.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-1.5B-Instruct, con 1.543.714.304 parámetros totales según los pesos en safetensors del repositorio. El adaptador se distribuye como pesos PEFT (QLoRA) que deben fusionarse con el modelo base para su uso en inferencia; el repositorio incluye además recibos de evaluación y de fusión en formato JSON.

Su relevancia es acotada: no es un modelo de propósito general competitivo, sino un artefacto de investigación sobre comportamiento de abstención en pipelines de agentes con gobernanza. La información pública disponible es escasa en cuanto a métricas, datos de entrenamiento y detalles del currículo, y la propia model card declara `publication_eligible: false`, lo que limita su uso como referencia técnica más allá del estudio del adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct), adaptador PEFT QLoRA |
| Parametros totales | 1.543.714.304 (pesos en safetensors del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct; no confirmada en la card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; se menciona una fusión fp16 en los recibos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); requiere fusion con el modelo base para inferencia completa |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo QLoRA sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. El repositorio contiene los pesos del adaptador en safetensors (6,3 GB de tamaño total del repo, incluyendo assets y recibos) y recibos de entrenamiento, fusión y evaluación en JSON (`training_receipt.json`, `merge_receipt.json`, `eval_measured.json`, `eval_verified_2026-09-13.json`). La card indica que existe una fusión fp16 del adaptador sobre el modelo base, reconstruida el 2026-09-13 y etiquetada como `merged/khipu-abstain-retrain-1.5b-r2-fixed`.

No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La nomenclatura "abstain-retrain" y las etiquetas `governed-agent` y `proposal-only` sugieren un entrenamiento orientado a que el modelo se abstenga de responder o de actuar en condiciones no autorizadas dentro de un pipeline de agente, pero la card no detalla el currículo ni la metodología concreta. Tampoco se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención (*abstain*) bajo condiciones restringidas, según la nomenclatura del adaptador; la card no especifica el mecanismo exacto.
- Integración en pipelines de agentes gobernados (`governed-agent`), con política declarada de "solo propuesta" (`proposal-only`), es decir, orientado a proponer acciones sin ejecutarlas de forma autónoma.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se confirma explícitamente para el adaptador).
- Razonamiento multi-paso y agentes autónomos: la card declara `autonomy_eligible: false`, por lo que el uso autónomo está explícitamente desaconsejado.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la card.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre abstención en agentes: el adaptador permite estudiar cómo un modelo pequeño de 1,5B se comporta cuando debe declinar responder o actuar ante condiciones no autorizadas, dentro de un marco de gobernanza declarado.
- Evaluación de pipelines proposal-only: útil para prototipar sistemas en los que el modelo solo genera propuestas y un componente externo decide la ejecución, reduciendo el riesgo de acciones no supervisadas.
- Reproducción de experimentos con QLoRA: el repositorio incluye recibos de entrenamiento y fusión que permiten reproducir el proceso de adaptación sobre Qwen2.5-1.5B-Instruct en hardware modesto.
- Docencia y formación en gobernanza de IA: como ejemplo didáctico de artefacto con restricciones explícitas de publicación y autonomía, útil para discutir políticas de despliegue.
- Pruebas de integración de adaptadores PEFT: sirve para validar flujos de carga de adaptadores, fusión fp16 y evaluación con harness propios antes de escalar a modelos mayores.
- Análisis comparativo de linajes de adaptadores: la familia Amawta (línea C) y la referencia a `SZLHOLDINGS/SZL-Khipu-1.5B` permiten estudiar la evolución de adaptadores sucesivos sobre una misma base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card referencia recibos de evaluación (`eval_measured.json`, `eval_verified_2026-09-13.json`) y un fichero de batería de pruebas (`mass-battery-khipu_r2_v2_trained.json`), pero las puntuaciones aparecen como "-" en la tabla de resultados medidos y no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador solo requiere unos pocos cientos de MB adicionales sobre el modelo base; la inferencia completa en fp16 del modelo de 1,5B requiere aproximadamente 3-4 GB de VRAM, y en cuantización de 4 bits puede reducirse a menos de 1,5 GB (estimación basada en el tamaño de parámetros, no confirmada en la card).
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 4090); para entrenamiento o fusión se recomienda al menos una RTX 3090/4090 o una A100/H100 si se escala el pipeline.
- Cabe en GPU consumer: sí, con holgura, dado el tamaño de 1,5B parámetros.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la librería `peft` sobre el modelo base; para servirlo se puede fusionar y exportar a formatos estándar y usar vLLM, TGI, llama.cpp u Ollama, aunque la card no documenta ninguno de estos flujos de forma explícita.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo de 1,5B en una GPU moderna se esperan decenas de tokens por segundo, pero no hay mediciones publicadas en la card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| khipu-abstain-retrain-1.5b-r2 (este) | 1,5B (adaptador PEFT) | No disponible | Apache 2.0 | Hugging Face, 474 descargas | Adaptador de investigación, `publication_eligible: false` |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Hugging Face, ampliamente adoptado | Modelo base; capacidades generales de instrucción |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens (según documentación pública de Qwen) | Apache 2.0 | Hugging Face | Alternativa más ligera para entornos con VRAM muy limitada |
| Llama 3.2 1B Instruct | 1,2B | 128.000 tokens (según documentación pública de Meta) | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con licencia más restrictiva |

Nota: los datos de contexto de los modelos comparativos provienen de su documentación pública y no de la información proporcionada en esta ficha; verificar antes de usarlos en producción.

## Limitaciones y advertencias

- La model card declara `publication_eligible: false` y `autonomy_eligible: false`: el artefacto no está pensado para publicación ni para uso autónomo en producción.
- Uso restringido a investigación (`research-only` según las etiquetas); aunque la licencia es Apache 2.0, las restricciones declaradas por el autor deben respetarse.
- Idiomas: solo inglés según el campo `language` de la card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros; la abstención declarada no está cuantificada con métricas públicas en la información disponible.
- Sesgos conocidos: no documentados en la card; se heredan los del modelo base Qwen2.5-1.5B-Instruct, no evaluados aquí.
- Limitaciones de contexto: no se especifica la longitud de contexto efectiva del adaptador; se asume la del modelo base, pero no está confirmada.
- El repositorio incluye una cantidad considerable de metadatos internos (doctrina, linajes, recibos) que no constituyen documentación técnica verificable de rendimiento.
- La fusión fp16 referenciada (`merged/khipu-abstain-retrain-1.5b-r2-fixed`) debe validarse antes de su uso, ya que la card no detalla su proceso de verificación más allá de la fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2
- Modelo base: https://huguyenface.co/Qwen/Qwen2.5-1.5B-Instruct (corregido: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct)
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub: https://github.com/szl-holdings
- Recibo de evaluación medido: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_measured.json
- Recibo de evaluación verificado (2026-09-13): https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/eval_verified_2026-09-13.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/training_receipt.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-abstain-retrain-1.5b-r2/blob/main/merge_receipt.json
- Batería de pruebas (dataset): https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs
