# tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease

## Resumen

RAT_100M_tessa-sft-v2_111k_600_prerelease es un checkpoint experimental de chat del estudiante Tesseract-1 / WereRAT, desarrollado por tesseract-rat. Se trata de un modelo de aproximadamente 104,7 millones de parámetros que parte de un paso base de 111.000 (393.134.080 tokens de entrenamiento) y añade 600 pasos de ajuste supervisado (SFT) sobre una mezcla de instrucciones. Su interés es principalmente de investigación: explora una arquitectura alternativa a los transformers convencionales, con un tronco RAT (recurrent attention transformer) complejo de nivel 1 y un puente real hacia los embeddings y la cabeza de salida de SmolLM2-135M.

La arquitectura `tesseract` (WereRAT) emplea un tronco RAT complejo de 9 capas, 768 dimensiones complejas, 48 cabezas y bloque de 2048 tokens, con estado recurrente fijo y sin caché KV. Esta decisión de diseño reduce el coste de memoria en inferencia, pero limita la gestión de contexto a un único flujo secuencial. El modelo usa el tokenizador BPE de SmolLM2 y una plantilla ChatML con roles `other`/`self`, sin prompt de sistema.

Es relevante ahora como vista previa de una línea de investigación sobre arquitecturas recurrentes eficientes y como banco de pruebas para el fork de llama.cpp que soporta la arquitectura `tesseract`. El propio autor lo etiqueta como research preview: está infraentrenado, es propenso a alucinaciones y no incorpora filtro de seguridad, por lo que no debe usarse en producción ni como oráculo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `tesseract` (WereRAT): tronco RAT complejo de nivel 1, 9 capas, 768 complejas, 48 cabezas, bloque 2048; puente real hacia embeddings/cabeza de SmolLM2-135M; estado recurrente fijo, sin caché KV |
| Parámetros totales | 104.732.928 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (entrenado a ese bloque; contextos mayores no validados) |
| Tipos de cuantización | Q4_0, Q8_0, F16 (GGUF); export PyTorch de inferencia; puente en F16 y `attn_gamma` en F32 |
| Idiomas soportados | en (inglés) |
| Licencia | tessa-research-preview (research preview; términos de redistribución no definitivos) |
| Formato de pesos | GGUF (Q4_0, Q8_0, F16) y PyTorch `.pt` (export de inferencia) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `tesseract`, una variante WereRAT con un tronco RAT (recurrent attention transformer) de nivel 1 que opera con representaciones complejas: 9 capas, 768 dimensiones complejas y 48 cabezas, con un tamaño de bloque de 2.048 tokens. En lugar de una caché KV tradicional, mantiene un estado recurrente fijo, lo que cambia el perfil de memoria en inferencia. Los embeddings y la cabeza de salida (con pesos atados) se toman prestados de SmolLM2-135M y se conectan mediante un puente real entrenado. El tokenizador es el BPE de SmolLM2.

El entrenamiento parte de un checkpoint base en el paso 111.000, equivalente a 393.134.080 tokens procesados, al que se añaden 600 pasos de SFT. La mezcla de datos de SFT combina Tesseract v2 con un 2,34% de mezcla de instrucciones (everyday, Compassion, UltraChat y OpenOrca). No se registraron en el checkpoint ni la pérdida de entrenamiento ni la entropía cruzada de validación (ambas aparecen como n/a en la model card). Los GGUF se generaron con la herramienta `tardits2gguf/convert_wereat.py` del fork de llama.cpp y superaron la comprobación de paridad con PyTorch (max_abs < 1e-4 y argmax idéntico).

## Capacidades

- Generación de texto conversacional en inglés con plantilla ChatML (roles `other`/`self`).
- Chat multi-turno dentro de la ventana de 2.048 tokens.
- Seguimiento básico de instrucciones, aunque sin garantías formales (el autor lo califica de underfit).
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No incluye modo thinking, visión ni audio.
- Inferencia con estado recurrente fijo, sin caché KV, en el fork de llama.cpp.

## Casos de uso

- Investigación en arquitecturas recurrentes: sirve para estudiar el comportamiento de un tronco RAT complejo con estado fijo frente a transformers convencionales en tareas de lenguaje acotadas.
- Evaluación de paridad de cuantización: los GGUF Q4_0/Q8_0/F16 permiten reproducir la comprobación de paridad frente a PyTorch y medir el impacto de la cuantización en un modelo pequeño.
- Pruebas de integración del fork de llama.cpp: útil para validar `llama-cli` y `llama-server` con la arquitectura `tesseract` y el flag `-np 1`.
- Demostraciones educativas de chat: con prompts cortos en inglés y temperatura ~0,8, sirve para ilustrar el funcionamiento de una plantilla ChatML con roles personalizados.
- Desarrollo de la app Android Tesseract: el checkpoint puede usarse como referencia para probar el pipeline móvil de inferencia con modelos de ~100 M de parámetros.
- Benchmarking de latencia en CPU y GPU con modelos de menos de 1 GB: los GGUF de 79 MB (Q4_0) y 116 MB (Q8_0) permiten medir throughput en hardware modesto.
- Estudio de fallos de alineación: dado que el autor advierte de fugas de tokens especiales y repeticiones, puede emplearse para caracterizar modos de fallo en modelos infraentrenados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la pérdida de entrenamiento y la entropía cruzada de validación no se registraron en el checkpoint (n/a).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones; el GGUF Q4_0 ocupa 78.744.160 B (~75 MB), el Q8_0 115.903.072 B (~111 MB) y el F16 212.118.112 B (~202 MB). El export PyTorch `.pt` ocupa 418.996.591 B (~400 MB).
- GPU recomendadas: cualquier GPU consumer con al menos 1 GB de VRAM es suficiente; no se requiere A100 ni H100. El modelo cabe holgadamente en RTX 4090, RTX 3060 o incluso en iGPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer y también en CPU.
- Opciones de despliegue: fork `ml-lab/llama.cpp` (arquitectura `tesseract`) mediante `llama-cli` y `llama-server`; `llama-server` requiere `-np 1` por el estado recurrente de secuencia única. No hay soporte documentado para vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAT_100M_tessa-sft-v2_111k_600_prerelease | 104,7 M | 2.048 | RAT complejo (tesseract/WereRAT) | tessa-research-preview | Hugging Face, GGUF + PyTorch |
| SmolLM2-135M | 135 M | no disponible en esta ficha | Transformer | no disponible en esta ficha | Hugging Face |
| Qwen2.5-0.5B | 0,5 B | no disponible en esta ficha | Transformer | no disponible en esta ficha | Hugging Face |

La comparación con SmolLM2-135M es pertinente porque el modelo reutiliza su tokenizador, embeddings y cabeza de salida, aunque el tronco y el régimen de entrenamiento son distintos. No se dispone de datos de rendimiento comparables en la información proporcionada, por lo que la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo infraentrenado (research preview): se esperan fugas de tokens especiales, alucinaciones y repeticiones.
- Ventana de entrenamiento de 2.048 tokens; el comportamiento en contextos más largos no está validado.
- Sin filtro de seguridad y sin garantías de seguimiento de instrucciones.
- Solo inglés; no se documenta soporte multilingüe.
- Licencia `tessa-research-preview` con términos de redistribución no definitivos; es necesario contactar con el propietario antes de replicar el modelo o usarlo comercialmente.
- El estado recurrente fijo impide el procesamiento por lotes de secuencias independientes en `llama-server` (requiere `-np 1`).
- No debe usarse como oráculo ni en entornos de producción.
- No se registraron métricas de entrenamiento ni de validación, lo que dificulta evaluar la calidad objetiva del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tesseract-rat/RAT_100M_tessa-sft-v2_111k_600_prerelease
- Checkpoint base: https://huggingface.co/tesseract-rat/RAT_100M_base_111k_prerelease
- Motor (fork de llama.cpp): https://git.pvlb.dev/ml-lab/llama.cpp
- Pipeline: https://git.pvlb.dev/ml-lab/tesseract
- App Android: https://git.pvlb.dev/android/tesseract
- Colección preview: https://huggingface.co/collections/tesseract-rat/preview
