# posterior-learning/vanilla-sft-qwen3.5-4b

## Resumen

vanilla-sft-qwen3.5-4b es un ajuste fino supervisado (SFT) del modelo multimodal Qwen/Qwen3.5-4B, publicado por el grupo posterior-learning. No se trata de un modelo entrenado desde cero, sino de un modelo base con un adaptador LoRA fusionado en los pesos: el resultado es un checkpoint completo de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) almacenado en bf16, con un tamaño de repositorio de 9,3 GB.

El modelo forma parte del trabajo de investigación "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe" (arXiv:2611.32884), del grupo de Soujanya Poria (declare-lab). El ajuste se denomina "Vanilla SFT" porque entrena únicamente la línea de acción por turno: la línea de acción entra en la función de pérdida, mientras que el pensamiento (thought) y la etiqueta de cierre (CLOSE) se enmascaran. El adaptador se entrenó durante 50 pasos sobre 32 partidas, con learning rate 1e-5 y rango LoRA 16.

Su relevancia es doble: por un lado, sirve como línea base de comparación frente a los métodos de reinforcement learning con creencias verificables que propone el paper; por otro, es un ejemplo reproducible de fusión de LoRA en un modelo multimodal con pipeline image-text-to-text, pensado para experimentación en agentes conversacionales por turnos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al estar en safetensors bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16, 9,3 GB de repositorio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre esa base se aplicó un adaptador LoRA con rango 16 y lora_alpha 32 (escala efectiva 2,0). La fusión se realizó con la regla W <- W + (lora_alpha / r) * B @ A, calculada en fp32 y almacenada en bf16, sobre 200 módulos. El resto de tensores (538) son idénticos byte a byte al modelo base, y los ficheros no relacionados con pesos (config, tokenizer, chat template, processor configs, generation config) se mantienen sin cambios.

El entrenamiento es un SFT "vanilla" por turno: solo la línea de acción contribuye a la pérdida, mientras que el pensamiento y la etiqueta de cierre se enmascaran, forzando turnos de una sola línea. La configuración usada fue vanilla_sft_turn_qwen35_4b_suite (50 pasos x 32 partidas, lr 1e-5, pensamientos del modelo base con temperatura 1.0 y drop_cut 1). No se detalla el volumen de tokens de entrenamiento ni la composición del dataset. El autor advierte que, al fusionar en bf16, las salidas pueden diferir ligeramente de la combinación base + adaptador en tiempo de ejecución.

## Capacidades

- Generación de texto conversacional por turnos, con formato de turno de una sola línea.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text), heredado del modelo base.
- Razonamiento con pensamiento estructurado (etiquetas think) presente en el modelo base, aunque enmascarado durante el SFT.
- Capacidad de actuar como agente en entornos por turnos, que es el objeto de estudio del paper.
- Soporte de tool calling / function calling: no confirmado en la información disponible (probablemente heredado del base, pero no verificado).
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Línea base de investigación en agentes: sirve como referencia SFT contra la que comparar métodos de RL con creencias verificables (RLVB) del paper, en experimentos de agentes que deben actuar según lo que creen.
- Evaluación de agentes en entornos por turnos: el formato de turno de una línea y el enmascarado de pensamiento lo hacen adecuado para medir si el agente ejecuta la acción correcta sin cadena de razonamiento explícita.
- Reproducción de experimentos de fusión LoRA: el repositorio documenta la regla de fusión, el hash del adaptador y el informe MERGE-REPORT.json, lo que permite reproducir la fusión y verificar la integridad de los pesos.
- Prototipado de asistentes multimodales: al ser image-text-to-text, puede usarse para describir imágenes o responder preguntas sobre ellas en flujos conversacionales sencillos.
- Análisis de comportamiento "lazy" en LLM: útil para estudiar el fenómeno descrito en el paper, en el que los agentes responden en contra de sus propias creencias.
- Docencia y experimentación académica: modelo pequeño (4,66 B) que cabe en GPUs de consumo con cuantización, adecuado para cursos y talleres sobre SFT, LoRA y agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 12-16 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB (estimación, no verificada para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 (16-24 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, con cuantización en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB) y en bf16 en GPUs de 16 GB o más con contexto corto.
- Opciones de despliegue: transformers (librería declarada), vLLM, TGI, llama.cpp/Ollama tras conversión a GGUF; al ser multimodal, conviene verificar el soporte del procesador de imagen en cada runtime.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3.5-4b | ~4,66 B | no disponible | no disponible | Hugging Face | SFT por turno, LoRA fusionado, multimodal |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste; referencia directa |
| Modelos de ~4 B de la familia Qwen3 (generación previa) | ~4 B | no disponible | no disponible | Hugging Face | Alternativa de tamaño similar; comparación no verificada |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: antes de cualquier uso comercial debe consultarse la licencia del modelo base Qwen/Qwen3.5-4B y la del repositorio; la ausencia de licencia explícita es un riesgo legal.
- Sesgos: no documentados; al heredar el modelo base, arrastra los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: no evaluado en la información disponible; es un SFT de solo 50 pasos, por lo que el ajuste es superficial y el comportamiento es muy cercano al base.
- Contexto e idiomas: no documentados; no se garantiza un rendimiento multilingüe concreto.
- Diferencia numérica por la fusión: el autor advierte que la fusión en bf16 puede producir salidas ligeramente distintas de base + adaptador en tiempo de ejecución.
- Enmascarado de pensamiento: el entrenamiento solo optimiza la línea de acción, por lo que la calidad del razonamiento explícito no está garantizada y puede degradarse respecto al base.
- Uso previsto de investigación: el modelo está pensado como línea base experimental, no como producto listo para producción.
- Volumen de entrenamiento reducido (50 pasos, 32 partidas): el ajuste puede no generalizar fuera de la distribución de las partidas usadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (arXiv): https://arxiv.org/abs/2611.32884
- Página del proyecto: https://declare-lab.github.io/RLVB/
