# tstepspam/gpt-oss-20b-MLX

## Resumen

`tstepspam/gpt-oss-20b-MLX` es una conversión al formato MLX del modelo `openai/gpt-oss-20b`, publicada por el usuario tstepspam. Se trata de una cuantización de 4 bits (según los tags del repositorio) pensada para ejecutar el modelo de OpenAI en hardware Apple Silicon mediante el framework MLX, lo que permite inferencia local en equipos Mac con memoria unificada. El repositorio ocupa 13,8 GB y contiene pesos en safetensors.

El modelo base, gpt-oss-20b, es un transformer de tipo Mixture-of-Experts (MoE) publicado por OpenAI bajo licencia Apache 2.0, con aproximadamente 20.900 millones de parámetros totales. Esta conversión concreta no aporta información adicional sobre arquitectura, datos de entrenamiento ni capacidades: la model card es prácticamente vacía y solo declara la licencia, el pipeline y el modelo base.

La relevancia de esta ficha es limitada: se trata de una conversión de la comunidad, sin descargas ni interacciones registradas, y sin documentación técnica propia. Para evaluar el modelo en sí conviene remitirse a la model card oficial de `openai/gpt-oss-20b`, que no forma parte de la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base gpt_oss; presumiblemente transformer MoE, sin confirmar en esta ficha) |
| Parametros totales | 20.914.755.648 (~20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (según tags); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna en la documentación de esta conversión. El modelo base es `openai/gpt-oss-20b`, del que esta ficha no incluye detalles de arquitectura, número de tokens de entrenamiento, composición del dataset ni procesos de alineación (RLHF/DPO). Los tags del repositorio indican el tipo `gpt_oss` y la presencia de `vllm`, lo que sugiere compatibilidad con ese motor de inferencia, pero no se documenta ninguna innovación técnica propia de esta conversión.

La única modificación respecto al modelo original es la cuantización a 4 bits y el empaquetado en formato MLX, orientado a la ejecución en Apple Silicon. No hay información sobre el método de cuantización empleado (por ejemplo, group size o calibración) ni sobre posibles pérdidas de calidad derivadas del proceso.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es `text-generation` y el tag `conversational`, por lo que se espera uso en diálogo multi-turno.
- Capacidades específicas (razonamiento, código, matemáticas, tool calling, agentes, multilingüismo): no documentadas en esta conversión; deben consultarse en la model card del modelo base.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo de razonamiento extendido: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: gracias al formato MLX y a la cuantización de 4 bits, el modelo puede ejecutarse en equipos con memoria unificada suficiente, sin necesidad de GPU dedicada.
- Prototipado de asistentes conversacionales en local: el pipeline `text-generation` y el tag `conversational` permiten montar un chatbot de pruebas en un Mac antes de pasar a producción.
- Evaluación comparativa de cuantizaciones: útil para medir la pérdida de calidad de una versión 4-bit MLX frente al modelo original en tareas de generación.
- Desarrollo de aplicaciones de escritorio para macOS: la integración con MLX facilita incorporar generación de texto en apps nativas de Apple.
- Experimentación académica sin infraestructura cloud: permite a investigadores con hardware Apple probar el modelo base sin depender de GPUs remotas.
- Pruebas de integración con vLLM: el tag `vllm` sugiere que el modelo puede servir como banco de pruebas en pipelines de inferencia basados en ese motor, aunque la combinación MLX/vLLM no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 13,8 GB, por lo que se necesita al menos esa cantidad de memoria unificada libre para cargar los pesos en 4 bits.
- Hardware objetivo: equipos Apple Silicon (serie M). No se documentan requisitos mínimos de chip ni de RAM.
- GPU dedicadas (A100, H100, RTX 4090): no aplica de forma nativa, al ser un formato MLX orientado a Apple Silicon.
- Cabe en GPU de consumo: no confirmado; el formato MLX no está pensado para GPUs NVIDIA/AMD convencionales.
- Opciones de despliegue: MLX (librería declarada); el tag `vllm` aparece en el repositorio, pero no se documenta su uso con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tstepspam/gpt-oss-20b-MLX | ~20,9 mil millones | no disponible | MLX 4-bit (safetensors) | apache-2.0 | Repositorio de la comunidad, 0 descargas |
| openai/gpt-oss-20b | ~20,9 mil millones | no disponible | safetensors originales | apache-2.0 | Modelo base oficial de OpenAI |
| Otras conversiones MLX del mismo modelo | no disponible | no disponible | MLX | apache-2.0 | no disponible |

La comparación se limita al modelo base y a la propia conversión, ya que no se dispone de datos de rendimiento ni de otras alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Documentación inexistente: la model card no describe arquitectura, datos de entrenamiento, idiomas ni capacidades, lo que dificulta evaluar el modelo con rigor.
- Cuantización agresiva: los 4 bits pueden degradar la calidad frente al modelo original; no se documenta el método ni métricas de pérdida.
- Sesgos y alucinaciones: no documentados en esta conversión; deben asumirse los del modelo base, que tampoco se detallan aquí.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original.
- Madurez: repositorio sin descargas ni interacciones, creado y actualizado el mismo día; no hay evidencia de uso en producción.
- Compatibilidad: el formato MLX restringe su uso a entornos Apple Silicon; el tag `vllm` no está respaldado por documentación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tstepspam/gpt-oss-20b-MLX
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
