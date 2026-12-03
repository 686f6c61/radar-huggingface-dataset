# Softsasi/Commerce-1-Order-AI

## Resumen

Commerce-1-Order-AI es un adaptador LoRA de 8B parámetros desarrollado por Softsasi, especializado en automatización de pedidos, atención al cliente y reservas para cadenas de reparto de comida y comercio electrónico multivendedor. Se construye sobre el modelo base Qwen3-8B (en su variante cuantizada de Unsloth) y se entrena con QLoRA para emitir acciones deterministas en formato `<tool_call>` JSON, calcular importes exactos en taka bangladesí (BDT) y aplicar reglas de negocio sobre stock, horarios y cancelaciones.

El modelo está diseñado específicamente para el mercado de Bangladés y opera en tres registros lingüísticos: inglés, bengalí nativo (script bangla) y banglish (bengalí romanizado). Esta combinación lo hace relevante para despliegues de comercio conversacional en una región donde los usuarios alternan entre idiomas en una misma conversación, manteniendo al mismo tiempo un esquema JSON estricto para la integración con backends.

La relevancia actual reside en su enfoque de "agente de pedidos" con salvaguardas explícitas: ventana de cancelación de 5 minutos, bloqueo de SKUs sin stock, horario de servicio de 11:00 a 23:00 y escalado a humano ante alergias o débitos duplicados. El adaptador se distribuye bajo licencia Apache-2.0 y el autor publica también una versión GGUF Q4_K_M (5,03 GB) para Ollama y llama.cpp, además de una demo ZeroGPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/QLoRA sobre base cuantizada en 4 bits NF4 |
| Parámetros totales | 8,2B (modelo base Qwen3-8B); adaptador LoRA entrenado con r=16 sobre las 7 capas lineales |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.536 tokens durante el entrenamiento; el modelo base Qwen3-8B soporta contexto nativo mayor (no especificado en la información disponible para este adaptador) |
| Tipos de cuantización | Base en 4-bit NF4 durante el entrenamiento; GGUF Q4_K_M publicado por el autor (5,03 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés (en), bengalí (bn) y banglish (bengalí romanizado) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3-8B, un transformer decoder-only de 36 capas y dimensión oculta 4096. El ajuste fino se realizó con QLoRA en precisión 4-bit NF4, con rango LoRA r=16, `lora_alpha=32`, `lora_dropout=0.05` y adaptadores aplicados a las siete capas lineales. El entrenamiento se ejecutó en una única NVIDIA Tesla T4 de 15 GiB (pico de 11,43 GiB) usando Unsloth, con 45 pasos, contexto de 1.536 tokens, batch efectivo de 8, LR coseno de 2e-4 y 6 pasos de calentamiento.

El conjunto de datos de entrenamiento consta de 1.600 conversaciones de entrenamiento y 80 de evaluación, con 3.386 llamadas `<tool_call>` JSON validadas y una media de 7,0 turnos por conversación. La versión pública del dataset (v1.1) amplía a 1.800 conversaciones de entrenamiento y 100 de evaluación, con 3.826 llamadas validadas e incorpora las herramientas `update_cart` y `remove_from_cart`. El contenido está anclado en 101 platos y políticas reales de un menú de restaurante. No se documenta en la información disponible el uso de RLHF o DPO; el entrenamiento es supervisado sobre pares conversación-acción.

## Capacidades

- Generación de texto conversacional multi-turno orientada a pedidos, reservas y soporte al cliente.
- Emisión de acciones estructuradas `<tool_call>` JSON para `add_to_cart`, `update_cart`, `remove_from_cart`, `apply_coupon`, `place_order`, `track_order`, `cancel_order`, `search_products`, `book_table` y `escalate_to_human`.
- Cálculo determinista de subtotales, cupones y cargos de envío en BDT.
- Soporte trilingüe: inglés, bengalí nativo y banglish romanizado, manteniendo el esquema JSON estricto en los tres casos.
- Enrutador NLU estructurado que extrae `intent`, `language`, `items`, `delivery_info`, `payment_method` y `tool_suggestion` como JSON.
- Gestión de métodos de pago: COD, bKash, Nagad, Rocket, Upay, Visa/Mastercard y monedero.
- Salvaguardas de negocio: bloqueo de SKUs sin stock con alternativas, horario de servicio 11:00–23:00, ventana de cancelación de 5 minutos y escalado a humano.
- Seguimiento de pedidos por ID o número de teléfono.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada en cadenas de reparto: el modelo gestiona conversaciones multi-turno en inglés, bengalí y banglish, resolviendo platos del menú y emitiendo llamadas `add_to_cart` o `place_order` con JSON validado que el backend puede ejecutar directamente.
- Integración en webhooks de pedidos: el enrutador NLU extrae intención, idioma, ítems, dirección, teléfono y método de pago como JSON estricto, lo que permite conectarlo a pasarelas de pago como bKash, Nagad o COD sin postprocesado frágil.
- Reserva de mesas en restaurantes: mediante `book_table`, el modelo aplica el horario de servicio 11:00–23:00 y valida los datos de reserva antes de confirmar.
- Seguimiento de pedidos en soporte de primer nivel: con `track_order` por ID o teléfono, el agente responde consultas de estado sin intervención humana y escala cuando detecta incidencias.
- Gestión de cancelaciones con reglas de negocio: aplica la ventana de 5 minutos antes de cocina y deriva a `escalate_to_human` los pedidos ya en preparación o con débitos duplicados.
- Comercio electrónico multivendedor: resuelve SKUs, bloquea productos sin stock con `search_products` y ofrece alternativas cercanas, útil en catálogos con inventario volátil.
- Filtrado de seguridad alimentaria: detecta consultas sobre alergias graves y las marca para revisión inmediata de chef o humano, reduciendo riesgo operativo.
- Localización de chatbots para Bangladés: al cubrir banglish además de bengalí nativo, permite desplegar asistentes conversacionales que entienden la forma real en que los usuarios escriben en la región.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Trilingual Autonomous Ordering & Tool Calling | Commerce-1-Order-AI-Dataset (validation) | Validation Loss (Step 30) | 0,1258 |
| Trilingual Autonomous Ordering & Tool Calling | Commerce-1-Order-AI-Dataset (validation) | Training Loss (Step 33) | 0,0538 |

Progresión de pérdida reportada: training loss de 1,9767 (paso 1) a 0,0538 (paso 33), con norma de gradiente de 2,355 a 0,203; validation loss de 0,42558 (paso 15) a 0,1258 (paso 30). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia del adaptador: requiere cargar el modelo base Qwen3-8B junto con el adaptador PEFT; en bf16 el base ocupa aproximadamente 16 GB, por lo que se recomienda GPU con 24 GB o más (RTX 4090, A10G, L4, A100).
- Cuantización 4-bit del base: permite ejecución en GPUs de 12–16 GB (RTX 4080, RTX 4070 Ti, Tesla T4), aunque el entrenamiento del autor usó T4 con pico de 11,43 GiB.
- Versión GGUF Q4_K_M (5,03 GB): cabe en GPUs consumer de 8 GB (RTX 3060 Ti, RTX 4060) y en CPU con llama.cpp u Ollama.
- Despliegue: transformers + PEFT (referencia del autor), llama.cpp u Ollama para el GGUF, TGI (etiqueta `text-generation-inference` en el repo) y vLLM para el base con adaptador cargado.
- Latencia y throughput: no disponibles en la información proporcionada.
- Demo: espacio ZeroGPU publicado por el autor, útil para pruebas sin infraestructura propia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Commerce-1-Order-AI | 8,2B (base) + LoRA r=16 | 1.536 en entrenamiento | Pedidos, reservas y tool calling trilingüe (en/bn/banglish) | Apache-2.0 | HF: adaptador, GGUF Q4_K_M y demo ZeroGPU |
| Qwen3-8B (base) | 8,2B | Contexto nativo de Qwen3-8B (no detallado aquí) | Modelo generalista multilingüe | Apache-2.0 | HF oficial |
| Neural-1-Verify (Softsasi) | 1,5B | No disponible | Verificación de hechos y afirmaciones | No disponible en la información | HF: `Softsasi/Neural-1-Verify` |
| Insight-1-ERP-Analytics (Softsasi) | 4B | No disponible | BI de ERP, forense Benford y Text-to-SQL | No disponible en la información | HF: LoRA, GGUF y demo |

La comparación con alternativas de la misma categoría (agentes de pedidos para comercio) no está disponible en la información proporcionada; los modelos listados son del mismo autor y distinto dominio.

## Limitaciones y advertencias

- El adaptador está anclado a un menú de 101 platos y a políticas concretas; su comportamiento fuera de ese dominio no está validado y puede degradarse.
- El contexto de entrenamiento es de 1.536 tokens, muy inferior al nativo de Qwen3-8B; conversaciones largas pueden exceder lo visto durante el ajuste.
- Riesgo de alucinación en importes, IDs de producto o estados de pedido si el backend no valida el JSON emitido; se recomienda validación estricta de esquema y de totales en servidor.
- Sesgos potenciales derivados del dataset de 1.800 conversaciones y del mercado bangladesí; el rendimiento en otros países, monedas o métodos de pago no está documentado.
- Aunque la licencia es Apache-2.0, el uso comercial en producción requiere verificar por cuenta propia las salvaguardas (alergias, cancelaciones, pagos) y añadir supervisión humana en flujos sensibles.
- Los resultados de pérdida reportados no están verificados de forma independiente (`verified: false` en el model-index).
- No se documentan evaluaciones de robustez frente a prompt injection ni de fuga de datos en el contexto de conversación.
- El tamaño del repo (0,2 GB) corresponde solo al adaptador; el despliegue real necesita el base Qwen3-8B o el GGUF.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Softsasi/Commerce-1-Order-AI
- Modelo base: https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Commerce-1-Order-AI-Dataset
- GGUF Q4_K_M: https://huggingface.co/Softsasi/Commerce-1-Order-AI-GGUF
- Demo ZeroGPU: https://huggingface.co/spaces/Softsasi/Commerce-1-Order-AI-Demo
- Perfil del autor: https://huggingface.co/Softsasi
- Unsloth: https://github.com/unslothai/unsloth
- Neural-1-Verify: https://huggingface.co/Softsasi/Neural-1-Verify
- Insight-1-ERP-Analytics (LoRA): https://huggingface.co/Softsasi/Insight-1-ERP-Analytics
- Insight-1-ERP-Analytics (GGUF): https://huggingface.co/Softsasi/Insight-1-ERP-Analytics-GGUF
