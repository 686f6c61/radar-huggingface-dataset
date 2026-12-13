# SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104

## Resumen

Chimpu qwen25-1.5b-experimental-20261104 es un adaptador PEFT (LoRA) publicado por SZLHOLDINGS sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`, una versión cuantizada a 4 bits del Qwen2.5-1.5B-Instruct de Alibaba. El adaptador está etiquetado como "ReceiptAgent" y se presenta como un modelo experimental orientado a tareas de agente con "receipts firmados", es decir, artefactos de evaluación y entrenamiento verificables criptográficamente. El repositorio tiene un tamaño de 0,1 GB, coherente con un adaptador LoRA y no con un modelo completo.

El modelo se distribuye bajo licencia Apache 2.0 y declara únicamente el idioma inglés. Su relevancia es limitada y de nicho: se trata de un experimento de la organización SZLHOLDINGS dentro de su familia "Chimpu · line B", con un enfoque metodológico en la trazabilidad (recibos firmados, métricas medidas) más que en capacidades de vanguardia. No hay información pública sobre el dataset de entrenamiento, hiperparámetros del LoRA ni resultados de benchmarks estándar.

La model card está dominada por elementos de presentación (banners SVG, tablas de leaderboard de la organización, badges) y por referencias a artefactos de recibos, pero carece de la información técnica habitual: composición del dataset, número de tokens de entrenamiento, método de alineación o evaluación comparativa. Para un evaluador técnico, esto limita seriamente la utilidad práctica del modelo fuera del contexto experimental del propio autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 1,5B (modelo base); tamano del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Qwen2.5-1.5B-Instruct soporta 32 768 tokens, pero la card no lo confirma para este adaptador) |
| Tipos de cuantizacion | base en bnb-4bit; el adaptador se distribuye en safetensors sin cuantizar |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base en formato bnb-4bit |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros con atención causal estándar. El base empleado es la versión cuantizada a 4 bits de Unsloth, lo que sugiere que el entrenamiento del adaptador se realizó con técnicas de QLoRA o similares para reducir requisitos de memoria. El repositorio solo contiene los pesos del adaptador (0,1 GB), no el modelo fusionado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de RLHF o DPO. La model card menciona un "curriculum" denominado `SZLHOLDINGS/szl-1-doctrine-sft` y un modelo de referencia `SZLHOLDINGS/receiptagent-1.5b-v2-trained`, pero no detalla su contenido. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. El elemento diferencial declarado es el uso de "receipts firmados" (archivos JSON con firma criptográfica) para registrar evaluaciones y entrenamiento, un mecanismo de auditoría más que una innovación arquitectónica.

## Capacidades

- Generación de texto en inglés, heredada del base Qwen2.5-1.5B-Instruct.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 1,5B parámetros.
- Generación de código y matemáticas a nivel de modelo pequeño (sin datos específicos publicados).
- Soporte de tool calling y function calling: no confirmado explícitamente en la card; el base Qwen2.5-Instruct lo soporta, pero el adaptador no lo documenta.
- Capacidades de agente multi-paso: el nombre "ReceiptAgent" sugiere un enfoque agéntico, pero no se detallan herramientas, formato de acciones ni protocolos.
- Multilingüe: limitado a inglés según la etiqueta de idioma.
- Capacidades especiales: no se declaran modos de pensamiento, visión ni audio.

## Casos de uso

- Extracción de datos de recibos y facturas: el nombre del modelo sugiere un uso orientado a procesar documentos de compra y devolver campos estructurados; su tamaño de 1,5B permite ejecución en CPU o GPU modesta, aunque no hay evidencia publicada de precisión en esta tarea.
- Prototipado de agentes de back-office: al ser un adaptador pequeño sobre Qwen2.5-1.5B, sirve para experimentar con flujos de agentes en entornos de bajo coste antes de escalar a modelos mayores.
- Evaluación de pipelines de auditoría: los "receipts firmados" permiten verificar la integridad de los resultados de evaluación en un entorno de investigación, útil para reproducibilidad.
- Clasificación y etiquetado de texto corto: con 1,5B parámetros y contexto moderado, puede emplearse en tareas de clasificación de tickets o correos en inglés.
- Generación de respuestas en asistentes de dominio acotado: fine-tuning adicional sobre el adaptador para un vertical concreto (por ejemplo, atención al cliente de comercio electrónico) es viable con recursos limitados.
- Educación y experimentación con PEFT: el repositorio sirve como ejemplo práctico de cómo publicar un adaptador LoRA con artefactos de auditoría, útil para investigadores que estudian reproducibilidad en modelos pequeños.

## Benchmarks y rendimiento

La model card incluye una tabla "Measured Results" con una única entrada relevante:

| Receipt | Score | State | Model/lane | Curriculum |
|---|---|---|---|---|
| mass-battery-receiptagent_1_5b_v2_trained.json | 4/6 | MEASURED | SZLHOLDINGS/receiptagent-1.5b-v2-trained | SZLHOLDINGS/szl-1-doctrine-sft |

No se especifica qué mide la batería "mass-battery" ni qué seis tareas componen el denominador. No hay resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos. El resto de entradas de la tabla aparecen con guiones ("-") en score y state.

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en 4 bits ocupa aproximadamente 1 GB; el adaptador añade decenas de MB. En FP16, el base de 1,5B requiere unos 3 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; para mayor throughput, RTX 4090 o A100 no aportan ventaja significativa por el tamaño reducido.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU modernas e incluso en CPU con llama.cpp.
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI y transformers con PEFT. Para el adaptador es necesario cargar el base y aplicar el LoRA, o fusionarlo previamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chimpu qwen25-1.5b-experimental-20261104 | 1,5B (base) + LoRA | no disponible | Apache 2.0 | Hugging Face | Adaptador experimental, sin benchmarks estándar |
| Qwen2.5-1.5B-Instruct | 1,5B | 32 768 tokens | Apache 2.0 | Hugging Face | Base del adaptador; benchmarks publicados por Alibaba |
| Llama 3.2 1B Instruct | 1,2B | 128 000 tokens | Llama 3.2 Community License | Hugging Face | Alternativa de tamaño similar con contexto mucho mayor |
| SmolLM2-1.7B-Instruct | 1,7B | 8 192 tokens | Apache 2.0 | Hugging Face | Modelo pequeño de Hugging Face con benchmarks publicados |

La comparación directa es difícil porque el adaptador de SZLHOLDINGS no publica métricas estándar. Frente al Qwen2.5-1.5B-Instruct original, el adaptador añade un fine-tuning específico no documentado; frente a Llama 3.2 1B o SmolLM2-1.7B, carece de la documentación y evaluación que estos sí ofrecen.

## Limitaciones y advertencias

- Ausencia de benchmarks estándar: no hay resultados de MMLU, HumanEval ni GSM8K, lo que impide evaluar su calidad frente a alternativas.
- Documentación insuficiente: no se detalla el dataset, los hiperparámetros del LoRA ni el proceso de alineación.
- Riesgo de alucinación: inherente a un modelo de 1,5B parámetros, especialmente en tareas de extracción de datos estructurados donde la precisión es crítica.
- Idioma: solo se declara inglés; el rendimiento en castellano no está garantizado.
- Contexto: no confirmado en la card; si hereda los 32 768 tokens del base, sigue siendo limitado para documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Estado experimental: la propia card lo etiqueta como "experimental" y "STRICT-DONE", con métricas internas no verificables de forma independiente.
- Los "receipts firmados" son un mecanismo de auditoría del autor, no una garantía de calidad del modelo.
- El nombre "Chimpu" es una denominación de exhibición en quechua; el ID del repositorio no ha cambiado, lo que puede generar confusión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit
- Organización SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/eval_receipt.signed.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/training_receipt.signed.json
- Clave pública del propietario: https://huggingface.co/SZLHOLDINGS/szl-receiptagent-qwen25-1.5b-experimental-20261104/blob/main/receipts/owner_pubkey.json
- Dataset de benchmarks: https://huggingface.co/datasets/SZLHOLDINGS/frontier-54-runs/blob/main/benchmark/mass-battery-receiptagent_1_5b_v2_trained.json
