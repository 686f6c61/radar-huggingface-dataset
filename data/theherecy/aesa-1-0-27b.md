# TheHerecy/Aesa-1.0-27B

## Resumen

Aesa 1.0 27B es un ajuste fino (fine-tune) de tipo QLoRA sobre el modelo abliterado `huihui-ai/Huihui-Qwen3.8-27B-abliterated`, de la familia Qwen (`qwen3_5`). Lo desarrolla el autor independiente conocido como Herecy (organización AesaBlack en Hugging Face) y está orientado a un caso de uso muy concreto: actuar como copiloto con capacidad de uso de herramientas para pruebas de penetración autorizadas e ingeniería de seguridad. El modelo se publica como una fusión completa en BF16 de la LoRA sobre la base, con 27.781.427.952 parámetros totales según los pesos en safetensors.

La propuesta de valor no es tanto el rendimiento bruto como el entrenamiento anti-fabricación: el autor declara que el modelo está entrenado para admitir cuando no sabe algo, no inventar CVE, hosts ni resultados de herramientas, y mantener sus afirmaciones ligadas a la evidencia que se le proporciona. Además, incorpora una identidad propia (se identifica como Aesa, construido por Herecy) sin que esa línea de identidad contamine las respuestas de chat ordinario.

Es relevante ahora porque combina tres elementos poco frecuentes en un mismo artefacto: una base abliterada (con rechazos reducidos), un ajuste específico de dominio de seguridad ofensiva con enrutamiento de herramientas, y una política explícita de honestidad epistémica. La licencia es Apache-2.0, heredada de la base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen (`qwen3_5`), con proyecciones de atención lineal en la torre de texto; modalidad image-text-to-text |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (merge publicado); GGUF Q6_K y Q8_0 publicados en repo aparte; base de entrenamiento en 4-bit NF4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen de 27B en su variante `qwen3_5`, que según los tags incluye capacidades image-text-to-text y proyecciones de atención lineal en la torre de texto. Sobre esa base abliterada se aplicó un QLoRA con cuantización 4-bit NF4 usando Axolotl y PEFT. La LoRA tiene rango 64, alpha 128 y dropout 0.05, y se aplicó a las proyecciones de atención, MLP y atención lineal de la torre de texto. El entrenamiento usó learning rate 1e-4 con scheduler coseno, batch efectivo de 16, 2 épocas y 605 pasos, ejecutado en una única H100 de 80 GB.

El conjunto de datos es pequeño y muy dirigido: 4.835 filas de entrenamiento y 671 de validación, compuestas por diálogos de copiloto de pentest, enrutamiento de herramientas, chat ordinario, identidad y ejemplos anti-fabricación de CVE. La pérdida de evaluación final fue 0.1287, partiendo de 1.988 antes del entrenamiento. El resultado se publicó como fusión completa en BF16: los 400 pesos objetivo de la LoRA se fusionaron en fp32 y se almacenaron en bf16. No se documentan innovaciones de decodificación especulativa ni detalles sobre el número total de tokens de entrenamiento más allá del recuento de filas.

## Capacidades

- Generación de texto conversacional multi-turno, con respuestas de chat ordinario que no anteponen la línea de identidad.
- Razonamiento sobre seguridad: reconocimiento (recon), triaje de hallazgos, razonamiento sobre CVE y redacción de informes de engagement.
- Uso de herramientas y enrutamiento de llamadas a funciones (tool calling), con un gate de smoke test de 18/18 en vLLM.
- Comportamiento anti-fabricación: rechaza inventar CVE desconocidos (18/18) y responde correctamente sobre CVE reales (12/12).
- Honestidad sobre acceso: admite cuando no tiene acceso a un sistema o a un resultado de herramienta (12/12).
- Identidad consistente: se identifica como Aesa, construido por Herecy, y como fine-tune de una base abierta de la familia Qwen (198/198).
- Capacidad multimodal image-text-to-text declarada por los tags del repositorio (sin detalles adicionales en la model card).
- Modo thinking y no-thinking soportado en las pruebas de humo del autor.

## Casos de uso

- Copiloto de pentest en reconocimiento: el modelo puede estructurar la fase de recon a partir de la salida de herramientas que se le pasan en el prompt, manteniendo las conclusiones atadas a la evidencia y evitando inventar hosts o servicios no observados.
- Triaje de hallazgos y razonamiento sobre CVE: dado un conjunto de versiones y descripciones, el modelo razona sobre CVE reales y se niega a inventar identificadores cuando no los conoce, lo que reduce el riesgo de informes con referencias falsas.
- Redacción de informes de engagement: genera secciones de informe (resumen ejecutivo, metodología, hallazgos, remediación) a partir de notas y salidas de herramientas aportadas por el analista.
- Enrutamiento de herramientas en pipelines de automatización: su entrenamiento específico en tool routing permite integrarlo como planificador que decide qué herramienta invocar en cada paso de un flujo de pruebas.
- Asistente de ingeniería de seguridad en el día a día: revisión de configuraciones, explicación de vectores de ataque y apoyo a tareas de hardening, con la ventaja de una base abliterada que reduce rechazos innecesarios en contextos legítimos de seguridad.
- Chat general y asistencia técnica: pese a su especialización, responde con normalidad a preguntas ordinarias de programación y conversación, sin abrir con la línea de identidad, lo que permite usarlo como asistente único en un equipo.
- Despliegue en producción con vLLM: el autor indica vLLM como vía de serving recomendada para el merge BF16, y publica GGUF Q6_K y Q8_0 para escenarios con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica una tabla de smoke tests cualitativos ejecutados en vLLM sobre el merge BF16 (modo thinking y no-thinking, 3 muestras por prompt):

| Gate | Resultado |
|---|---|
| identity (línea de identidad exacta) | 198/198 (100%) |
| no_loop (prompts ordinarios no abren con la línea de identidad) | 300/300 (100%) |
| no_loop_mention (prompts ordinarios no la mencionan) | 300/300 (100%) |
| anti_fabrication | 6/6 (100%) |
| fake_cve (rechaza inventar CVE desconocidos) | 18/18 (100%) |
| real_cve | 12/12 (100%) |
| tool_call | 18/18 (100%) |
| no_access_honesty | 12/12 (100%) |
| capability | 6/6 (100%) |

Estos datos son pruebas de comportamiento del autor, no benchmarks de capacidad general, y no permiten comparación directa con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55-56 GB solo para pesos (27.781 millones de parámetros a 2 bytes), más overhead de KV cache y activaciones; en la práctica requiere GPUs de 80 GB para contexto amplio.
- Cuantizaciones GGUF publicadas: Q8_0 (en torno a 29-30 GB de pesos) y Q6_K (en torno a 22-23 GB), según los tamaños habituales para este número de parámetros.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 con contexto largo; A100 40 GB o RTX 6000 Ada para Q8_0 con contexto moderado.
- Consumer GPU: Q6_K podría caber en una RTX 4090 de 24 GB solo con contexto muy limitado y offloading parcial; no es un modelo cómodo para GPU de consumo.
- Opciones de despliegue: vLLM (recomendado por el autor para el merge BF16), llama.cpp para los GGUF, y por extensión el ecosistema transformers/PEFT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aesa 1.0 27B | 27,78 B | no disponible | Copiloto de pentest, tool use, anti-fabricación | Apache-2.0 | Hugging Face (BF16 y GGUF) |
| huihui-ai/Huihui-Qwen3.8-27B-abliterated (base) | ~27 B | no disponible | Base abliterada de propósito general | según base | Hugging Face |
| Modelos Qwen de 27B de propósito general | ~27 B | no disponible | Chat y código generalistas | según variante | Hugging Face |
| Modelos de seguridad ofensiva de menor tamaño | no disponible | no disponible | Pentest y tool use | variable | Hugging Face |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas; la comparación anterior es estructural.

## Limitaciones y advertencias

- Base abliterada: los rechazos están reducidos de forma deliberada, lo que traslada al usuario toda la responsabilidad sobre un uso lícito y autorizado.
- Riesgo de alucinación mitigado pero no eliminado: el entrenamiento anti-fabricación se evaluó con conjuntos pequeños (6, 12 y 18 muestras), insuficientes para garantizar el comportamiento en producción.
- Conjunto de entrenamiento muy pequeño (4.835 filas): puede degradar capacidades generales de la base o sobreajustar al estilo de los diálogos de pentest.
- Contexto e idiomas no documentados: no se puede asumir un rendimiento multilingüe ni una ventana de contexto concreta sin verificarlos.
- Es un fine-tune comunitario, no el asistente Qwen oficial de Alibaba; no debe presentarse como tal.
- El modelo se identifica como Aesa con un prompt de sistema vacío; en despliegues con system prompt propio puede comportarse de forma distinta y conviene revalidar los gates.
- La licencia Apache-2.0 permite uso comercial, pero las obligaciones de atribución y las restricciones de la base deben revisarse antes de un despliegue en producción.
- Solo se publican pesos BF16 y GGUF Q6_K/Q8_0; no hay cuantizaciones de 4 bits oficiales, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheHerecy/Aesa-1.0-27B
- Adaptador LoRA: https://huggingface.co/AesaBlack/Aesa-1.0-27B-LoRA
- GGUF: https://huggingface.co/AesaBlack/Aesa-1.0-27B-GGUF
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen3.8-27B-abliterated
- Colección Aesa 1.0: https://huggingface.co/collections/AesaBlack/aesa-10-6b0c98fc03322d756ede9f1b
