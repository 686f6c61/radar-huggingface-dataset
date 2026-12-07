# YuyangZhao/NonCorp-Qwen3.5-4B-Foresight-r3-Step50

## Resumen

NonCorp-Qwen3.5-4B-Foresight-r3-Step50 es un checkpoint de ajuste fino completo (full-parameter fine-tuning) derivado de Qwen/Qwen3.5-4B, publicado por el usuario YuyangZhao. Se trata de un experimento de investigación en el ámbito de la negociación automatizada: concretamente, el modelo actúa como la parte compradora (buyer) en un escenario de negociación y ha sido entrenado mediante aprendizaje por refuerzo (reinforcement learning) con señales de modelado del oponente en línea.

La innovación metodológica declarada por el autor es el uso de "Foresight r3", un esquema de RL que incorpora predicciones sobre la próxima respuesta del vendedor (forecasts of the seller's next response) como señal de modelado del oponente durante el entrenamiento. El checkpoint corresponde al paso 50 del optimizador, por lo que es un artefacto intermedio de un proceso de entrenamiento, no un modelo final pulido para producción.

El modelo hereda la arquitectura multimodal image-text-to-text de Qwen3.5-4B (etiqueta qwen3_5, pipeline reinforcement-learning) y cuenta con 5.174.964.736 parámetros según los pesos en safetensors. Es relevante como pieza de investigación reproducible en negociación con RL, no como modelo de propósito general: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no incluye datos de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), segun tags del repo |
| Parametros totales | 5.174.964.736 (5,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors nativos) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + tokenizer; repo de 10,4 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text, y se ha sometido a un ajuste fino de todos los parámetros (full-parameter). El entrenamiento se enmarca en el experimento "NonCorp Foresight r3", cuyo rasgo distintivo es el uso de señales de modelado del oponente obtenidas en línea: durante el RL se generan previsiones de la siguiente respuesta del vendedor y se emplean como señal adicional. El checkpoint publicado corresponde al paso 50 del optimizador.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron etapas de RLHF/DPO adicionales más allá del esquema de RL descrito. El autor documenta la integridad del export mediante un fichero `SHA256SUMS` con los checksums de los siete ficheros nativos; el SHA-256 de `model.safetensors` es `2f50a364fdd3efbfa01ef001bd3397a9d7fb65b0e2d863803a0b8293f0dacf31`.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, heredados del modelo base Qwen3.5-4B.
- Procesamiento de entradas imagen-texto (pipeline image-text-to-text según los tags del repositorio).
- Negociación orientada a la parte compradora: el ajuste se ha realizado específicamente para el rol de buyer en escenarios de negociación.
- Modelado del oponente: el entrenamiento incorpora previsiones de la respuesta del vendedor, lo que puede traducirse en estrategias de contrapropuesta más informadas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles más allá de la etiqueta image-text-to-text.

## Casos de uso

- Investigación en negociación automatizada: sirve como checkpoint de referencia para reproducir o comparar el esquema Foresight r3, ya que el autor publica el estado exacto del paso 50 del optimizador.
- Simulación de compradores sintéticos: el modelo puede actuar como agente comprador en entornos de entrenamiento de contrapartes vendedoras, generando contraofertas condicionadas al historial de la conversación.
- Evaluación de estrategias de modelado del oponente: permite medir si las previsiones de la respuesta del vendedor mejoran la calidad de las contrapropuestas frente a un baseline sin foresight.
- Generación de datos sintéticos de negociación: útil para producir trayectorias de diálogo comprador-vendedor que alimenten posteriores etapas de RLHF o evaluación.
- Estudio de dinámicas multi-turno con contexto largo: al heredar la ventana de contexto de Qwen3.5-4B, puede emplearse en diálogos de negociación que requieran mantener el estado de la oferta a lo largo de muchos turnos.
- Prototipado de asistentes de compra con razonamiento sobre imágenes: la naturaleza image-text-to-text permite escenarios donde el comprador razona sobre fotos de producto además del texto de la oferta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 10,3 GB solo para pesos (5,17 mil millones de parámetros), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones a partir del recuento de parámetros; el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) suficiente para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 y en GPUs de 8-12 GB mediante cuantización (si bien no se distribuyen pesos GGUF oficiales).
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para servicio; llama.cpp/Ollama requerirían conversión propia a GGUF al no publicarse pesos cuantizados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-Foresight-r3-Step50 | 5,17 mil millones | no disponible | RL para negociación (buyer) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 mil millones (nominal) | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Otros checkpoints de negociación basados en Qwen | no disponible | no disponible | Ajuste supervisado / RL | variable | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 50 del optimizador), no un modelo final; su calidad puede ser inferior a la de un modelo convergido.
- No se publican evaluaciones, benchmarks ni métricas de win-rate en negociación, por lo que su eficacia real es desconocida.
- El ajuste está especializado en el rol de comprador; su comportamiento como vendedor o en tareas generales puede degradarse respecto al modelo base.
- No se documentan los idiomas soportados ni la composición del dataset de entrenamiento, lo que impide evaluar sesgos y cobertura lingüística.
- Riesgo de alucinación inherente a los modelos de 4-5 mil millones de parámetros, especialmente en razonamiento numérico sobre precios y condiciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener términos adicionales que conviene verificar antes de desplegarlo en producción.
- El repositorio no incluye pesos cuantizados ni configuraciones de despliegue probadas; el soporte de la comunidad es nulo (0 descargas, 0 likes).
- El SHA-256 de los ficheros debe verificarse contra `SHA256SUMS` antes de usar los pesos en entornos de investigación reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-Foresight-r3-Step50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Perfil del autor: https://huggingface.co/YuyangZhao
