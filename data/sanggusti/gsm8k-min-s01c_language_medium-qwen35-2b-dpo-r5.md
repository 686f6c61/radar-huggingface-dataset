# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5` es un ajuste fino por DPO (Direct Preference Optimization) de un modelo base de la familia Qwen 3.5, con aproximadamente 1.880 millones de parametros (1,88 B). Lo publica el usuario sanggusti en Hugging Face y esta pensado para generacion de texto conversacional, con un enfasis claro en el razonamiento matematico de tipo GSM8K, a juzgar por el nombre del repositorio. El modelo se distribuye en formato safetensors y es compatible con la libreria transformers.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de alineacion mediante DPO sobre un modelo pequeno (2 B), lo que lo convierte en un candidato interesante para entornos con recursos de GPU modestos y para estudiar como el DPO afecta al rendimiento en tareas de razonamiento aritmetico. El nombre incluye etiquetas que sugieren una variante de "language medium" y una ronda de entrenamiento "r5", aunque el autor no documenta su significado.

La model card es la plantilla automatica de Hugging Face y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni idiomas. Por tanto, buena parte de las especificaciones que siguen se marcan como "no disponible", y las estimaciones tecnicas se basan en el tamano real de los pesos y en la arquitectura declarada en las etiquetas (`qwen3_5_text`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`; detalles no disponibles) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 3,9 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen 3.5, segun la etiqueta de arquitectura `qwen3_5_text` incluida en los metadatos. El numero real de parametros almacenados en safetensors es de 1.881.825.088, lo que confirma un modelo de aproximadamente 2 B. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas de atencion ni sobre el mecanismo de atencion (si usa atencion lineal, sliding window o atencion completa).

El entrenamiento declarado es un ajuste por DPO (Direct Preference Optimization) usando la libreria TRL, segun las etiquetas `trl` y `dpo`. El nombre del repositorio sugiere que el objetivo es mejorar el rendimiento en GSM8K (problemas matematicos de primaria) y que se trata de la ronda 5 de un experimento ("r5"). No se documentan el dataset de preferencias, el numero de pasos, la tasa de aprendizaje, el valor de beta del DPO ni si hubo una fase previa de SFT. Tampoco se indica la composicion del corpus de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto conversacional en formato de chat (etiqueta `conversational`).
- Razonamiento matematico orientado a problemas tipo GSM8K, segun el nombre del repositorio.
- Ajuste por preferencias (DPO), lo que en principio deberia alinear las respuestas con preferencias humanas, aunque no se documenta la magnitud del efecto.
- Soporte de tool calling / function calling: no disponible (no se menciona en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Evaluacion de DPO en modelos pequenos: el modelo sirve como banco de pruebas para medir como el DPO afecta al rendimiento en GSM8K frente al modelo base Qwen 3.5 de 2 B, en un entorno de investigacion con una sola GPU.
- Prototipado de tutores de matematicas: con 1,88 B de parametros, puede desplegarse en una GPU de consumo para generar explicaciones paso a paso de problemas aritmeticos, siempre que se valide la calidad de las respuestas.
- Generacion de texto conversacional de bajo coste: util para demos, chatbots internos o pruebas de concepto donde el coste por token y la huella de memoria importan mas que la calidad puntera.
- Fine-tuning posterior: al ser un modelo pequeno en safetensors y compatible con transformers/TRL, es un punto de partida razonable para experimentos de alineacion adicional (DPO, ORPO, KTO) con presupuesto limitado.
- Investigacion sobre alucinacion en razonamiento: permite estudiar la tasa de errores aritmeticos y la coherencia de la cadena de razonamiento en modelos de 2 B tras DPO.
- Despliegue en edge o entornos con VRAM limitada: con cuantizacion a 4 bits (si se genera GGUF a partir de los pesos) cabria en GPUs de 8 GB, lo que habilita pruebas en portatiles con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, aproximadamente 3,8 GB solo para pesos, mas cache KV y activaciones (estimacion orientativa de 5-7 GB segun contexto). En cuantizacion 8 bits, ~2 GB de pesos; en 4 bits, ~1 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegues con contexto largo y concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si. En bf16 cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070); en cuantizacion 4 bits cabria en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI (si la arquitectura `qwen3_5_text` esta soportada por la version correspondiente), llama.cpp/Ollama solo si se genera una cuantizacion GGUF a partir de los safetensors.
- Latencia y throughput estimados: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5 | ~1,88 B | no disponible | no disponible | Hugging Face |
| Qwen 3.5 base (2 B, modelo de origen) | ~2 B | no disponible | no disponible | Hugging Face (referencia) |
| Gemma 2 2B | ~2,6 B | 8.192 tokens | Gemma license | Hugging Face |
| Phi-3-mini | ~3,8 B | 4.096 tokens | MIT | Hugging Face |

La comparativa con Gemma 2 2B y Phi-3-mini es orientativa por tamano; no se dispone de resultados de benchmarks del modelo evaluado que permitan una comparacion de rendimiento rigurosa.

## Limitaciones y advertencias

- La model card es la plantilla automatica de Hugging Face: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Riesgo de alucinacion elevado en un modelo de ~2 B, especialmente en razonamiento aritmetico multi-paso; el DPO no garantiza correccion factual.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; la licencia del modelo base Qwen 3.5 tambien condiciona la redistribucion.
- Idiomas no declarados: no hay garantia de calidad fuera del ingles (o del idioma del dataset de preferencias, que no se documenta).
- Longitud de contexto desconocida: no se debe asumir una ventana grande sin verificacion empirica.
- Modelo experimental (0 descargas, 0 likes en el momento de la consulta): sin validacion de la comunidad ni mantenimiento garantizado.
- El nombre del repositorio sugiere una ronda de experimento ("r5") y un subconjunto "min" de GSM8K; los resultados pueden no generalizar a otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r5
- TRL (libreria de entrenamiento DPO): https://github.com/huggingface/trl
- Paper de DPO (Rafailov et al.): https://arxiv.org/abs/2305.18290
- Calculadora de impacto climatico (Lacoste et al., 2019): https://mlco2.github.io/impact
- Paper de Lacoste et al.: https://arxiv.org/abs/1910.09700
