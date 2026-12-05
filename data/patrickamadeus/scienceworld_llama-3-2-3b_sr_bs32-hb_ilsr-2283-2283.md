# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2283.2283

## Resumen

El modelo `scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2283.2283` es un ajuste fino (fine-tuning) del modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación derivado de un entrenamiento sobre el entorno ScienceWorld, un benchmark de tareas científicas interactivas para agentes. El nombre del repositorio sugiere una configuración de entrenamiento con batch size 32, un esquema de refuerzo (SR, probablemente "self-reward" o similar) y un total de 2.283 pasos de optimización.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original, con 3.606.752.256 parámetros y pesos en formato safetensors. No se ha publicado información sobre el conjunto de datos, la metodología de entrenamiento ni los hiperparámetros utilizados, más allá de la indicación de que se trata de los pesos en el paso final de un schedule de 2.283 pasos y que no se incluye el estado del optimizador.

Su relevancia actual es limitada: cuenta con cero descargas y cero "likes" en el momento de la consulta, y la model card es extremadamente escueta. Es un artefacto de investigación que puede interesar a quienes trabajan en agentes para entornos científicos o en ajuste fino de Llama-3.2-3B, pero no está pensado como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (el modelo base soporta multilingue, pero no se especifica para este ajuste) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El modelo base fue entrenado por Meta con alrededor de 9 billones de tokens y posteriormente alineado mediante RLHF y DPO. El ajuste fino aquí presentado parte de ese checkpoint instruct.

El entrenamiento específico de este repositorio se describe únicamente como "weights at step 2,283 of a 2,283-step schedule", con batch size 32 (según el nombre) y un esquema denotado "SR" y "hB" cuyo significado no se detalla. No se especifica el número de tokens de entrenamiento, la composición del dataset, si se usó RLHF, DPO o aprendizaje por refuerzo con recompensas, ni si se congelaron capas. Tampoco se indica si se aplicaron técnicas como decodificación especulativa o atención lineal. El nombre "scienceworld" sugiere que el entrenamiento se realizó sobre el entorno ScienceWorld, pero no hay confirmación en la model card.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Llama-3.2-3B-Instruct, incluyendo respuesta a instrucciones y razonamiento multi-paso.
- Código y matemáticas: el modelo base tiene competencia básica en generación de código y resolución de problemas matemáticos sencillos; no se ha verificado si el ajuste fino preserva o modifica estas capacidades.
- Tool calling / function calling: el modelo base soporta formato de llamadas a herramientas; no se especifica si este ajuste lo mantiene.
- Agentes y razonamiento multi-paso: el nombre "scienceworld" sugiere un entrenamiento orientado a agentes en entornos interactivos, pero no hay documentación que lo confirme.
- Capacidades multilingües: no disponible para este ajuste; el modelo base soporta varios idiomas.
- Capacidades especiales: no se documentan modos de pensamiento, visión ni audio.

## Casos de uso

- Investigación en agentes para entornos científicos: el modelo puede evaluarse en tareas de ScienceWorld (experimentos, mediciones, manipulación de objetos) para estudiar cómo el ajuste fino afecta al rendimiento en agentes; es adecuado porque parte de un instruct base y el nombre indica un entrenamiento específico en ese dominio.
- Reproducción de experimentos de ajuste fino: sirve como checkpoint de referencia para comparar con otros ajustes del mismo modelo base en configuraciones de batch size y pasos similares.
- Evaluación de degradación por sobreajuste: al ser un checkpoint final de un schedule corto (2.283 pasos), puede usarse para medir la pérdida de capacidades generales frente al modelo base en tareas de razonamiento y código.
- Generación de texto controlada en dominios científicos: si el ajuste conserva el formato instruct, puede emplearse para redactar descripciones de procedimientos experimentales, aunque sin garantías de precisión.
- Base para nuevos ajustes: al estar en safetensors y con la licencia llama3.2, puede servir como punto de partida para fine-tuning adicional en tareas de agentes.
- Estudio de licencias y trazabilidad: útil para analizar cómo se propaga la licencia llama3.2 en modelos derivados y qué obligaciones impone a los usuarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (si se generan cuantizaciones, no publicadas).
- GPU recomendadas: A100 40 GB, H100 80 GB para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 sin problemas; RTX 4070 (12 GB) para fp16 justo; RTX 3060 (12 GB) para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización, y en RTX 4090 en fp16.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se convierte a GGUF), Ollama (mediante importación de safetensors o GGUF), Transformers con PyTorch.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Para un modelo de 3,6B en una RTX 4090 en fp16, se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2283.2283 | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Ajuste fino específico, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128k | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados por Meta |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face | Alternativa con licencia MIT y buen rendimiento en razonamiento |

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del Llama-3.2-3B-Instruct, que no están documentados en esta model card; no se ha realizado una evaluación de sesgos sobre el ajuste.
- Riesgo de alucinación: alto en tareas de dominio científico si el ajuste no ha sido validado; no hay benchmarks que midan la precisión factual.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto efectiva tras el ajuste; el modelo base soporta 128k, pero el ajuste podría haberla reducido. Los idiomas soportados no están documentados para este checkpoint.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, incluida la obligación de incluir el aviso "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales; es necesario revisar los términos completos.
- Caveat para producción: el modelo tiene cero descargas y ninguna validación externa; no se recomienda su uso en producción sin una evaluación exhaustiva. La model card no documenta el dataset, la metodología ni los hiperparámetros, lo que dificulta la reproducibilidad.
- El checkpoint incluye solo los pesos, no el estado del optimizador, por lo que no se puede reanudar el entrenamiento desde este punto sin reinicializar el optimizador.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2283.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ScienceWorld (entorno): no se ha proporcionado enlace en la información disponible.
