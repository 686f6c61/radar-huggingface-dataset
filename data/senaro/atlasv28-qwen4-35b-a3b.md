# senaro/atlasv28-qwen4-35b-a3b

## Resumen

Atlas v28 — Qwen4-35B-A3B es un checkpoint de investigación publicado por el usuario senaro en Hugging Face. Se trata de un ajuste fino mediante LoRA sobre el modelo base senaro/atlasv27-trm-qwen4-35b-a3b, que a su vez parte de una arquitectura denominada qwen4_moe_text (mezcla de expertos de la familia Qwen). El modelo se distribuye en formato BF16 fusionado (merged) y está orientado exclusivamente a generación de texto.

El entrenamiento se realizó con LoRA de rango 16 sobre los módulos de atención, en precisión bf16, durante 3 épocas y con una longitud máxima de 4096 tokens, empleando un conjunto de datos de 3.431 conversaciones (kintsugicollective/atlas-dataset-v8-final). El repositorio ocupa 111 GB y declara 55.518.065.792 parámetros totales según los pesos en safetensors.

La relevancia de esta ficha es limitada y fundamentalmente documental: el modelo no cuenta con descargas ni valoraciones, no declara licencia ni idiomas soportados, y el propio autor lo etiqueta como checkpoint de investigación no apto para uso clínico o de crisis. Además, la model card advierte explícitamente de que no ha sido evaluado en seguridad y de que, en una comprobación puntual, no respondió adecuadamente ante un mensaje que describía riesgo suicida inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4_moe_text (mezcla de expertos, familia Qwen); detalles internos no disponibles |
| Parametros totales | 55.518.065.792 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el entrenamiento usó max length 4096 |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, merged) |
| Modelo base | senaro/atlasv27-trm-qwen4-35b-a3b |
| Dataset de entrenamiento | kintsugicollective/atlas-dataset-v8-final (3.431 conversaciones) |
| Metodo de ajuste | LoRA r=16 sobre modulos de atencion, bf16, 3 epocas, max length 4096 |
| Plantilla de chat | no usa plantilla Jinja; requiere `encoding_qwen4.py` del repositorio |
| Tamano del repositorio | 111,0 GB |

## Arquitectura y entrenamiento

La arquitectura declarada es qwen4_moe_text, es decir, un transformer con mezcla de expertos (MoE) perteneciente a la familia Qwen4. No se dispone de información sobre el número de expertos, el ratio de activación, el número de capas ni la dimensión oculta. El dato de parámetros totales (55.518.065.792) procede de los pesos en safetensors, mientras que el nombre del modelo sugiere una variante de aproximadamente 35B con activación tipo A3B, aunque esta correspondencia no se confirma en la información disponible.

El proceso de entrenamiento consistió en un ajuste LoRA de rango 16 aplicado exclusivamente a los módulos de atención, en precisión bf16, durante 3 épocas y con una longitud máxima de secuencia de 4096 tokens. El corpus empleado fue kintsugicollective/atlas-dataset-v8-final, compuesto por 3.431 conversaciones. No se documenta el número total de tokens vistos, la composición del dataset, ni si hubo etapas de RLHF, DPO u otro tipo de alineación posterior. Tampoco se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). Los pesos se publican fusionados (merged) en BF16, de modo que el adaptador LoRA ya está incorporado en el checkpoint.

## Capacidades

- Generación de texto conversacional: el ajuste se realizó sobre un dataset de conversaciones, por lo que el modelo está orientado a diálogo multi-turno.
- Razonamiento y conocimiento general: heredados del modelo base Qwen4-35B-A3B, sin evaluación específica publicada para este checkpoint.
- Código y matemáticas: capacidades presumibles del modelo base, no verificadas ni documentadas en esta ficha.
- Tool calling / function calling: no disponible; no se menciona soporte en la model card.
- Agentes y razonamiento multi-paso: no disponible; no se documenta.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el pipeline declarado es únicamente text-generation.
- Formato de chat propio: requiere el script `encoding_qwen4.py` incluido en el repositorio, al no existir plantilla Jinja.

## Casos de uso

- Investigación sobre ajuste fino con LoRA: el checkpoint sirve como referencia reproducible de un pipeline LoRA r=16 sobre módulos de atención con un dataset conversacional pequeño (3.431 conversaciones), útil para estudiar el efecto del ajuste en modelos MoE de gran tamaño.
- Experimentación académica con arquitecturas MoE: permite analizar el comportamiento de un modelo qwen4_moe_text fusionado en BF16 en tareas de generación de texto controladas.
- Evaluación de seguridad de modelos: dado que el autor advierte de que no ha sido evaluado en seguridad, puede emplearse como caso de estudio en protocolos de red-teaming y evaluación de riesgos en modelos conversacionales.
- Generación de texto en entornos de laboratorio: con 55.518 millones de parámetros en BF16, requiere hardware de gama alta; su uso realista se limita a clústeres con GPU de datacenter para pruebas de generación.
- Reproducción de experimentos de fusión de adaptadores: al publicarse en formato merged, facilita comparar el comportamiento antes y después de fusionar el LoRA con el modelo base atlasv27.
- Estudio de formatos de chat no estándar: la ausencia de plantilla Jinja y la dependencia de `encoding_qwen4.py` lo convierten en un caso práctico para investigar la tokenización y el formateo de prompts en modelos Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 111 GB solo para los pesos (55.518 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica se necesitan 120 GB o más de memoria agregada.
- Cuantización: no se publican versiones GGUF, AWQ ni GPTQ; sería necesario generarlas a partir de los safetensors BF16. En una hipotética cuantización a 8 bits, el peso rondaría los 55 GB; a 4 bits, unos 28 GB, aunque estos valores son estimaciones y no están verificadas por el autor.
- GPU recomendadas: para BF16 se requieren múltiples GPU de datacenter (por ejemplo, 2× A100 80 GB o 2× H100 80 GB, con tensor parallelism). No cabe en una única GPU consumer.
- GPU consumer: no es viable en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin cuantización agresiva y offloading a CPU/RAM, lo que degradaría gravemente la latencia.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de vLLM o TGI si se valida la arquitectura qwen4_moe_text; llama.cpp/Ollama requerirían conversión previa a GGUF, no disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones detalladas de modelos comparables de la misma categoría (MoE de ~35B-55B con ajuste conversacional), por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| senaro/atlasv28-qwen4-35b-a3b | 55.518.065.792 | no disponible | no disponible | Hugging Face (0 descargas) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo no evaluado en seguridad: el autor indica explícitamente que no ha pasado evaluaciones de seguridad.
- Riesgo en contextos de crisis: en una comprobación puntual, la respuesta a un mensaje que describía riesgo suicida inmediato no abordó el acceso a medios ni proporcionó ningún contacto de crisis. No debe usarse en aplicaciones de salud mental, emergencias ni atención clínica.
- Licencia no declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; en la práctica, debe asumirse que no hay autorización explícita.
- Idiomas no declarados: se desconoce el soporte multilingüe real y la calidad en castellano.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual para este checkpoint.
- Dataset de entrenamiento pequeño: 3.431 conversaciones y 3 épocas con LoRA r=16 implican un ajuste limitado, con riesgo de sobreajuste al estilo del corpus y de degradación de capacidades del modelo base.
- Formato de chat no estándar: la ausencia de plantilla Jinja y la dependencia de `encoding_qwen4.py` complican la integración en frameworks estándar y pueden provocar errores si se usa el tokenizador por defecto.
- Sin tracción comunitaria: 0 descargas y 0 valoraciones en el momento de la consulta; no hay evidencia de validación externa.
- Checkpoint de investigación: el propio autor lo etiqueta como research checkpoint, no como modelo listo para producción.
- Requisitos de hardware elevados: 111 GB en BF16 hacen inviable su despliegue en infraestructura convencional sin cuantización adicional no publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senaro/atlasv28-qwen4-35b-a3b
- Modelo base: https://huggingface.co/senaro/atlasv27-trm-qwen4-35b-a3b
- Dataset de entrenamiento: kintsugicollective/atlas-dataset-v8-final (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Script de codificación: `encoding_qwen4.py` (incluido en el repositorio del modelo)
