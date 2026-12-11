# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5000.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5000.5248 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento de 5.248 pasos, del que se distribuyen únicamente los pesos correspondientes al paso 5.000, sin el estado del optimizador, que permanece en la máquina de entrenamiento. El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (agente de compras web) con un brazo experimental denominado SRreal y un tamaño de batch de 4 con 2 pasos de acumulación.

El modelo hereda por completo la arquitectura de Llama 3.2 3B Instruct: un transformer decoder-only de aproximadamente 3.606 millones de parámetros, entrenado originalmente por Meta con una ventana de contexto de 128.000 tokens y capacidades multilingües. Este checkpoint, sin embargo, no documenta cambios en la arquitectura base ni en la tokenizador, y la model card no incluye información sobre el dataset de ajuste, hiperparámetros, resultados o evaluación.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación reproducible (el autor referencia el repositorio github.com/patrickamadeus/imagined-experience, la rama repro/srreal y hashes de dataset en la carpeta resume/) que puede interesar a quienes investigan ajuste fino de modelos pequeños para agentes de compra o entornos WebShop. No es un modelo listo para producción ni cuenta con validación pública.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basada en meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada en este checkpoint) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors, cuantificables a GGUF/AWQ/GPTQ por herramientas externas) |
| Idiomas soportados | No disponible (heredados del modelo base: principalmente ingles, con soporte multilingue limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención causal estándar (no se documenta ningún cambio estructural), normalización RMSNorm, activación SwiGLU y embeddings rotatorios. El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF (DPO). Este checkpoint conserva esa arquitectura sin modificaciones.

El ajuste fino lo realizó el autor sobre el modelo Instruct con un esquema de 5.248 pasos, batch efectivo de 8 (bs4 con 2 pasos de acumulación) y un brazo experimental llamado SRreal, presumiblemente relacionado con la tarea WebShop. La model card indica que solo se publican los pesos del paso 5.000 y que la carpeta resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git. No se especifica el número de tokens de ajuste, la composición del dataset, si hubo RLHF/DPO adicional ni ninguna innovación técnica (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo Instruct base.
- Generación de código y resolución de problemas matemáticos básicos, según las capacidades del Llama 3.2 3B Instruct original.
- Soporte de tool calling / function calling, heredado del modelo base (formato de plantilla de Llama 3.2).
- Capacidad de agentes y razonamiento multi-paso, presumiblemente reforzada por el ajuste en WebShop, aunque no hay evaluación publicada que lo confirme.
- Capacidades multilingües limitadas, heredadas del modelo base.
- No se documenta modo thinking, visión ni audio en este checkpoint.

## Casos de uso

- Investigación en agentes de compra web: el checkpoint puede usarse como punto de partida para reproducir experimentos de WebShop, ya que el autor publica la configuración y los hashes del dataset en resume/.
- Reproducibilidad de experimentos de ajuste fino: al conservar el commit de git y la configuración exacta, sirve para auditar o repetir el entrenamiento en un entorno controlado.
- Comparación de brazos experimentales: útil para contrastar el brazo SRreal frente a otros brazos del mismo proyecto imagined-experience.
- Prototipado de asistentes conversacionales con contexto largo: los 128.000 tokens del modelo base permiten manejar conversaciones o documentos extensos en pruebas de laboratorio.
- Generación de código en entornos de investigación: puede integrarse en pipelines de evaluación de código (HumanEval, MBPP) para medir el efecto del ajuste frente al modelo base.
- Extracción de información y resumen de documentos largos en pruebas internas, aprovechando la ventana de contexto heredada.
- Fine-tuning posterior como base: al ser un checkpoint intermedio, puede servir de inicialización para nuevos ajustes en tareas de agentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16 GB o más para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB y superiores, especialmente con cuantización a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5000.5248 | 3.606 M | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion, sin evaluacion publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3.606 M | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluacion publica de Meta |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en codigo |
| Phi-3.5-mini-instruct | 3.820 M | 128.000 | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- No hay evaluación publicada: se desconoce si el ajuste mejora o degrada las capacidades del modelo base.
- Es un checkpoint intermedio (paso 5.000 de 5.248), no el estado final del entrenamiento; puede estar infraentrenado respecto al objetivo del autor.
- La model card no documenta el dataset de ajuste, por lo que no se puede evaluar sesgos introducidos ni la calidad de los datos.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento complejo y contextos largos.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de cualquier despliegue en producción.
- El soporte multilingüe es limitado y no está verificado en este checkpoint; el modelo base está optimizado para inglés.
- No se garantiza la reproducibilidad exacta del entrenamiento sin acceso al estado del optimizador, que no se distribuye.
- El repositorio tiene 0 descargas y 0 likes, sin señales de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s2_ILSR.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento referenciado: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
