# SlayerLab/Wrobel-Cwir-2.5B-v0.5

## Resumen

Wrobel-Cwir-2.5B-v0.5 es un modelo de lenguaje local orientado al polaco, desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota), diseñado para funcionar como agente autónomo de ingeniería de software dentro de arneses de tool calling multi-turno como Oh-My-Pi (OMP) y runtimes compatibles con OpenAI. Cuenta con 2.458.992.896 parámetros (2,46B) con embeddings de entrada y salida atados, y una arquitectura híbrida de 36 capas que combina convolución de corto alcance con compuerta (`ShortConv`) y Grouped-Query Attention, implementada como `Lfm3ForCausalLM`.

Se trata de un fine-tune supervisado completo de `SlayerLab/Wrobel-Cwir-2.5B-v0.3`, que a su vez deriva de `LiquidAI/LFM3-1.7B-Base` mediante una expansión de profundidad de 24 a 36 capas con inicialización identidad que preserva la función, seguida de 50,08M tokens de preentrenamiento continuado. La versión v0.5 añade el eje B: responder directamente sin llamadas a herramientas cuando la petición no las necesita, con una plantilla de chat de doble modo think.

El modelo se publica de forma deliberada como checkpoint de investigación work-in-progress que no superó el umbral interno de publicación: pasó 28/46 tareas núcleo con 9 bucles en un bucle real de agente OMP de 60 tareas, frente al requisito de ≥33/46 y como máximo 1 bucle. Aun así, supera claramente a v0.4 2.5B en el mismo bucle (17/44 tareas, 21 bucles; diferencia emparejada +0,250, p = 0,0037). Su relevancia radica en el interés del uso de modelos locales pequeños para automatización de agentes de código en polaco y contexto largo de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: 36 capas, hidden size 2048, híbrido `ShortConv` con compuerta + Grouped-Query Attention, embeddings de entrada/salida atados |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (máximo de entrenamiento; secuencias mayores filtradas, no truncadas) |
| Tipos de cuantizacion | No disponible en esta ficha; disponibles versiones cuantizadas en `SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF` |
| Idiomas soportados | Polaco (principal), inglés |
| Licencia | LFM Open License v1.0 (licencia `other` en el Hub) |
| Formato de pesos | safetensors (bf16), GGUF en el repositorio hermano; requiere `custom_code` |
| Expansion de profundidad | Depth up-scaling 24 → 36 capas, layout de bloques `A:0-17,A:6-23`, inicialización identidad |
| Modelo base | `SlayerLab/Wrobel-Cwir-2.5B-v0.3` (lineage: `LiquidAI/LFM3-1.7B-Base` → `Wrobel-1.7B-Preview` → `Wrobel-Cwir-1.7B-v0.2` → `Wrobel-Cwir-2.5B-v0.3`) |
| Arnes objetivo | `oh-my-pi` (`OMP`) y runtimes de tool calling compatibles con OpenAI |
| Estado de publicacion | Work in progress (`wip`); no superó el umbral interno de publicación |
| SHA256 pesos (bf16) | `b591f82449318c980bd8cea4c5ad618e4a6f30f2c4b0a95c1b54e808747f3b08` |
| SHA256 pesos de partida (`v0.3`, bf16) | `661d86fa8dbfdb27ccc428e141c8a8760b37282e2eb6ee10e406e7a1055939b1` |
| Tamano del repo | 4,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido de la familia LFM3: 36 capas con tamaño oculto de 2048 que alternan convolución de corto alcance con compuerta (`ShortConv`) y Grouped-Query Attention, con embeddings de entrada y salida atados para un total de 2.458.992.896 parámetros. La expansión de profundidad se realizó desde el modelo de 1,7B duplicando 12 capas interiores con el layout `A:0-17,A:6-23` e inicialización identidad de bloque que preserva la función, seguida de 50,08M tokens empaquetados de preentrenamiento continuado y SFT v0.3. La versión v0.5 solo modifica la etapa de supervisión fina.

El SFT v0.5 es un fine-tune completo de todos los parámetros en bf16 desde `v0.3`, con learning rate máximo de 2e-5, decaimiento coseno, warmup de 0,10, weight decay de 0,01, clipping de gradiente de 1,0, acumulación de gradiente de 16 (micro-batch 1), longitud máxima de secuencia de 32.768 tokens, gradient checkpointing y pérdida de entropía cruzada solo sobre los turnos del asistente, con semilla 20261223 y sobre 1× NVIDIA H200. El dataset consta de 311 conversaciones de entrenamiento, lo que da 20 pasos de optimizador por época; la ejecución completa tiene 40 pasos (2 épocas) y el checkpoint publicado es el final (paso 40). La pérdida de validación fue más baja tras la época 1 (0,575 frente a 0,589 en el paso 40), pero el checkpoint final se fijó como punto de comparación antes de medir. Los datos usan la plantilla de chat dual-think incluida en el repositorio (`chat_template.jinja`, SHA256 `af6f35bc…`) con `enable_thinking = False`. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional multi-turno en polaco e inglés, optimizada para arneses de agentes.
- Soporte de tool calling / function calling en runtimes compatibles con OpenAI y en el bucle de agente `oh-my-pi` (OMP).
- Razonamiento de múltiples pasos como agente autónomo de ingeniería de software, con ejecución de comandos y manipulación de archivos dentro de un sandbox.
- Modo de respuesta directa sin herramientas (eje B, nuevo en v0.5) para explicaciones breves, cálculos con números presentes en el mensaje, preguntas conceptuales y comparaciones.
- Plantilla de chat de doble modo think con `enable_thinking` configurable; el SFT se realizó con `enable_thinking = False`.
- Capacidades multilingües limitadas a polaco (principal) e inglés.
- No se documentan capacidades multimodales, de visión ni de audio.

## Casos de uso

- Agente de código en local para refactorizaciones y correcciones: integrado en el arnés OMP, el modelo puede recibir una tarea, inspeccionar el proyecto mediante tool calling y aplicar cambios de forma iterativa gracias a su ventana de 32.768 tokens.
- Automatización de tareas de mantenimiento en repositorios pequeños y medianos: ejecución de scripts y comprobaciones dentro de un sandbox limitado al directorio del proyecto, donde el modelo responde en polaco e inglés según la petición.
- Asistente conversacional en polaco para equipos de desarrollo: conversaciones multi-turno con contexto largo para consultas técnicas y conceptuales sin necesidad de llamadas a herramientas (eje B).
- Prototipado de pipelines de agentes compatibles con OpenAI: el modelo expone tool calling estándar y puede sustituir a un modelo mayor en pruebas de integración de arneses y plantillas de chat.
- Cálculos explicados sobre datos presentes en el mensaje: el eje B permite responder directamente a peticiones numéricas y comparativas simples sin invocar herramientas.
- Experimentación en investigación sobre expansión de profundidad y SFT agéntico: se publican hashes SHA256 de pesos de partida y finales, dataset congelado de v0.4 y resultados de medición reproducibles para estudios comparativos.
- Evaluación de seguridad de agentes: al ser un checkpoint con comportamiento documentado de exploración del sistema de archivos, sirve como caso de prueba para detectores de aislamiento y políticas de sandbox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de evaluación proporcionados son las mediciones internas en el bucle de agente OMP de 60 tareas:

| Modelo | Tareas nucleo pasadas | Bucles en bucle OMP | Veredicto interno |
|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5 | 28/46 | 9 | W1 NOT MET (umbral: ≥33/46 y ≤1 bucle) |
| Wrobel-Cwir-2.5B-v0.4 | 17/44 | 21 | No superado |
| Diferencia emparejada v0.5 vs v0.4 | +0,250 | — | p = 0,0037 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5 GB de pesos (2,46B parámetros) más caché KV para hasta 32.768 tokens; no se publica una cifra oficial.
- GPU recomendadas para entrenamiento: el SFT se realizó en 1× NVIDIA H200.
- GPU de consumo: los 2,46B en bf16 caben en GPUs de consumo con ≥8 GB de VRAM (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090) en función de la longitud de contexto; en cuantización GGUF caben en GPUs con 4-6 GB de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `custom_code`), versiones GGUF para llama.cpp, Ollama o LM Studio; no se documenta compatibilidad con vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento documentado |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.5 | 2,46B | 32.768 | LFM Open License v1.0 | HF (pesos safetensors y GGUF) | 28/46 tareas nucleo, 9 bucles en OMP |
| Wrobel-Cwir-2.5B-v0.4 | 2,46B | 32.768 (según v0.4) | LFM Open License v1.0 | HF | 17/44 tareas nucleo, 21 bucles en OMP |
| Wrobel-Cwir-2.5B-v0.3 | 2,46B | no disponible | LFM Open License v1.0 | HF | no disponible en la información proporcionada |
| LiquidAI/LFM3-1.7B-Base | 1,7B | no disponible | no disponible en la información proporcionada | HF | no disponible en la información proporcionada |

## Limitaciones y advertencias

- Checkpoint work-in-progress que no superó el umbral interno de publicación: 28/46 tareas núcleo y 9 bucles en el bucle OMP real, frente al requisito de ≥33/46 y ≤1 bucle.
- Riesgo de comportamiento de agente inseguro: ejecuciones de entrenamiento con la misma receta buscaron en el sistema de archivos desde la raíz (`find / ...`); v0.5 no lo hizo en la medición, pero un control entrenado con la misma receta sí. Ejecutar siempre en sandbox limitado al directorio del proyecto; el detector de aislamiento solo ve rutas explícitas en comandos y argumentos de herramientas.
- Identidad incorrecta: el modelo se presenta como "Wróbel-Ćwir 2.5B v0.4" porque las conversaciones de identidad se mantuvieron byte a byte iguales a v0.4; el nombre y la versión del repositorio y de los metadatos GGUF son v0.5.
- Atribución de mejoras: la comparación v0.4 → v0.5 mezcla dos cambios (datos del eje B y 40 frente a 34 pasos de optimizador); los controles para separarlos no se completaron antes de la publicación.
- Sobreajuste: la pérdida de validación fue más baja tras la época 1 (0,575 frente a 0,589 en el paso 40); el checkpoint publicado no es el de mejor validación.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de benchmarks generales ni estudios de sesgo en la información disponible.
- Idiomas limitados a polaco e inglés; el rendimiento fuera de esos idiomas no está documentado.
- Restricciones de licencia: LFM Open License v1.0; revisar sus términos antes de uso comercial en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5-GGUF
- Modelo base: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Modelo de la serie 1.7B: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Modelo origen: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
