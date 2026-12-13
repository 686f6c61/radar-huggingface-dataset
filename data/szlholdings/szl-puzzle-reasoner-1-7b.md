# SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B

## Resumen
SZL-Puzzle-Reasoner-1.7B es un adaptador LoRA (QLoRA con rsLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No es un modelo entrenado desde cero, sino un ajuste fino supervisado (SFT) orientado a la resolución de puzles de razonamiento, entrenado sobre el dataset propio SZLHOLDINGS/reasoning-puzzles-sft-v1. El adaptador se distribuye en formato PEFT (safetensors) y requiere cargar el modelo base para su uso.

El entrenamiento documentado en la model card es muy acotado: 242 filas de datos, 300 pasos, batch 2x4, longitud máxima de secuencia 1536, learning rate 1e-4 y aproximadamente 9,7 épocas sobre un único nodo con GPU NVIDIA RTX A6000. La pérdida de entrenamiento registrada es de 0,182. El resultado es un adaptador pequeño (repo de 0,1 GB) pensado como experimento de "resurrección" de un modelo base pequeño, no como un modelo de propósito general.

Su relevancia es limitada y muy específica: sirve como ejemplo de adaptación de bajo coste de Qwen3-1.7B para tareas de razonamiento estructurado, y como artefacto reproducible con recibos de entrenamiento y evaluación publicados. No debe confundirse con un modelo de razonamiento de gran escala; sus capacidades reales están acotadas por el tamaño del base (1,7B parámetros) y por el volumen mínimo del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA (rsLoRA) sobre q/k/v/o y gate/up/down |
| Parametros totales | 1,7B en el modelo base; el adaptador LoRA añade un conjunto reducido de parámetros (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens durante el entrenamiento; contexto nativo del base Qwen3-1.7B no disponible en la informacion proporcionada |
| Tipos de cuantizacion | base cargado en 4-bit durante el entrenamiento (QLoRA); cuantizaciones de inferencia no documentadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento
El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El ajuste emplea QLoRA: el base se carga en 4 bits y se entrenan adaptadores rsLoRA de rango 16 y alpha 32 insertados en las proyecciones de atención (q, k, v, o) y en las capas MLP (gate, up, down). La semilla documentada es 20260721 y el esquema de entrenamiento es 300 pasos con batch efectivo de 8 (2x4), learning rate 1e-4 y longitud máxima de secuencia 1536.

Los datos de entrenamiento provienen de SZLHOLDINGS/reasoning-puzzles-sft-v1 (train.jsonl, sha256 a36c52576e0f02cf...), con 242 filas y aproximadamente 9,69 épocas. El entrenamiento se ejecutó en un nodo con GPU RTX A6000 (49.140 MiB) y duró 458,6 segundos, con pérdida final de 0,182. No se documenta RLHF, DPO ni innovaciones de decodificación; el proceso es un SFT estándar sobre un corpus pequeño.

## Capacidades
- Generación de texto conversacional (pipeline text-generation) sobre el base Qwen3-1.7B.
- Razonamiento sobre puzles y problemas estructurados, objetivo declarado del ajuste.
- Herencia de las capacidades del base Qwen3-1.7B (generación, código básico, matemáticas elementales), aunque no se documentan métricas específicas.
- Soporte de tool calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo thinking, visión, audio): no documentadas.

## Casos de uso
- Experimentación académica con QLoRA: el adaptador sirve como referencia reproducible de ajuste de bajo coste sobre Qwen3-1.7B, con recibos de entrenamiento y evaluación publicados.
- Prototipado de resolución de puzles: para validar pipelines de razonamiento estructurado en entornos de investigación con recursos limitados, dado el reducido tamaño del adaptador.
- Evaluación de técnicas rsLoRA: permite comparar rango 16 frente a otras configuraciones sobre el mismo base y dataset.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuar entrenándose con nuevos corpus específicos.
- Demostraciones docentes: ilustra el flujo completo QLoRA (carga 4-bit, adaptadores, recibos) en un caso real con GPU consumer/prosumer.
- Pruebas de integración con la librería PEFT: útil para verificar la carga de adaptadores sobre Qwen3-1.7B en pipelines de text-generation.

## Benchmarks y rendimiento
La model card documenta una evaluación propia ("estate-battery-6probe") con resultado 4/6 (4 aciertos de 6 sondas), ejecutada en RTX A6000. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Conjunto de evaluación | Resultado | Filas | Notas |
|---|---|---|---|
| estate-battery-6probe | 4/6 | 6 | Medido en RTX A6000; sin comparación con otros modelos |
| Entrenamiento (loss) | 0,182 | 242 | 300 pasos, ~9,69 épocas |

## Requisitos de hardware
- VRAM estimada para inferencia: el base Qwen3-1.7B en 4 bits ocupa del orden de 1-2 GB; en FP16, alrededor de 3,5-4 GB. El adaptador añade una cantidad marginal.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para el base en cuantización; el entrenamiento documentado usó RTX A6000 (48 GB).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores, siempre que se cuantice el base.
- Opciones de despliegue: PEFT + transformers; llama.cpp/Ollama requerirían fusionar el adaptador con el base y convertir a GGUF (no documentado). vLLM y TGI no documentados para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Puzzle-Reasoner-1.7B | 1,7B + adaptador LoRA | 1536 (entrenamiento) | apache-2.0 | Hugging Face | Adaptador específico para puzles; evaluación propia 4/6 |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible | apache-2.0 | Hugging Face | Modelo base sin ajuste; capacidades generales |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1,7B + LoRA | variable | variable | Hugging Face | Comparación no disponible por falta de datos |

## Limitaciones y advertencias
- Dataset de entrenamiento muy reducido (242 filas) y solo 300 pasos: riesgo alto de sobreajuste y de generalización limitada fuera del dominio de puzles.
- No hay datos publicados sobre sesgos, alucinación o robustez; el adaptador hereda los sesgos del base Qwen3-1.7B.
- Contexto de entrenamiento limitado a 1536 tokens; usos con contextos más largos no están validados.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe.
- La model card indica explícitamente "Not deployed; training completion is not deployment approval": no hay validación para producción.
- Evaluación propia de solo 6 sondas (4/6), insuficiente para inferir calidad general.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de benchmarks estándar desaconseja su uso en producción sin evaluación adicional.
- El nombre "1.7B" se refiere al base; el adaptador en sí es un conjunto de pesos LoRA de pequeño tamaño.

## Enlaces
- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/reasoning-puzzles-sft-v1
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
- Recibos de evaluación y entrenamiento: disponibles en el propio repositorio del modelo (evaluations/estate-battery-6probe.json, training_receipt.json, training_receipt.unsloth.json)
