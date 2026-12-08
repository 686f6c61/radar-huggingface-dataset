# roman220220/gemma-4-E2B-it-qat-phone-GGUF

## Resumen

Gemma 4 E2B it qat phone GGUF es una cuantización de terceros del modelo Gemma 4 E2B de Google, publicada por el usuario roman220220. Parte del checkpoint oficial `google/gemma-4-E2B-it-qat-q4_0-unquantized`, que Google entrenó con quantization-aware training (QAT) específicamente para el formato Q4_0 de llama.cpp, y produce un GGUF de 2,86 GB para el decodificador de texto más un mmproj de 0,99 GB con las torres de visión y audio. El resultado es medio gigabyte más pequeño que el GGUF oficial de Google (3,35 GB) y, según las mediciones del autor, con una perplejidad ligeramente inferior a la del propio modelo en bf16.

El modelo es multimodal: acepta texto, imagen y audio (pipeline image-text-to-text) y está pensado para ejecutarse en dispositivos móviles y equipos de consumo, no en servidores. El repositorio pesa 4,4 GB en total y acumula 905 descargas desde su creación en octubre de 2026.

La relevancia de esta ficha está en que muestra una técnica de cuantización mixta (Q4_0 + Q8_0 + Q4_K + Q6_K por tensor) que mejora la relación calidad/tamaño respecto al GGUF oficial de Google, manteniendo la licencia Apache 2.0 del modelo base. Es, por tanto, una opción interesante para quien quiera desplegar Gemma 4 E2B en local con llama.cpp, Ollama o aplicaciones móviles con requisitos de memoria ajustados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión + audio), basada en Gemma 4 E2B; detalles internos de capas y atención no disponibles |
| Parametros totales | 4.628.569.635 (4,63 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF mixta: Q4_0 (149 lineales de texto, idénticos a Google), Q8_0 (126 lineales), Q4_K (embeddings por capa), Q6_K (embeddings de tokens); mmproj sin modificar respecto a Google |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); dos ficheros: decodificador de texto (2,86 GB) y mmproj (0,99 GB) |

## Arquitectura y entrenamiento

El modelo base es Gemma 4 E2B, un transformer multimodal de Google que integra un decodificador de texto y torres separadas de visión y audio con sus proyectores correspondientes. Google lo entrenó con quantization-aware training para que los pesos funcionaran bien a 4 bits en el formato Q4_0 de llama.cpp; el checkpoint resultante es `google/gemma-4-E2B-it-qat-q4_0-unquantized`, del que deriva esta cuantización. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación de esta build es la asignación de precisión por tensor. El autor mantiene los 149 lineales de texto en Q4_0 byte a byte idénticos a los de Google, sube 126 lineales a Q8_0 (seleccionados por pérdida de calidad medida en KL por MB sobre la build MLX, principalmente puertas y proyecciones pequeñas por capa y proyecciones de atención), cuantiza la tabla de embeddings por capa a Q4_K (que ocupa aproximadamente la mitad del modelo y es la fuente principal del ahorro de tamaño) y deja los embeddings de tokens en Q6_K, igual que Google. La conversión se hizo con `llama-quantize --tensor-type` a partir del GGUF bf16 del checkpoint QAT. El autor reporta una perplejidad de 42,24 frente a 42,84 del bf16 y 46,47 del GGUF oficial de Google, medidas con `llama-perplexity --kl-divergence` sobre wikitext-2 (32 fragmentos de 512 tokens); una PPL por debajo del bf16 está dentro del ruido del test, ya que el modelo QAT fue entrenado a través de sus pesos de 4 bits.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia de Gemma 4 (tokens de control `<|turn>` y `<|channel>`), que exige `--jinja` en llama.cpp para funcionar correctamente.
- Comprensión de imágenes: el autor verificó la descripción de una fotografía de un zorro como "a small mammal with reddish-orange fur" usando `llama-mtmd-cli` con el mmproj.
- Transcripción de audio: verificada palabra por palabra con un clip hablado ("the quick brown fox jumps over the lazy dog").
- Razonamiento y respuesta a preguntas factuales (el autor probó tres hechos sobre el Imperio romano).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional en móvil: con 2,86 GB de decodificador en Q4_0, el modelo cabe en la memoria de un teléfono de gama alta actual y permite chat multi-turno sin conexión, que es el escenario para el que el autor lo diseñó ("phone" en el nombre).
- Descripción de imágenes en local: usando el mmproj de 0,99 GB con `llama-mtmd-cli`, se puede construir una herramienta de accesibilidad o de catalogación de fotos que describa imágenes sin enviar datos a la nube.
- Transcripción de audio offline: el mismo mmproj permite transcribir notas de voz o reuniones en el propio dispositivo, útil en entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: al ser un GGUF compatible con llama.cpp, Ollama y LLMTray, sirve para validar rápidamente una app image-text-to-text antes de invertir en infraestructura mayor.
- Despliegue en equipos sin GPU dedicada: el tamaño reducido permite ejecutarlo en CPU con llama.cpp en portátiles modestos, con latencia aceptable para tareas no interactivas.
- Servicio de API compatible con OpenAI en local: LLMTray expone una API compatible con OpenAI sobre este GGUF, lo que permite conectar agentes de código y aplicaciones existentes sin modificar el cliente.
- Evaluación comparativa de cuantizaciones: útil para investigadores que quieran reproducir el análisis de perplejidad y KL del autor y comparar estrategias de cuantización mixta.

## Benchmarks y rendimiento

| Modelo | Tamaño GGUF | PPL (wikitext-2) | PPL vs bf16 |
|---|---|---|---|
| bf16 de los pesos QAT | 9,27 GB | 42,84 | referencia |
| GGUF oficial de Google (`gemma-4-E2B_q4_0-it.gguf`) | 3,35 GB | 46,47 | +8,5% |
| Esta build (`gemma-4-E2B-it-qat-phone-Q4_0.gguf`) | 2,86 GB | 42,24 | −1,4% |

Medición con `llama.cpp llama-perplexity --kl-divergence` contra el GGUF bf16, wikitext-2 (test) en crudo, 32 fragmentos de 512 tokens. El autor advierte que la PPL ligeramente inferior al bf16 está dentro del ruido del test. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,9 GB para el decodificador de texto en Q4_0; hay que sumar unos 1 GB adicionales si se carga el mmproj para visión o audio (total cercano a 3,9 GB).
- GPU recomendadas: no se especifican en la información disponible; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería poder cargar el modelo completo, incluyendo el mmproj.
- Cabe en GPU consumer: sí, por el tamaño del fichero; el autor lo orienta explícitamente a teléfonos y equipos locales.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` con `--jinja` obligatorio), Ollama, LLMTray para Windows (x64 y ARM64) y LLMTray para macOS mediante la build MLX hermana. El autor indica compatibilidad con "endpoints_compatible".
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño | PPL | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (roman220220, Q4_0 mixta) | 4,63 mil millones | no disponible | 2,86 GB + 0,99 GB mmproj | 42,24 | Apache 2.0 | Hugging Face, llama.cpp, Ollama, LLMTray |
| GGUF oficial de Google (Q4_0) | 4,63 mil millones | no disponible | 3,35 GB | 46,47 | Apache 2.0 | Hugging Face |
| Checkpoint bf16 de los pesos QAT | 4,63 mil millones | no disponible | 9,27 GB | 42,84 | Apache 2.0 | Hugging Face |
| Build MLX hermana (roman220220) | 4,63 mil millones | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, LLMTray macOS |

No se dispone de datos de otros modelos de la misma categoría (por ejemplo, alternativas multimodales de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización de terceros, no un modelo oficial de Google; la calidad y el mantenimiento dependen del autor roman220220.
- La plantilla de chat de Gemma 4 usa tokens de control propios y requiere `--jinja` en llama.cpp; sin esa opción el chat se rompe, según advierte el autor.
- El mmproj se reutiliza sin modificar del GGUF oficial de Google, por lo que las capacidades de visión y audio dependen de ese fichero y de su compatibilidad con la versión de llama.cpp empleada.
- La perplejidad reportada se midió en un único conjunto (wikitext-2, 32 fragmentos de 512 tokens); no hay evaluación en tareas downstream que confirme el rendimiento en producción.
- No hay información sobre sesgos conocidos, riesgo de alucinación específico, idiomas soportados ni limitaciones de contexto.
- Licencia Apache 2.0, la misma que el modelo base, por lo que en principio permite uso comercial; conviene revisar igualmente los términos del modelo base de Google.
- El repositorio tiene 0 likes y 905 descargas, lo que indica una adopción todavía limitada y poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/gemma-4-E2B-it-qat-phone-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- GGUF oficial de Google: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-gguf
- Build MLX hermana: https://huggingface.co/roman220220/gemma-4-E2B-it-qat-phone-mlx
- Código y notas del método: https://github.com/rromenskyi/quant-ternary/tree/main/gemma4-quant
- LLMTray para Windows: https://github.com/ipsupport-llc/llmtray-windows
- LLMTray para macOS: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- LLMTray en Microsoft Store: https://apps.microsoft.com/detail/9NPT1456KS29
