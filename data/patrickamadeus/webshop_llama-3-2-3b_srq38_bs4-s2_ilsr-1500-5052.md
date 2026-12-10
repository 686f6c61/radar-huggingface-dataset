# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1500.5052 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos correspondientes al paso 1.500 de un programa de entrenamiento de 5.052 pasos, dentro de un experimento identificado como run NR_RUN=srrwsq38_s2, arm SRreal, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre sugiere un entrenamiento orientado a la tarea WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.600 millones de parámetros. Al ser un checkpoint intermedio de investigación, su relevancia práctica es limitada: no se publican resultados de evaluación, no se documenta la composición del dataset de ajuste fino más allá de hashes, y no se especifican los idiomas soportados. Es un artefacto útil para reproducibilidad de experimentos y para estudiar dinámicas de entrenamiento, no para despliegue en producción.

La licencia es llama3.2, heredada del modelo base, lo que impone las condiciones de uso de la Llama 3.2 Community License. El repositorio ocupa 7,2 GB en formato safetensors y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, normalización RMSNorm y embeddings rotatorios (RoPE). El checkpoint publicado no modifica esa arquitectura; solo contiene pesos ajustados. El entrenamiento del que procede se describe como un schedule de 5.052 pasos, del cual este repositorio contiene los pesos del paso 1.500, con batch size 4 (bs4) y una configuración de run identificada como srrwsq38_s2, arm SRreal.

La model card indica que solo se publican pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otra fase de alineación adicional sobre el modelo base. El nombre del repositorio sugiere un ajuste orientado a WebShop, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto en inglés (heredada del base Llama 3.2 3B Instruct), aunque no se documenta el soporte multilingüe del checkpoint ajustado.
- Razonamiento de instrucciones y seguimiento de diálogo multi-turno, presumiblemente conservados del base.
- Capacidad potencial de actuar en entornos WebShop (selección de productos, navegación web simulada), inferida del nombre del repositorio y no verificada.
- Soporte de tool calling y function calling: no disponible en la model card; probable herencia del base, sin confirmar.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 1.500 frente a otros pasos del mismo schedule, usando la configuración y hashes de `resume/`.
- Estudio de dinámicas de ajuste fino: al ser un checkpoint intermedio, sirve para analizar cómo evolucionan los pesos y el comportamiento a lo largo de un schedule de 5.052 pasos.
- Evaluación de agentes en WebShop: si el ajuste está orientado a esa tarea, puede emplearse como punto de partida para medir la competencia del modelo en entornos de compra simulados antes del checkpoint final.
- Baseline para comparativas de entrenamiento: útil para contrastar el efecto de distintas configuraciones (arm SRreal frente a otras ramas) sobre el rendimiento en tareas de agente.
- Análisis de olvido catastrófico: permite evaluar si el ajuste en WebShop degrada capacidades generales del base Llama 3.2 3B Instruct a mitad de entrenamiento.
- Docencia y divulgación: ejemplo práctico de publicación de checkpoints intermedios con metadatos de reproducibilidad (config, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque no se publican pesos cuantizados en el repo).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantización, en GPUs de 8 GB como RTX 3070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con PyTorch.
- Latencia y throughput: no disponible; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (hasta 128K con RoPE) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparación con el base es la más directa: este checkpoint parte de Llama-3.2-3B-Instruct y añade un ajuste fino del que no se publican métricas. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de evaluación pública en este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: representa el paso 1.500 de 5.052, por lo que no es el modelo final del schedule y su calidad puede ser inferior a la del checkpoint completo.
- Sin evaluación publicada: no hay benchmarks, lo que impide estimar su rendimiento real en ninguna tarea.
- Sesgos conocidos: no documentados para este checkpoint; hereda los del base Llama 3.2 3B Instruct, que no se detallan en la model card.
- Riesgo de alucinación: no cuantificado; el ajuste en WebShop podría incrementar la generación de acciones o productos inexistentes si el entorno no está bien delimitado.
- Idiomas: no se especifican; el base está orientado principalmente al inglés y no hay confirmación de soporte multilingüe tras el ajuste.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución y restricciones de uso), que deben revisarse antes de cualquier despliegue.
- Reproducibilidad parcial: el estado del optimizador no se publica, por lo que no es posible reanudar el entrenamiento exactamente desde este punto solo con los pesos.
- Uso en producción: no recomendado sin evaluación previa, dado el carácter experimental del artefacto y la falta de documentación sobre datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s2_ILSR.1500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
