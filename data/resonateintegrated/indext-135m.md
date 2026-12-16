# ResonateIntegrated/InDEXt-135M

## Resumen

InDEXt-135M (InDEX-Transformer) es un modelo de lenguaje causal bilingüe inglés/ruso de 135,2 millones de parámetros desarrollado por ResonateIntegrated y entrenado completamente desde cero sobre un tokenizador BPE propio de 32.768 tokens (InDEXt-BPE-32k). Su diseño apuesta por una topología "deep-and-narrow" de 24 capas con dimensión oculta de 576, atención de consultas agrupadas (GQA 9Q/3KV), RoPE con theta 100.000, QK-Norm, SwiGLU y regularización Z-loss, optimizado con el optimizador Muon para los parámetros matriciales y AdamW para embeddings y parámetros 1D.

El modelo se distribuye en formato `safetensors` con pesos atados entre entrada y salida, y está pensado para ejecutarse en GPU de consumo o incluso CPU sin dependencias externas más allá de `torch`, `tokenizers` y `safetensors`. Su relevancia radica en ser un ejemplo reproducible de entrenamiento completo desde cero (tokenizador, preentrenamiento de 437,5M de tokens vistos y SFT posterior) en aproximadamente una hora sobre una única NVIDIA A100-SXM4-40GB, lo que lo convierte en una referencia útil para experimentación educativa y despliegues de muy baja huella.

La ventana de contexto es de 2048 tokens, la licencia es Apache 2.0 y el checkpoint publicado corresponde a la versión final tras fine-tuning supervisado con plantilla de chat basada en los tokens especiales `user` y `assistant`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (RMSNorm, GQA, RoPE, SwiGLU, sin sesgos) con QK-Norm por cabeza |
| Parametros totales | ~135,2M (embeddings de entrada/salida atados) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | F16 (~270 MB) y Q8_0 (~145 MB) recomendados para GGUF; bfloat16 en entrenamiento |
| Idiomas soportados | Inglés y ruso (bilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`); exportable a GGUF |
| Capas | 24 |
| Dimension oculta | 576 |
| FFN intermedio | 1536 (SwiGLU) |
| Cabezas de atencion | 9 query / 3 KV, head_dim 64 |
| Tokenizador | InDEXt-BPE-32k, BPE a nivel de byte, 32.768 tokens |
| Tokens especiales | `endoftext` (0), `pad` (1), `user` (2), `assistant` (3) |

## Arquitectura y entrenamiento

La arquitectura sigue el esquema de un transformer causal denso con disposición "deep-and-narrow": 24 capas, dimensión 576 y FFN de 1536 con activación SwiGLU. La atención emplea GQA con 9 cabezas de consulta y 3 de clave/valor (head_dim 64), RoPE con theta 100.000 para soportar hasta 2048 tokens, RMSNorm en bloques pre-norm y QK-Norm específica por cabeza. Los embeddings de entrada y salida están atados. El tokenizador InDEXt-BPE-32k es un BPE a nivel de byte con normalización Unicode NFC, entrenado sobre 140.000 documentos balanceados 50/50 entre inglés (HuggingFaceTB/smollm-corpus) y ruso (HuggingFaceFW/fineweb-2), con vocabulario alineado a múltiplos de 128 para eficiencia en Tensor Cores.

El preentrenamiento usó 1.080 millones de tokens únicos (`train.bin`) más 10 millones de validación, con una mezcla del 35% fineweb-edu-dedup (inglés), 25% cosmopedia-v2 (inglés) y 40% fineweb-2 rus_Cyrl (ruso). Se ejecutaron 6.675 pasos con batch efectivo de 65.536 tokens por paso (~437,5M de tokens vistos). Los parámetros matriciales se optimizaron con Muon (lr 0.008, ortogonalización Newton-Schulz de 3 pasos, weight_decay 0.1) y el resto con AdamW (lr 1.2e-3, betas 0.9/0.95, weight_decay 0.1), en precisión mixta bfloat16 con `torch.compile` y FlashAttention nativo para GQA. Todo el pipeline, incluido el SFT, se completó en aproximadamente una hora sobre una A100-SXM4-40GB. El SFT empleó 50 millones de tokens empaquetados (60% inglés / 40% ruso) de smoltalk y ru_turbo_saiga, con enmascaramiento de pérdida aplicado solo a los tokens de respuesta del asistente, durante 2 épocas con Muon (lr 3e-3) y AdamW (lr 4e-4).

## Capacidades

- Generación de texto causal en inglés y ruso, con soporte de conversación multi-turno mediante la plantilla `user`/`assistant`.
- Instrucciones conversacionales básicas y explicaciones sencillas tras el fine-tuning supervisado.
- Generación bilingüe de texto en registro general, orientada a tareas ligeras de chat.
- No dispone de modo de razonamiento extendido, tool calling, function calling ni capacidades de agente multi-paso.
- Sin capacidades de visión, audio ni multimodalidad.
- Sin decodificación especulativa ni mecanismos de atención lineal o SSM.
- Plantilla de chat sin prompts de sistema: el modelo espera turnos `user` seguidos de `assistant` terminados en `endoftext`.

## Casos de uso

- Experimentación educativa con entrenamiento desde cero: el modelo permite reproducir el pipeline completo (tokenizador, preentrenamiento y SFT) en una sola A100 durante aproximadamente una hora, lo que lo hace adecuado para cursos, talleres y validación de técnicas como Muon o QK-Norm.
- Chat ligero en inglés y ruso en entornos con recursos limitados: con 135,2M de parámetros y cuantización Q8_0 (~145 MB), puede ejecutarse en CPU o en GPU de consumo para asistentes conversacionales de baja latencia en aplicaciones de borde.
- Generación de texto bilingüe en dispositivos empotrados o navegador: el tamaño reducido y el formato safetensors permiten integrarlo en demos locales sin infraestructura de servidor.
- Evaluación comparativa de optimizadores y arquitecturas: sirve como referencia para medir el efecto de Muon frente a AdamW, QK-Norm o GQA en modelos de escala reducida con presupuesto de cómputo acotado.
- Prototipado rápido de interfaces conversacionales: la plantilla de chat con tokens especiales definidos y el script CLI incluido (`chat_indext.py`) permiten levantar un asistente de prueba en minutos.
- Base para fine-tuning posterior en dominios concretos: al ser Apache 2.0 y estar entrenado en inglés y ruso, puede adaptarse con SFT adicional a tareas específicas de clasificación, resumen o generación controlada en esos idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 270 MB en F16 y 145 MB en Q8_0 para los pesos; con overhead de activaciones y contexto de 2048 tokens, menos de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; el modelo se entrenó en NVIDIA A100-SXM4-40GB, pero la inferencia funciona en GPU de consumo como RTX 3060, RTX 4060 o superiores, así como en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna, e incluso en CPU con cuantización Q8_0.
- Opciones de despliegue: PyTorch nativo con `safetensors` y `tokenizers` (script `chat_indext.py` incluido); exportación a GGUF para `llama.cpp` u Ollama, mapeando `q_norm.weight` y `k_norm.weight` a una arquitectura GGUF que soporte QK-Norm (por ejemplo `qwen3` u `olmo2`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica que el pipeline completo de entrenamiento y SFT tomó aproximadamente una hora en una A100-40GB, pero no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| InDEXt-135M | ~135,2M | 2048 | Inglés, ruso | Apache 2.0 | Entrenado desde cero con Muon y QK-Norm; SFT bilingüe |
| SmolLM-135M | 135M | 2048 | Inglés (principalmente) | Apache 2.0 | Referencia de la familia SmolLM de HuggingFace; entrenado con datos mayoritariamente en inglés |
| Qwen2.5-0.5B | ~494M | 32.768 | Multilingüe | Apache 2.0 | Mayor tamaño y contexto, pero requiere más recursos |
| Llama 3.2 1B | ~1,2B | 128K | Multilingüe | Llama 3.2 Community License | Escala superior y restricciones de licencia distintas |

La comparación con SmolLM-135M es la más directa por escala y licencia, aunque InDEXt-135M añade soporte bilingüe inglés/ruso explícito y QK-Norm. No se dispone de datos de benchmarks para comparar rendimiento numérico entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- A 135,2M de parámetros, el modelo está pensado para tareas conversacionales ligeras y explicaciones básicas; no es adecuado para razonamiento multi-paso complejo, demostraciones matemáticas, generación de código ni recuperación factual de temas especializados.
- Riesgo de alucinación elevado en consultas factuales, especialmente fuera de los dominios cubiertos por los corpus de entrenamiento (fineweb-edu, cosmopedia y fineweb-2 ruso).
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Soporte lingüístico restringido a inglés y ruso; el rendimiento en otros idiomas, incluido el español, no está garantizado ni documentado.
- La plantilla de chat no admite prompts de sistema; introducir mensajes de sistema puede degradar la calidad de las respuestas.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo no ha sido evaluado para aplicaciones de producción críticas y no se han publicado evaluaciones de sesgos ni de seguridad.
- El modelo se creó en noviembre de 2026 y no registra descargas ni likes en Hugging Face en el momento de la consulta, por lo que carece de validación comunitaria.
- Para exportar a GGUF es necesario mapear los pesos de QK-Norm a una arquitectura compatible, lo que añade complejidad al despliegue en `llama.cpp` u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/ResonateIntegrated/InDEXt-135M
- Corpus de preentrenamiento inglés: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Corpus de preentrenamiento ruso: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset de SFT inglés: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset de SFT ruso: https://huggingface.co/datasets/IlyaGusev/ru_turbo_saiga
