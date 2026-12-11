# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3000.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3000.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: los pesos corresponden al paso 3.000 de un calendario total de 5.052 pasos, dentro de una ejecución identificada como NR_RUN=srrwsq38_s2, brazo SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulados para agentes), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original: un transformer decoder-only de 3.606.752.256 parámetros, licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB, lo que incluye los pesos en precisión completa (fp16/bf16) más el directorio `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

Es relevante como artefacto de reproducibilidad: el autor publica únicamente los pesos (el estado del optimizador permanece en la máquina de entrenamiento) junto con los metadatos necesarios para reanudar o auditar el proceso. No es un modelo pensado para uso general en producción, sino un checkpoint de investigación dentro de un experimento de ajuste fino sobre instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128k tokens, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 3.000 de 5.052 |
| Tamano del repo | 7,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA) y activaciones SwiGLU, tal como define Meta para la familia Llama 3.2. Este checkpoint no modifica la arquitectura, sino que aplica un ajuste fino supervisado sobre el modelo instruct. La model card no detalla hiperparámetros (learning rate, batch size efectivo, tipo de pérdida), aunque el identificador bs4-s2 sugiere batch size 4 y una semilla o configuración s2.

El entrenamiento forma parte de un experimento reproducible: el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git de la rama repro/srreal del repositorio imagined-experience. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la información disponible solo indica que se trata de un ajuste fino sobre el modelo instruct con un calendario de 5.052 pasos. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto e instrucciones heredadas del Llama-3.2-3B-Instruct base.
- Razonamiento y respuesta a instrucciones en formato conversacional (modelo instruct).
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Llama-3.2-3B-Instruct sí lo soporta, pero no hay evidencia de que el ajuste fino lo preserve.
- Capacidades de agente multi-paso: el nombre del modelo (webshop) sugiere entrenamiento para entornos de compra simulados, pero la model card no lo documenta.
- Capacidades multilingües: no disponibles; no se indica qué idiomas conserva tras el ajuste.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite reanudar el entrenamiento desde el paso 3.000 usando la configuración de `resume/`, útil para investigadores que quieran verificar resultados o continuar el calendario hasta 5.052 pasos.
- Auditoría de metodología: los hashes del dataset y el commit de git permiten reconstruir exactamente qué datos y código produjeron estos pesos, lo que facilita revisiones de reproducibilidad.
- Investigación en agentes para entornos WebShop: si el ajuste está orientado a tareas de compra simulada, el modelo puede evaluarse en ese entorno, aunque no hay métricas publicadas que lo confirmen.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede servir como inicialización para experimentos que comparen el efecto de distintos pasos de entrenamiento.
- Estudio de degradación o deriva del modelo: comparar este paso 3.000 con el modelo base y con el paso final permitiría analizar cómo evoluciona el comportamiento durante el ajuste fino.
- Docencia y formación: ejemplo práctico de publicación de checkpoints intermedios con metadatos de reproducibilidad, útil en cursos de ajuste fino de LLMs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación típica de 10-12 GB para contexto moderado).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (estimaciones basadas en el tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en precisión completa; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8-12 GB de VRAM si se usa cuantización; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: no documentadas por el autor; al ser safetensors compatible con el modelo base, podría cargarse con transformers, vLLM o TGI (no verificado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3000.5052 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1B | 32k tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k tokens | MIT | Hugging Face |

La comparativa se basa en características conocidas de los modelos alternativos; no hay benchmarks de este checkpoint que permitan comparar rendimiento. Frente al Llama-3.2-3B-Instruct oficial, este modelo es un ajuste fino intermedio sin evaluación publicada, por lo que no se puede afirmar que mejore al base en ninguna tarea.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.052, por lo que el entrenamiento no está completado; el rendimiento puede ser inferior al del modelo final.
- Sin benchmarks: no hay métricas publicadas que permitan evaluar su calidad o compararlo con alternativas.
- Sin documentación de sesgos: no se describen sesgos conocidos ni evaluación de seguridad.
- Riesgo de alucinación: inherente a los modelos de 3B de la familia Llama; no hay evaluación específica para este checkpoint.
- Idiomas no especificados: se desconoce si el ajuste fino ha degradado capacidades multilingües del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Estado del optimizador no incluido: solo se publican los pesos; reanudar el entrenamiento exacto requiere reconstruir el estado del optimizador desde la configuración de `resume/`.
- Sin pipeline declarado: la model card no indica tarea ni pipeline, lo que dificulta el uso directo con las herramientas de Hugging Face.
- Cero descargas y likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.3000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
