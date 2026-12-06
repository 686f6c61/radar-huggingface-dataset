# wonjin-shin/nota-pi05-libero-vtp-drift-opt-openvino

## Resumen

nota-pi05-libero-vtp-drift-opt-openvino es una exportación optimizada del modelo vision-language-action (VLA) pi0.5 de Physical Intelligence, adaptada al benchmark LIBERO y convertida a formato OpenVINO para su ejecución en hardware Intel (iGPU y NPU de la plataforma Panther Lake). El autor, wonjin-shin, parte de un fine-tuning previo de geonmin-kim sobre el checkpoint lerobot/pi05_libero_finetuned_v044 y aplica técnicas de cuantización, poda de tokens y generación en pocos pasos para reducir el coste computacional en inferencia robótica.

El modelo resuelve el problema de desplegar políticas VLA en dispositivos de borde con recursos limitados, manteniendo la capacidad de mapear observaciones visuales y lenguaje natural a acciones motoras. Es relevante porque demuestra que un VLA de tamaño considerable puede ejecutarse en iGPU/NPU integradas en lugar de depender exclusivamente de GPUs dedicadas, lo que abre la puerta a robótica de bajo coste y baja latencia en el propio robot.

La ficha se basa únicamente en los metadatos disponibles del repositorio; no se han publicado detalles de arquitectura interna, composición del dataset ni resultados de benchmarks en la información proporcionada, por lo que muchos campos figuran como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) derivada de pi0.5; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantizacion para OpenVINO (INT8/INT4 segun pipeline); niveles exactos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | OpenVINO IR (exportado desde safetensors de LeRobot); tamano del repo 5.7 GB |

## Arquitectura y entrenamiento

El modelo deriva de pi0.5, un VLA de Physical Intelligence que combina un codificador visual, un modelo de lenguaje y un cabezal de acciones para producir comandos motores a partir de observaciones e instrucciones en lenguaje natural. La variante aquí publicada ha sido fine-tuneada sobre el benchmark LIBERO (tareas de manipulación robótica) y posteriormente optimizada con poda de tokens (token pruning) y generación en pocos pasos (few-step generation), técnicas que reducen el número de tokens procesados y las iteraciones de decodificación para acelerar la inferencia.

La conversión a OpenVINO permite ejecutar el grafo en iGPU y NPU de Intel, en particular la plataforma Panther Lake. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. El checkpoint base es geonmin-kim/nota-pi05-libero-vtp-drift-openvino, a su vez derivado de un fine-tuning sobre lerobot/pi05_libero_finetuned_v044.

## Capacidades

- Control robótico viso-motor: genera acciones a partir de imágenes e instrucciones de lenguaje natural en tareas de manipulación tipo LIBERO.
- Razonamiento viso-lingüístico: interpreta escenas y consignas para decidir la siguiente acción.
- Generación en pocos pasos: la optimización few-step reduce el número de iteraciones de decodificación por paso de control.
- Poda de tokens: descarta tokens redundantes para acelerar la inferencia en hardware Intel.
- Ejecución en iGPU y NPU: soporte nativo vía OpenVINO, incluyendo la NPU de Panther Lake.
- Integración con LeRobot: compatible con el ecosistema de entrenamiento y despliegue de políticas de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no disponible (el modelo emite acciones motoras, no llamadas a herramientas).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Manipulación robótica en el borde: desplegar la política en un robot con iGPU/NPU Intel para ejecutar tareas de pick-and-place sin GPU dedicada, aprovechando la exportación OpenVINO y la baja latencia de la NPU.
- Investigación en VLA sobre LIBERO: usar el checkpoint como referencia para reproducir experimentos del benchmark LIBERO y comparar variantes de cuantización y poda de tokens.
- Evaluación de cuantización en robótica: medir el impacto de la cuantización OpenVINO en la tasa de éxito de tareas de manipulación frente al modelo en precisión completa.
- Prototipado de bajo coste: montar un banco de pruebas con Panther Lake para validar políticas VLA antes de escalar a hardware más potente.
- Educación y demos: mostrar en un portátil con iGPU cómo un VLA ejecuta instrucciones en lenguaje natural sobre un entorno simulado.
- Benchmarking de few-step generation: comparar la calidad de las acciones generadas con distinto número de pasos de decodificación para optimizar el compromiso latencia/éxito.
- Integración en pipelines LeRobot: sustituir el checkpoint original por esta versión optimizada en flujos de evaluación existentes sin cambiar la interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repo pesa 5.7 GB, por lo que la inferencia en FP16 requeriría del orden de 6-12 GB según el grafo completo, y menos con cuantización INT8/INT4.
- GPU recomendadas: hardware Intel con iGPU y NPU (plataforma Panther Lake); no se especifican GPUs dedicadas.
- Cabe en consumer GPU: el objetivo declarado es iGPU/NPU integradas; la compatibilidad con GPUs de consumo no está documentada.
- Opciones de despliegue: OpenVINO Runtime (formato IR); integración con LeRobot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nota-pi05-libero-vtp-drift-opt-openvino | no disponible | no disponible | OpenVINO IR | gemma | gated en HF |
| geonmin-kim/nota-pi05-libero-vtp-drift-openvino (base) | no disponible | no disponible | OpenVINO | no disponible | HF |
| lerobot/pi05_libero_finetuned_v044 (origen) | no disponible | no disponible | safetensors (LeRobot) | no disponible | HF |
| pi0.5 (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa entre estas variantes.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use, que imponen restricciones y obligaciones de atribución; revisar antes de producción.
- Especialización en LIBERO: el fine-tuning está orientado a tareas del benchmark LIBERO, por lo que la generalización a otros entornos robóticos no está garantizada.
- Sin datos de evaluación: no hay benchmarks publicados que permitan estimar la pérdida de precisión por cuantización o poda de tokens.
- Riesgo de alucinación motora: como todo VLA, puede generar acciones incorrectas ante escenas fuera de distribución; se recomienda supervisión y límites de seguridad en el robot.
- Idiomas no documentados: no se especifica qué lenguas acepta como instrucción.
- Sin soporte documentado de tool calling ni agentes multi-paso.
- Fecha de creación futura en los metadatos (2026-12-06): verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/wonjin-shin/nota-pi05-libero-vtp-drift-opt-openvino
- Modelo base: https://huggingface.co/geonmin-kim/nota-pi05-libero-vtp-drift-openvino
- Checkpoint de fine-tuning: https://huggingface.co/geonmin-kim/pi05-Mdrift_vtp_K128_cft-Dlibero-step10000
- Modelo origen LeRobot: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Paper referenciado (arXiv:2504.16054): https://arxiv.org/abs/2504.16054
