# TSC-pretrain/1.3B-en-ja-no-prepend

## Resumen

El modelo `TSC-pretrain/1.3B-en-ja-no-prepend` es un modelo de lenguaje causal de 1.244.760.064 parámetros desarrollado por el grupo TSC-pretrain dentro de su serie de modelos de 1,3B. Se trata de un checkpoint de investigación centrado en el par de idiomas inglés-japonés, concretamente la variante "No Prepend" de un estudio comparativo que incluye tres configuraciones (Baseline, TSC y No Prepend). El checkpoint publicado corresponde al paso de entrenamiento 140.000.

Arquitectura y tamaño lo sitúan en la categoría de modelos pequeños tipo Llama, con 24 capas, vocabulario de 32.000 tokens (tokenizer de Llama 2) y una ventana de contexto de 2.048 tokens. El modelo se distribuye en formato BF16 SafeTensors y es compatible con la librería `transformers` y con text-generation-inference. Su relevancia es principalmente experimental: permite reproducir y comparar el efecto de distintas estrategias de entrenamiento (con y sin "prepend") en un modelo bilingüe inglés-japonés de escala reducida.

No hay información pública sobre la licencia, el dataset de entrenamiento ni resultados de benchmarks, por lo que debe tratarse como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only) |
| Parámetros totales | 1.244.760.064 (incluyendo embeddings y cabeza de salida) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible (pesos publicados en BF16; cuantizaciones GGUF/INT8 no publicadas) |
| Idiomas soportados | inglés (en), japonés (ja) |
| Licencia | no disponible |
| Formato de pesos | SafeTensors (BF16) |
| Capas | 24 |
| Tamaño de vocabulario | 32.000 (tokenizer de Llama 2) |
| Paso de entrenamiento publicado | 140.000 |
| Tamaño del repositorio | 34,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM: un transformer decoder-only con 24 capas, 1.244.760.064 parámetros totales (incluyendo embeddings y cabeza de salida) y un vocabulario de 32.000 tokens heredado del tokenizer de Llama 2. La ventana de contexto es de 2.048 tokens. El checkpoint corresponde al paso 140.000 de entrenamiento dentro de la variante "No Prepend" del estudio TSC-pretrain, que compara tres configuraciones (Baseline, TSC y No Prepend) sobre el mismo par de idiomas.

No se ha publicado información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.). El repositorio incluye checkpoints intermedios etiquetados desde `iter_0010000` hasta `iter_0140000` en pasos de 10.000, lo que permite analizar la evolución del entrenamiento. Un detalle relevante del autor es que el tokenizer depende del par de idiomas: los pares en-bn y en-hi usan el tokenizer de Llama 3.2 (128.256 tokens), mientras que en-fr, en-ja y en-swh usan el tokenizer de Llama 2 (32.000 tokens). Los IDs de token no son intercambiables entre familias, por lo que debe cargarse el tokenizer empaquetado con cada checkpoint.

## Capacidades

- Generación de texto autoregresiva en inglés y japonés.
- Modelado de lenguaje causal con ventana de contexto de 2.048 tokens.
- Compatibilidad con `transformers` (AutoModelForCausalLM) y con text-generation-inference.
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think).
- No se documentan capacidades multilingües más allá de inglés y japonés.

## Casos de uso

- Investigación sobre estrategias de entrenamiento bilingüe: el modelo permite reproducir y comparar las variantes Baseline, TSC y No Prepend sobre el mismo par de idiomas (en-ja) y la misma escala (1,3B), lo que resulta adecuado para estudios controlados de ablación.
- Análisis de la evolución del entrenamiento: los checkpoints intermedios `iter_0010000` a `iter_0140000` permiten estudiar curvas de pérdida y comportamiento por paso sin necesidad de reentrenar.
- Generación de texto en japonés e inglés en entornos de laboratorio: con 1,3B parámetros y contexto de 2.048 tokens, el modelo puede ejecutarse en una sola GPU consumer para prototipos de generación de texto breve.
- Evaluación de tokenizadores: al usar el tokenizer de Llama 2 con 32.000 tokens, el checkpoint sirve para medir el impacto de un vocabulario reducido en la eficiencia de codificación del japonés frente a tokenizers más grandes como el de Llama 3.2.
- Base para fine-tuning ligero: su tamaño de 1,3B y formato SafeTensors BF16 lo hacen manejable para ajuste con LoRA/QLoRA en una GPU de 24 GB, por ejemplo para tareas específicas de generación en japonés.
- Referencia en pipelines de evaluación: puede integrarse en harness de evaluación de modelos pequeños para comparar perplejidad y calidad de generación entre checkpoints de la serie TSC-pretrain.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,5 GB solo para pesos (1,24B × 2 bytes), más overhead de activaciones y KV cache; en la práctica, alrededor de 3-4 GB para contexto completo de 2.048 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 1,3-1,5 GB de pesos; en 4 bits, aproximadamente 0,7-0,9 GB (cuantizaciones no publicadas por el autor, pero generables con herramientas estándar).
- GPU recomendadas para producción: A100, H100 o L40S si se necesita throughput alto; para desarrollo, cualquier GPU con 8 GB o más es suficiente.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo documentado), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp, Ollama y vLLM al ser arquitectura Llama, aunque el autor no los documenta explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TSC-pretrain/1.3B-en-ja-no-prepend | 1,24B | 2.048 | en, ja | no disponible | Hugging Face |
| Llama 3.2 1B | 1,24B (aprox.) | 128.000 | multilingüe | Llama 3.2 Community License | Hugging Face / Meta |
| Qwen2.5 1.5B | 1,54B | 32.768 | multilingüe | Apache 2.0 | Hugging Face / Alibaba |
| SmolLM2 1.7B | 1,7B | 8.192 | inglés principalmente | Apache 2.0 | Hugging Face |

La comparativa se basa en datos públicos de los modelos alternativos; no hay benchmarks del modelo TSC-pretrain para contrastar rendimiento. Frente a las alternativas, el modelo TSC-pretrain destaca por su foco específico en el par inglés-japonés y por la disponibilidad de checkpoints intermedios, pero queda por detrás en contexto (2.048 frente a 8.192-128.000 tokens), licencia (no disponible frente a licencias abiertas) y documentación de entrenamiento.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial sin confirmación del autor.
- Ventana de contexto muy limitada (2.048 tokens), insuficiente para tareas de contexto largo, RAG con muchos documentos o conversaciones multi-turno extensas.
- Solo inglés y japonés; no hay soporte documentado para otros idiomas.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad de generación.
- No se documenta el dataset de entrenamiento, lo que impide evaluar sesgos, contaminación o riesgos de alucinación de forma informada.
- El tokenizer de Llama 2 (32.000 tokens) es menos eficiente para japonés que tokenizers más grandes, lo que puede aumentar el coste en tokens y reducir la calidad efectiva.
- Los IDs de token difieren entre familias de tokenizers del proyecto (Llama 2 frente a Llama 3.2); mezclar tokenizers y checkpoints produce resultados incorrectos.
- Checkpoint de investigación en el paso 140.000, sin garantía de convergencia ni de estabilidad para producción.
- Riesgo de alucinación inherente a un modelo de 1,3B sin ajuste documentado con RLHF/DPO.

## Enlaces

- Hugging Face: https://huggingface.co/TSC-pretrain/1.3B-en-ja-no-prepend
- Archivos y versiones (checkpoints por paso): https://huggingface.co/TSC-pretrain/1.3B-en-ja-no-prepend/tree/main
- Tokenizer de referencia Llama 2: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Tokenizer de referencia Llama 3.2: https://huggingface.co/meta-llama/Llama-3.2-3B
