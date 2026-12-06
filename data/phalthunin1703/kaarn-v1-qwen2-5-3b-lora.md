# Phalthunin1703/KaArn-v1-Qwen2.5-3B-LoRA

## Resumen

KaArn-v1-Qwen2.5-3B-LoRA es un ajuste fino mediante LoRA del modelo Qwen2.5-3B-Instruct, publicado por el usuario Phalthunin1703 en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/Qwen2.5-3B-Instruct-bnb-4bit`) y se ha entrenado con la librería Unsloth, que según el autor permite un entrenamiento aproximadamente 2 veces más rápido que el flujo estándar con Transformers.

Se trata de un adaptador LoRA de propósito no especificado: la model card no documenta el conjunto de datos de entrenamiento, el objetivo del ajuste ni los hiperparámetros utilizados. El repositorio ocupa 0,1 GB, lo que es coherente con un adaptador de bajo rango y no con pesos completos del modelo base de 3.000 millones de parámetros.

Por su naturaleza (adaptador sobre Qwen2.5-3B-Instruct, licencia Apache 2.0, idioma declarado inglés), resulta relevante como ejemplo de flujo de ajuste eficiente con Unsloth sobre hardware de consumo, pero no dispone de benchmarks publicados ni de documentación que permita evaluar su calidad frente al modelo base. Cualquier uso en producción debería ir precedido de una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre Qwen2.5-3B-Instruct |
| Parametros totales | 3.000 millones (modelo base Qwen2.5-3B); tamaño del adaptador no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | el modelo base de partida esta en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles declarado); el modelo base Qwen2.5 es multilingue, pero este ajuste solo declara ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA); libreria transformers |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de tipo LoRA sobre Qwen2.5-3B-Instruct, un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa global, normalización RMSNorm y activación SwiGLU, propio de la familia Qwen2. La particularidad del repositorio es que el punto de partida es la variante ya cuantizada en 4 bits de Unsloth, lo que reduce el coste de memoria durante el entrenamiento.

El entrenamiento se realizó con Unsloth, que aplica kernels optimizados (Triton) para acelerar el paso hacia delante y hacia atrás y reducir el uso de VRAM. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, si hubo fases de RLHF o DPO, ni el rango y alpha del adaptador LoRA. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y respuesta a instrucciones, presumiblemente conservados del ajuste instructivo original, aunque no verificados para este adaptador.
- Generación de código y matemáticas básicas: capacidad típica de la familia Qwen2.5, no confirmada específicamente en este ajuste.
- Soporte de tool calling y function calling: el modelo base Qwen2.5-Instruct lo soporta; no se documenta si el ajuste lo preserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este adaptador.
- Capacidades multilingües: solo se declara inglés; el multilingüismo del base no está garantizado tras el ajuste.
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Prototipado rápido de ajustes LoRA: sirve como referencia de flujo de trabajo con Unsloth sobre un modelo de 3B en 4 bits, útil para equipos que quieran replicar el pipeline en una GPU de consumo.
- Experimentación académica con adaptadores de bajo rango: el reducido tamaño del repositorio (0,1 GB) facilita la distribución y el versionado del adaptador entre investigadores.
- Evaluación comparativa base vs. ajuste: permite medir el impacto del ajuste fino sobre Qwen2.5-3B-Instruct en tareas concretas, siempre que se disponga de un conjunto de evaluación propio.
- Generación de texto en inglés en entornos con recursos limitados: al cargarse sobre el base cuantizado en 4 bits, puede ejecutarse en GPUs de gama media para tareas de redacción o resumen.
- Base para nuevos ajustes incrementales: el adaptador puede servir de punto de partida para entrenamientos posteriores con Unsloth o TRL.
- Docencia sobre ajuste eficiente: ejemplo práctico de cómo se publica un adaptador LoRA en Hugging Face con metadatos mínimos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; el modelo base Qwen2.5-3B en 4 bits requiere aproximadamente 2-3 GB de VRAM, y en FP16 en torno a 6-7 GB (estimaciones del base, no confirmadas para este ajuste).
- GPU recomendadas: no documentadas por el autor. Por tamaño del base, cabría en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo base; no verificado.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta del repo) y, por compatibilidad con el base, llama.cpp u Ollama si se convierte a GGUF; no documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| KaArn-v1-Qwen2.5-3B-LoRA | 3B (base) + adaptador | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Ajuste no documentado ni evaluado |
| Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Llama 3.2 Community License | Hugging Face, Meta | Alternativa de tamaño similar con contexto mayor |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, Microsoft | Orientado a razonamiento y código |

La comparación con el base Qwen2.5-3B-Instruct es la más directa: este adaptador no aporta métricas propias que justifiquen su uso frente al original sin una evaluación previa.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, lo que impide evaluar sesgos introducidos por el ajuste.
- Riesgo de alucinación heredado del base y potencialmente incrementado si el ajuste se realizó con datos de baja calidad; no verificable.
- Idioma limitado al inglés declarado; el multilingüismo del base puede haberse degradado.
- Longitud de contexto no documentada para el adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni validación por la comunidad.
- El adaptador se entrenó sobre una versión cuantizada en 4 bits del base, lo que puede introducir una discrepancia de precisión al combinarlo con pesos en FP16.
- No apto para producción sin una evaluación exhaustiva previa y sin conocer la finalidad del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phalthunin1703/KaArn-v1-Qwen2.5-3B-LoRA
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
