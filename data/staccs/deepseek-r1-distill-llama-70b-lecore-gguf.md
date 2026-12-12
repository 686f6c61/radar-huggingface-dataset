# staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF

## Resumen

El repositorio `staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF` es una distribución en formato GGUF del modelo `deepseek-ai/DeepSeek-R1-Distill-Llama-70B`, publicada por el usuario staccs bajo el paraguas de un proyecto denominado "open bake". El modelo base es un destilado de DeepSeek-R1 sobre la arquitectura Llama, con 70.553.706.560 parámetros totales (unos 70,5 mil millones), desarrollado originalmente por DeepSeek y redistribuido aquí en cuantizaciones GGUF para su uso en llama.cpp, Ollama y LM Studio.

El interés de esta ficha reside en dos capas: por un lado, el modelo subyacente es un destilado de razonamiento de gran tamaño con licencia MIT, útil para tareas de razonamiento multi-paso y matemáticas; por otro, la model card del repositorio es inusualmente confusa y contiene afirmaciones sobre "circuitos" (SHA-256, QWork/1, Leanify/1) que el propio autor reconoce como no verificadas. El repositorio se presenta explícitamente como un "open bake" en estado pendiente, no como una versión validada del modelo.

La relevancia práctica es limitada pero concreta: ofrece pesos GGUF de un modelo de 70B en dos cuantizaciones (lecore-mix de 25,33 GiB y Q4_K_M de 39,60 GiB) que caben en hardware de gama alta de consumo o en estaciones con 36 GB o 128 GB de memoria unificada. La licencia MIT del modelo base facilita el uso comercial, aunque la documentación del repositorio no aclara del todo el estado de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Llama (`LlamaForCausalLM`, `model_type: llama`) |
| Parametros totales | 70.553.706.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | lecore-mix (25,33 GiB de pesos), Q4_K_M (39,60 GiB de pesos) |
| Idiomas soportados | en (ingles) segun la model card |
| Licencia | MIT |
| Formato de pesos | GGUF (repo de 72,8 GB); el modelo base upstream usa safetensors |

## Arquitectura y entrenamiento

El modelo base `deepseek-ai/DeepSeek-R1-Distill-Llama-70B` es un destilado de DeepSeek-R1 sobre la arquitectura Llama, con `LlamaForCausalLM` como clase de modelo y `model_type: llama`. Esto implica un transformer decoder-only estándar con atención causal, sin mezcla de expertos ni mecanismos híbridos SSM. El proceso de destilación consiste en transferir las capacidades de razonamiento del modelo R1 (originalmente entrenado con refuerzo) a un modelo Llama de 70B mediante entrenamiento supervisado sobre trazas de razonamiento generadas por el profesor; la model card del repositorio no aporta detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO adicionales.

La innovación técnica que se anuncia en el repositorio (los "circuitos" SHA-256, QWork/1 y Leanify/1, junto con un supuesto manifiesto `qwencoin-circuits.json`) no está verificada: el propio autor marca la fila `forward-reads-circuit` como `fail` y reconoce que "una construcción que no produjo tensores no es un bake". La model card indica que no se ha generado ningún token desde ningún checkpoint con los loaders de TensorFold (ROCm, MLX, MPS), que están en PRs abiertos. En la práctica, debe tratarse como un GGUF estándar del modelo base, sin circuitos funcionales demostrados.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredadas del destilado de DeepSeek-R1.
- Razonamiento matemático y resolución de problemas tipo GSM8K, con resultados reportados en la propia model card.
- Generación de código y tareas de programación, aunque sin benchmarks específicos publicados en la información disponible.
- Soporte de tool calling / function calling: la model card menciona un "tool slot" nativo con sintaxis `generic_openai/deepseek_plain` y `openai_tools_jinja`, pero el estado de esa integración está marcado como pendiente (`tool-slot` en la work list).
- Capacidades de agente y razonamiento multi-paso: el modelo base soporta cadenas de razonamiento largas, aunque la model card no detalla un modo "thinking" explícito con etiquetas think.
- Multilingüe: limitado a inglés según el campo `language: en` de la model card; no se declaran otros idiomas.
- Capacidades especiales anunciadas (circuitos SHA-256, Leanify) no verificadas y, por tanto, no utilizables en producción.

## Casos de uso

- Razonamiento matemático asistido: el modelo puede resolver problemas de aritmética y álgebra paso a paso; la model card reporta un 83,0 % en GSM8K strict sobre una submuestra de 100 problemas, lo que lo hace adecuado para tutores o validadores de ejercicios.
- Generación de código en pipelines de desarrollo: al ser un destilado de R1, mantiene capacidad de razonamiento sobre código; puede integrarse en flujos de revisión o generación de tests, aunque sin benchmarks de HumanEval publicados en la información disponible.
- Despliegue local en estaciones de trabajo: la cuantización lecore-mix (25,33 GiB de pesos, 27,83 GiB totales) cabe en equipos con 36 GB de memoria unificada, como un Mac de 36 GB o una Strix Halo de 128 GB, lo que permite inferencia privada sin GPU dedicada.
- Experimentación con llama.cpp y Ollama: el repositorio incluye instrucciones directas para `ollama run hf.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF:Q4_K_M` y para `llama-cli -hf`, lo que facilita pruebas rápidas de razonamiento en local.
- Evaluación de cuantizaciones: sirve como caso de estudio para comparar el impacto de cuantizaciones agresivas; la model card reporta una caída drástica de MMLU (69,8 % en lecore-mix frente a 25,3 % en una cuantización affine de 3 bits simulada).
- Investigación sobre destilación de razonamiento: útil para estudiar cómo se comportan los destilados de R1 en formato GGUF y con cuantizaciones de baja precisión, aunque con la advertencia de que los "circuitos" anunciados no están validados.
- Atención al cliente o asistentes conversacionales en inglés: el modelo soporta generación conversacional multi-turno, aunque la ausencia de plantilla de chat upstream (`Chat template: none upstream`) obliga a definir una plantilla propia.

## Benchmarks y rendimiento

Los datos provienen de la model card del repositorio, ejecutados con lm-eval-harness 0.4.9 sobre los pesos enviados desquantizados a bf16 en GPU. Se trata de submuestras (primeras 10 preguntas de cada una de las 57 materias de MMLU; primeros 100 problemas de GSM8K), con un ruido de muestreo estimado de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 69,8 % | 83,0 % | 86,0 % |
| stock 3-bit affine, group 64 (simulado) | 25,3 % | 0,0 % | 0,0 % |

No se han publicado resultados de benchmarks adicionales (HumanEval, MATH, BBH) en la información disponible. La comparación con la cuantización affine de 3 bits es interna al repositorio y no equivale a una comparación con otros modelos de la misma categoría.

## Requisitos de hardware

- VRAM estimada para inferencia: lecore-mix requiere 27,83 GiB totales (25,33 GiB de pesos); Q4_K_M requiere 42,10 GiB totales (39,60 GiB de pesos).
- GPU recomendadas: para Q4_K_M se necesita al menos 48 GB de VRAM (A100 80GB, H100, o memoria unificada de 128 GB en Strix Halo); para lecore-mix, 36 GB de memoria unificada o GPU de 40–48 GB.
- ¿Cabe en GPU de consumo? No en tarjetas de 24 GB (RTX 4090, RTX 3090): la model card marca explícitamente "no" para 24 GB en ambas cuantizaciones. Sí cabe en equipos con 36 GB de memoria unificada (Mac de 36 GB) usando lecore-mix, y en Strix Halo de 128 GB con cualquiera de las dos.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama, LM Studio. TensorFold (ROCm, MLX, MPS) está anunciado pero sus loaders siguen en PRs abiertos y no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-70B-lecore-GGUF (este repo) | 70,5B | no disponible | 69,8 % (submuestra) | 83,0 % strict (submuestra) | MIT | GGUF |
| deepseek-ai/DeepSeek-R1-Distill-Llama-70B (base) | 70,5B | no disponible | no disponible | no disponible | MIT | safetensors |
| DeepSeek-R1-Distill-Qwen-32B | 32,8B | no disponible | no disponible | no disponible | MIT | safetensors, GGUF |
| Llama 3.3 70B Instruct | 70,6B | 128k | no disponible | no disponible | Llama 3.3 Community License | safetensors, GGUF |

La comparación se limita a parámetros y licencia, ya que la información proporcionada no incluye benchmarks de los modelos alternativos. El modelo base upstream y los destilados de Qwen son las alternativas naturales; Llama 3.3 70B es el competidor de mismo tamaño, pero con licencia comunitaria más restrictiva que la MIT de este repositorio.

## Limitaciones y advertencias

- Los "circuitos" SHA-256, QWork/1 y Leanify/1 anunciados en la model card no están verificados: la propia gate marca `forward-reads-circuit` como `fail` y varias filas como `pending`. No deben asumirse capacidades criptográficas o de verificación en producción.
- La model card retira explícitamente afirmaciones previas sobre "fleet bookends" y circuitos generados; el repositorio incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado ni documentado.
- Riesgo de alucinación: inherente a los modelos de razonamiento destilados, especialmente en tareas de matemáticas y código cuando la cuantización es agresiva; la caída de MMLU a 25,3 % en 3-bit affine simulada muestra la sensibilidad a la precisión.
- Licencia MIT del modelo base, pero la documentación del repositorio no aclara si los pesos redistribuidos mantienen exactamente la licencia original; conviene verificar antes de uso comercial.
- Sin plantilla de chat upstream (`Chat template: none upstream`), lo que obliga a definir una plantilla propia para uso conversacional.
- No cabe en GPU de consumo de 24 GB; requiere 36 GB o más de memoria unificada o GPU de 48 GB.
- Los benchmarks son submuestras con ruido de ±2–4 puntos; no deben citarse como resultados completos de MMLU o GSM8K.
- El estado del repositorio es "open bake" pendiente; no es una versión validada ni recomendada para producción sin pruebas propias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/DeepSeek-R1-Distill-Llama-70B-lecore-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Llama-70B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
