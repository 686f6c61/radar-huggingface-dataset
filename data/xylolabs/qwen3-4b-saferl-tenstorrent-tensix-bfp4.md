# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3-4B-SafeRL de Alibaba Qwen, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent. La desarrolla Xylolabs, un estudio independiente que publica herramientas de cuantización en bloque para aceleradores de Tenstorrent (tensix-bfp-gptq). El modelo resuelve el problema de desplegar un LLM de 4.400 millones de parámetros en hardware Tensix, donde los formatos de coma flotante por bloques (BFP4 y BFP8) son nativos y permiten reducir el peso de los pesos de precisión completa.

El modelo base, Qwen3-4B-SafeRL, es una variante de Qwen3-4B alineada mediante aprendizaje por refuerzo con una señal de recompensa híbrida procedente de Qwen3Guard-Gen, que penaliza contenido inseguro a la vez que preserva la utilidad y evita rechazos excesivos. Esta versión mantiene la arquitectura transformer densa del original, pero sustituye las capas del decodificador por tensores empaquetados en bfloat4_b (BFP4) o bfloat8_b (BFP8), dejando el resto de pesos en bf16.

La relevancia actual reside en que es una de las pocas publicaciones que empaqueta un modelo Qwen3 directamente para el formato de bloque de Tenstorrent con herramientas reproducibles y métricas de divergencia (KL) frente a la referencia en BF16. El repositorio incluye dos carpetas separadas, una por formato, con scripts de empaquetado y verificación, lo que facilita la validación del proceso en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), capas del decodificador cuantizadas en bloque BFP4/BFP8 |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) por bloques; resto de pesos en bf16 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con tensores empaquetados para ttnn; indice model.safetensors.index.json; metadatos quant4.json |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4.400 millones de parámetros con atención causal estándar, entrenado originalmente por el equipo Qwen. La variante SafeRL se obtiene mediante aprendizaje por refuerzo con una función de recompensa híbrida que combina tres objetivos: maximización de seguridad (penalización de contenido inseguro según Qwen3Guard-Gen-4B), maximización de utilidad (evitar rechazos indiscriminados) y una tercera componente de equilibrio entre ambas. Este proceso busca garantizar robustez frente a prompts adversarios sin degradar la experiencia de usuario con rechazos sistemáticos.

La contribución de Xylolabs es puramente de cuantización: no reentrena el modelo, sino que empaqueta las matrices del decodificador en formatos de coma flotante por bloques compatibles con las NPU Tensix. El formato BFP4 empaqueta el decodificador en bfloat4_b y deja el resto en bf16, con un tamaño empaquetado de 2,822 GB y una divergencia KL media de 0,0672 frente a BF16 sobre 16.240 posiciones evaluadas en textos en inglés y coreano. El formato BFP8 usa bfloat8_b en el decodificador, ocupa 4,639 GB y reduce la KL a 0,00115. El repositorio incluye scripts pack_tensix.py y verify_grid.py para empaquetar y verificar la conversión, incluyendo una comprobación de ida y vuelta con ttnn.to_torch.

## Capacidades

- Generación de texto conversacional y completado de instrucciones en inglés y coreano.
- Razonamiento de un solo turno y multi-turno, con modo de pensamiento configurable mediante el parámetro enable_thinking del chat template.
- Alineación de seguridad reforzada frente a prompts dañinos o adversariales, manteniendo respuestas útiles en lugar de rechazos genéricos.
- Soporte de chat template nativo de Qwen3 (roles user/assistant, generación con add_generation_prompt).
- Inferencia determinista con decodificación greedy (do_sample=False) verificada en los ejemplos de la model card.
- Ejecución tanto en PyTorch/Transformers como en el runtime ttnn de Tenstorrent.
- No se documentan capacidades de tool calling, agentes, visión, audio ni matemáticas avanzadas en la información proporcionada.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado para ejecutarse sobre NPU Tensix con ttnn, lo que permite servir generación de texto en hardware de Tenstorrent sin conversión adicional por parte del usuario.
- Evaluación de cuantización BFP en producción: los scripts de verificación y las métricas KL permiten comparar la fidelidad del formato BFP4 frente a BFP8 antes de fijar un despliegue, usando los 16.240 puntos de evaluación ya publicados.
- Asistentes conversacionales con filtro de seguridad: al estar alineado con SafeRL, es adecuado para aplicaciones de atención al cliente o moderación donde se quiere reducir la probabilidad de respuestas dañinas sin caer en rechazos sistemáticos.
- Investigación en alineación de seguridad: sirve como referencia para estudiar el efecto del RL con recompensa híbrida sobre el comportamiento de rechazo en modelos de 4B, comparándolo con Qwen3-4B sin alinear.
- Prototipado en inglés y coreano: los dos idiomas declarados permiten usarlo en demos bilingües de generación de texto y chat en esos mercados.
- Benchmarking de hardware: al publicar tamaños empaquetados exactos (2,822 GB en BFP4 y 4,639 GB en BFP8), resulta útil para medir throughput y latencia en distintas configuraciones de NPU Tensix.
- Base para fine-tuning ligero: la licencia Apache 2.0 y el formato safetensors estándar permiten partir de estos pesos para adaptaciones posteriores, siempre que se respete la documentación de cambios en NOTICE.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 2,822 | 4,639 |
| KL media frente a BF16 | 0,067215654 | 0,001148298 |
| Posiciones evaluadas | 16.240 | 16.240 |
| Idiomas de evaluacion | en, ko | en, ko |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son las de divergencia KL frente a la referencia en BF16.

## Requisitos de hardware

- VRAM estimada: el repositorio completo ocupa 16,1 GB, pero cada carpeta de formato es mucho menor (2,822 GB en BFP4 y 4,639 GB en BFP8 empaquetados). En inferencia con PyTorch y dtype bfloat16 se carga el modelo completo, por lo que se recomienda al menos 8-10 GB de memoria para BFP4 y 10-12 GB para BFP8, sin contar overhead de activaciones.
- GPU recomendadas: no se especifican en la informacion proporcionada. El ejemplo de la model card usa device_map="auto" con PyTorch, lo que permite repartir el modelo entre varias GPU.
- Hardware objetivo: NPU Tensix de Tenstorrent mediante el runtime ttnn y tt-metal, que es el destino principal de esta cuantización.
- Consumer GPU: por tamaño, el formato BFP4 (2,822 GB de pesos) podría caber en GPUs de consumo con 8 GB o más, aunque no se confirma compatibilidad ni rendimiento en la información disponible.
- Opciones de despliegue: Transformers 5.23.0 con PyTorch (ejemplo oficial), y ttnn sobre dispositivo Tensix (ejemplo oficial con ttnn.open_device y ttnn.as_tensor). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4 | 4.411.424.256 | no disponible | safetensors BFP4/BFP8 para ttnn | Apache 2.0 | Cuantizado para NPU Tensix, KL 0,0672 (BFP4) |
| Qwen/Qwen3-4B-SafeRL | 4.411.424.256 | no disponible | safetensors BF16 | Apache 2.0 | Modelo base sin cuantizar, referencia de fidelidad |
| Qwen/Qwen3-4B | 4.411.424.256 | no disponible | safetensors BF16 | Apache 2.0 | Versión sin alineación SafeRL |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modelo está empaquetado específicamente para NPU Tensix; su uso en GPU convencional requiere cargarlo con Transformers y aceptar el overhead de los tensores empaquetados, sin garantía de rendimiento óptimo.
- La cuantización BFP4 introduce una divergencia KL media de 0,0672 frente a BF16, sustancialmente mayor que la de BFP8 (0,00115); para tareas sensibles a la fidelidad se recomienda BFP8.
- Solo se declaran los idiomas inglés y coreano; el rendimiento en castellano u otros idiomas no está documentado y puede degradarse.
- El modelo base es una alineación de seguridad, no un filtro perfecto: persiste riesgo de alucinación y de respuestas dañinas en prompts adversariales no cubiertos por el entrenamiento RL.
- La licencia Apache 2.0 permite uso comercial, pero los cambios respecto al modelo original deben documentarse en NOTICE según indica la model card.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad en producción.
- El repositorio ha cambiado de estructura (anteriormente dos repos separados para BFP4 y BFP8), lo que puede afectar a scripts que apunten a las rutas antiguas.
- No se publican benchmarks de tareas estándar, por lo que la evaluación funcional del modelo cuantizado queda a cargo del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Modelo Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- Informe técnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- README upstream de Qwen3-4B-SafeRL: https://huggingface.co/Qwen/Qwen3-4B-SafeRL/blob/1b95ccb88cabaf284ffb6968719c40ae6cd4085b/README.md
- Referencia arXiv: arxiv:2510.14276
