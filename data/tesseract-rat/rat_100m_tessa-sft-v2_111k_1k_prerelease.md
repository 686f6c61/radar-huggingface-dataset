# tesseract-rat/RAT_100M_tessa-sft-v2_111k_1k_prerelease

## Resumen

RAT 100M Tessa SFT v2 (checkpoint de 1.000 pasos) es un modelo de lenguaje conversacional experimental de 104,7 millones de parámetros desarrollado por tesseract-rat. Emplea una arquitectura propia denominada `tesseract` (variante WereRAT), basada en un tronco RAT (Recurrent Attention Transformer) con estado recurrente fijo y sin caché KV, lo que lo aleja del transformer estándar y lo hace incompatible con llama.cpp convencional. El modelo parte de un base preentrenado hasta el paso 111.000 (~393M tokens de entrenamiento) y se afina con 1.000 pasos de SFT sobre el corpus Tesseract v2 más una mezcla del 2,34% de instrucciones (everyday, Compassion, UltraChat, OpenOrca).

Su relevancia es fundamentalmente investigadora: explora una arquitectura recurrente de estado fijo en un tamaño muy reducido (100M), con contexto de entrenamiento de 2.048 tokens y un tokenizador BPE de SmolLM2 (49.152 tokens). No es un asistente utilizable en producción; el propio autor lo describe como una preview de investigación infraentrenada, propensa a alucinaciones, repeticiones y fugas de tokens especiales, y sin filtro de seguridad.

La distribución se realiza en GGUF (Q4_0, Q8_0, F16) y en un export de inferencia PyTorch, y requiere un fork específico de llama.cpp (`ml-lab/llama.cpp`) para cargarse. La licencia es `tessa-research-preview`, con términos de redistribución no definitivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `tesseract` (WereRAT): tronco RAT complejo de nivel 1, 9 capas, dimensión 768 compleja, 48 cabezas, bloque 2048, estado recurrente fijo (~0,84 MiB), sin caché KV |
| Parametros totales | 104.732.928 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenamiento); contextos mayores no validados |
| Tipos de cuantizacion | Q4_0, Q8_0, F16 (GGUF); export PyTorch de inferencia |
| Idiomas soportados | inglés (en) |
| Licencia | tessa-research-preview (license: other) |
| Formato de pesos | GGUF, PyTorch (.pt) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura `tesseract`, una variante WereRAT que combina un tronco RAT (Recurrent Attention Transformer) de nivel 1 con 9 capas, dimensión compleja de 768, 48 cabezas y bloque de 2.048 tokens. Mantiene un estado recurrente fijo de aproximadamente 0,84 MiB en lugar de caché KV, lo que reduce drásticamente el coste de memoria en secuencias largas. El embedding y la cabeza de salida están atados (tied head) y se toman prestados de SmolLM2-135M, conectados mediante un puente real ("bridge"). El tokenizador es el BPE de SmolLM2 con 49.152 tokens.

El entrenamiento parte de un base preentrenado hasta el paso 111.000 (~393M tokens). Sobre ese base se aplican 1.000 pasos de SFT con el corpus Tesseract v2 más una mezcla del 2,34% de instrucciones (everyday, Compassion, UltraChat, OpenOrca), con learning rate 2e-5, warmup de 100 pasos y parámetros entrenables E/H. La pérdida final de entrenamiento es 4,175 y la cross-entropy de validación 4,475. El autor indica que el modelo está infraentrenado (aproximadamente el 2% del corpus de SFT). La política de cuantización mantiene el tronco en Q4_0/Q8_0/F16, las matrices del puente en F16 y `attn_gamma` en F32, por ser las partes sensibles a la precisión.

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML orientada a objetos (`other` = usuario, `self` = Tessa, sin system prompt).
- Formato de chat con etiquetas `tokenizer.chat_template` embebidas en los GGUF.
- Capacidad de conversación multi-turno básica dentro de la ventana de 2.048 tokens.
- No dispone de tool calling, function calling ni soporte de agentes documentado.
- No dispone de visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo inglés.
- No hay filtro de seguridad ni garantías de seguimiento de instrucciones.

## Casos de uso

- Investigación de arquitecturas recurrentes alternativas: el modelo sirve como banco de pruebas para estudiar el comportamiento de un tronco RAT de estado fijo frente a transformers estándar en un tamaño de 100M.
- Estudio de cuantización en arquitecturas no convencionales: los GGUF Q4_0/Q8_0/F16 permiten analizar cómo afecta la precisión del puente y de `attn_gamma` a la calidad de salida.
- Experimentos de eficiencia de memoria en secuencias largas: al no requerir caché KV, es útil para medir el coste real del estado recurrente fijo (~0,84 MiB) en despliegues con recursos muy limitados.
- Evaluación de pipelines de conversión (`tardits2gguf/convert_wereat.py`): sirve para validar herramientas de conversión y verificación frente a la referencia PyTorch.
- Docencia y divulgación sobre SFT y tokenizadores: su tamaño reducido y su pérdida de validación conocida (4,475) permiten ilustrar el efecto de un SFT insuficiente.
- Integración en la app Android del proyecto Tesseract: como checkpoint de referencia para probar el motor en dispositivos móviles.
- Comparación de checkpoints (600 vs 1.000 pasos): el autor mantiene este repo para comparar el sobreentrenamiento del run de 1.000 pasos frente al checkpoint de 600 pasos recomendado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: muy baja. El GGUF Q4_0 ocupa 78.744.160 B (~75 MiB), el Q8_0 115.903.072 B (~110 MiB) y el F16 212.118.112 B (~202 MiB); el export PyTorch de inferencia ocupa 418.996.426 B (~400 MiB). El estado recurrente fijo añade ~0,84 MiB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; también es viable en CPU. No se especifican modelos concretos en la información disponible.
- Cabe holgadamente en GPU consumer (RTX 3060, RTX 4090, etc.) y en dispositivos móviles.
- Opciones de despliegue: exclusivamente el fork `ml-lab/llama.cpp` (arquitectura `tesseract`, commit upstream fusionado `7b975cff7`). llama.cpp estándar, Ollama, LM Studio y TGI no cargan el modelo. `llama-server` requiere `-np 1` (secuencia única).
- Latencia y throughput: no disponibles. El contexto máximo práctico es 2.048 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAT 100M Tessa SFT v2 (1k) | 104,7M | 2.048 | tesseract / WereRAT (RAT recurrente) | tessa-research-preview | GGUF + PyTorch, fork llama.cpp |
| SmolLM2-135M | 135M | 2.048 | Transformer estándar | Apache 2.0 | GGUF, llama.cpp estándar, ampliamente soportado |
| RAT 100M Tessa SFT v2 (600 pasos) | 104,7M | 2.048 | tesseract / WereRAT | tessa-research-preview | GGUF + PyTorch, fork llama.cpp |

Nota: SmolLM2-135M se incluye como referencia por tamaño y por compartir tokenizador y embedding; no se dispone de datos de benchmarks comparativos en la información proporcionada. El checkpoint de 600 pasos es la variante recomendada por el propio autor frente a este de 1.000 pasos.

## Limitaciones y advertencias

- Modelo infraentrenado (~2% del corpus de SFT): se esperan fugas de tokens especiales, alucinaciones y repeticiones en bucle.
- Contexto de entrenamiento limitado a 2.048 tokens; el comportamiento con contextos mayores no está validado.
- Sin filtro de seguridad ni garantías de seguimiento de instrucciones; no debe usarse como oráculo ni en producción.
- Solo inglés; sin capacidades multilingües.
- Licencia `tessa-research-preview` con términos de redistribución no definitivos: es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- Incompatibilidad con llama.cpp estándar, Ollama, LM Studio y otras herramientas convencionales: requiere el fork `ml-lab/llama.cpp`.
- Restricción de secuencia única en `llama-server` (`-np 1`).
- El autor recomienda el checkpoint de 600 pasos; este de 1.000 pasos presenta sobreentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_1k_prerelease
- Checkpoint recomendado (600 pasos): https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease
- Base preentrenado: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Colección de previews: https://huggingface.co/collections/tesseract-rat/preview
- Fork de llama.cpp (motor): https://git.pvlb.dev/ml-lab/llama.cpp
- Pipeline Tesseract: https://git.pvlb.dev/ml-lab/tesseract
- App Android: https://git.pvlb.dev/android/tesseract
