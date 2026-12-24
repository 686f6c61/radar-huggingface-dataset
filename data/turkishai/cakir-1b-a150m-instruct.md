# turkishai/Cakir-1B-A150M-Instruct

## Resumen

Çakır-1B-A150M-Instruct es la variante afinada para instrucciones de Cakir-1B-A150M-Base, un modelo de lenguaje híbrido **tokenizer-free y byte-level** para turco desarrollado por DevHunterAI como proyecto de investigación independiente. Combina una familia arquitectónica que el autor describe como Byte Latent Transformer + híbrido Mamba2/GQA + MoE disperso con un bucle latente tipo Ponder, con ~1,13B de parámetros totales y ~153M activos por token (top-1 de 16 expertos).

El modelo procesa UTF-8 crudo byte a byte, sin tokenizador, con una ventana de contexto de 3072 bytes (512 parches de 6 bytes). Fue preentrenado con ~3B tokens de texto turco y después afinado con ~59.000 diálogos nativos en turco, más packs sintéticos de identidad y memoria episódica. La propia model card lo posiciona explícitamente como un artefacto de investigación, no como un chatbot de producción: su interés está en la arquitectura que demuestra, no en una calidad conversacional competitiva en benchmarks.

La relevancia actual radica en su enfoque poco común: un modelo byte-level sin tokenizador, con estado espacio (Mamba2) y MoE disperso, aplicado a un idioma con morfología aglutinante como el turco, donde los tokenizadores subóptimos suelen penalizar el rendimiento. El repositorio en Hugging Face es un espejo comunitario (turcoshi/turkishai) del original de DevHunterAI, con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Byte Latent Transformer + híbrido Mamba2/GQA + MoE disperso + bucle latente tipo Ponder |
| Parámetros totales | ~1,13B |
| Parámetros activos | ~153M (top-1 de 16 expertos) |
| Longitud de contexto | 3072 bytes (512 parches × 6 bytes) |
| Tipos de cuantización | No disponible en la documentación del repositorio |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (blob con claves `config` y `model`); no se indica GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura es una combinación de componentes: tokenizador inexistente (entrada y salida de bytes UTF-8 crudos), codificador a nivel de parches de 6 bytes (el modelo trabaja sobre 512 parches en contexto), capas híbridas de Mamba2 con atención GQA (Grouped Query Attention), una mezcla de expertos dispersa con 16 expertos y selección top-1 (~153M parámetros activos de ~1,13B totales) y un bucle latente de estilo Ponder que permite iteración interna adicional por token. Esta combinación busca reducir el coste de inferencia por token frente a un transformer denso del mismo tamaño total, manteniendo la interfaz byte-level.

El preentrenamiento usó aproximadamente 3B tokens (~12 GB) del corpus `hasankursun/turkish-corpus-100b`. El afinado (SFT v2) se realizó con solo datos nativos en turco, sin traducción automática: 4.440 diálogos filtrados de `serhatkagans/turkish-chat-sft-v3` y 54.561 de `MarulAI/Marul-SFT-TR` (con filtrado de diálogos con tool use y respuestas de más de ~1500 bytes), más ~940 diálogos sintéticos de identidad y smalltalk y ~940 diálogos de memoria episódica (373 plantillas únicas) con ejemplos negativos para evitar confabulación. El autor reporta dos técnicas clave: **replay mixing** (40 % de cada lote proveniente del corpus de preentrenamiento, no de los datos SFT) y una **deriva de pesos** mediana de ~2,1 % respecto al modelo base, frente al ~4,8 % destructivo de la versión SFT v1 con datos traducidos. Una pasada final de ~95 pasos con LR 2e-5 sobre el pack episódico con 40 % de replay de SFT completa el recetario.

## Capacidades

- Generación de texto en turco con interfaz byte-level (sin tokenizador), incluyendo caracteres turcos como Ç, ğ, ı, İ, ö, ş, ü.
- Respuestas conversacionales cortas en formato de chat con plantilla `### Kullanıcı: ...` / `### Çakır: ...`.
- Identidad consistente como Çakır, desarrollado por DevHunterAI, y respuestas a preguntas frecuentes de smalltalk (estado, chistes, capacidades).
- Recuerdo episódico dentro de la conversación de datos proporcionados por el usuario (nombre, ciudad, profesión, mascota, equipo, comida), con ejemplos negativos para responder "no me lo dijiste, no lo sé" en lugar de inventar.
- Respuestas factuales simples heredadas del preentrenamiento cuando se aplica replay (por ejemplo, mencionar Ankara como capital de Turquía).
- Inferencia con `best_of` (muestreo de varios candidatos y reselección por NLL del propio modelo) y parada por bytes (`stop_bytes`).
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas o código avanzado; los diálogos con tool use se filtraron del conjunto de entrenamiento.

## Casos de uso

- Investigación de arquitecturas tokenizer-free: el modelo permite estudiar el comportamiento de un híbrido Mamba2 + MoE byte-level sobre un idioma aglutinante como el turco, comparando con transformers densos y tokenizadores BPE.
- Prototipos de chat en turco de baja latencia: con ~153M parámetros activos, sirve para validar pipelines conversacionales cortos en entornos de investigación y docencia, siempre con la advertencia de que la calidad es limitada.
- Experimentos de memoria episódica en contexto: las ~940 plantillas de memoria permiten evaluar si el modelo recuerda datos del usuario (nombre, ciudad, mascota) dentro de los 3072 bytes de contexto y si sabe admitir desconocimiento.
- Evaluación de estrategias de decodificación byte-level: `best_of=4`, `temperature=0.4`, `top_k=20` y `no_repeat_ngram=10` están documentados por el autor como necesarios para evitar bucles degenerados, lo que lo convierte en una plataforma para investigar decodificación en modelos sin tokenizador.
- Estudio de catástrofe de olvido y replay mixing: la comparación entre SFT v1 y v2 (con y sin replay del 40 %) ofrece un caso documentado para medir deriva de pesos y pérdida de conocimiento factual tras el afinado.
- Base para demostraciones académicas de Mamba2 y MoE: su implementación en PyTorch (`CakirByteLM`, `CakirConfig`) y licencia MIT facilitan su uso en laboratorios y proyectos formativos sin restricciones comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la documentación; por tamaño total (~1,13B parámetros en el blob `.pt`) y tamaño del repositorio (4,5 GB), el checkpoint completo cabe en GPUs de 8 GB o más en mitad de precisión; ~153M parámetros activos por token reducen el coste computacional de la decodificación.
- GPU recomendadas: no aportadas por el autor. El ejemplo de uso carga en CPU (`map_location="cpu"`) y mueve el modelo a CUDA con `.cuda()`; cualquier GPU NVIDIA con soporte CUDA y al menos ~8 GB de VRAM es suficiente para el checkpoint completo.
- Consumidor: cabe en una RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, etc.; también en placas de 8 GB si se usa precisión reducida o se cuantiza con herramientas PyTorch.
- Despliegue: el autor proporciona un script Python con PyTorch nativo (`torch.load` + `model.load_state_dict`); no se documenta soporte oficial para vLLM, llama.cpp, Ollama o TGI, ni formatos GGUF o safetensors.
- Latencia y throughput: no se publican cifras; el posicionamiento es "respuestas cortas" con `max_new_patches=24`, lo que implica ventanas de generación muy breves.

## Comparativa con modelos similares

No hay benchmarks comparativos publicados por el autor. La comparación siguiente es estructural y no de rendimiento, con modelos representativos de la misma categoría (LLM pequeños para turco o byte-level):

| Modelo | Parámetros totales | Contexto | Tokenizer | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cakir-1B-A150M-Instruct | ~1,13B (~153M activos) | 3072 bytes | Byte-level, sin tokenizador | MIT | Hugging Face (espejo comunitario) |
| Cakir-1B-A150M-Base | ~1,13B (~153M activos) | 3072 bytes | Byte-level, sin tokenizador | MIT | Hugging Face |
| Modelos densos turcos de ~1B (referencia genérica) | No disponible | No disponible | BPE/sentencepiece | Variada | Variada |
| BTC-Byte / modelos byte-level de辜 referencia | No disponible | No disponible | Byte-level | Variada | Variada |

## Limitaciones y advertencias

- El propio autor califica el modelo como artefacto de investigación: la calidad conversacional es real pero limitada e inconsistente; no es un chatbot de producción.
- Entrenado con solo ~3B tokens, muy por debajo de modelos de tamaño similar; el conocimiento factual es escaso y la alucinación es un riesgo alto, aunque se entrenó con ejemplos negativos para mitigar confabulación.
- Ventana de contexto de 3072 bytes (512 parches × 6 bytes), equivalente a muy pocos caracteres en turco; no apto para documentos largos ni conversaciones multi-turno extensas.
- El formato de chat requiere coincidencia exacta de bytes en la plantilla `### Kullanıcı: ...` / `### Çakır: ...` (con la Ç turca); errores de plantilla degradan severamente las respuestas.
- Decodificación byte-level tiende a bucles degenerados sin `no_repeat_ngram`, `temperature` baja y `best_of`; el uso con parámetros por defecto puede fallar.
- Solo turco: no hay soporte documentado de otros idiomas (aunque las etiquetas indican solo `tr`).
- Licencia MIT: permite uso comercial y modificación sin restricción, pero no hay garantía de idoneidad; el espejo comunitario pide citar a los autores originales.
- El repositorio en Hugging Face es un espejo de comunidad (turcoshi/turkishai) con 0 descargas y 0 likes; los pesos no se modificaron, pero conviene verificar el commit original de DevHunterAI antes de producción.

## Enlaces

- Modelo en Hugging Face (espejo comunitario): https://huggingface.co/turkishai/Cakir-1B-A150M-Instruct
- Modelo original: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Instruct
- Modelo base: https://huggingface.co/DevHunterAI/Cakir-1B-A150M-Base
- Dataset de preentrenamiento: https://huggingface.co/datasets/hasankursun/turkish-corpus-100b
- Dataset SFT: https://huggingface.co/datasets/serhatkagans/turkish-chat-sft-v3
- Dataset SFT: https://huggingface.co/datasets/MarulAI/Marul-SFT-TR
- Licencia MIT: https://opensource.org/license/mit
