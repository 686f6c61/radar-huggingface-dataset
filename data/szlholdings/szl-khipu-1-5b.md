# SZLHOLDINGS/SZL-Khipu-1.5B

## Resumen

SZL-Khipu-1.5B es un ajuste fino (fine-tune) del modelo Qwen2.5-1.5B-Instruct desarrollado por SZLHOLDINGS. Su propósito declarado es generar planes de recuperación (retrieval plans) en modo "proposal-only" sobre identificadores (handles) suministrados externamente, dentro de un marco que el autor denomina "governed-agent" y "grounded-only". El modelo se distribuye como checkpoint de investigación y, según su propia model card, tiene la publicación bloqueada (`publication_eligible: false`) y el estado de release bloqueado.

Arquitectura transformer densa heredada de Qwen2.5, con 1.543.714.304 parámetros reales verificados en safetensors. El entrenamiento se realizó mediante QLoRA sobre el modelo base instruct. La ventana de contexto, los idiomas y el resto de especificaciones heredan las del modelo base Qwen2.5-1.5B-Instruct, aunque la model card solo declara inglés de forma explícita.

La relevancia del modelo es limitada y debe interpretarse con cautela: el propio autor documenta un resultado negativo de abstención (2 de 6) que actúa como bloqueante de release, advierte que los recuentos sintéticos de contratos no establecen capacidad amplia ni garantía de rechazo, y subraya que los planes requieren validación y autorización externas. No hay endpoint desplegado ni ejecución autónoma establecida por la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajuste fino QLoRA sobre Qwen2.5-1.5B-Instruct |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct; no confirmada en la card) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; el entrenamiento uso QLoRA) |
| Idiomas soportados | en (ingles, declarado) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso de la familia Qwen2. El ajuste se realizó con QLoRA (quantized low-rank adaptation), técnica que congela los pesos del modelo base en precisión reducida y entrena adaptadores de bajo rango. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores al ajuste.

La model card describe el objetivo como la generación de planes de recuperación "proposal-only" sobre handles suministrados, dentro de un marco "grounded-only" y "governed-agent". El autor incluye un "evidence passport" con hashes SHA-256 de recibos de entrenamiento y evaluación (`training_receipt.signed.json`, `eval_receipt.signed.json`), así como artefactos de reproducibilidad, pero estos documentos no se han verificado en la información proporcionada. No se documentan innovaciones arquitectónicas propias (atención lineal, decodificación especulativa, SSM ni híbridos): se trata de un ajuste estándar sobre el modelo base.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Generación de planes de recuperación (retrieval plans) en modo propuesta sobre handles proporcionados por el usuario.
- Comportamiento "grounded-only": el modelo está orientado a operar sobre evidencia suministrada, no a recuperación autónoma.
- Marco "governed-agent": orientado a flujos con validación y autorización externas.
- Soporte de tool calling / function calling: no confirmado en la información disponible para este fine-tune.
- Capacidades de agente multi-paso: no confirmadas; la card indica que no se establece ejecución autónoma.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Generación de planes de recuperación en pipelines de RAG controlados: el modelo puede proponer secuencias de consulta sobre handles ya suministrados, adecuado porque su entrenamiento se orienta a ese formato "proposal-only" y requiere validación externa antes de ejecutarse.
- Prototipado de agentes gobernados en investigación: sirve para experimentar con el patrón "governed-agent" donde cada plan generado se somete a autorización antes de la ejecución, apropiado por su naturaleza de checkpoint de investigación.
- Evaluación de comportamiento de abstención: útil como banco de pruebas para estudiar cuándo el modelo rechaza generar un plan, dado que el autor documenta explícitamente un resultado de abstención 2/6 y lo trata como bloqueante.
- Experimentación académica sobre fine-tuning QLoRA: el checkpoint y sus recibos firmados permiten reproducir el ajuste sobre Qwen2.5-1.5B-Instruct en entornos con recursos limitados.
- Integración en entornos de desarrollo con transformers: su tamaño (1,5B) y formato safetensors permiten cargarlo en una sola GPU consumer para pruebas de concepto.
- Verificación de integridad de artefactos: los hashes SHA-256 de recibos y manifiestos permiten auditar la procedencia del checkpoint en flujos de cadena de suministro de modelos.
- Generación de texto general en inglés como caso secundario: al derivar de Qwen2.5-1.5B-Instruct, puede usarse para tareas conversacionales básicas, aunque no es su propósito declarado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona un resultado de abstención de 2/6 en una evaluación propia, pero no se aportan métricas comparables ni detalles del conjunto de evaluación. El autor advierte que la pérdida de entrenamiento no es rendimiento en held-out y que los recuentos sintéticos no establecen capacidad amplia.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3-4 GB en fp16 para los 1,54B parámetros, más overhead de activaciones y contexto; en cuantización de 8 bits en torno a 2 GB y en 4 bits en torno a 1-1,5 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; A100, H100 o RTX 4090 son sobredimensionadas para este tamaño y solo tendrían sentido para lotes grandes.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 y superiores, así como en Apple Silicon con memoria unificada.
- Opciones de despliegue: transformers (soporte declarado), text-generation-inference (etiqueta presente en el Hub). No se confirma soporte de vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Khipu-1.5B | 1,54B | no disponible | apache-2.0 | Hugging Face, checkpoint de investigacion con release bloqueado | Fine-tune QLoRA de Qwen2.5-1.5B-Instruct para planes de recuperacion |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (modelo base) | apache-2.0 | Hugging Face, ampliamente adoptado | Modelo base instruct generalista |
| Qwen2.5-1.5B | 1,54B | 32.768 tokens (modelo base) | apache-2.0 | Hugging Face | Variante base sin ajuste instruct |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | apache-2.0 | Hugging Face | Alternativa pequena instruct de Hugging Face |

La comparativa con Qwen2.5-1.5B-Instruct es la más directa, ya que Khipu deriva de él. Las cifras de contexto del modelo base se indican como referencia; la model card de Khipu no las confirma para el fine-tune.

## Limitaciones y advertencias

- El autor declara `publication_eligible: false` y release bloqueado; el modelo no debe tratarse como listo para producción.
- Resultado de abstención 2/6 documentado como bloqueante: el modelo no ofrece garantía de rechazo ante entradas no válidas.
- Los recuentos sintéticos de contratos de entrenamiento no establecen capacidad amplia ni generalización.
- Los planes generados requieren validación y autorización externas; no se establece ejecución autónoma ni endpoint desplegado.
- Riesgo de alucinación inherente a modelos de 1,5B y a fine-tunes sobre datos sintéticos; no se documentan mitigaciones.
- Idioma limitado al inglés declarado; el rendimiento en castellano no está verificado.
- Licencia apache-2.0 permite uso comercial, pero el estado de investigación y los bloqueantes del autor desaconsejan su uso en producción sin evaluación independiente.
- La documentación incluye afirmaciones y marcos propietarios ("doctrine v11", "evidence passport") cuya verificación depende de artefactos externos no auditados en esta ficha.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/tree/7328262402e05b10bffa16cf6446da504b05f666
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Código fuente canónico: https://github.com/szl-holdings/szl-forge/tree/main/khipu
- README revisado del autor: https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu/card/README.md
- Discusión de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12781
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/training_receipt.signed.json
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/eval_receipt.signed.json
- Reproducibilidad (eval-navigate-0): https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/agent-run-2026-07-16/eval-navigate-0.json
- Manifiesto de reproducibilidad: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/repro/MANIFEST.json
- Metadatos de publicación: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B/raw/7328262402e05b10bffa16cf6446da504b05f666/publication.json
