# rwkv-rs/rwkv7-g1-st

## Resumen

RWKV-7 G1 ST es un repositorio de conversiones nativas a Safetensors y Transformers de los checkpoints canónicos de la familia RWKV-7 G1, publicados originalmente por BlinkDL y convertidos por el proyecto rwkv-rs. RWKV-7 es una arquitectura recurrente con formulación de atención lineal (una evolución de las RNN lineales con estado matricial), lo que la sitúa como alternativa a los transformers clásicos con coste de inferencia constante respecto a la longitud de contexto. El repositorio cubre cuatro escalas (1,5B, 2,9B, 7,2B y 13,3B parámetros) y varias generaciones de checkpoints (G1i, G1j, G1k, G1l, G1m) con ventanas de contexto que van de 16.384 a 65.536 tokens.

La relevancia de este repositorio es de infraestructura: elimina la dependencia de código remoto, empaqueta cada checkpoint con su tokenizer nativo RWKV World y su plantilla de chat, y permite cargar los pesos con `AutoModelForCausalLM` estándar. El cálculo del producto de la arquitectura RWKV-7 se delega al paquete de operadores FlashRWKV2, sin fallback local en PyTorch, FLA o CUDA, lo que exige hardware compatible. No se han publicado checkpoints instruct: todos los artefactos disponibles son modelos base.

El repositorio ocupa 399,1 GB e incluye tanto checkpoints de release como previews de entrenamiento. La licencia es Apache-2.0 para los pesos convertidos, mientras que FlashRWKV2 se distribuye bajo MIT como paquete independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente, atención lineal, `model_type="rwkv"`, `RwkvForCausalLM`) |
| Parámetros totales | 1.527.404.544 (1,5B) / 2.947.735.040 (2,9B) / 7.199.141.888 (7,2B) / 13.269.245.952 (13,3B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 (G1i, G1j) / 25.600 (G1k) / 34.304 (G1l release) / 32.768 (G1l preview) / 65.536 (G1m) |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 (pesos); FlashRWKV2 bajo MIT |
| Formato de pesos | Safetensors (bfloat16), con `config.json`, tres configuraciones de generación, tokenizer y `chat_template.jinja` por subcarpeta |

## Arquitectura y entrenamiento

RWKV-7 es una arquitectura recurrente con atención lineal que mantiene un estado comprimido en lugar de una caché KV que crece con el contexto. La identidad pública del modelo es `model_type="rwkv"` con `architecture_version="rwkv7"`, vocabulario de modelo de 65.536 entradas y vocabulario de tokenizer con IDs de 0 a 65.529. BOS y EOS comparten el ID 0; PAD y UNK no están definidos intencionadamente. El producto matricial característico de RWKV-7 se ejecuta mediante el paquete FlashRWKV2, y si el hardware no está soportado o falta el operador nativo, la carga falla de forma cerrada (fail closed) sin alternativa local.

El repositorio no documenta el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde a los checkpoints originales de BlinkDL y no se detalla en la model card de esta conversión. Los checkpoints están organizados por generación (`base/<generación>/<checkpoint>`), con sufijos que indican fecha y longitud de contexto, por ejemplo `rwkv7-g1m-13.3b-20261130-ctx65536`. La carpeta raíz no contiene un checkpoint por defecto: es obligatorio seleccionar una subcarpeta explícitamente.

## Capacidades

- Generación de texto autoregresiva y modelado causal de lenguaje, en modo base (sin alineamiento instruct publicado).
- Conversación multi-turno mediante la plantilla `chat_template.jinja` incluida, que actúa como interfaz de prompt y no implica alineamiento de seguridad.
- Procesamiento de contextos largos de hasta 65.536 tokens en los checkpoints G1m, con coste de inferencia constante gracias al estado recurrente.
- Capacidades multilingües limitadas a inglés y chino según los metadatos del modelo.
- Compatibilidad con la API estándar de Transformers (`AutoModelForCausalLM`, `AutoTokenizer`) sin `trust_remote_code`.
- Soporte de tool calling, function calling y razonamiento agéntico multi-paso: no disponible (no documentado y sin checkpoint instruct).
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Evaluación de arquitecturas recurrentes frente a transformers: el repositorio permite cargar las cuatro escalas con la API estándar de Transformers y comparar latencia y memoria frente a modelos de atención cuadrática en la misma tarea.
- Procesamiento de documentos largos en inglés o chino: los checkpoints G1m admiten 65.536 tokens, útiles para resumen o extracción sobre contratos, informes o expedientes sin troceado agresivo.
- Generación de texto en streaming con memoria acotada: al mantener un estado recurrente en lugar de una caché KV creciente, el consumo de memoria no escala con la longitud de la secuencia, lo que facilita servir sesiones largas en hardware limitado.
- Base para fine-tuning específico de dominio: al ser checkpoints base con licencia Apache-2.0, se pueden adaptar con SFT o LoRA a tareas concretas (soporte, clasificación, redacción técnica) antes de desplegar.
- Investigación sobre eficiencia de inferencia: la integración con FlashRWKV2 y la ausencia de fallback permiten medir el rendimiento real del operador nativo en distintas GPU.
- Prototipado de asistentes conversacionales en inglés y chino: usando la plantilla de chat incluida se puede montar un pipeline multi-turno, asumiendo que la calidad conversacional requerirá ajuste posterior al no existir versión instruct.
- Despliegue en entornos con restricciones de memoria: la escala de 1,5B en bfloat16 permite ejecutar inferencia en GPU de gama media para pruebas y validaciones de pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16 (solo pesos): aproximadamente 3 GB (1,5B), 6 GB (2,9B), 14,4 GB (7,2B) y 26,5 GB (13,3B). Añadir margen para estados recurrentes, activaciones y overhead del runtime.
- GPU recomendadas: A100 o H100 para las escalas 7,2B y 13,3B; RTX 4090 (24 GB) para 7,2B en bfloat16 y para 13,3B solo con cuantización o técnicas de reducción de memoria.
- Cabe en GPU de consumo: 1,5B y 2,9B en tarjetas de 8-12 GB; 7,2B en RTX 4090 o similares de 24 GB.
- El repositorio no publica archivos GGUF ni cuantizaciones listas; el soporte en llama.cpp, Ollama o vLLM no está documentado en la información disponible.
- Despliegue: la vía documentada es Transformers con `AutoModelForCausalLM` y el operador FlashRWKV2. Hardware no soportado o ausencia del operador provoca fallo de carga, sin fallback en PyTorch, FLA o kernels CUDA locales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-7 G1 ST (este repo) | RWKV-7 recurrente | 1,5B / 2,9B / 7,2B / 13,3B | 16.384 a 65.536 | Apache-2.0 | Hugging Face, formato Safetensors |
| BlinkDL/rwkv7-g1 | RWKV-7 recurrente | Mismas escalas (checkpoints originales) | Según checkpoint | No disponible en la información | Hugging Face |
| Transformers con atención completa (p. ej. familias Llama o Qwen de tamaño equivalente) | Transformer denso | Escalas comparables | Variable, típicamente 8K-128K | Variable según familia | Amplia, con GGUF y cuantizaciones |

La comparación cuantitativa de rendimiento frente a transformers densos de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No existen checkpoints instruct publicados: los modelos son base y requieren fine-tuning para seguir instrucciones con fiabilidad.
- La plantilla de chat incluida es solo una interfaz de prompt; no implica alineamiento de seguridad ni filtrado de contenido.
- Riesgo de alucinación y de salidas incoherentes en modo base, especialmente fuera de los idiomas inglés y chino.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Dependencia estricta de FlashRWKV2: sin operador nativo o en hardware no soportado, la carga falla sin alternativa, lo que complica el despliegue en entornos heterogéneos.
- El repositorio ocupa 399,1 GB y no incluye un checkpoint por defecto; es necesario descargar subcarpetas concretas y gestionar el almacenamiento.
- Licencia Apache-2.0 para los pesos, con la salvedad de que FlashRWKV2 se distribuye aparte bajo MIT; conviene revisar ambas licencias antes de uso comercial.
- Sin datos publicados de benchmarks, cuantizaciones ni soporte en runtimes de inferencia alternativos, la evaluación en producción debe hacerse con pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rwkv-rs/rwkv7-g1-st
- Modelo base: https://huggingface.co/BlinkDL/rwkv7-g1
- Checkpoints de entrenamiento de referencia: https://huggingface.co/BlinkDL/temp-latest-training-models
