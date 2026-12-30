# Serve12/shu-14b

## Resumen

`Serve12/shu-14b` es un adaptador LoRA publicado en Hugging Face que afina por instrucciones (SFT) el modelo destilado DeepSeek-R1-Distill-Qwen-14B en su variante cuantizada en 4 bits de Unsloth. El repositorio no contiene pesos completos, sino únicamente los pesos del adaptador PEFT (0,6 GB), por lo que su uso exige cargar primero el modelo base `unsloth/DeepSeek-R1-Distill-Qwen-14B-bnb-4bit` y aplicar el adaptador encima.

El proyecto lo firma el usuario Serve12 y se presenta como una pieza derivada de un pipeline estándar TRL + Unsloth, sin documentación sobre el dataset de entrenamiento, la finalidad del ajuste ni los hiperparámetros utilizados. Su relevancia es limitada: en el momento de la consulta el repo acumula 0 descargas y 0 likes, no declara licencia ni idiomas, y la model card es la plantilla automática de TRL. Resulta útil como ejemplo reproducible de un adaptador LoRA sobre un modelo de razonamiento de 14B, pero no hay evidencia pública de calidad ni de caso de uso concreto.

Al estar construido sobre DeepSeek-R1-Distill-Qwen-14B, hereda la arquitectura Transformer decoder-only de Qwen2.5-14B, con aproximadamente 14,8 mil millones de parámetros totales, ventana de contexto nativa de 32.768 tokens (extensible hasta 131.072 con RoPE scaling) y un modo de razonamiento que emite cadenas de pensamiento delimitadas por etiquetas think antes de la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base: Qwen2.5-14B; adaptador LoRA PEFT) |
| Parametros totales | ~14,8 mil millones en el modelo base; el adaptador LoRA ocupa 0,6 GB en disco |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens nativa en el modelo base (hasta 131.072 con RoPE scaling) |
| Tipos de cuantizacion | Base disponible en 4 bits (bnb-4bit, formato Unsloth); el adaptador se publica en safetensors sin cuantizar |
| Idiomas soportados | No disponible (la model card no los declara; el modelo base de DeepSeek-R1 se entrenó principalmente en inglés y chino) |
| Licencia | No disponible (el repo no declara licencia; el modelo base de DeepSeek-R1-Distill-Qwen-14B usa la licencia MIT de DeepSeek-R1) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); el base requiere bnb-4bit o conversion a GGUF/otros formatos para despliegue |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/DeepSeek-R1-Distill-Qwen-14B-bnb-4bit`, un modelo de 14,8B parámetros derivado de Qwen2.5-14B que DeepSeek destiló a partir de DeepSeek-R1 usando datos de razonamiento generados por el modelo grande. La arquitectura es un Transformer decoder-only clásico con atención completa, RoPE y GQA, y el checkpoint en 4 bits de Unsloth reduce la huella de memoria para permitir fine-tuning en GPUs de consumo. El modelo base emplea etiquetas think para separar la cadena de razonamiento de la respuesta final.

El entrenamiento del adaptador se ha realizado con SFT (supervised fine-tuning) mediante TRL 1.20.0 y PEFT 0.21.2, con Unsloth como framework de aceleración, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. No se publican el número de tokens de entrenamiento, la composición del dataset, la longitud máxima de secuencia, el rank del LoRA ni la tasa de aprendizaje. Tampoco consta si hubo etapas posteriores de RLHF o DPO. La model card no documenta ninguna innovación técnica adicional más allá del propio proceso de ajuste.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento paso a paso mediante cadenas de pensamiento delimitadas por etiquetas think, heredadas del modelo base DeepSeek-R1-Distill-Qwen-14B.
- Resolución de problemas matemáticos y lógicos, en principio comparable al modelo base, aunque no hay evaluación del adaptador.
- Generación y explicación de código, también heredada del base (que a su vez procede de Qwen2.5-14B, fuerte en código).
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base Qwen2.5-14B sí lo soporta, pero el adaptador SFT podría haberlo degradado.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no declaradas; el base se entrenó principalmente en inglés y chino, con soporte parcial de otros idiomas, pero el ajuste podría haber inducido sesgo hacia un idioma concreto no especificado.
- Capacidades multimodales (visión, audio): no soportadas (modelo de texto).

## Casos de uso

- Fine-tuning experimental de modelos de razonamiento en GPU única: el adaptador sirve como plantilla para entrenar LoRA sobre DeepSeek-R1-Distill-Qwen-14B con Unsloth, replicando el pipeline TRL+Unsloth documentado.
- Investigación sobre el efecto del SFT en modelos destilados de R1: permite comparar el base frente al adaptador en tareas de razonamiento, siempre que se documente el dataset de entrenamiento (que aquí no se publica).
- Prototipado rápido en cuadernos de Hugging Face: con 0,6 GB de adaptador más el base en 4 bits, cabe en una RTX 4090 o similar para generar respuestas conversacionales con cadenas de pensamiento.
- Evaluación de pipelines PEFT: útil como caso de prueba para la carga de adaptadores `library_name: peft` con Transformers 5.20 y PEFT 0.21.2.
- Generación de código asistida en entornos de desarrollo con presupuesto limitado de VRAM, siempre que se valide la calidad tras el ajuste (no hay benchmarks publicados).
- Como referencia negativa para auditorías de modelos: permite inspeccionar qué ocurre cuando se publica un adaptador sin licencia, sin idiomas declarados y sin dataset documentado, útil para lecciones sobre model cards.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia del modelo base en 4 bits (bnb-4bit): aproximadamente 10-12 GB solo para pesos; con cache KV para 8.192 tokens se recomienda al menos 16 GB.
- VRAM para inferencia del base en FP16/BF16: aproximadamente 30 GB para pesos; se recomienda A100 40 GB, H100 80 GB o dos GPUs de 24 GB con tensor parallel.
- GPU de consumo: cabe en RTX 4090 (24 GB) usando la variante 4 bits; en RTX 3090 (24 GB) también, con margen para contextos moderados. En GPUs de 8-12 GB sería necesario recurrir a GGUF Q4_K_M del base (hay disponibles variantes de la comunidad).
- Aceleración durante el fine-tuning: Unsloth está optimizado para GPUs NVIDIA Ampere o superior; el entrenamiento de un LoRA rank bajo sobre el base en 4 bits es viable en RTX 4090/3090.
- Despliegue: Transformers con PEFT (ruta oficial del repo), llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI soportan LoRA dinámico si se fusionan los pesos en un checkpoint único.
- Latencia y throughput: no disponibles; no hay mediciones publicadas en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Serve12/shu-14b (adaptador LoRA) | 0,6 GB de adaptador sobre base de 14,8B | 32.768 (heredado del base) | PEFT safetensors | No disponible | 0 descargas, 0 likes |
| unsloth/DeepSeek-R1-Distill-Qwen-14B-bnb-4bit (modelo base) | 14,8B | 32.768 | bnb-4bit safetensors | MIT (DeepSeek-R1) | Ampliamente usado |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,8B | 32.768 | safetensors BF16 | MIT | Oficial, benchmarks publicados |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32,8B | 32.768 | safetensors BF16 | MIT | Oficial, mejor rendimiento |

## Limitaciones y advertencias

- Sin licencia declarada en el repositorio: aunque el modelo base de DeepSeek-R1 usa licencia MIT, la ausencia de licencia en el adaptador impide asumir derechos de uso comercial; hay que contactar con el autor o usar el base sin el adaptador.
- Datos de entrenamiento no documentados: se desconoce el dataset, el idioma, el tamaño y el objetivo del ajuste, por lo que no se puede evaluar el riesgo de sobreajuste ni de sesgos introducidos.
- Riesgo de alucinación: igual que el modelo base (DeepSeek-R1-Distill-Qwen-14B), que en contextos largos o tareas abiertas puede generar cadenas de razonamiento plausibles pero incorrectas.
- Idiomas no declarados: no está claro qué idiomas cubre el adaptador. El base se orienta a inglés y chino; el español no está garantizado.
- Posible degradación de capacidades: un SFT sobre un modelo de razonamiento puede reducir el rendimiento en matemáticas o código si el dataset de ajuste no está equilibrado; no hay benchmarks que lo verifiquen.
- Licencia del base: la DeepSeek-R1 License (MIT) permite uso comercial, pero el repo del adaptador no la referencia ni la hereda explícitamente.
- Repositorio inactivo: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni issues que documenten uso real.
- Etiquetas think: el modelo base las emite; los parsers de salida deben gestionarlas o eliminarlas para obtener respuestas limpias.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Serve12/shu-14b
- Modelo base (Unsloth 4 bits): https://huggingface.co/unsloth/DeepSeek-R1-Distill-Qwen-14B-bnb-4bit
- Modelo base original: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- TRL (framework de entrenamiento): https://github.com/huggingface/trl
- Unsloth: https://github.com/unslothai/unsloth
- PEFT: https://github.com/huggingface/peft
