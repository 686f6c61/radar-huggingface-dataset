# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5210.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5210.5210 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de pesos correspondiente al paso 5.210 de un entrenamiento de 5.210 pasos, realizado en el marco de un experimento de investigación sobre aprendizaje por experiencia imaginada, vinculado al repositorio github.com/patrickamadeus/imagined-experience y al entorno ALFWorld (un benchmark de tareas de agente en mundos de texto).

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: 3.212.749.824 parámetros totales, pesos en formato safetensors y licencia llama3.2. No se trata de un modelo de propósito general nuevo ni de un lanzamiento de producto, sino de un artefacto de investigación reproducible: el autor indica que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento, y que la carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

Su relevancia es por tanto acotada y experimental: sirve para reproducir o inspeccionar un resultado concreto de un estudio sobre memoria y planificación en agentes, no como modelo listo para producción. El nombre del checkpoint codifica el brazo experimental (SRmemo), el tamaño de batch (bs16) y la variante de entrenamiento (ILSR), lo que lo convierte en un registro de un punto concreto de una barrido de hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma que el fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 5.210 de 5.210 |
| Region declarada | us |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros. El fine-tune no introduce cambios estructurales documentados: se publican únicamente los pesos resultantes del entrenamiento, sin modificaciones de arquitectura declaradas en la model card.

El entrenamiento se realizó en el marco del proyecto imagined-experience, en la rama `repro/srreal`, con el identificador de ejecución `srralfmemo` y el brazo experimental `SRmemo`, con un batch size de 16. El nombre del checkpoint sugiere un ajuste orientado a tareas de agente en el entorno ALFWorld (tareas de manipulación de objetos en un mundo textual). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o refuerzo. La model card indica explícitamente que el estado del optimizador no se publica y que los detalles reproducibles (configuración, hashes del dataset, commit de git) se encuentran en la carpeta `resume/` del repositorio.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld, presumiblemente el objetivo del ajuste (no verificado con benchmarks en la información disponible).
- Seguimiento de instrucciones multi-turno, capacidad propia del modelo instruct original.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base Llama-3.2-3B-Instruct lo soporta, pero no hay documentación de que el fine-tune lo preserve.
- Capacidades multilingües: no documentadas; el modelo base es multilingüe, pero no se especifica el comportamiento tras el ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint junto con la configuración de `resume/` para replicar el resultado del paso 5.210 en el estudio imagined-experience.
- Evaluación de agentes en ALFWorld: usar el modelo como política para tareas de manipulación de objetos en el entorno textual y comparar con el modelo base.
- Análisis de olvido catastrófico: comparar las respuestas del fine-tune con las de Llama-3.2-3B-Instruct para medir la degradación en tareas generales tras el ajuste.
- Estudio de dinámicas de entrenamiento: inspeccionar el checkpoint final de un schedule de 5.210 pasos para analizar convergencia y estabilidad con batch size 16.
- Base para nuevos fine-tunes: partir de este checkpoint como inicialización en experimentos posteriores sobre memoria y planificación en agentes.
- Docencia y divulgación: ejemplo práctico de artefacto de investigación reproducible con pesos abiertos y licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos (3,21 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización a 8 bits: alrededor de 3,2 GB de pesos; a 4 bits, alrededor de 1,6 GB, aunque no se publican versiones GGUF ni AWQ/GPTQ oficiales.
- GPU recomendadas: A100 (40/80 GB), H100 o L40S para experimentos por lotes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia cómoda en precisión completa.
- GPU de consumo: cabe en tarjetas con 8 GB o más en fp16 con contexto corto; en 4 bits podría ejecutarse en GPUs de 6-8 GB, siempre que se genere la cuantización localmente.
- Opciones de despliegue: transformers con PyTorch, vLLM o TGI para servir en fp16; llama.cpp u Ollama requerirían convertir los pesos safetensors a GGUF, paso no documentado por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5210.5210 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) | Fine-tune de investigación sobre ALFWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, propósito general |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (128.000 con YaRN) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | MIT | Hugging Face | Alternativa de tamaño similar, licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint parte de Llama-3.2-3B-Instruct y solo se diferencia por el ajuste en ALFWorld. No hay datos de rendimiento publicados que permitan comparar métricas.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.
- No se documentan benchmarks ni evaluaciones de calidad; el rendimiento real en tareas de agente es desconocido.
- Riesgo de olvido catastrófico: el ajuste sobre ALFWorld puede degradar capacidades generales del modelo base (conversación, código, matemáticas).
- Riesgo de alucinación inherente a los modelos de 3B parámetros, probablemente acentuado por el ajuste específico.
- Idiomas soportados no documentados; el ajuste podría haber reducido el multilingüismo del modelo base.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de Meta antes de cualquier despliegue.
- Solo se publican pesos: sin el estado del optimizador ni la configuración de `resume/`, la reproducibilidad exacta depende de esos archivos auxiliares.
- No se garantiza que el contexto de 128.000 tokens del modelo base se mantenga tras el fine-tune.
- No apto para producción sin una evaluación previa exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.5210.5210
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Entorno ALFWorld: no disponible en la informacion proporcionada (referencia habitual: https://alfworld.github.io/)
