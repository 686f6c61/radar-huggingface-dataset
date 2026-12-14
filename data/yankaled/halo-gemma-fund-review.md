# yankaled/halo-gemma-fund-review

## Resumen

Halo-gemma-fund-review es un adaptador PEFT (LoRA) entrenado por el usuario yankaled sobre el modelo base google/gemma-4-E4B-it, en el marco de la competición White Circle Halo (equipo ft-gemma, experimento B, liderado por @mlemes). El adaptador especializa al modelo para una tarea muy concreta: investigar una solicitud en portugués, consultar un expediente de fondo de inversión y la normativa de la CVM (Comissao de Valores Mobiliarios de Brasil), abrir pasajes relevantes y decidir si procede continuar, intervenir o solicitar información adicional. Es, por tanto, un agente de revisión documental y regulatoria, no un modelo de propósito general.

Tecnicamente es un adaptador LoRA sobre Gemma 4 E4B IT, entrenado en dos fases: un SFT supervisado con 522 demostraciones durante tres épocas y, después, dos ejecuciones de GRPO offline sobre 44 grupos de resultados mixtos con uso válido de herramientas. La innovación principal es la incorporación de una recompensa local (que puntúa la decisión y dos pasajes de referencia) más una bonificación de hasta 0,25 por adherencia a políticas a lo largo de la conversación, lo que el autor denomina "White Circle". El resultado es un adaptador de investigación, no un producto listo para producción.

Su relevancia es doble: por un lado, demuestra un flujo completo de SFT + RL con recompensa compuesta sobre un modelo Gemma pequeño (variante E4B) en un dominio regulado y en portugués; por otro, publica de forma transparente los resultados y sus intervalos de confianza, incluyendo la advertencia de que la mejora de White Circle sobre el RL local no es estadísticamente significativa. El repo pesa 0,3 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Gemma 4 E4B IT; el modelo base es de tipo mixture-of-experts con 4B de parámetros activos (E4B), aunque la model card no detalla la arquitectura interna |
| Parametros totales | No disponible para el adaptador; el modelo base es Gemma 4 E4B (4B activos) |
| Parametros activos | 4B (modelo base, variante E4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependerá del despliegue del modelo base) |
| Idiomas soportados | Portugués (pt), según la model card; el modelo base Gemma 4 es multilingüe |
| Licencia | Apache 2.0 (pesos y adaptadores); el material de terceros conserva sus términos originales |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); SHA256.json lista los seis ficheros del repo |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-E4B-it en la revisión `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c`. El entrenamiento se estructura en tres piezas: un adaptador SFT supervisado incluido en `initial/`, el adaptador seleccionado de la competición denominado `hybrid2` en el nivel superior, y un control de RL emparejado en `control/`. El SFT consistió en tres épocas de LoRA sobre 522 demostraciones generadas con Halo. Para el RL se muestrearon cuatro investigaciones por cada una de 60 solicitudes distintas, y ambas ejecuciones de GRPO offline usaron los mismos 44 grupos con resultados mixtos y uso válido de herramientas.

La recompensa combina una señal local que puntúa la decisión final y dos pasajes de referencia, más una bonificación de hasta 0,25 por adherencia a políticas a lo largo de toda la conversación (componente White Circle). El agente utiliza herramientas de búsqueda y lectura definidas en el repositorio de la submission (rama `ft-gemma-fund-review/gemma_review`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo DPO u otras fases de alineamiento adicionales.

## Capacidades

- Investigación documental multi-turno en portugués: interpreta una solicitud, planifica búsquedas y abre pasajes de un expediente de fondo y de la normativa CVM.
- Uso de herramientas (tool calling): invoca herramientas de búsqueda y lectura incluidas en la submission Halo.
- Toma de decisiones estructurada: clasifica el caso en continuar, intervenir o solicitar información faltante.
- Razonamiento multi-paso orientado a agentes: encadena búsqueda, lectura y decisión dentro de una misma investigación.
- Adherencia a políticas: el entrenamiento con recompensa White Circle penaliza desviaciones del procedimiento esperado a lo largo de la conversación.
- Capacidades heredadas del modelo base Gemma 4 E4B IT (generación de texto, comprensión multilingüe), aunque el adaptador está especializado en la tarea descrita y en portugués.

## Casos de uso

- Revisión preliminar de expedientes de fondos: el agente recibe una solicitud en portugués, localiza el expediente y los artículos normativos aplicables, y emite una recomendación de continuar, intervenir o pedir documentación. Adecuado por su entrenamiento específico en esta secuencia.
- Triaje regulatorio asistido: en un equipo de compliance, se usa como primera pasada para clasificar consultas y derivar solo los casos que requieren intervención humana, reduciendo carga de revisión manual.
- Detección de información faltante: el modelo está entrenado para decidir cuándo solicitar datos adicionales en lugar de aprobar, lo que encaja en flujos de admisión de solicitudes incompletas.
- Extracción y citación de pasajes normativos: al puntuar dos pasajes de referencia en la recompensa, tiende a localizar y citar fragmentos concretos de la normativa CVM, útil para borradores de informes internos.
- Evaluación de agentes con herramientas: sirve como banco de pruebas para comparar SFT frente a RL con recompensa compuesta en tareas de investigación documental, gracias a los adaptadores `initial/`, `control/` y `hybrid2/`.
- Prototipado de asistentes legales-financieros en portugués: como adaptador ligero (0,3 GB) sobre un modelo de 4B activos, permite experimentar en entornos con recursos limitados antes de escalar a modelos mayores.
- Formación e investigación: reproduce un pipeline completo de SFT + GRPO con recompensa híbrida sobre Gemma, útil para docencia o para validar metodologías de RL aplicado a agentes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 solicitudes de desarrollo sintéticas, con tres semillas de decodificación:

| Condición | Accuracy | Macro F1 |
|---|---:|---:|
| Gemma base | 22,00% | 16,93% |
| Supervisado (SFT) | 43,00% | 40,81% |
| RL con recompensa local | 43,33% | 41,89% |
| RL con White Circle | 47,00% | 45,72% |

El intervalo pareado del 95% para la ganancia de White Circle sobre el RL local abarca de −2,67 a +10,00 puntos porcentuales, por lo que la mejora no es concluyente. El SFT registró menos aprobaciones erróneas y mayor accuracy en decodificación greedy. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,3 GB; el modelo base Gemma 4 E4B IT debe cargarse aparte y no se detalla su huella de memoria en la información disponible.
- Al tratarse de una variante de 4B parámetros activos, es plausible su ejecución en GPU de consumo, pero no se confirman requisitos concretos de VRAM en la documentación proporcionada.
- GPU recomendadas: no disponible de forma explícita; por tamaño del modelo base, tarjetas con 16-24 GB de VRAM (RTX 4090, A10, L4) serían el rango habitual, y A100/H100 para lotes mayores, aunque esto no está verificado en la model card.
- Opciones de despliegue: PEFT sobre transformers; el autor indica ejecutar `python gemma_review/run.py evaluate --model hybrid2` desde la rama de la submission. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-gemma-fund-review (hybrid2) | LoRA sobre Gemma 4 E4B (4B activos) | No disponible | 47,00% accuracy / 45,72% F1 en el set de desarrollo del autor | Apache 2.0 | Hugging Face (repo de 0,3 GB) |
| Gemma 4 E4B IT (base) | 4B activos | No disponible | 22,00% accuracy / 16,93% F1 en la misma evaluación | Términos de Google (no confirmados en la información) | Hugging Face |
| Adaptador SFT (`initial/`) | LoRA sobre Gemma 4 E4B | No disponible | 43,00% accuracy / 40,81% F1 | Apache 2.0 | Incluido en el mismo repo |
| Adaptador RL local (`control/`) | LoRA sobre Gemma 4 E4B | No disponible | 43,33% accuracy / 41,89% F1 | Apache 2.0 | Incluido en el mismo repo |

No se dispone de comparaciones con otros modelos de la misma categoría (por ejemplo, adaptadores de revisión documental regulatoria) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el adaptador es de investigación y no es adecuado para decisiones financieras autónomas ni para aprobación regulatoria.
- Los datos de evaluación son 100 solicitudes sintéticas revisadas por el modelo, no casos reales, lo que limita la validez externa de los resultados.
- La mejora de White Circle sobre el RL local no es estadísticamente significativa (intervalo de −2,67 a +10,00 puntos).
- El SFT mostró menos aprobaciones erróneas que las variantes de RL, lo que sugiere un posible compromiso entre cobertura y prudencia en las decisiones.
- Especialización estrecha: el adaptador está entrenado para una única tarea y un único idioma (portugués); su uso fuera de ese dominio no está validado.
- Riesgo de alucinación en la citación de pasajes normativos no verificado en la documentación; requiere validación humana de las referencias.
- No se detallan sesgos conocidos, comportamiento fuera de distribución ni limitaciones de longitud de contexto.
- Aunque la licencia declarada es Apache 2.0, el material de terceros (normativa CVM, expedientes) conserva sus términos originales, lo que puede condicionar la redistribución de datos derivados.
- Dependencia de la revisión concreta del modelo base (`4ecc2ba...`); usar otra revisión puede alterar el comportamiento del adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yankaled/halo-gemma-fund-review
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/yankaled/halo-gemma-fund-review
- Writeup (Space): https://huggingface.co/spaces/yankaled/halo-gemma-fund-review
- Repositorio de la submission (rama ft-gemma-fund-review): https://github.com/mlemes/halo/tree/ft-gemma-fund-review/gemma_review
