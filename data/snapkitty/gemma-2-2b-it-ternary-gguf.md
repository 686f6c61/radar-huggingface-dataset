# Snapkitty/gemma-2-2b-it-ternary-gguf

## Resumen

`Snapkitty/gemma-2-2b-it-ternary-gguf` es una conversión a pesos ternarios del modelo instructivo Gemma 2 2B de Google, empaquetada en formato GGUF por el usuario Snapkitty. El artefacto parte de un checkpoint ternario publicado en el repositorio `ternary-shards` de AHMADALIPARR y se ha reconstruido en bloques Q4_0 estándar para que pueda cargarse en runtimes GGUF compatibles con Gemma 2. El resultado es un fichero de 1,48 GB que conserva los valores y escalas de los pesos ternarios originales.

El modelo base, Gemma 2 2B Instruct, es un transformer decoder-only de 2.614.341.888 parámetros entrenado por Google DeepMind con un contexto nativo de 8.192 tokens y ajuste instructivo mediante SFT y RLHF. Esta versión ternaria busca reducir drásticamente el peso en disco y el ancho de banda de memoria respecto al checkpoint original en bfloat16, manteniendo la plantilla de chat instructiva de Gemma 2.

La relevancia actual del artefacto es acotada: se trata de una cuantización experimental de bajo perfil (380 descargas, sin likes) orientada a despliegues en hardware con recursos muy limitados, como se ilustra en la demo Soul Forge 4K sobre Jetson Orin con llama.cpp b3496. No incluye benchmarks publicados ni documentación sobre la pérdida de calidad respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), pesos ternarios empaquetados en bloques Q4_0 |
| Parametros totales | 2.614.341.888 (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Gemma 2 2B soporta 8.192 tokens) |
| Tipos de cuantizacion | Ternaria empaquetada en Q4_0 (fichero `gemma-2b-ternary-q4-exact.gguf`, 1,48 GB) |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (con Gemma Prohibited Use Policy) |
| Formato de pesos | GGUF |
| Tamano del repo | 1,5 GB |
| Modelo base | google/gemma-2-2b-it |
| Runtime probado | llama.cpp b3496 (demo sobre Jetson Orin) |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 2 2B Instruct, un transformer decoder-only de Google con atención multi-cabeza, normalización RMSNorm y activaciones GeGLU, ajustado para instrucciones mediante supervisión y preferencias humanas. Sobre ese checkpoint, el autor aplica una cuantización ternaria (pesos restringidos a tres valores) y posteriormente empaqueta los valores y escalas resultantes en bloques Q4_0 estándar, de modo que el fichero GGUF es legible por runtimes que esperan cuantización Q4_0 convencional. El fichero incluye un `SHA256SUMS` para verificación de integridad.

No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni el procedimiento exacto de ternarización (por ejemplo, si se usó quantización post-entrenamiento con calibración o un método tipo BitNet/Ternary Weight Quantization). Tampoco se especifica si hubo ajuste fino adicional tras la ternarización. La model card únicamente describe el proceso de empaquetado y remite al repositorio `ternary-shards` para el origen del checkpoint ternario.

## Capacidades

- Generación de texto conversacional con plantilla de chat instructiva de Gemma 2.
- Razonamiento básico y respuesta a instrucciones heredadas del ajuste instructivo del modelo base.
- Generación de código y matemáticas a nivel de modelo pequeño (2B), sin garantías de calidad tras la ternarización.
- Soporte multilingüe heredado de Gemma 2, aunque la lista de idiomas no está declarada en el artefacto.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags).
- Ejecución en runtimes GGUF de bajo consumo, incluida demo en Jetson Orin.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en este artefacto.

## Casos de uso

- Despliegue en dispositivos de borde: el fichero de 1,48 GB permite ejecutar el modelo en placas como Jetson Orin con llama.cpp, útil para asistentes locales sin conexión.
- Prototipado rápido de chatbots: la plantilla de chat de Gemma 2 Instruct permite montar un asistente conversacional básico con un único fichero GGUF.
- Evaluación de cuantización ternaria: sirve como referencia para medir la degradación de calidad frente al Gemma 2 2B Instruct original en tareas concretas.
- Inferencia en CPU con memoria limitada: el empaquetado Q4_0 reduce el ancho de banda de memoria y permite correr el modelo en equipos sin GPU dedicada.
- Filtrado y clasificación de texto ligera: tareas de etiquetado o resumen corto donde la latencia y el tamaño importan más que la precisión máxima.
- Educación y experimentación: útil para estudiar el impacto de pesos ternarios en un modelo instructivo conocido, con verificación de integridad mediante SHA256.
- Generación de texto en pipelines de CI: al ser un artefacto pequeño y determinista en formato, se puede integrar en pruebas automatizadas de runtimes GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con el fichero ternario Q4_0 de 1,48 GB, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para despliegue cómodo; probado en Jetson Orin (memoria unificada).
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, GTX 1660 o superiores con 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (versión b3496 probada), y potencialmente otros runtimes GGUF compatibles con Gemma 2; Ollama y vLLM no están confirmados para este artefacto.
- Latencia y throughput: no disponibles; la model card solo menciona streaming de respuesta en Jetson Orin sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Snapkitty/gemma-2-2b-it-ternary-gguf | 2,6B | no disponible | GGUF ternario Q4_0 | Gemma Terms | Experimental, sin benchmarks |
| google/gemma-2-2b-it | 2,6B | 8.192 tokens | safetensors | Gemma Terms | Modelo base oficial, referencia de calidad |
| Gemma 2 2B en GGUF Q4_0 estándar (p. ej. bartowski) | 2,6B | 8.192 tokens | GGUF Q4_0 | Gemma Terms | Cuantización convencional, mayor comunidad |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens | safetensors/GGUF | Apache 2.0 | Alternativa de tamaño similar con licencia permisiva |

## Limitaciones y advertencias

- La ternarización degrada la calidad respecto al Gemma 2 2B Instruct original; no hay métricas publicadas que cuantifiquen esa pérdida.
- Riesgo de alucinación inherente a modelos de 2B, potencialmente acentuado por la cuantización agresiva.
- La lista de idiomas no está declarada; el soporte multilingüe es el heredado del modelo base y no está verificado en este artefacto.
- Licencia Gemma Terms of Use con Gemma Prohibited Use Policy: restricciones de uso comercial y de redistribución que se aplican en cascada al artefacto derivado.
- Artefacto de muy baja adopción (380 descargas, 0 likes) y creado recientemente; sin validación comunitaria ni mantenimiento garantizado.
- No se documenta soporte de tool calling, agentes ni contexto largo extendido; el contexto efectivo debe asumirse como el del modelo base (8.192 tokens) hasta confirmación.
- El empaquetado Q4_0 de pesos ternarios es una solución de compatibilidad; runtimes que no interpreten correctamente las escalas podrían producir salidas incorrectas.
- Verificar el checksum `SHA256SUMS` antes de desplegar, dado el origen no oficial del checkpoint ternario.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/gemma-2-2b-it-ternary-gguf
- Repositorio de checkpoints ternarios: https://github.com/AHMADALIPARR/ternary-shards
- Modelo base: https://huggingface.co/google/gemma-2-2b-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
- llama.cpp: https://github.com/ggerganov/llama.cpp
