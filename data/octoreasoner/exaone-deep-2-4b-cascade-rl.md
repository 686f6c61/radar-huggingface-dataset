# OctoReasoner/EXAONE-Deep-2.4B-Cascade-RL

## Resumen
EXAONE-Deep-2.4B-Cascade-RL es un ajuste fino (fine-tune) del modelo LGAI-EXAONE/EXAONE-Deep-2.4B, publicado por el usuario OctoReasoner en Hugging Face. El modelo conserva la arquitectura y el tamaño del modelo base (2.405.327.360 parámetros, aproximadamente 2,4B) y se orienta a generación de texto con énfasis en código y razonamiento de código, según las etiquetas del repositorio (code, code-generation, code-reasoning).

El ajuste se realizó mediante aprendizaje por refuerzo (reinforcement-learning), con las etiquetas cispo y verl, lo que indica el uso de variantes de policy optimization (CISPO) implementadas sobre el framework verl. El dataset de entrenamiento indicado es OctoReasoner/FinalMix3. El modelo se distribuye en formato safetensors con código personalizado (custom_code) y requiere transformers.

Es relevante porque representa una iniciativa de la comunidad (no oficial de LG AI Research) para especializar un modelo EXAONE-Deep pequeño en tareas de razonamiento de código mediante RL. El acceso al repositorio está restringido (gated) y la licencia es la licencia EXAONE (license: exaone), no una licencia permisiva estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de EXAONE-Deep-2.4B), no disponible detalle interno |
| Parametros totales | 2.405.327.360 (≈2,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | EXAONE (license:other; acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo parte de LGAI-EXAONE/EXAONE-Deep-2.4B, un transformer de aproximadamente 2,4B parámetros. El repositorio no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención) ni la longitud de contexto nativa, más allá de heredar las del modelo base. El repositorio requiere custom_code, lo que implica que la carga del modelo depende de código personalizado incluido en el propio repo.

El entrenamiento del ajuste se realizó con aprendizaje por refuerzo, según las etiquetas reinforcement-learning, cispo y verl. CISPO es una variante de optimización de política (policy optimization) y verl es un framework de RL para modelos de lenguaje. El dataset empleado es OctoReasoner/FinalMix3. No se dispone de información sobre número de tokens, composición del dataset, ni si hubo fases adicionales de SFT o DPO.

## Capacidades
- Generación de texto conversacional (etiqueta conversational).
- Generación de código y razonamiento sobre código (etiquetas code, code-generation, code-reasoning).
- Razonamiento potenciado por RL, orientado a tareas de código.
- No se dispone de información sobre soporte de tool calling, function calling ni agentes multi-paso.
- No se dispone de información sobre capacidades multilingües.
- No se dispone de información sobre capacidades de visión o audio.

## Casos de uso
- Asistencia a la programación en editores: el modelo puede recibir fragmentos de código y devolver explicaciones o correcciones, aprovechando su especialización en razonamiento de código.
- Generación de funciones y tests unitarios en pipelines de desarrollo: puede producir borradores de código y pruebas a partir de descripciones, integrándose en flujos locales por su tamaño reducido (2,4B).
- Explicación de código heredado: analizar funciones y resumir su lógica para documentación técnica.
- Revisión de código automatizada en entornos con recursos limitados: al ser un modelo de 2,4B, puede ejecutarse en GPU de consumo, lo que facilita revisiones en local o en CI con hardware modesto.
- Prototipado de agentes de código: base para experimentos de razonamiento multi-paso sobre código en investigación, dado el entrenamiento con RL (CISPO/verl).
- Educación y tutores de programación: generar explicaciones paso a paso de algoritmos y ejercicios en entornos interactivos.
- Experimentación en investigación de RL: reutilizar la receta CISPO/verl sobre un modelo base pequeño para estudiar efectos del refuerzo en razonamiento de código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 4,8 GB en safetensors (pesos en precisión original, probablemente bf16/fp16 para 2,4B parámetros). En bf16 serían necesarios aproximadamente 5-6 GB de VRAM; en cuantización de 8 bits, ~3 GB; en 4 bits, ~2 GB (estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas).
- GPU recomendadas: al no haber datos de despliegue publicados, cualquier GPU con ≥8 GB de VRAM es candidata razonable; A100/H100 no son necesarias por tamaño, aunque pueden usarse.
- GPU de consumo: sí, cabe en GPU de consumo con ≥8 GB (por ejemplo, RTX 3070/4060 Ti/4070 o superiores) en bf16, y en GPUs de 4-6 GB con cuantización de 4 bits.
- Opciones de despliegue: transformers (con custom_code y acceso gated). No hay información sobre soporte en vLLM, llama.cpp, Ollama o TGI; al requerir custom_code, la compatibilidad con motores de inferencia alternativos no está garantizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EXAONE-Deep-2.4B-Cascade-RL (este) | 2,4B | no disponible | no disponible | EXAONE (gated) | HF, acceso restringido |
| LGAI-EXAONE/EXAONE-Deep-2.4B (base) | 2,4B | no disponible en la info | no disponible | EXAONE | HF (modelo base) |
| Otros modelos de 2-3B para código | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no está disponible con los datos proporcionados; el único punto de comparación directo es el modelo base LGAI-EXAONE/EXAONE-Deep-2.4B, del que este es un ajuste RL.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un fine-tune de la comunidad sin documentación, no hay análisis de sesgos.
- Riesgo de alucinación: no cuantificado; los modelos de 2,4B ajustados con RL pueden generar código plausible pero incorrecto, por lo que requiere verificación.
- Limitaciones de contexto o idioma: no disponibles; se desconoce la ventana de contexto y los idiomas soportados.
- Restricciones de licencia: licencia EXAONE (license:other), no permisiva; es necesario revisar los términos de la licencia EXAONE antes de cualquier uso comercial. El acceso al repo es restringido (gated) y requiere aceptar condiciones.
- Caveats para producción: el repo requiere custom_code, lo que complica el despliegue con motores estándar; no hay benchmarks publicados, por lo que no se puede validar su rendimiento frente al modelo base; el número de descargas y likes es 0, lo que indica ausencia de validación por la comunidad.
- El modelo es un fine-tune no oficial de LG AI Research; no cuenta con el respaldo del desarrollador original del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-2.4B-Cascade-RL
- Modelo base en Hugging Face: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-2.4B
- Dataset de entrenamiento: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Framework verl: no disponible en la búsqueda; referencia habitual https://github.com/volcengine/verl (no verificado en la información proporcionada)
- Resultado de búsqueda web no relacionado (perfil de Zhihu "Deep Van"): https://www.zhihu.com/people/yang-lei-96-72
