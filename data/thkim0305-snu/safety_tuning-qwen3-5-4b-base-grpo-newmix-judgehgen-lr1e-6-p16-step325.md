# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step325 es un punto de control experimental derivado de Qwen/Qwen3.5-4B-Base al que el autor (thkim0305-SNU) ha aplicado ajuste fino con GRPO (Group Relative Policy Optimization) en línea para mejorar el comportamiento de seguridad y razonamiento. El modelo forma parte de una línea de investigación sobre seguridad en LLM y se publica como checkpoint de investigación, no como versión final.

El entrenamiento se realizó sobre una mezcla de 15.456 indicaciones de seguridad (6.741 dañinas, 5.533 benignas y 3.182 de consejos difíciles), recompensadas por un juez Qwen3.8-27B con prompt H-Gen y Model Spec v2 (escala 0-4). Se trata de la actualización 325 de 966 del proceso completo, por lo que el modelo no ha completado el ciclo de entrenamiento.

Tiene 4.205.751.296 parámetros en pesos y se distribuye en formato safetensors con licencia Apache 2.0. Por su tamaño y su enfoque específico en seguridad, es relevante para investigadores que quieran estudiar el efecto de GRPO en el alineamiento de modelos de 4B y para desarrolladores que necesiten integrar un modelo pequeño con comportamientos moderados en entornos controlados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, derivado de Qwen/Qwen3.5-4B-Base) |
| Parámetros totales | 4.205.751.296 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (base Qwen3.5-4B; el entrenamiento usó rollouts de 32.768 tokens) |
| Tipos de cuantización | No disponible (pesos originales en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-4B-Base y la refina mediante un proceso de RL en línea con GRPO. El bucle de entrenamiento empleó 16 indicaciones por actualización y 8 muestras por indicación, con un lr de 1e-6, un coeficiente KL de 0.001, rollouts de 32.768 tokens (una respuesta truncada al límite recibe recompensa 0), semilla 42 y el framework slime Megatron. El modelo juez fue Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna una calificación de 0 a 4 y solo otorga recompensa positiva (1) si la nota es 3 o 4.

El dataset de entrenamiento está compuesto por 15.456 indicaciones divididas en tres categorías: 6.741 dañinas, 5.533 benignas y 3.182 de consejos difíciles. El export contiene únicamente los tensores del modelo de texto (prefijo `model.language_model.*`); los tensores del codificador de visión no se incluyen y proceden del modelo base. El estado publicado corresponde a la actualización 325 (iteración 324 de Megatron) de las 966 previstas, por lo que el proceso de entrenamiento no ha concluido.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad, con etiquetas think heredadas del modelo base.
- Modos de razonamiento paso a paso durante la inferencia (rollouts de hasta 32.768 tokens).
- Respuestas calibradas para distinguir indicaciones dañinas, benignas y de consejo difícil, objetivo directo del ajuste GRPO.
- Capacidad multilingüe no verificada en la información disponible.
- Soporte de tool calling y function calling no documentado en la model card.
- Capacidades de visión: los tensores del codificador de visión no están incluidos en el export, por lo que la modalidad visual puede no estar operativa con este checkpoint.

## Casos de uso

- Evaluación de seguridad en investigación: el modelo sirve para estudiar la curva de alineamiento a lo largo de las 966 iteraciones y comparar la evolución de la tasa de respuestas seguras frente al modelo base.
- Moderación de contenido en pipelines de generación: su ajuste en indicaciones dañinas permite usarlo como filtro o clasificador previo en aplicaciones de bajo presupuesto de VRAM (4B parámetros).
- Generación de consejos sensibles en entornos controlados: los 3.182 ejemplos de "difficult advice" lo orientan a responder de forma útil pero segura en consultas delicadas.
- Investigación en RLHF/GRPO: sirve como caso de estudio reproducible del bucle recompensa-juez (Qwen3.8-27B con Model Spec v2) para diseñar nuevos esquemas de recompensa.
- Despliegue en pruebas de regresión de seguridad: integrarlo en suites de evaluación automática que comprueben que futuras iteraciones o variantes no degradan el comportamiento seguro.
- Base para ajustes posteriores: al estar en un paso intermedio de entrenamiento, puede servir como punto de partida para continuar el GRPO o aplicar SFT adicional sobre dominios específicos.
- Experimentos de cuantización: con 4,2B parámetros es adecuado para probar cuantizaciones int8/int4 y medir su impacto en el comportamiento de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8,4 GB solo para pesos, más la caché KV; con un contexto de 32.768 tokens la caché añade varios GB adicionales.
- GPU recomendadas: A100, H100, L40S o RTX 4090 para FP16/BF16; RTX 3090 o RTX 4080 con cuantización int8.
- Cabe en GPU de consumo: sí, en tarjetas con 12-16 GB de VRAM usando cuantización int8 o int4 (por ejemplo, RTX 4080, RTX 4090, RTX 3090). En FP16 necesitaría al menos 16 GB.
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles con la arquitectura Qwen3.5, si bien no hay confirmación de que el export se haya probado en todas ellas; Transformers es la ruta más segura.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-... (este) | 4.205.751.296 | No disponible | Seguridad + GRPO | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base | ~4,2B (no disponible exacto) | No disponible | Base general | Apache 2.0 | Disponible en Hugging Face |
| Qwen3.8-27B | 27B (no disponible exacto) | No disponible | Juez general | No disponible | No disponible |
| Alternativas de 4B con foco en seguridad | No disponibles | No disponible | Seguridad | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint de investigación: es la iteración 325 de 966, por lo que el modelo no ha terminado el proceso de entrenamiento y su comportamiento puede ser inestable o inconsistente.
- Sesgos: no hay información sobre sesgos demográficos o culturales; el modelo base Qwen3.5-4B puede heredar los suyos.
- Riesgo de alucinación: no evaluado; al ser un modelo de 4B entrenado con RL sobre seguridad, la capacidad de razonamiento factual no está verificada.
- Idiomas: la model card no documenta los idiomas soportados; el entrenamiento parece basado en indicaciones en inglés (no confirmado).
- Licencia: Apache 2.0 permite uso comercial, pero el modelo no está recomendado para producción por su estado experimental.
- Tensores de visión ausentes: el export solo contiene el modelo de texto; el codificador de visión procede del modelo base sin ajustar, por lo que la calidad en tareas visuales no está garantizada.
- Sin métricas públicas: cero descargas y cero likes, y ausencia de benchmarks publicados, lo que dificulta validar su rendimiento.
- Juez de recompensa: depende de un modelo juez de 27B, cuyas posibles limitaciones o sesgos pueden haberse transferido al modelo ajustado.

## Enlaces

- [Hugging Face - Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step325](https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step325)
- [Modelo base Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
