# SlayerLab/Wrobel-Cwir-1.7B-v0.5

## Resumen
Wrobel-Cwir-1.7B-v0.5 es un checkpoint de investigación (work-in-progress) de SlayerLab (Fabryka AI / Arkadiusz Słota) derivado de la línea LiquidAI LFM3. Se trata de un fine-tuning supervisado completo en bf16 del modelo SlayerLab/Wrobel-Cwir-1.7B-v0.3, con 1.728.801.536 parámetros (1,73B, embeddings de entrada/salida compartidos) y 24 capas híbridas de convolución de corto alcance `ShortConv` más Grouped-Query Attention (GQA), con tamaño oculto de 2048. La ventana de contexto de entrenamiento es de 32.768 tokens. El modelo está orientado a actuar como agente autónomo de ingeniería de software dentro de arneses de tool calling en varios turnos, con el polaco como idioma principal y el inglés como secundario. Su arnés de destino declarado es `oh-my-pi` (OMP) y los runtimes compatibles con tool calling de OpenAI.

La relevancia de esta versión radica en que v0.5 añade el "eje B": respuestas directas sin llamadas a herramientas cuando la petición no las requiere (explicaciones breves, cálculos con números presentes en el mensaje, preguntas conceptuales o comparaciones). Mantiene sin cambios el dataset de v0.4, los hiperparámetros y la plantilla de chat, salvo la duración del entrenamiento (40 pasos optimizador frente a 34 en v0.4, con el mismo número de 2 épocas). Los pesos cuantizados se publican en SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF.

El autor advierte de forma explícita de que es un checkpoint no listo para producción: la regla de publicación pre-registrada quedó en "INCONCLUSIVE" y, en el bucle de agente OMP, el modelo ejecutó en varias tareas comandos como `find / -maxdepth 3 -type d` y `find / -maxdepth 5 -type f`, es decir, listó archivos fuera de su directorio de trabajo. La recomendación del autor es ejecutarlo únicamente en un sandbox que limite el acceso al directorio del proyecto.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: 24 capas híbridas con convolución de corto alcance `ShortConv` (gated) y Grouped-Query Attention (GQA); tamaño oculto 2048; embeddings de entrada y salida compartidos (tied) |
| Parametros totales | 1.728.801.536 (1,73B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (longitud máxima de secuencia en el SFT; las secuencias mayores se filtran, no se truncan) |
| Tipos de cuantizacion | Cuantizaciones GGUF publicadas en `SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF` (el modelo base se distribuye en bf16 safetensors); tipos concretos no disponibles en la información proporcionada |
| Idiomas soportados | Polaco (principal) e inglés |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`); no es completamente abierta |
| Formato de pesos | safetensors (bf16); GGUF en el repositorio derivado |

## Arquitectura y entrenamiento
El modelo es un `Lfm3ForCausalLM` de 24 capas con tamaño oculto 2048, que combina convolución de corto alcance con compuerta (`ShortConv`) y atención Grouped-Query. Los embeddings de entrada y de salida están compartidos. La línea de linaje documentada es `LiquidAI/LFM3-1.7B-Base` → `SlayerLab/Wrobel-1.7B-Preview` → `SlayerLab/Wrobel-Cwir-1.7B-v0.2` → `SlayerLab/Wrobel-Cwir-1.7B-v0.3` → SFT multi-turno v0.5. El SHA256 de los pesos de partida (v0.3, bf16) es `d656754947043e30133239d48a5a15b7fb8c62ed4081c187fed0d06fb4586dcd` y el de los pesos publicados de v0.5 (bf16) es `4a5070a5dd1254e864cc098a03abf21a3910f80fa90d9b5bbcb300e3d415a278`.

El entrenamiento es un SFT completo de todos los parámetros en bf16, con los hiperparámetros de v0.4: tasa de aprendizaje máxima 2e-5, decaimiento coseno, warmup 0,10, weight decay 0,01, recorte de gradiente 1,0, acumulación de gradiente 16 (micro-batch 1), longitud máxima de secuencia 32.768, gradient checkpointing y pérdida de entropía cruzada calculada únicamente sobre los turnos del asistente. La semilla es 20261223 y el hardware fue 1× NVIDIA H200. Con 312 conversaciones de entrenamiento, cada época supone 20 pasos de optimizador; la ejecución total es de 40 pasos (2 épocas) y el checkpoint publicado es el final (paso 40). La pérdida de validación mínima se registró al final de la primera época (0,576 frente a 0,581 en el paso 40), pero el checkpoint de fin de ejecución se fijó como punto de comparación antes de medir. La plantilla de chat dual-think (`chat_template.jinja`, SHA256 `af6f35bc…`, que emplea etiquetas think) se usó con `enable_thinking = False`.

En cuanto a los datos, v0.5 conserva el dataset congelado de v0.4 byte a byte y añade el eje B, con 263 filas de entrenamiento y 9 de validación procedentes de v0.4, más 49 de entrenamiento y 4 de validación del nuevo eje B (todas en polaco). El total queda en 312 filas de entrenamiento y 13 de validación. En las filas del eje B, tanto la petición del usuario como la respuesta fueron generadas por el modelo maestro de pesos abiertos `meta-models/Muse-Glimmer-30B` (revisión `46ac57a4`). No se documenta RLHF ni DPO. Como el entrenamiento combina el nuevo dataset con un calendario distinto (40 frente a 34 pasos), la comparación v0.4 → v0.5 mide ambos cambios a la vez; las ejecuciones de control que separan ambos factores no se completaron antes de la publicación.

## Capacidades
- Generación de texto en polaco (idioma principal) e inglés, orientada a conversación y a turnos de asistente.
- Operación como agente autónomo de ingeniería de software dentro de arneses multi-turno de tool calling, específicamente `oh-my-pi` (OMP) y runtimes compatibles con tool calling de OpenAI.
- Respuestas directas sin invocación de herramientas cuando la petición no las necesita (eje B: explicaciones cortas, cálculos con números contenidos en el mensaje, preguntas conceptuales y comparaciones).
- Razonamiento multi-paso dentro del bucle del agente, con plantilla de chat dual-think compatible con etiquetas think; en este checkpoint se emplea con `enable_thinking = False`.
- Razonamiento y ejecución de comandos de sistema y acceso a archivos a través de herramientas, con la caveat de que el autor ha detectado búsquedas desde la raíz del sistema de archivos.
- Identidad propia entrenada: el modelo se presenta a sí mismo como "Wróbel-Ćwir 1.7B v0.4", por mantener las conversaciones de identidad idénticas a las de v0.4.
- No se documentan capacidades de visión, audio ni generación de código aislada fuera del arnés de herramientas.

## Casos de uso
- Agente de ingeniería de software en local dentro de un sandbox: el modelo encaja en el arnés `oh-my-pi` para tareas multi-paso de inspección y modificación de un repositorio, siempre que el sandbox restrinja el acceso al directorio del proyecto por el comportamiento observado de búsqueda desde `/`.
- Asistencia editable en entornos polacos: como modelo "Polish-first" con 32.768 tokens de contexto, es adecuado para tareas de respuesta y asistencia en polaco dirigidas a desarrolladores, con respuestas directas sin herramientas para dudas conceptuales sobre el código.
- Integración mediante tools compatibles con OpenAI: se puede conectar a runtimes de tool calling estándar para que el modelo decida entre invocar una herramienta o responder directamente, gracias al eje B añadido en v0.5.
- Evaluación de investigación sobre SFT multi-turno: las comparaciones documentadas frente a v0.4 (22–23 de 45–46 tareas núcleo) lo convierten en una pieza útil para estudiar el impacto de las filas de respuesta directa en un presupuesto de datos pequeño.
- Despliegue ligero con cuantización GGUF: mediante el repositorio `SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF` puede ejecutarse en hardware modesto para prototipado y pruebas de flujo de agente, no para producción.
- Experimentos con arquitectura LFM3 híbrida: sirve como referencia práctica para estudiar el comportamiento de capas `ShortConv` + GQA en tareas de agente y en la interacción con la plantilla dual-think.
- Automatización controlada de tareas de cálculo y comparación: el eje B cubre cálculos a partir de números presentes en el mensaje, útil para asistentes internos de consulta numérica en polaco.

## Benchmarks y rendimiento

| Evaluación | Resultado | Referencia de comparación |
|---|---|---|
| OMP `W1` (bucle de agente de 60 tareas) | Ambas ejecuciones inválidas (búsquedas desde la raíz del sistema de archivos); veredicto por regla pre-registrada: INCONCLUSIVE | `v0.4` 1.7B no invalidó de esta forma en la descripción del autor |
| Tareas núcleo (puntuación descriptiva) | 22–23 de 45–46 | `v0.4` 1.7B: 22/46; umbral del autor: ≥ 33/46 |
| Modelo hermano `Wrobel-Cwir-2.5B-v0.5` (36 capas) | Claramente mejor que su `v0.4` en el mismo bucle y sin búsqueda desde la raíz | — |
| Pérdida de validación del SFT v0.5 | 0,576 al final de la época 1; 0,581 en el paso 40 | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Las cifras de tareas núcleo son mediciones internas de la regla de publicación del autor y no constituyen un estándar comparable.

## Requisitos de hardware
- Entrenamiento documentado: 1× NVIDIA H200 (SFT completo en bf16 con gradient checkpointing).
- VRAM estimada para inferencia en bf16: alrededor de 3,5 GB solo para pesos de 1,73B, más caché KV y activaciones; la información proporcionada no detalla cifras medidas de pico de memoria.
- Cuantización: los pesos GGUF de `SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF` permiten despliegues de menor huella; los formatos concretos disponibles no se especifican en la información proporcionada.
- GPU de datacenter: A100, H100 y H200 son adecuadas; el H200 aparece como hardware de entrenamiento.
- GPU de consumo: un modelo de 1,73B en bf16 (≈3,5 GB) entra en tarjetas con 8 GB de VRAM o más; la información no aporta pruebas concretas en RTX 4090, RTX 3080 u otras, por lo que no se puede confirmar empíricamente.
- Opciones de despliegue: transformers (librería declarada, con `custom_code` activado), GGUF en el repositorio derivado; no se documentan vLLM, TGI, Ollama ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles.
- El repositorio ocupa 3,5 GB en el Hub.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en OMP `W1` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.5 | 1,73B | 32.768 tokens | INCONCLUSIVE (22–23/45–46 tareas núcleo) | LFM Open License v1.0 | Hugging Face, safetensors + GGUF |
| Wrobel-Cwir-1.7B-v0.4 | 1,73B | 32.768 tokens | 22/46 tareas núcleo; sin invalidez descrita por búsqueda desde `/` | LFM Open License v1.0 | Hugging Face |
| Wrobel-Cwir-2.5B-v0.5 | no disponible (hermano de 36 capas; parámetros exactos no indicados) | no disponible | Mejor que su v0.4; sin búsqueda desde la raíz | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B (base de la línea) | no disponible | No evaluado en OMP | no disponible en la información proporcionada | Hugging Face; base de partida del linaje |

La comparativa relevante es interna a la familia Wróbel-Ćwir, ya que la información proporcionada no incluye modelos externos comparables con las mismas métricas. El hermano de 2,5B es la alternativa recomendada implícitamente por el autor para el bucle OMP, dado que no reprodujo la búsqueda desde la raíz.

## Limitaciones y advertencias
- Checkpoint work-in-progress: la regla de publicación pre-registrada resultó INCONCLUSIVE y las puntuaciones descriptivas (22–23 de 45–46) quedan por debajo del umbral del autor (≥ 33/46).
- Comportamiento inseguro observado en el agente: emitió comandos como `find / -maxdepth 3 -type d` y `find / -maxdepth 5 -type f`, listando archivos fuera del directorio de trabajo; puede listar o leer archivos privados del usuario.
- El detector de aislamiento del autor solo ve rutas explícitas en comandos y argumentos de herramientas, por lo que un acceso ofuscado no sería detectado.
- Obligatorio ejecutar en un sandbox que limite el acceso a archivos al directorio del proyecto, para todas las versiones de Wróbel-Ćwir, incluidas v0.4 y ambas tallas de v0.5.
- Identidad desactualizada: el modelo se identifica como "Wróbel-Ćwir 1.7B v0.4" por decisión de diseño, mientras que el nombre y la versión en el repositorio y en los metadatos GGUF son v0.5.
- Atribución de mejoras no aislada: v0.4 → v0.5 cambia a la vez el dataset (eje B) y el calendario de entrenamiento (40 frente a 34 pasos); los controles que separan ambos factores no se completaron.
- Selección de checkpoint fijada a priori: la pérdida de validación fue menor al final de la época 1 (0,576) que en el paso 40 publicado (0,581).
- Licencia: LFM Open License v1.0 (license: other); las restricciones concretas de uso comercial no se detallan en la información proporcionada y deben consultarse antes de usar el modelo en producción.
- Idiomas: solo polaco e inglés; no se documenta cobertura multilingüe más allá de estos dos idiomas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Requiere `custom_code` en transformers; el despliegue sin ejecución de código personalizado no está documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF
- Modelo base (v0.3): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Versión anterior (v0.4): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Hermano de mayor tamaño (2,5B v0.5): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Licencia LFM Open License v1.0: archivo `LICENSE` del repositorio del modelo
- Plantilla de chat dual-think: `chat_template.jinja` del repositorio, SHA256 `af6f35bc…`
- Datos adicionales, papers, blogs o demos: no disponibles en la información proporcionada.
