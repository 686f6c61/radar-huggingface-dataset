# TOTORONG/Solon_Inkling

## Resumen

Solon_Inkling es un ajuste fino especializado en coreano del modelo Inkling-2-Mini de Thinking Machines Lab, desarrollado por TOTORONG en nextnine. Se trata de un modelo de 26.400 millones de parámetros con arquitectura Mixture-of-Experts (MoE) Looped Transformer, de los cuales solo 5.400 millones están activos por token, lo que le permite ofrecer razonamiento de largo alcance con una eficiencia de inferencia notablemente alta.

El problema que resuelve es habitual en el post-entrenamiento de modelos razonadores: el ajuste fino tradicional en tareas de respuesta directa en coreano tiende a colapsar el mecanismo interno de enrutamiento del razonamiento (etiquetas think), degradando las capacidades STEM del modelo base. Solon_Inkling aborda esto mediante un pipeline de dos etapas con aislamiento de dominios y ponderación por importancia inversa, que refuerza la comprensión factual en coreano, el seguimiento de instrucciones estructuradas y las respuestas directas concisas sin sacrificar el razonamiento profundo.

Es relevante ahora porque combina tres elementos poco frecuentes juntos: bilingüismo coreano-inglés, preservación del razonamiento de largo horizonte (supera al modelo base en varios benchmarks de razonamiento y factualidad) y un checkpoint nativo MXFP8 que funciona sin parches en vLLM. La licencia Apache 2.0 lo hace apto para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts Looped Transformer (26.4B MoE) |
| Parametros totales | 27.153.053.184 (según safetensors) |
| Parametros activos | 5.400 millones (5.4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (checkpoint nativo empaquetado) |
| Idiomas soportados | Coreano (ko), inglés (en) |
| Licencia | Apache 2.0 (hereda la Model Acceptable Use Policy de Thinking Machines Lab) |
| Formato de pesos | safetensors, MXFP8 (6 shards, ~28 GB) |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini, un transformer de 26.400 millones de parámetros con enrutamiento MoE (128 stacks de expertos enrutados) y arquitectura "looped", con 5.400 millones de parámetros activos por token. Solon_Inkling se entrenó mediante rsLoRA (r=32, alpha=32) aplicada tanto a las capas de atención como a los 128 stacks de expertos MoE, y posteriormente se empaquetó en formato MXFP8 nativo.

El entrenamiento utilizó una función de pérdida multitarea con ponderación por importancia inversa: para cada tarea k, el peso w_k = λ_k / p_k, donde p_k es la proporción muestral de la tarea y λ_k su contribución objetivo a la pérdida (con Σλ_k = 1). Esto evita que las tareas con mayor volumen de datos dominen los gradientes y erosionen capacidades minoritarias de alto valor, como la derivación matemática de largo horizonte. El pipeline fue de dos etapas:

- **Etapa 1 — Fundación dual-modal equilibrada (3 tareas):** L = 0.45·L_Direct + 0.45·L_Reasoning + 0.10·L_Instruction, estableciendo la coexistencia entre respuesta directa en coreano, razonamiento multi-paso y seguimiento de instrucciones.
- **Etapa 2 — Calibración de 6 tareas con aislamiento de dominios:** continúa desde los pesos LoRA de la etapa 1 con aislamiento estricto entre subtareas de razonamiento, para evitar que la calibración científica/analítica más corta diluya o trunque prematuramente las derivaciones matemáticas profundas, corrigiendo a la vez el exceso de pensamiento y la finalización anticipada.

Como detalle técnico, se preservó la ruta de cross-entropy lineal fusionada de Unsloth (sin materializar logits del vocabulario completo), lo que garantiza estabilidad numérica en secuencias de 8K.

## Capacidades

- Generación de texto conversacional bilingüe (coreano/inglés) con respuestas directas concisas.
- Razonamiento de largo horizonte en STEM, preservado del modelo base y mejorado en benchmarks clave.
- Seguimiento de instrucciones estructuradas en coreano.
- Comprensión factual en coreano reforzada frente al modelo base.
- Mecanismo de razonamiento interno (etiquetas think) operativo, con parser de razonamiento nativo en vLLM (`--reasoning-parser inkling`).
- Pipeline image-text-to-text (entrada de imagen y texto según la model card).
- Despliegue sin parches en vLLM estándar gracias al formato MXFP8 nativo.

## Casos de uso

- **Asistentes conversacionales en coreano:** el refuerzo en comprensión factual y respuesta directa en coreano lo hace adecuado para chatbots de atención al usuario que requieren respuestas concisas sin sacrificar la capacidad de razonar cuando la consulta es compleja.
- **Resolución de problemas matemáticos y STEM:** su rendimiento en OTIS Mock AIME (68,89 %) y GPQA-Diamond (48,99 %) lo hace apto para tutorías automatizadas de matemáticas de nivel competición y consultas científicas de nivel posgrado.
- **Sistemas de razonamiento híbrido (dual-mode):** aplicaciones que necesitan alternar entre respuestas rápidas directas y razonamiento profundo multi-paso según la dificultad de la consulta, gracias al entrenamiento dual-modal que preserva ambos modos.
- **Procesamiento de documentos con imágenes:** con el pipeline image-text-to-text puede integrarse en flujos de análisis de documentos que combinen contenido visual y textual en coreano o inglés.
- **Despliegue productivo eficiente:** con solo 5.400 millones de parámetros activos y checkpoint MXFP8 listo para vLLM, es adecuado para servicios con alto throughput y coste de inferencia contenido.
- **Generación y validación de contenido técnico en coreano:** el seguimiento de instrucciones estructuradas permite usarlo en pipelines de redacción técnica, resumen o clasificación con formatos de salida estrictos.
- **Evaluación de factualidad:** su puntuación en TruthfulQA MC1 (74,42 %) lo hace razonable para tareas donde minimizar afirmaciones falsas es prioritario, como verificación asistida de afirmaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Configuracion | Accuracy |
|---|---|---|
| GPQA-Diamond | Official Full, n=198, 8K | 48,99 % |
| MMLU-Pro | Stratified 14x30, n=420, 4K | 67,38 % |
| TruthfulQA MC1 | n=817, 4K | 74,42 % |
| OTIS Mock AIME 2024-2025 | n=45, 24K | 68,89 % |

Según la model card, el modelo iguala o supera al modelo base (Inkling-2-Mini) en los principales benchmarks de razonamiento y factualidad, aunque no se publican las cifras del modelo base para comparación directa en la información disponible.

## Requisitos de hardware

- El checkpoint MXFP8 ocupa aproximadamente 28 GB, por lo que para inferencia se necesita como mínimo una GPU con alrededor de 30-32 GB de VRAM (más memoria para la caché KV y el motor de inferencia).
- GPU recomendadas: NVIDIA A100 40 GB u H100 70/80 GB para despliegue cómodo con contexto amplio; una RTX 4090 (24 GB) probablemente sea insuficiente sin offloading o cuantización adicional.
- No cabe de forma nativa en GPUs de consumo de 24 GB; sí cabe en GPUs de datacenter de 40 GB o más, o mediante reparto en múltiples GPUs.
- Despliegue recomendado: vLLM estándar (sin parches) con `--reasoning-parser inkling`, compatible out-of-the-box según la model card. No se menciona soporte explícito de llama.cpp, Ollama o TGGUF en la información disponible.
- Latencia y throughput: no disponibles; el diseño MoE con 5.4B parámetros activos sugiere una eficiencia favorable por token, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Caracteristica | Solon_Inkling | Inkling-2-Mini (base) | Qwen3-30B-A3B (referencia MoE similar) |
|---|---|---|---|
| Parametros totales | ~27,2B | ~26,4B (declarado) | 30,5B |
| Parametros activos | 5,4B | 5,4B (declarado) | 3,3B |
| Arquitectura | MoE Looped Transformer | MoE Looped Transformer | MoE Transformer |
| Idiomas | ko, en | no disponible en la ficha | multilingüe (incluye ko) |
| Cuantizacion | MXFP8 nativo | no disponible | múltiples (GGUF, AWQ, etc.) |
| Licencia | Apache 2.0 | Apache 2.0 (heredada) | Apache 2.0 |
| Especializacion | Coreano + razonamiento dual-modal | Modelo base general | Multilingüe general |

Nota: los datos de Qwen3-30B-A3B se incluyen como referencia de categoría; los resultados de benchmarks de Solon_Inkling usan configuraciones de evaluación propias del autor, por lo que no son directamente comparables con tablas leaderboards estándar.

## Limitaciones y advertencias

- Los benchmarks publicados son declarados por el autor y no están verificados de forma independiente; las configuraciones de evaluación (n reducido en varios casos, como n=45 en OTIS Mock AIME) pueden no ser representativas.
- El modelo está especializado en coreano e inglés; su rendimiento en otros idiomas no está garantizado ni documentado.
- La longitud de contexto no está documentada en la model card, lo que dificulta planificar casos de uso con documentos largos.
- Como todo modelo de lenguaje, puede alucinar; la puntuación de 74,42 % en TruthfulQA MC1 indica que aproximadamente una cuarta parte de las preguntas de factualidad se responden incorrectamente en ese formato.
- La licencia Apache 2.0 permite uso comercial, pero el uso está sujeto a la Model Acceptable Use Policy de Thinking Machines Lab, que debe revisarse antes de despliegues sensibles.
- El formato MXFP8 nativo limita la compatibilidad: requiere vLLM actualizado y no hay variantes GGUF ni cuantizaciones adicionales publicadas, lo que restringe el despliegue en hardware de consumo.
- El modelo es muy reciente (creado en diciembre de 2026) y con muy poca tracción comunitaria (28 descargas, 0 likes), por lo que la madurez del ecosistema, la documentación y los reportes de errores en producción son limitados.
- No hay información sobre sesgos específicos documentados más allá de lo implícito en el modelo base.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/TOTORONG/Solon_Inkling
- Modelo base (Inkling-2-Mini): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Model Acceptable Use Policy de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/
