# zhtstar/MedAD-R1

## Resumen
MedAD-R1 es un modelo multimodal compacto desarrollado por Haitao Zhang y colaboradores (repositorio `zhtstar`) para deteccion de anomalias medicas interpretable mediante preguntas y respuestas sobre imagenes (VQA). El modelo parte de la base Qwen3.5-0.8B (852.985.920 parametros totales) y se especializa en generar razonamiento estructurado que permanezca anclado en la imagen y sea consistente con la respuesta final.

Su relevancia reside en la combinacion de entrenamiento supervisado (Cognitive Injection) con un algoritmo de optimizacion de politica por grupo reforzada por consistencia (Con-GRPO), aplicado sobre el dataset MedAD-38K, que contiene 38.422 imagenes medicas y 130.146 instancias de VQA. El modelo fue aceptado en AAAI 2027 y se distribuye con pesos publicos sin solicitud de acceso, lo que lo hace util como referencia reproducible en investigacion sobre razonamiento visual en dominio medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-0.8B (no se detalla la variante concreta en la informacion disponible) |
| Parametros totales | 852.985.920 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen3.5-0.8B, un modelo multimodal de aproximadamente 853 millones de parametros, y se ajusta especificamente para deteccion de anomalias medicas interpretable. La arquitectura exacta (componente visual, proyector, configuracion de atencion) no se detalla en la informacion proporcionada.

El entrenamiento se realiza en dos fases sobre el dataset MedAD-38K (38.422 imagenes medicas, 130.146 instancias VQA): primero una inyeccion cognitiva supervisada (SFT) y despues Consistency Group Relative Policy Optimization (Con-GRPO), una variante de GRPO que penaliza la inconsistencia entre el razonamiento generado y la respuesta final. La innovacion principal es precisamente este refuerzo de consistencia, que segun la model card eleva la exactitud en MedAD-38K de 90,89 (solo SFT) a 95,12 y la consistencia razonamiento-respuesta de 94,35 a 97,26.

## Capacidades
- Respuesta a preguntas visuales sobre imagenes medicas (pipeline `visual-question-answering`).
- Deteccion de anomalias medicas con razonamiento estructurado e interpretable.
- Generacion de cadenas de razonamiento ancladas en la imagen y consistentes con la respuesta final (etiquetas think).
- Capacidad multimodal: procesamiento conjunto de imagen y texto.
- Entrenamiento especifico para reducir la brecha entre justificacion y diagnostico final.
- Soporte multilingue limitado al ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente multi-paso en la informacion disponible.

## Casos de uso
- Investigacion en razonamiento visual medico: el modelo sirve como checkpoint reproducible para estudiar como el refuerzo de consistencia (Con-GRPO) mejora la fidelidad del razonamiento frente a SFT puro, con metricas directas de consistencia razonamiento-respuesta.
- Evaluacion de tecnicas de RL para modelos pequenos: al partir de Qwen3.5-0.8B, permite comparar el impacto de Con-GRPO en un modelo de menos de 1.000 millones de parametros sin requerir hardware de gran escala.
- Prototipado de sistemas de triaje asistido en investigacion: el modelo puede responder preguntas sobre imagenes medicas y aportar una justificacion textual que un investigador puede auditar, util en estudios de interpretabilidad.
- Generacion de datos sinteticos de razonamiento: las cadenas de razonamiento consistentes producidas por el modelo pueden emplearse para aumentar datasets de VQA medica en investigacion.
- Benchmarking de modelos medicos multimodales: sus cifras reportadas (95,12 de exactitud en MedAD-38K, 90,09 en evaluacion externa) permiten usarlo como referencia en comparativas academicas.
- Docencia y formacion en IA medica: el modelo ilustra de forma compacta el flujo completo de SFT mas RL con verificacion de consistencia sobre un dataset publico (MedAD-38K).
- Analisis de sensibilidad a la consistencia: permite estudiar casos donde el razonamiento y la respuesta divergen, un fenomeno relevante para la seguridad de sistemas medicos.

## Benchmarks y rendimiento

| Modelo / entrenamiento | Exactitud MedAD-38K | Consistencia razonamiento-respuesta | Exactitud externa |
|---|---:|---:|---:|
| Qwen3.5-0.8B, zero-shot | 76,43 | 92,12 | 68,12 |
| Qwen3.5-0.8B, solo SFT | 90,89 | 94,35 | 88,36 |
| MedAD-R1, SFT + Con-GRPO | 95,12 | 97,26 | 90,09 |

Los datos proceden de la model card del autor; el protocolo completo de evaluacion y la comparativa con baselines adicionales se remiten al paper (arXiv:2602.01081). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 852.985.920 parametros, en precision completa (fp32) serian aproximadamente 3,4 GB de pesos, y en fp16/bf16 alrededor de 1,7 GB, a lo que habria que sumar el coste del componente visual y del cache de atencion.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, el modelo es compatible con GPU de consumo (por ejemplo, RTX 3090, RTX 4090) y con GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, por el tamano de pesos (repo de 1,7 GB en safetensors).
- Opciones de despliegue: no se documentan en la model card; al ser un modelo multimodal basado en Qwen3.5, cabria esperar soporte en frameworks compatibles con transformers, pero no se confirma en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedAD-R1 | 852.985.920 | no disponible | 95,12 exactitud MedAD-38K; 90,09 externa | other | Pesos publicos en Hugging Face y ModelScope |
| Qwen3.5-0.8B (zero-shot) | ~0,8B | no disponible | 76,43 exactitud MedAD-38K; 68,12 externa | no disponible | Base del modelo |
| Qwen3.5-0.8B (solo SFT) | ~0,8B | no disponible | 90,89 exactitud MedAD-38K; 88,36 externa | no disponible | Variante de entrenamiento |

No se dispone en la informacion proporcionada de otros modelos comparables de deteccion de anomalias medicas multimodales con cifras verificables.

## Limitaciones y advertencias
- Checkpoint de investigacion: la propia model card indica que no ha sido validado para diagnostico clinico ni atencion a pacientes; no debe usarse en produccion clinica.
- Licencia "other": no se especifican los terminos exactos; es necesario consultar el archivo de licencia del repositorio antes de cualquier uso comercial.
- Idioma: solo ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- Contexto: la longitud de contexto no esta documentada, lo que limita planificar conversaciones multi-turno largas.
- Riesgo de alucinacion: como modelo generativo multimodal, puede producir justificaciones plausibles pero incorrectas; el entrenamiento en consistencia reduce, pero no elimina, este riesgo.
- Sesgos: el dataset MedAD-38K determina la distribucion de patologias, modalidades y poblaciones; no se documenta analisis de sesgos.
- Capacidades de agente: no se documenta soporte de tool calling ni razonamiento multi-paso fuera del dominio VQA medico.
- Despliegue: al no documentarse cuantizaciones ni integracion con vLLM, llama.cpp u Ollama, el soporte en produccion debe validarse por el usuario.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zhtstar/MedAD-R1
- Dataset MedAD-38K en Hugging Face: https://huggingface.co/datasets/zhtstar/MedAD-38K
- Dataset MedAD-38K en ModelScope: https://modelscope.cn/datasets/zhtstar/MedAD-38K
- Modelo en ModelScope: https://modelscope.cn/models/zhtstar/MedAD-R1
- Paper (arXiv): https://arxiv.org/abs/2602.01081
- Codigo en GitHub: https://github.com/zhtstar/MedAD-R1
