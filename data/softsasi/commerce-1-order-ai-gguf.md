# Softsasi/Commerce-1-Order-AI-GGUF

## Resumen

Commerce-1-Order-AI-GGUF es la distribucion cuantizada en formato GGUF del modelo Commerce-1-Order-AI, un fine-tuning QLoRA sobre Qwen3-8B desarrollado por Softsasi (Bangladesh) para automatizar la toma de pedidos en restaurantes y comercio electronico multi-vendedor. El paquete incluye el archivo `Qwen3-8B.Q4_K_M.gguf` (5,03 GB) y un `Modelfile` listo para Ollama con la plantilla ChatML de Qwen3 y soporte de `<tools>` / `<tool_call>`.

El modelo resuelve un problema concreto: convertir lenguaje natural trilingue (ingles, bengali y bengali romanizado o "banglish") en JSON estructurado de pedido, con items, cantidades, direccion, telefono, metodo de pago y sugerencia de herramienta. Esta pensado para desplegarse en VPS, Apple Silicon o GPUs de consumo de 8 GB o mas, sin depender de APIs externas.

Con 8.190.735.360 parametros (8B, arquitectura Qwen3 con 36 capas y 4096 de dimension oculta), licencia Apache-2.0 y un contexto declarado de 40.960 tokens, resulta relevante para equipos que necesitan un enrutador de pedidos autoalojado con salida JSON determinista y bajo coste de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3ForCausalLM), 36 capas, hidden 4096 |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (segun `config.json`); el autor recomienda servir con `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (4-bit), unico archivo publicado |
| Idiomas soportados | Ingles (en), bengali (bn) y bengali romanizado (banglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`Qwen3-8B.Q4_K_M.gguf`), mas `Modelfile` y `config.json` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only denso con 36 capas y 4096 de dimension oculta. Sobre esa base se aplico un fine-tuning QLoRA (adaptadores LoRA sobre pesos base cuantizados en 4-bit mediante la receta de Unsloth, `unsloth/Qwen3-8B-unsloth-bnb-4bit`), y posteriormente se fusionaron los adaptadores y se convirtio el resultado a GGUF con cuantizacion Q4_K_M. El repositorio GGUF es, por tanto, una relacion `quantized` respecto al adaptador `Softsasi/Commerce-1-Order-AI`.

El entrenamiento se realizo sobre `Softsasi/Commerce-1-Order-AI-Dataset`, compuesto por 1.900 conversaciones segun la model card, orientadas a enrutamiento de pedidos sobre un catalogo de 101 items de restaurante mas SKUs de comercio electronico. El autor reporta una perdida de entrenamiento que baja de 1,9767 (paso 1) a 0,0538 (paso 33) y una perdida de evaluacion de 0,42558 (paso 15) a 0,1258 (paso 30). No se documentan tecnicas de RLHF o DPO, ni el volumen total de tokens de entrenamiento. La innovacion principal no es arquitectonica sino de formato: el `Modelfile` incluye la plantilla ChatML de Qwen3 con tokens de parada `<|im_end|>` y `<|im_start|>`, lo que permite que el modelo emita bloques `<tool_call>` consumibles directamente por llama.cpp u Ollama.

## Capacidades

- Generacion de JSON estructurado de pedido: intencion (`place_order`), idioma detectado, lista de items con `product_id`, `slug`, `name` y `quantity`, informacion de entrega y metodo de pago.
- Comprension trilingue: procesa peticiones en ingles, bengali y banglish romanizado, incluyendo numeros de telefono y direcciones locales de Bangladesh.
- Tool calling / function calling: emite sugerencias de herramienta (`add_to_cart`, entre otras) mediante el formato `<tool_call>` de Qwen3.
- Enrutamiento de intenciones en conversaciones de pedido, con campos de control como `requires_confirmation` y `requires_human` para derivar a un operador.
- Extraccion de entidades de entrega: area o barrio, telefono y metodo de pago (por ejemplo, `cash_on_delivery`).
- Generacion de texto conversacional multi-turno heredada de Qwen3-8B.
- Capacidad de razonamiento y codigo del modelo base, aunque el fine-tuning esta especializado en pedidos y no se documenta su rendimiento en esas tareas.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito en la informacion disponible.

## Casos de uso

- Toma de pedidos por WhatsApp o chat web: el modelo convierte mensajes como "2ta Cheese Volcano Pizza pathan Court Para te, COD, 01711223344" en un JSON con items, area, telefono y pago, listo para insertar en el backend del restaurante.
- Integracion con Laravel o Next.js como API compatible con OpenAI: el autor documenta el despliegue con `llama-server --jinja -c 4096 --temp 0.2 --port 8080`, lo que permite sustituir llamadas a APIs externas por inferencia local.
- Automatizacion de pedidos en comercio electronico multi-vendedor: el modelo resuelve SKUs y cantidades sobre un catalogo amplio, adecuado para carritos con multiples productos y validacion de stock previa.
- Atencion al cliente con derivacion a humano: los campos `requires_confirmation` y `requires_human` permiten construir flujos donde el bot confirma antes de confirmar el pedido o escala a un agente cuando la peticion es ambigua.
- Despliegue en VPS de bajo coste o Apple Silicon: al ser un GGUF Q4_K_M de 5,03 GB, cabe en maquinas sin GPU dedicada y permite operar un bot de pedidos con coste marginal casi nulo.
- Prototipado rapido con Ollama: `ollama run hf.co/Softsasi/Commerce-1-Order-AI-GGUF` permite validar el enrutador de pedidos en local antes de invertir en infraestructura.
- Normalizacion de pedidos en banglish para mercados de Bangladesh: el modelo cubre la variante romanizada que los clientes usan habitualmente en mensajeria, un caso que los modelos generalistas suelen fallar.

## Benchmarks y rendimiento

Los unicos datos publicados por el autor en el `model-index` son de perdida de validacion sobre su propio dataset, no comparables con benchmarks estandar:

| Metrica | Dataset | Split | Valor | Verificado |
|---|---|---|---|---|
| Validation Loss (Step 30) | Softsasi/Commerce-1-Order-AI-Dataset | validation | 0,1258 | No |

El autor reporta ademas, en la model card, perdida de entrenamiento de 1,9767 (paso 1) a 0,0538 (paso 33) y de evaluacion de 0,42558 (paso 15) a 0,1258 (paso 30). No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks de tool calling en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5,5-6 GB para el archivo Q4_K_M de 5,03 GB mas overhead de contexto; con `-c 4096` el consumo adicional de KV cache es moderado.
- GPU de consumo: cabe en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070). En 6 GB puede requerir offload parcial a CPU.
- GPU profesional: A100, H100 y L40S ejecutan el modelo con holgura y permiten mayor paralelismo y contexto.
- Apple Silicon: viable en Mac con memoria unificada de 8 GB o superior mediante llama.cpp u Ollama.
- CPU: el autor indica que el quant Q4_K_M es apto para "CPU VPS", aunque sin datos de throughput publicados.
- Opciones de despliegue: Ollama (`ollama run hf.co/Softsasi/Commerce-1-Order-AI-GGUF`), llama.cpp (`llama-server`, `llama-cli`) y cualquier runtime compatible con GGUF. El autor recomienda `--temp 0.2` para JSON determinista.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Commerce-1-Order-AI-GGUF | 8B | 40.960 (recomendado 4.096) | Pedidos de restaurante y e-commerce, trilingue en/bn/banglish | Apache-2.0 | GGUF Q4_K_M |
| Qwen3-8B (base) | 8B | 40.960 | Proposito general, tool calling | Apache-2.0 | safetensors, GGUF |
| Insight-1-ERP-Analytics (Softsasi) | 4B | no disponible | BI de ERP, Text-to-SQL, analisis forense | Apache-2.0 | LoRA, GGUF |
| Neural-1-Verify (Softsasi) | 1,5B | no disponible | Verificacion de hechos | Apache-2.0 | no disponible |

Frente a Qwen3-8B sin ajustar, Commerce-1-Order-AI intercambia amplitud de capacidades generales por precision en el esquema JSON de pedidos y en la comprension de banglish. No se dispone de datos publicos que comparen su rendimiento en tool calling con alternativas genericas de 7-8B como Llama 3.1 8B o Mistral 7B.

## Limitaciones y advertencias

- El fine-tuning esta acotado a un dominio muy concreto (pedidos de restaurante y e-commerce) y a un catalogo de 101 items; fuera de ese vocabulario la precision puede degradarse.
- La perdida de validacion reportada (0,1258) es sobre el propio dataset del autor y no ha sido verificada de forma independiente; no es comparable con benchmarks estandar.
- Riesgo de alucinacion en `product_id` y `slug`: el modelo puede inventar identificadores si el catalogo no esta incluido en el prompt o si el item no existe.
- Cobertura limitada a ingles, bengali y banglish; no se documenta soporte para castellano ni otros idiomas.
- El contexto nativo es de 40.960 tokens, pero el autor recomienda servir con `-c 4096`; ventanas mayores implican mas KV cache y posible perdida de calidad.
- Para produccion se recomienda temperatura baja (`--temp 0.2`) y validacion posterior del JSON contra el catalogo real antes de confirmar el pedido.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base Qwen3-8B tambien es Apache-2.0, por lo que no hay restricciones adicionales conocidas; conviene revisar igualmente los terminos del dataset de entrenamiento.
- No se documentan sesgos especificos, pero al estar entrenado con datos locales de Bangladesh puede tener un sesgo geografico en direcciones, telefonos y metodos de pago.
- El repositorio tiene un volumen bajo de descargas (804) y un solo "like", lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Softsasi/Commerce-1-Order-AI-GGUF
- Adaptador LoRA base: https://huggingface.co/Softsasi/Commerce-1-Order-AI
- Dataset de entrenamiento: https://huggingface.co/datasets/Softsasi/Commerce-1-Order-AI-Dataset
- Demo en ZeroGPU: https://huggingface.co/spaces/Softsasi/Commerce-1-Order-AI-Demo
- Modelo base Qwen3-8B (Unsloth 4-bit): https://huggingface.co/unsloth/Qwen3-8B-unsloth-bnb-4bit
- Repositorio GitHub: https://github.com/Softsasi/Commerce-1-Order-AI
- Suite unificada en GitHub: https://github.com/Softsasi/-Softsasi-AI-Suite
- Ollama: https://ollama.com/Softsasi/commerce-1-order
- Kaggle (modelo): https://www.kaggle.com/models/shakilanowersamrat/commerce-1-order-ai
- Kaggle (dataset): https://www.kaggle.com/datasets/shakilanowersamrat/commerce-1-order-ai-dataset-trilingual-ordering
- Web del autor: https://www.softsasi.com
- Aplicacion de e-commerce del autor: https://www.softsasi.com/services/ecommerce
