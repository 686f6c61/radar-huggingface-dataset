# Xylolabs/gemma-4-31B-Tensix-BFP8

## Resumen

Gemma 4 31B Tensix BFP8 es una cuantización del modelo multimodal google/gemma-4-31B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de una redistribución de pesos con formatos de bloque en coma flotante (block-floating-point, BFP) que el hardware Tensix puede consumir directamente a través de tt-metal y ttnn, evitando la conversión en tiempo de ejecución.

El modelo base es un transformer de 32.682.375.020 parámetros (aproximadamente 32,7 mil millones) con pipeline image-text-to-text, es decir, acepta entradas de imagen y texto. La cuantización BFP8 aplica bfloat8_b a las capas de atención y MLP, dejando el resto de tensores en bf16, lo que reduce el peso empaquetado a 33,938 GB frente a los 61,39 GB del BF16 original, con una divergencia media de KL de 0,00154 respecto al modelo de referencia.

La relevancia de esta ficha radica en que es una de las pocas distribuciones públicas de un modelo de esta escala preparada para aceleradores Tenstorrent, un nicho creciente frente a las GPU de NVIDIA. El repositorio incluye además una variante BFP4 (más agresiva, 23,534 GB) y scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) para validar la conversión en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 32.682.375.020 (32,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP8 (bfloat8_b en atención y MLP, bf16 en el resto); variante BFP4 (bfloat4_b en MLP, bfloat8_b en atención); BF16 de referencia; Q4_K_M de llama.cpp como referencia de comparación |
| Idiomas soportados | no disponible (la evaluación de KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para Tensix), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo subyacente es google/gemma-4-31B, un transformer multimodal descrito en el Gemma 4 Technical Report (arXiv:2607.02770). La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens ni si hubo etapas de RLHF o DPO; esa información corresponde al modelo base y no se reproduce aquí.

La innovación técnica de esta distribución es el uso de block-floating-point (BFP) para Tensix: en lugar de una cuantización entera clásica, se agrupan valores en bloques que comparten un exponente, lo que encaja con el formato nativo de la NPU. El repositorio separa los formatos en carpetas (`bfp8/`, `bfp4/`) y expone un mapeo por capa en `quant4.json`, de modo que cada matriz (por ejemplo `layers.0.mlp.down_proj`) declara su formato. La verificación se hace con `verify_grid.py`, que comprueba el round-trip de los valores empaquetados contra el tensor original en PyTorch.

## Capacidades

- Generación de texto autoregresiva; el modelo es la versión preentrenada y continúa texto, sin plantilla de chat.
- Procesamiento de imagen y texto (pipeline image-text-to-text), heredado del modelo base.
- Capacidades de razonamiento, código y matemáticas del Gemma 4 31B original (no detalladas en esta model card).
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: la evaluación de KL cubre inglés y coreano, pero no se declara una lista oficial de idiomas.
- No se mencionan modos especiales (thinking, audio) en la model card.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: cargar la carpeta `bfp8/` directamente en una NPU Wormhole o Blackhole mediante ttnn, sin pasar por GPU, para inferencia de un modelo de 32,7 B con 33,9 GB de pesos.
- Servicio de generación de texto en entornos con restricciones de memoria: el formato BFP8 reduce el peso a casi la mitad respecto a BF16, lo que permite alojar el modelo en configuraciones de memoria más ajustadas del acelerador.
- Tareas image-text-to-text: al conservar el pipeline multimodal, se puede usar para descripción de imágenes o respuesta a preguntas sobre imágenes, siempre que se respete la naturaleza preentrenada (sin chat template).
- Validación de pipelines de cuantización: los scripts `pack_tensix.py` y `verify_grid.py` sirven para comprobar que una conversión BFP reproduce fielmente los tensores originales antes de llevarla a producción.
- Investigación en eficiencia de hardware: comparar la calidad (KL 0,00154 en BFP8 frente a 0,02813 en BFP4) para estudiar el compromiso entre compresión y fidelidad en NPU.
- Prototipado de inferencia en borde con Tenstorrent: usar la variante BFP4 (23,5 GB) cuando el presupuesto de memoria del acelerador es el factor limitante.
- Evaluación comparativa de cuantizaciones: usar las métricas KL publicadas (inglés y coreano, WikiText-2 y Wikipedia coreana) como referencia para decidir entre BFP8, BFP4, BF16 y Q4_K_M.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). El único dato de calidad es la divergencia KL frente al BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 23,534 | 0,02813 |
| BFP8 | 33,938 | 0,00154 |
| BF16 (referencia) | 61,39 | 0 |
| Q4_K_M (llama.cpp) | 18,687 | 0,03187 |

La KL se mide sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia coreana), con un límite de 1,5 veces la KL de referencia de Q4_K_M.

## Requisitos de hardware

- VRAM/peso: BFP8 ocupa 33,938 GB empaquetado; BFP4, 23,534 GB; BF16, 61,39 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole), no GPU convencional.
- GPU de consumo: no es el destino de esta distribución; para GPU se recomienda usar el modelo base o una cuantización GGUF/Q4_K_M.
- Despliegue: ttnn/tt-metal para Tensix; transformers con `AutoModelForCausalLM` y `dtype="bfloat16"` para inspección en CPU/GPU (según el ejemplo de la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B Tensix BFP8 (este) | 32,7 B | no disponible | safetensors BFP8 | Apache 2.0 | Hugging Face |
| google/gemma-4-31B (BF16) | 32,7 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Gemma 4 31B Tensix BFP4 | 32,7 B | no disponible | safetensors BFP4 | Apache 2.0 | Hugging Face |
| Q4_K_M (llama.cpp) | 32,7 B | no disponible | GGUF | Apache 2.0 | llama.cpp |

No se dispone de datos de rendimiento por tarea para comparar cualitativamente con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones; no debe usarse directamente como asistente conversacional sin un post-entrenamiento.
- La cuantización introduce degradación: BFP8 tiene KL 0,00154 y BFP4 0,02813 frente a BF16; BFP4 se acerca al nivel de Q4_K_M (0,03187).
- La evaluación de calidad solo cubre inglés y coreano; el comportamiento en castellano no está validado en esta model card.
- El destino es hardware Tenstorrent; en GPU el rendimiento y la compatibilidad no están garantizados por esta distribución.
- Riesgo de sesgos y alucinaciones heredado del modelo base; no se documentan mitigaciones específicas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el `NOTICE` y la licencia del modelo base para obligaciones de atribución.
- No se publican datos de contexto máximo, idiomas oficiales ni benchmarks de tareas, lo que limita la evaluación previa a producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-Tensix-BFP8
- Modelo base: https://huggingface.co/google/gemma-4-31B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-Tenstorrent-Tensix/blob/main/LICENSE
