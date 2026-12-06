# TwoBitsOneDemo/oft-libero-1280

## Resumen

oft-libero-1280 es un checkpoint de un modelo vision-language-action (VLA) para robótica, derivado de OpenVLA-OFT (7B) y cuantizado a 2 bits en pesos y 4 bits en activaciones de entrada en 224 proyecciones del bloque de lenguaje. Lo desarrolla el usuario TwoBitsOneDemo y se publica como un bundle empaquetado que incluye los 32 bloques del modelo de lenguaje, los tensores compartidos, la cabeza de acción y los ficheros de procesador y tokenizador. El modelo base es `moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10`, un fine-tuning de OpenVLA sobre las tareas LIBERO.

El problema que aborda es el coste de despliegue de un VLA de 7B en hardware de robótica: la cuantización agresiva (W2A4) reduce el peso del repositorio a 4,5 GB, lo que permite ejecutar el modelo en GPUs de menor capacidad que las necesarias para el checkpoint original en precisión completa. La evaluación se realiza exclusivamente en simulación sobre las cuatro suites de LIBERO (Spatial, Object, Goal y Long), con un total de 518/600 episodios exitosos (86,33 %).

Es relevante ahora porque combina dos líneas activas de investigación: los modelos VLA de código abierto para control robótico y las técnicas de cuantización extrema de pesos (2 bits) aplicadas a transformers multimodales, un régimen poco explorado fuera de modelos puramente de lenguaje. El checkpoint se publica con artefactos de integridad (SHA256SUMS y manifest) y un runtime propio para preparación e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action basada en OpenVLA-OFT (transformer multimodal con cabeza de accion) |
| Parametros totales | 7B (heredados del modelo base OpenVLA-7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos a 2 bits (W2), activaciones de entrada a 4 bits (A4) en 224 proyecciones del bloque de lenguaje |
| Idiomas soportados | en |
| Licencia | llama-2-community (license: other) |
| Formato de pesos | safetensors (bundle empaquetado con procesador y tokenizador) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OpenVLA-OFT: un transformer multimodal que combina un codificador visual con un backbone de lenguaje de 7B y una cabeza de acción que emite comandos motores de dimensión continua. El checkpoint cuantizado conserva los 32 bloques del modelo de lenguaje, los tensores compartidos y la cabeza de acción, y aplica cuantización W2A4 sobre 224 proyecciones del bloque de lenguaje, manteniendo el resto de componentes en su formato original.

El proceso de entrenamiento se organiza en tres etapas con 1280, 320 y 320 observaciones respectivamente, según la model card. No se especifican en la información disponible el número total de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable es la cuantización a 2 bits de pesos en un VLA multimodal, un régimen que habitualmente degrada gravemente el rendimiento y que aquí se valida empíricamente sobre las suites LIBERO.

## Capacidades

- Control robótico visomotor: genera acciones a partir de observaciones visuales y consignas en lenguaje, orientado a manipulación de objetos.
- Ejecución de tareas de manipulación en los dominios LIBERO: Spatial, Object, Goal y Long.
- Procesamiento de instrucciones en inglés (único idioma declarado).
- Inferencia por lotes mediante un runtime propio con formato de observación definido (`observation.json`) y salida de acciones (`actions.json`).
- Integración con el ecosistema OpenVLA-OFT a través del repositorio `third_party/openvla-oft`.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, visión general, audio ni modo de razonamiento explícito.

## Casos de uso

- Evaluación comparativa de cuantización en robótica: usar el checkpoint W2A4 frente al modelo base en precisión completa sobre las suites LIBERO para medir la pérdida de tasa de éxito (86,33 % global reportado) y decidir si la compresión es aceptable en producción.
- Despliegue en robots con GPUs de gama media: el bundle de 4,5 GB permite cargar el modelo en hardware con menos memoria que el checkpoint de 7B original, habilitando experimentos de manipulación en laboratorios con recursos limitados.
- Reproducción de experimentos académicos: los artefactos de integridad (SHA256SUMS, manifest) y la configuración de entrenamiento publicada permiten replicar la evaluación en simulación de forma verificable.
- Investigación en compresión de modelos multimodales: sirve como caso de estudio de cuantización W2A4 aplicada a proyecciones de un backbone de lenguaje dentro de un VLA, un régimen con pocos puntos de referencia públicos.
- Prototipado de pipelines de inferencia robótica: el flujo `prepare_model.py` → `infer.py` con ficheros JSON de entrada y salida facilita integrar el modelo en sistemas de control existentes sin reescribir la capa de inferencia.
- Docencia y formación en VLA: al ser un checkpoint pequeño y con instrucciones de ejecución claras, es adecuado para cursos prácticos sobre modelos visión-lenguaje-acción en simulación.

## Benchmarks y rendimiento

Evaluación en simulación LIBERO reportada por el autor:

| Suite | Episodios exitosos |
|---|---|
| Spatial | 134/150 |
| Object | 143/150 |
| Goal | 107/150 |
| Long | 134/150 |
| **Global** | **518/600 (86,33 %)** |

No se han publicado en la información disponible resultados comparativos frente al modelo base en precisión completa ni frente a otras variantes cuantizadas, ni métricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 4,5 GB, por lo que la carga en memoria del bundle cuantizado es sustancialmente menor que la de un 7B en fp16 (unos 14 GB solo en pesos).
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del bundle, es plausible su ejecución en GPUs consumer con 8-12 GB de VRAM, pero no hay confirmación del autor.
- Cabe en GPU consumer: probable según el tamaño del bundle, sin datos oficiales de consumo en tiempo de ejecución.
- Opciones de despliegue: runtime propio de TwoBitsOneDemo (`prepare_model.py` e `infer.py`) sobre `third_party/openvla-oft`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oft-libero-1280 (este) | 7B (W2A4) | no disponible | 518/600 (86,33 %) | llama-2-community | Hugging Face, 4,5 GB |
| moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10 (base) | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| OpenVLA-7B (original) | 7B | no disponible | no disponible en esta ficha | no disponible | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Evaluación únicamente en simulación (LIBERO); no hay validación en robot real ni en entornos fuera de las cuatro suites evaluadas.
- La cuantización W2A4 puede introducir degradación no medida frente al modelo base en precisión completa; no se publica la comparación directa.
- El modelo solo declara soporte de inglés, lo que limita su uso con instrucciones en castellano u otros idiomas.
- Riesgo de alucinación y de acciones erróneas inherente a los VLA; en robótica, un fallo de acción puede tener consecuencias físicas, por lo que requiere supervisión y límites de seguridad en el controlador.
- Licencia Llama 2 Community: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de cualquier despliegue productivo.
- La fecha de creación del repositorio (2026-12-06) y el identificador arXiv (2611.41603) deben verificarse antes de citar el trabajo.
- No se documentan sesgos específicos ni composición del dataset de entrenamiento, lo que impide evaluar sesgos de dominio.
- El checkpoint depende de un runtime propio y de un repositorio de terceros (`third_party/openvla-oft`); la reproducibilidad está ligada a la disponibilidad de esos artefactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280
- Paper: https://arxiv.org/abs/2611.41603
- Código e instalación: https://github.com/Qiuxu00/TwoBitsOneDemo
- Guía de inferencia y benchmark: https://github.com/Qiuxu00/TwoBitsOneDemo/blob/main/docs/evaluation.md
- Detalles del checkpoint: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/MODEL_CARD.md
- Licencia Llama 2 Community: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/licenses/LLAMA2_COMMUNITY_LICENSE.txt
- Aviso de atribución: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/licenses/LLAMA2_NOTICE.txt
- Avisos de terceros: https://huggingface.co/TwoBitsOneDemo/oft-libero-1280/blob/main/licenses/THIRD_PARTY_NOTICES.md
- Modelo base: https://huggingface.co/moojink/openvla-7b-oft-finetuned-libero-spatial-object-goal-10
