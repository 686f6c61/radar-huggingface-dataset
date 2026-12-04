# OpenVINO/MiniCPM5-2B-int4-ov

## Resumen

MiniCPM5-2B-int4-ov es la version cuantizada a INT4 y convertida al formato OpenVINO IR del modelo MiniCPM5-2B, desarrollado originalmente por OpenBMB. Esta variante la publica el equipo de OpenVINO (Intel) para facilitar el despliegue optimizado del modelo sobre hardware Intel (CPU, GPU integrada y NPU) sin necesidad de GPU dedicada. El modelo base es un transformer de 2.000 millones de parametros orientado a generacion de texto y conversacion, con soporte para ingles y chino.

El problema que resuelve esta version es el de la eficiencia en inferencia: la compresion de pesos a INT4 asimetrico con group_size 64 reduce el peso del repositorio a 1,6 GB, lo que permite ejecutar el modelo en equipos de consumo y en dispositivos edge con recursos limitados. La cuantizacion se realiza con NNCF (Neural Network Compression Framework) mediante `nncf.compress_weights` en modo INT4_ASYM con estimacion de escala activada, lo que preserva mejor la precision que una cuantizacion simetrica ingenua.

Es relevante ahora porque el ecosistema OpenVINO 2026.5 y Optimum Intel 2.3.0 permiten integrar este modelo en pipelines de Transformers con backend OpenVINO, o bien desplegarlo con OpenVINO GenAI para aplicaciones de chat y generacion de texto en local. La licencia Apache 2.0 del modelo original facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, formato OpenVINO IR; detalles del modelo base no disponibles) |
| Parametros totales | 2B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 asimetrico (INT4_ASYM), group_size 64, ratio 1.0, scale_estimation activado |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (compatible con OpenVINO >= 2026.5.0 y Optimum Intel >= 2.3.0) |

## Arquitectura y entrenamiento

El modelo base MiniCPM5-2B es un transformer decoder-only de 2.000 millones de parametros, segun la informacion disponible. No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. Esta variante concreta no introduce cambios arquitectonicos: es una conversion del modelo original al formato OpenVINO IR con compresion de pesos.

La innovacion tecnica de esta version es la cuantizacion INT4 asimetrica con group_size 64 y estimacion de escala, realizada con NNCF. La compresion afecta a los pesos (weight-only quantization), no a las activaciones, lo que reduce el uso de memoria y acelera la inferencia en CPU y NPU sin requerir recalibracion completa del modelo. El resultado es un artefacto de 1,6 GB listo para ejecutarse con OpenVINO GenAI o con Optimum Intel.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Formato de chat mediante `apply_chat_template` (roles user/assistant).
- Inferencia en CPU, GPU integrada y NPU mediante OpenVINO.
- Integracion con Transformers a traves de Optimum Intel (`OVModelForCausalLM`).
- Integracion con OpenVINO GenAI (`LLMPipeline`) para despliegue nativo.
- Compatible con pipelines de RAG y generacion de texto segun los notebooks de OpenVINO.
- Soporte de tool calling, agentes o modos de razonamiento especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar dialogos multi-turno en ingles y chino con un consumo de memoria reducido (1,6 GB de pesos en INT4), adecuado para aplicaciones de escritorio o portatiles sin GPU dedicada.
- Despliegue en AI PCs con NPU: al estar en formato OpenVINO IR, puede ejecutarse sobre la NPU de procesadores Intel recientes, liberando la CPU y reduciendo el consumo energetico en asistentes integrados en el sistema operativo.
- Generacion de texto en dispositivos edge: su tamano compacto permite integrarlo en gateways o mini-PCs para tareas de resumen, clasificacion o redaccion asistida sin conexion a la nube.
- Pipelines de RAG: los notebooks de OpenVINO documentan su uso en sistemas de generacion aumentada por recuperacion, donde el modelo responde a consultas sobre documentos recuperados.
- Prototipado rapido con Optimum Intel: investigadores pueden cargar el modelo con la API de Transformers y evaluar su comportamiento sin reescribir codigo, gracias a la compatibilidad con `OVModelForCausalLM`.
- Servicio de chat ligero en contenedores: con OpenVINO GenAI se puede empaquetar un `LLMPipeline` en un contenedor de bajo footprint para APIs internas de generacion de texto.
- Educacion y demos: su licencia Apache 2.0 y su reducido tamano lo hacen util para talleres y demostraciones de inferencia optimizada en hardware Intel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica estrictamente, ya que el modelo esta pensado para CPU, GPU integrada y NPU; los pesos ocupan aproximadamente 1,6 GB en INT4.
- GPU recomendadas: no se especifican en la informacion; el modelo esta optimizado para hardware Intel (CPU, GPU integrada, NPU). Para GPU dedicadas no hay datos de compatibilidad ni rendimiento.
- Cabe en consumer GPU: no hay datos especificos; por tamano (2B en INT4, 1,6 GB) seria viable en GPUs de consumo, pero la informacion disponible no lo confirma para este formato.
- Opciones de despliegue: OpenVINO GenAI (`LLMPipeline`), Optimum Intel (`OVModelForCausalLM`), y los notebooks de OpenVINO para LLM y RAG.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-int4-ov | 2B | no disponible | OpenVINO IR INT4 | Apache 2.0 | Hugging Face (OpenVINO) |
| MiniCPM5-2B (original) | 2B | no disponible | safetensors (presumiblemente) | Apache 2.0 | Hugging Face (OpenBMB) |
| Otros modelos 2B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card remite a la model card original de MiniCPM5-2B para las limitaciones; no se detallan sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion INT4 puede degradar ligeramente la calidad frente al modelo original en FP16/BF16; no se han publicado metricas de la perdida de precision.
- Requiere OpenVINO >= 2026.5.0 y Optimum Intel >= 2.3.0 (o OpenVINO GenAI equivalente); versiones anteriores no son compatibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la model card original para condiciones adicionales.
- El modelo esta optimizado para hardware Intel; su rendimiento en otras plataformas no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVINO/MiniCPM5-2B-int4-ov
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Documentacion OpenVINO: https://docs.openvino.ai/
- Repositorio OpenVINO en GitHub: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- NNCF: https://github.com/openvinotoolkit/nncf
- Optimum Intel: https://huggingface.co/docs/optimum/intel/index
- Guia de compresion de pesos de OpenVINO: https://docs.openvino.ai/2026/openvino-workflow/model-optimization-guide/weight-compression.html
- Formato OpenVINO IR: https://docs.openvino.ai/2026/documentation/openvino-ir-format.html
- Notebooks de OpenVINO (LLM): https://openvinotoolkit.github.io/openvino_notebooks/?search=LLM
- Notebooks de OpenVINO (RAG): https://openvinotoolkit.github.io/openvino_notebooks/?search=RAG+system&tasks=Text+Generation
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
