# TwoBitsOneDemo/oft-libero-320

## Resumen

oft-libero-320 es un modelo vision-language-action (VLA) para control robótico derivado de OpenVLA-OFT, publicado por TwoBitsOneDemo. Se trata de una versión cuantizada del checkpoint `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, que aplica cuantización de pesos a 2 bits y de activaciones de entrada a 4 bits (esquema w2a4) en 224 proyecciones del bloque de lenguaje. El modelo conserva los 32 bloques del transformer de lenguaje, las tensores compartidos, la cabeza de acción y los ficheros de procesador y tokenizador.

El modelo resuelve el problema de desplegar un VLA de 7 mil millones de parámetros en entornos con memoria limitada, manteniendo el rendimiento en tareas de manipulación robótica del benchmark LIBERO. Los tres estadios de entrenamiento utilizaron 320 observaciones cada uno, lo que indica un ajuste fino ligero sobre el modelo base ya entrenado en LIBERO.

Es relevante para investigadores en robótica que necesitan ejecutar políticas VLA en hardware modesto o en bucles de control de baja latencia, ya que la cuantización agresiva reduce el tamaño del checkpoint a 4,5 GB en el repositorio. La licencia hereda los términos de Llama 2 Community License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en transformer (OpenVLA-OFT), con cuantizacion w2a4 en 224 proyecciones del bloque de lenguaje |
| Parametros totales | No disponible (derivado de un modelo base de 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos a 2 bits, activaciones de entrada a 4 bits (w2a4); checkpoint empaquetado |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 2 Community License (other) |
| Formato de pesos | safetensors (repo de 4,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de OpenVLA-OFT, una variante de OpenVLA que combina un codificador visual con un transformer de lenguaje de 7B y una cabeza de acción para generar comandos motores de 7 dimensiones. La contribución de este checkpoint es la cuantizacion post-entrenamiento: los pesos de 224 proyecciones del bloque de lenguaje se comprimen a 2 bits y las activaciones de entrada a 4 bits, mientras que el resto de componentes (32 bloques de lenguaje, tensores compartidos, cabeza de acción) se mantienen en el bundle empaquetado.

El ajuste fino se realizó en tres estadios con 320 observaciones cada uno sobre el checkpoint base `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`. No se especifican en la información disponible el número total de tokens, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica principal es la cuantización w2a4 selectiva, que reduce el peso del modelo sin cuantizar la cabeza de acción ni los tensores compartidos.

## Capacidades

- Generación de acciones robóticas de 7 dimensiones a partir de observaciones visuales y comandos en lenguaje natural.
- Control de manipulación en entornos simulados LIBERO (suites Spatial, Object, Goal y Long).
- Procesamiento de instrucciones en inglés para tareas de objetivo espacial y de objeto.
- Integración con el runtime TwoBitsOneDemo mediante scripts de preparación e inferencia.
- No se documentan capacidades de tool calling, agentes multi-paso, matemáticas, código ni visión general fuera del dominio robótico.
- Capacidad multilingüe limitada al inglés.
- No se menciona modo thinking ni otras capacidades especiales.

## Casos de uso

- Evaluación de políticas VLA en simulación: el modelo permite reproducir los resultados de LIBERO con el runtime oficial, útil para comparar variantes cuantizadas frente al checkpoint base en las cuatro suites.
- Despliegue en hardware con VRAM limitada: al reducir el checkpoint a 4,5 GB, se puede cargar en GPUs de consumo para experimentación en laboratorio sin necesidad de A100.
- Investigación en cuantización de modelos robóticos: sirve como caso de estudio de cuantización w2a4 selectiva sobre un VLA de 7B, comparando la degradación por suite (Spatial 125/150 frente a Goal 83/150).
- Prototipado de pipelines de control: el script `infer.py` acepta un fichero `observation.json` y produce `actions.json`, lo que facilita integrarlo en bucles de simulación propios.
- Reproducibilidad de experimentos: los ficheros `SHA256SUMS` y `artifact_manifest.json` permiten verificar la integridad de la descarga en entornos de investigación.
- Formación y docencia: el modelo y su guía de evaluación permiten ilustrar el flujo completo de un VLA cuantizado, desde la descarga hasta la generación de acciones.
- Benchmarking de robustez: la diferencia entre suites (Long 120/150 frente a Goal 83/150) es útil para estudiar cómo afecta la cuantización a tareas de horizonte largo.

## Benchmarks y rendimiento

Resultados de evaluación en LIBERO publicados en la model card (episodios exitosos sobre 150 por suite):

| Suite | Episodios exitosos |
|---|---|
| Spatial | 125/150 |
| Object | 120/150 |
| Goal | 83/150 |
| Long | 120/150 |
| Total | 448/600 (74,67%) |

No se proporcionan resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con el modelo base sin cuantizar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,5 GB, por lo que el checkpoint cuantizado cabe en GPUs de consumo de 8-12 GB, aunque la VRAM real depende del runtime y de los tensores no cuantizados.
- GPU recomendadas: no especificadas; por tamaño, una RTX 4090 o RTX 3090 deberían ser suficientes para inferencia, y A100/H100 para evaluación a mayor escala.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del bundle, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime propio TwoBitsOneDemo (`scripts/prepare_model.py` e `scripts/infer.py`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-320 (este) | Derivado de 7B, w2a4 | No disponible | 448/600 (74,67%) | Llama 2 Community | Hugging Face, 15 descargas |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (modelo base) |
| OpenVLA-7B | 7B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación numérica queda limitada al resultado propio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un modelo entrenado en simulación LIBERO, puede no generalizar a entornos reales.
- Riesgo de alucinación: en un VLA se traduce en acciones incorrectas o no válidas; la suite Goal muestra un rendimiento notablemente inferior (83/150).
- Limitación de idioma: solo inglés.
- Limitación de contexto: no se especifica la longitud de contexto, lo que dificulta planificar tareas de horizonte largo.
- Restricciones de licencia: hereda la Llama 2 Community License, con obligaciones de atribución y restricciones de uso comercial que deben revisarse antes de producción.
- El entrenamiento con solo 320 observaciones por estadio sugiere un ajuste fino limitado; el rendimiento puede degradarse fuera de las distribuciones de LIBERO.
- La cuantización w2a4 puede introducir errores numéricos no caracterizados en la model card.
- El modelo depende de un runtime propio (TwoBitsOneDemo) y de un repositorio de terceros (`third_party/openvla-oft`), lo que añade complejidad de despliegue.
- No se documentan latencias ni throughput, datos críticos para bucles de control en tiempo real.

## Enlaces

- Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-320
- Paper: https://arxiv.org/abs/2611.41603
- GitHub del proyecto: https://github.com/Qiuxu00/TwoBitsOneDemo
- Guía de evaluación: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-320/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
