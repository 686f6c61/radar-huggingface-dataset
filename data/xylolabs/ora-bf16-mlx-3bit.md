# Xylolabs/Ora-BF16-MLX-3bit

## Resumen

Ora-BF16-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Amazon-FAR/Ora-BF16, un vision-language-action (VLA) de 9B parámetros desarrollado originalmente por Amazon FAR (Frontier AI & Robotics) y orientado al control de robots. La versión aquí descrita la publica Xylolabs, que aplica cuantización afín de 3 bits con `group_size=64` sobre el checkpoint BF16 de referencia, manteniendo intactos los 333 tensores del codificador visual y los ficheros del tokenizador de acciones.

El modelo resuelve una tarea concreta: razonar en lenguaje natural sobre una escena captada por cámara y emitir acciones de control para dos brazos robóticos a 30 Hz. Su relevancia radica en que reduce el peso del modelo a 4,845 GB, lo que permite ejecutarlo en Apple Silicon con MLX sin renunciar por completo a la fidelidad respecto a BF16, si bien con una degradación medible frente a otras cuantizaciones del mismo modelo.

La ficha describe la variante 3-bit exclusivamente; el modelo base Ora-BF16 es el origen de los datos de arquitectura y capacidades recogidos aquí.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en Qwen3.5-9B; librería MLX |
| Parámetros totales | 9B (según la model card del modelo base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3-bit afín (affine), `group_size=64` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); repo de 5,0 GB |

## Arquitectura y entrenamiento

El modelo es una política VLA construida sobre Qwen3.5-9B y exportada por Amazon FAR en BF16 sin cuantizar. La model card del modelo base menciona que incluye un procesador de cámara, tokenizador de texto y tokenizador de acciones, y que el modelo razona en palabras mientras controla dos brazos robóticos a 30 Hz. No se detalla composición del dataset, número de tokens de entrenamiento ni si hubo RLHF o DPO; la model card indica que el paper, el código de entrenamiento y la infraestructura de RL están "coming soon".

La variante Xylolabs aplica una cuantización afín de 3 bits con `group_size=64` sobre los tensores del modelo. Los 333 tensores del codificador visual y los ficheros del tokenizador de acciones quedan sin modificar, de modo que la pérdida de fidelidad respecto a BF16 proviene únicamente de los pesos cuantizados del backbone lingüístico. El autor documenta una corrección posterior (22-12-2026) en los nombres de los tensores de visión del `model-00001-of-00001.safetensors`.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural como entrada al control robótico.
- Comprensión de imagen (pipeline `image-text-to-text`): interpretación de escenas captadas por cámara.
- Emisión de acciones de control para dos brazos robóticos a 30 Hz mediante tokenizador de acciones específico.
- Razonamiento en palabras ("reasoning traces") antes de emitir la acción, según la descripción del modelo base.
- Gestión de conversación multi-turno implícita en el pipeline declarado `conversational`.
- Capacidades multilingües: no disponible.
- Tool calling, agentes y modos de razonamiento especiales: no documentados en la información disponible.

## Casos de uso

- Control de brazos robóticos en bucle cerrado: el modelo recibe la imagen de la escena y emite tokens de acción a 30 Hz, lo que permite pilotar una célula de manipulación con dos brazos desde Apple Silicon mediante MLX.
- Prototipado de políticas VLA en local: al pesar 4,845 GB en 3 bits, se puede cargar en un Mac con Apple Silicon para iterar sobre prompts y comprobar el comportamiento antes de desplegar la versión BF16, 4-bit o 6-bit en el robot.
- Investigación sobre el impacto de la cuantización en políticas VLA: los datos de KL y Top-1 publicados frente a BF16 permiten estudiar cómo degrada la precisión al reducir bits en tareas de acción robótica.
- Integración en entornos sin GPU NVIDIA: la librería MLX está orientada a Apple Silicon, lo que ofrece una vía de ejecución alternativa en equipos macOS donde no hay CUDA.
- Demostraciones interactivas en el navegador: el modelo base tiene un demo en Hugging Face Spaces; esta variante puede servir de fuente para reproducer localmente el comportamiento de dicho demo en un Mac.
- Análisis de umbral de compresión: para equipos con poca memoria, esta variante 3-bit es la opción más ajustada del barrido de Xylolabs (8/6/4/3 bits), adecuada para experimentos donde el presupuesto de tamaño (menos de 5 GB) prima sobre la fidelidad.

## Benchmarks y rendimiento

La model card de Xylolabs publica puntuaciones de fidelidad frente a la referencia BF16 del modelo base, medidas con ventanas de 512 tokens (WikiText-2: 80 ventanas; chat: 39; held-out: 40). La métrica es divergencia KL media y acuerdo Top-1.

| Repo | Bits | Group | Tamaño | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Ora-BF16-MLX-8bit | 8-bit | 64 | 10,460 GB | 0,000582 | 0,000499 | 0,000474 | 0,000518 | 98,64% |
| Ora-BF16-MLX-6bit | 6-bit | 64 | 8,214 GB | 0,003531 | 0,003115 | 0,003082 | 0,003243 | 97,06% |
| Ora-BF16-MLX-4bit | 4-bit | 64 | 5,968 GB | 0,044688 | 0,040213 | 0,035504 | 0,040135 | 89,75% |
| Ora-BF16-MLX-3bit | 3-bit | 64 | 4,845 GB | 0,173720 | 0,162653 | 0,151198 | 0,162524 | 80,76% |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Repo de 5,0 GB en disco; el checkpoint cuantizado en MLX pesa 4,845 GB, por lo que la VRAM/unified memory recomendada ronda los 6 GB, cifra no indicada en la model card.
- Diseñado para Apple Silicon: la librería MLX y la etiqueta `apple-silicon` apuntan a ejecución nativa en chips M1 a M4.
- Cabría en Mac con 16 GB de memoria unificada con margen amplio; la viabilidad en equipos de 8 GB no está documentada en la información disponible.
- Despliegue mediante MLX-VLM (`python -m mlx_vlm.generate --model Xylolabs/Ora-BF16-MLX-3bit --image scene.jpg --prompt "..."`).
- Opciones alternativas del mismo autor en otros formatos: GGUF (para llama.cpp), NVFP4 (para GPUs Blackwell o inferencia cuantizada en float4) y versiones MLX de 4, 6 y 8 bits.
- Latencia y throughput no están publicados en la información disponible; el modelo base indica control a 30 Hz en su formato original.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ora-BF16-MLX-3bit (este) | 9B (base) | no disponible | MLX 3-bit, grupo 64, 4,845 GB | Apache 2.0 | HF, 76 descargas |
| Ora-BF16-MLX-4bit | 9B (base) | no disponible | MLX 4-bit, 5,968 GB | Apache 2.0 | HF |
| Ora-BF16-MLX-6bit | 9B (base) | no disponible | MLX 6-bit, 8,214 GB | Apache 2.0 | HF |
| Ora-BF16 (modelo base) | 9B (base) | no disponible | BF16 sin cuantizar | Apache 2.0 | HF |

Entre las variantes de Xylolabs, la 3-bit es la más pequeña y también la menos fiel: 80,76% de acuerdo Top-1 y Mean KL de 0,162524, frente a 89,75% y 0,040135 de la 4-bit, o 98,64% y 0,000518 de la 8-bit. Para el uso robótico en producción conviene evaluar si esa pérdida es aceptable para la tarea de manipulación concreta, dado que la model card solo ofrece métricas de lenguaje, no métricas de acción.

No dispongo de otros modelos VLA (por ejemplo, de Google, Physical Intelligence u otros) con datos suficientes en la información proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Degradación de fidelidad frente a BF16: el acuerdo Top-1 baja al 80,76% y la divergencia KL media es de 0,162524, más de tres veces la de la versión 4-bit. Puede afectar al razonamiento antes de la acción y a la calidad de las acciones emitidas.
- Solo se miden métricas de lenguaje; no se publican métricas específicas de acción robótica que permitan confirmar si la pérdida de fidelidad lingüística afecta al control del robot.
- La versión 3-bit es la primera del barrido con una degradación marcada; para uso robótico real se recomienda evaluar la 4-bit o superior si hay memoria disponible.
- Repo con corrección reciente de nombres de tensores de visión (22-12-2026): descargas anteriores a esa fecha pueden estar corruptas en el `safetensors`.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no evaluado para esta variante; el modelo base no incluye evaluación al respecto en la información disponible.
- Idiomas soportados: no disponibles; la model card no especifica la cobertura lingüística.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales (atribución, conservación de avisos), pero conviene revisar los avisos de Xylolabs y de Amazon FAR incluidos en el repo.
- Ejecución restringida en la práctica a Apple Silicon (MLX); no es directamente utilizable en CUDA sin cambiar de formato (GGUF o NVFP4).
- El modelo base tiene paper, código de entrenamiento e infraestructura de RL aún "coming soon"; la reproducibilidad completa no está disponible.

## Enlaces

- Repositorio Hugging Face (esta variante): https://huggingface.co/Xylolabs/Ora-BF16-MLX-3bit
- Modelo base: https://huggingface.co/Amazon-FAR/Ora-BF16
- Variante 8-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ora-BF16-MLX-4bit
- Versión GGUF: https://huggingface.co/Xylolabs/Ora-BF16-GGUF
- Versión NVFP4: https://huggingface.co/Xylolabs/Ora-BF16-NVFP4
- Repositorio GitHub de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio GitHub de Amazon FAR (Ora): https://github.com/amazon-far/Ora
- Web del proyecto Ora: https://ora-omni.github.io
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Amazon-FAR/Ora
- Colección de checkpoints de Ora: https://huggingface.co/collections/Amazon-FAR/ora-6b20afcb4bc1fc17457e350c
- Qwen3.5-9B (base del backbone): https://huggingface.co/Qwen/Qwen3.5-9B
