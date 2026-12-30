# SlayerLab/Wrobel-Cwir-2.5B-v0.5

## Resumen

Wrobel-Cwir-2.5B-v0.5 es un checkpoint de investigación publicado por SlayerLab (Fabryka AI, Arkadiusz Słota), un ajuste fino supervisado completo de `SlayerLab/Wrobel-Cwir-2.5B-v0.3` orientado a operar como agente autónomo de ingeniería de software dentro de harnesses multi-turno con llamadas a herramientas (`Oh-My-Pi / OMP` y runtimes compatibles con tool calling de OpenAI). Tiene 2.458.992.896 parámetros (2,46B) y una arquitectura `Lfm3ForCausalLM` de 36 capas híbridas que combinan convolución de corto alcance con compuerta (`ShortConv`) y atención con consultas agrupadas (GQA).

El modelo esta entrenado con prioridad para el polaco (idioma principal) y soporte de inglés, y su linaje parte de `LiquidAI/LFM3-1.7B-Base`, pasa por una expansión de profundidad de 24 a 36 capas con inicialización de identidad y 50,08M de tokens de preentrenamiento continuo, y culmina en varias rondas de SFT multi-turno. La versión v0.5 añade el eje `B`: responder directamente sin llamadas a herramientas cuando la petición no las requiere.

Es relevante ahora porque muestra el estado del arte en modelos pequeños (por debajo de 3B) especializados en bucles agénticos reales, pero también porque el autor lo publica como *work-in-progress* que **no supero su propio umbral de calidad**: la regla interna exigía ≥33/46 tareas núcleo y como máximo 1 bucle en un agente `OMP` real de 60 tareas, y v0.5 obtuvo 28/46 con 9 bucles. Aun así, mejora de forma estadísticamente significativa a v0.4 (17/44 tareas, 21 bucles; diferencia emparejada +0,250, p = 0,0037).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: 36 capas híbridas `ShortConv` (convolución de corto alcance con compuerta) + GQA, hidden size 2048, embeddings de entrada/salida atados |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens (ventana de entrenamiento; las secuencias más largas se filtran, no se truncan) |
| Tipos de cuantizacion | GGUF disponible en `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF` (niveles de cuantización concretos no disponibles) |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (bf16), con `custom_code` y `chat_template.jinja` en el repositorio |

## Arquitectura y entrenamiento

La arquitectura es una variante híbrida de `Lfm3ForCausalLM` en la que 36 capas alternan convolución de corto alcance con compuerta (`ShortConv`) y atención con consultas agrupadas (GQA), con size oculto de 2048 y embeddings atados. Las capas se obtuvieron por *depth up-scaling* desde `SlayerLab/Wrobel-Cwir-1.7B-v0.2`: se duplicaron 12 capas interiores con un esquema de bloques `A:0-17,A:6-23` e inicialización de identidad que preserva la función, y después se aplicaron 50,08M de tokens empaquetados de preentrenamiento continuo más SFT v0.3 para llegar a `SlayerLab/Wrobel-Cwir-2.5B-v0.3`.

v0.5 modifica únicamente la etapa de fine-tuning. Se trata de un SFT completo (todos los parámetros, bf16) partiendo de `v0.3`, con learning rate pico 2e-5, decaimiento coseno, warmup 0,10, weight decay 0,01, recorte de gradiente 1,0, acumulación de gradientes 16 con micro-batch 1, longitud máxima 32.768, gradient checkpointing, pérdida de entropía cruzada exclusivamente sobre los turnos del asistente, semilla 20261223 y ejecución en 1× NVIDIA H200. Con 311 conversaciones de entrenamiento, una época equivale a 20 pasos de optimizador; el run completo son 40 pasos (2 épocas) y se publica el checkpoint final. La pérdida de validación mínima se alcanzó tras la época 1 (0,575 frente a 0,589 en el paso 40). Los datos de v0.4 se conservan byte a byte y se añade el eje `B` (respuestas directas sin herramientas). El entrenamiento usa la plantilla de chat de doble pensamiento incluida en el repositorio (`chat_template.jinja`) con `enable_thinking = False`, es decir, etiquetas think desactivadas en entrenamiento.

## Capacidades

- Generación de texto en polaco (idioma principal) e inglés.
- Razonamiento y respuesta directa sin herramientas: el eje `B` añadido en v0.5 cubre explicaciones breves, cálculos con números presentes en el mensaje, preguntas conceptuales y comparaciones.
- Llamada a herramientas y *function calling* en runtimes compatibles con OpenAI y en el harness `Oh-My-Pi / OMP`.
- Operación como agente de software en múltiples pasos dentro de bucles con herramientas, con hasta 60 tareas por bucle en las pruebas internas.
- Gestión de conversaciones multi-turno con ventana de 32.768 tokens.
- Plantilla de chat de doble pensamiento en el repositorio (activación y desactivación mediante `enable_thinking`).
- Capacidad multilingüe limitada a polaco e inglés; no hay soporte de visión, audio ni streaming declarado.

## Casos de uso

- Agente de refactorización de código en un pipeline: ejecutar en un entorno `OMP` o compatible con OpenAI, con herramientas de lectura, escritura y ejecución de pruebas, aprovechando los 32.768 tokens de ventana para mantener el contexto de ficheros relevantes.
- Asistencia de programación en polaco: atender consultas de desarrolladores polacos sobre API y fragmentos de código en su idioma nativo, donde la mayoría de modelos pequeños rinden peor que en inglés.
- Automatización de tareas de consola con límites de acceso: pedir al modelo instrucciones para inspeccionar el repositorio o ejecutar comandos, siempre en sandbox, dado el comportamiento observado de búsquedas desde la raíz del sistema de archivos.
- Resolución de incidencias en un bot de soporte técnico: la pertinencia de responder sin llamadas a herramientas (eje `B`) permite contestar dudas breves y cálculos sencillos sin disparar un bucle innecesario de tool calling.
- Generación de scripts de automatización de bajo coste en local: al ser un modelo de 2,46B, cabe en GPU de consumo y puede ejecutarse en portátiles o estaciones de trabajo sin conexión.
- Clasificación y enrutado de peticiones en un sistema de agentes: usar el modelo como primer eslabón que decide si una petición requiere herramientas o una respuesta directa.
- Evaluación comparativa de robustez de harnesses: al ser un checkpoint experimental con métricas publicadas, sirve como referencia para validar mundos de aislamiento (sandbox) y detectores de bucles.

## Benchmarks y rendimiento

Datos publicados en la model card (evaluación interna del autor, no benchmarks estándar):

| Metrica | Wrobel-Cwir-2.5B-v0.4 | Wrobel-Cwir-2.5B-v0.5 | Umbral interno |
|---|---|---|---|
| Tareas núcleo superadas | 17/44 | 28/46 | ≥33/46 |
| Bucles en agente `OMP` de 60 tareas | 21 | 9 | ≤1 |
| Diferencia emparejada (v0.4 → v0.5) | — | +0,250 (p = 0,0037) | — |
| Pérdida de validación | no disponible | 0,575 (época 1) / 0,589 (paso 40) | — |

No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información proporcionada. El veredicto interno del autor es **W1 NOT MET**.

## Requisitos de hardware

- Inferencia en bf16: los pesos pesan 4,9 GB en el repositorio y requieren aproximadamente 5 GB de VRAM solo para pesos, más caché KV para la longitud de contexto usada (no se publican mediciones de VRAM máximas).
- Opciones cuantizadas: existe `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF`, que permite cargar el modelo en GPU de consumo de 8-16 GB según el nivel de cuantización elegido; los niveles concretos no están documentados en la información disponible.
- GPU aptas: cualquier GPU con al menos ~8 GB para cuantización agresiva; NVIDIA RTX 3090/4090 y GPUs de datacenter (A100, H100) son aptas para bf16. El entrenamiento se realizó en 1× NVIDIA H200.
- Despliegue: `transformers` con `trust_remote_code` (el repositorio usa `custom_code`), `vLLM` si el soporte de `Lfm3ForCausalLM` está disponible en la versión instalada, `llama.cpp` u `Ollama` mediante los GGUF, y `TGI` no disponible de forma nativa.
- Latencia y throughput: no disponibles. La arquitectura híbrida ShortConv+GQA reduce el coste de atención en secuencias largas frente a un transformer puro equivalente, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5 (este) | 2,46B | 32.768 | LFM Open License v1.0 | pl, en | HF: safetensors + GGUF |
| SlayerLab/Wrobel-Cwir-2.5B-v0.4 | 2,46B | 32.768 (asumido por linaje) | LFM Open License v1.0 | pl, en | HF: safetensors + GGUF |
| LiquidAI/LFM3-1.7B-Base | ~1,7B | no disponible | LFM Open License v1.0 | no disponible | HF |
| Qwen2.5-3B-Instruct | 3,1B | no disponible | Qwen License (según versión) | multilingüe | HF |

El único dato comparativo inequívoco publicado por el autor es la mejora de v0.5 sobre v0.4 (+0,250 en tareas núcleo, p = 0,0037). Frente a modelos generalistas de la misma categoría como Qwen2.5-3B o Llama 3.2-3B, no hay comparativas publicadas en la información disponible; las métricas de v0.5 son de carácter interno y no son directamente trasladables a benchmarks estándar.

## Limitaciones y advertencias

- Checkpoint de investigación *work-in-progress* que no supero el umbral interno de publicación (28/46 frente a 33/46; 9 bucles frente a máximo 1). No apto para uso en producción sin evaluación propia.
- Riesgo documentado de bucles infinitos y de comandos que buscan desde la raíz del sistema de archivos (`find / ...`). El autor recomienda ejecutar siempre en sandbox con acceso restringido al directorio del proyecto; el detector de aislamiento solo ve rutas explícitas en comandos y argumentos.
- Identidad incoherente: el modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" aunque el repositorio y los metadatos GGUF indican v0.5. Esto se hizo deliberadamente para mantener idénticas las conversaciones de identidad, pero puede confundir en integraciones.
- La comparación v0.4 → v0.5 mezcla dos cambios (datos del eje `B` y calendario de 40 vs 34 pasos); los runs de control que los separarían fueron inválidos, así que la atribución de la mejora a los datos no está demostrada.
- Capacidades multilingües restringidas a polaco e inglés.
- Riesgo de alucinación no cuantificado; no hay batería de evaluación de sesgos publicada.
- Licencia LFM Open License v1.0: revisar sus condiciones antes de un uso comercial, dado que no es una licencia permisiva estándar tipo Apache o MIT.
- Requiere `trust_remote_code` en `transformers`, lo que implica ejecutar código del autor del modelo.
- Los resultados de benchmarks son métricas internas de un agente `OMP` de 60 tareas; no deben interpretarse como rendimiento general.

## Enlaces

- Repositorio del modelo: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
- Checkpoint base (v0.3): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Modelo raíz del linaje: LiquidAI/LFM3-1.7B-Base (no se ha proporcionado URL directa en la información disponible)
- Licencia LFM Open License v1.0: fichero `LICENSE` del propio repositorio
- Paper, blog, demo o repositorio de código: no disponibles en la información proporcionada
