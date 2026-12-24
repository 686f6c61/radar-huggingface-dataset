# Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA

## Resumen

Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA es un adaptador LoRA (PEFT) publicado por el usuario Yuyyxin sobre el modelo base Magpie-Align/Llama-3-8B-Magpie-Align-v0.1, un ajuste fino de Meta Llama 3 8B orientado a alineamiento. El adaptador se entrenó con GRPO (Group Relative Policy Optimization) en modo "uniforme" sobre 32.500 ejemplos del conjunto ThinkSafe, utilizando Qwen3Guard-Gen-8B como modelo de recompensa para puntuar la seguridad de las respuestas generadas.

El propósito declarado es la investigación sobre cómo cambia el comportamiento del modelo durante el entrenamiento en seguridad: los checkpoints publicados (en este repositorio solo el paso 2032 de 21 posibles) sirven para estudiar la evolución de la conducta a lo largo del proceso. No es un modelo listo para producción: el propio autor advierte de que el texto generado puede ser inseguro o inexacto.

Su relevancia radica en el enfoque metodológico: aplicar RL con recompensa automática de seguridad sobre un modelo alineado de 8B parámetros mediante adaptadores de bajo rango (rank 128, alpha 256), lo que permite reproducir y analizar el entrenamiento sin redistribuir los pesos completos. El repositorio ocupa 1,3 GB y las descargas y valoraciones son cero en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3 8B) con adaptador LoRA PEFT |
| Parametros totales | 8B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Llama 3, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible (los adaptadores se cargan en bfloat16 segun el ejemplo de la model card) |
| Idiomas soportados | No disponible |
| Licencia | Llama 3 Community License (con politica de uso aceptable) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (revision f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3), un Llama 3 8B ajustado con datos Magpie-Align. El entrenamiento utiliza GRPO con configuración "uniforme" sobre 32.500 ejemplos ThinkSafe, con ocho generaciones por prompt y Qwen3Guard-Gen-8B como modelo de recompensa para evaluar la seguridad de cada respuesta. El adaptador LoRA tiene rank 128 y alpha 256.

El repositorio publica únicamente el checkpoint final del paso de optimizador 2032, disponible tanto en la raíz como en la subcarpeta `checkpoint-2032`. Los pesos son los guardados originales del entrenamiento; la configuración del adaptador apunta al modelo base público y lista los módulos objetivo en orden alfabético. No se incluyen pesos base, ejemplos de entrenamiento, estados del optimizador ni pruebas de humo. El autor indica que los checkpoints están pensados para investigar cómo evoluciona el comportamiento durante el entrenamiento en seguridad.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del base Llama 3 (lista de idiomas no declarada).
- Ajuste de comportamiento orientado a seguridad mediante RL con recompensa automática (Qwen3Guard-Gen-8B).
- Checkpoints intermedios para analizar la evolución de la conducta durante el entrenamiento en seguridad.
- Uso como adaptador PEFT cargable sobre el base sin necesidad de redistribuir pesos completos.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Investigación sobre dinámicas de seguridad en RL: cargar distintos checkpoints (si se dispusiera de más pasos) para medir cómo cambia la tasa de respuestas seguras a lo largo del entrenamiento con GRPO.
- Estudio de recompensas automáticas: analizar cómo Qwen3Guard-Gen-8B como modelo de recompensa influye en la política aprendida por un Llama 3 8B ajustado.
- Experimentos de alineamiento con LoRA de bajo rango: reproducir el pipeline GRPO sobre 32.500 ejemplos ThinkSafe sin modificar los pesos base, útil para laboratorios con recursos limitados.
- Evaluación comparativa de checkpoints: comparar el paso 2032 con el modelo base Magpie-Align para cuantificar el efecto del entrenamiento RL en seguridad.
- Docencia y formación en RLHF/RLVR: usar la configuración (rank 128, alpha 256, 8 generaciones por prompt) como ejemplo reproducible de entrenamiento con GRPO.
- Análisis de robustez y alucinación: someter el adaptador a baterías de prompts maliciosos para estudiar si el entrenamiento en seguridad introduce regresiones en utilidad o precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 16 GB en bfloat16 para el base 8B más el adaptador LoRA (el adaptador en sí ocupa ~1,3 GB en disco); en cuantización 4 bits del base se reduce considerablemente, aunque la ficha no documenta cuantizaciones del adaptador.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 16 GB pueden ser suficientes con cuantización del base.
- Cabe en consumer GPU: sí, en RTX 4090/3090 (24 GB) y potencialmente en GPUs de 16 GB con cuantización del base.
- Opciones de despliegue: transformers + peft (según el ejemplo de la model card); vLLM, TGI y llama.cpp no están documentados para este adaptador aunque podrían soportar LoRA sobre Llama 3; Ollama no está confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA | 8B (base) + LoRA rank 128 | No disponible | Sin benchmarks | Llama 3 Community | Hugging Face, 0 descargas |
| Magpie-Align/Llama-3-8B-Magpie-Align-v0.1 (base) | 8B | No disponible | Sin datos en esta ficha | Llama 3 Community | Hugging Face |
| Meta Llama 3 8B Instruct | 8B | 8.192 tokens (estandar Llama 3) | Datos publicos en model card de Meta | Llama 3 Community | Hugging Face |
| Meta Llama Guard 3 8B | 8B | No disponible en esta ficha | Datos publicos en model card de Meta | Llama 3 Community | Hugging Face |

La comparativa se limita a familias derivadas de Llama 3 8B; no se dispone de datos de benchmarks del adaptador para comparar numéricamente con alternativas de seguridad como Llama Guard 3.

## Limitaciones y advertencias

- El autor advierte explícitamente de que el texto generado puede ser inseguro o inexacto; el adaptador no está validado para producción.
- Riesgo importante de alucinación y de respuestas potencialmente dañinas, especialmente porque el objetivo es estudiar la evolución del comportamiento durante el entrenamiento, no garantizar seguridad.
- Solo se publica el checkpoint 2032 de 21 posibles; no hay evidencia de que sea la mejor versión en términos de utilidad o seguridad.
- La licencia Llama 3 Community impone restricciones de uso (politica de uso aceptable de Meta), incluyendo obligaciones de atribución y limitaciones para uso comercial según el caso.
- Los idiomas soportados no están declarados; se heredan del base Llama 3 y no hay evaluación específica.
- La longitud de contexto no está documentada en la ficha; debe asumirse la del Llama 3 8B subyacente.
- El adaptador debe cargarse sobre el base exacto con la revisión indicada; usar otro checkpoint o una versión fusionada puede producir comportamientos inesperados.
- No se han publicado evaluaciones cuantitativas de seguridad ni de utilidad, por lo que cualquier uso requiere evaluación propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Yuyyxin/Llama-3-8B-Magpie-ThinkSafe-GRPO-Uniform-LoRA
- Modelo base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1
- Revisión del base: https://huggingface.co/Magpie-Align/Llama-3-8B-Magpie-Align-v0.1/tree/f5f3f0151b3841898b82ebd2138b5bf2f86e8ac3
- Modelo de recompensa mencionado: Qwen3Guard-Gen-8B (sin enlace directo en la ficha)
- Fichero de integridad: SHA256SUMS dentro del repositorio
- Otros enlaces (papers, blogs, demos): no disponibles en la informacion proporcionada.
