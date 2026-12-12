# Thox-ai/thox-pro-24b

## Resumen

thox-pro-24b es una distribución y configuración del modelo Devstral-Small-2-24B-Instruct-2512 de Mistral AI, publicada por Thox-ai. No se trata de un modelo entrenado desde cero ni de un fine-tuning: el autor declara explícitamente que no ha entrenado los pesos, sino que su aportación consiste en la configuración de despliegue, una capa de clustering denominada MeshStack y la documentación asociada. Los pesos de la distribución Ollama son, según la model card, idénticos byte a byte a los de la distribución upstream de Mistral.

El modelo hereda por tanto las características del Devstral Small 2 24B: una arquitectura transformer densa de 24 000 millones de parámetros orientada a tareas de ingeniería de software agéntica, con soporte de function calling, uso de herramientas y flujos multi-paso sobre terminal y git. La ventana de contexto declarada es de 384 000 tokens, lo que permite análisis a escala de repositorio.

Su relevancia actual reside en la propuesta de inferencia local: un modelo de 24B cuantizado en Q4_K_M (unos 15 GB) puede ejecutarse en una sola máquina con Ollama, manteniendo el código en infraestructura propia. La licencia Apache 2.0 del modelo base facilita el uso comercial, aunque conviene revisar los términos upstream de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Devstral Small 2 24B) |
| Parametros totales | 24B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 384 000 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF) en la distribución Ollama |
| Idiomas soportados | Ingles; 30+ lenguajes de programación según el registro del modelo base |
| Licencia | Apache 2.0 (términos upstream de Mistral) |
| Formato de pesos | GGUF (build Ollama); repositorio Hugging Face sin pesos publicados |

## Arquitectura y entrenamiento

La arquitectura corresponde íntegramente al modelo base Devstral-Small-2-24B-Instruct-2512 de Mistral AI: un transformer denso de 24B parámetros. Thox-ai no aporta detalles adicionales sobre la arquitectura interna, la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF/DPO) del modelo original; esa información debe consultarse en la model card de Mistral.

La contribución declarada por Thox-ai se limita a la capa de configuración y al sistema MeshStack, una tecnología de clustering dispositivo a dispositivo pensada para distribuir modelos y compartir recursos entre hardware de la familia ThoxNova mediante pines magnéticos MagStack. El pipeline declarado en Hugging Face es image-text-to-text, aunque la model card no documenta capacidades de visión ni detalles sobre el entrenamiento multimodal; se trata de un dato de clasificación del repositorio que no se desarrolla en la documentación.

## Capacidades

- Generación de código y asistencia en ingeniería de software: desarrollo full-stack, móvil y DevOps sobre bases de código privadas.
- Function calling y uso de herramientas, según el soporte del modelo base y la integración de herramientas del usuario.
- Flujos agénticos multi-paso, incluidos escenarios de terminal y git.
- Refactorización multi-archivo y generación automatizada de tests con revisión humana.
- Análisis a escala de repositorio dentro de la ventana de 384 000 tokens.
- Cobertura de más de 30 lenguajes de programación según el registro del modelo base.
- Inferencia local con Ollama, manteniendo el código en infraestructura controlada por el usuario.
- Orquestación distribuida mediante MeshStack (componente separado de esta descarga).

## Casos de uso

- Asistencia de desarrollo full-stack: el modelo puede generar y modificar código en proyectos privados ejecutándose en local con Ollama, de modo que el código fuente no sale de la infraestructura de la organización.
- Refactorización multi-archivo: con 384 000 tokens de contexto puede cargar varios ficheros relacionados y proponer cambios coherentes entre módulos, con revisión humana posterior.
- Generación de tests automatizados: a partir del código y de la especificación, produce suites de pruebas que se integran en el pipeline de CI para su validación.
- Análisis de repositorios completos: la ventana de contexto permite tareas de auditoría, búsqueda de dependencias o explicación de arquitectura sobre bases de código de tamaño medio.
- Automatización de tareas DevOps: mediante function calling y uso de herramientas puede encadenar pasos sobre terminal y git, por ejemplo preparar ramas, aplicar parches o ejecutar comandos de build bajo supervisión.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en una sola máquina con cuantización Q4_K_M, encaja en equipos de desarrollo aislados o en estaciones de trabajo sin acceso a APIs externas.
- Evaluación de flujos agénticos en local: útil para prototipar agentes de codificación antes de escalar a infraestructura mayor, gracias a la disponibilidad del build en Ollama.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks propios en la información disponible. La model card incluye un aviso de corrección en el que el autor retira las cifras de SWE-Bench Verified y Terminal Bench que presentaba anteriormente como logros de esta release, y aclara que dichas cifras pertenecen a Mistral para el modelo base. Thox-ai no reclama ninguna métrica de rendimiento, latencia, throughput, concurrencia, disponibilidad ni ahorro de costes para esta distribución.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB para la cuantización Q4_K_M en GGUF, según el listado de Ollama.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una GPU con 16 GB o más de VRAM es el mínimo práctico para Q4_K_M; tarjetas de 24 GB (RTX 4090, RTX 3090) o superiores ofrecen margen para contexto largo.
- GPU de consumo: sí cabe en GPUs de gama alta para consumidores con 24 GB de VRAM en Q4_K_M; en tarjetas de 16 GB el contexto disponible se verá reducido respecto a los 384 000 tokens declarados.
- Despliegue: Ollama es el método soportado oficialmente (`ollama pull Thox-ai/thox-pro-24b`). No se documentan integraciones con vLLM, TGI o llama.cpp en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| thox-pro-24b | 24B | 384 000 | Apache 2.0 | Ollama; Hugging Face solo como model card | Configuración de Devstral Small 2 24B, sin entrenamiento propio |
| Devstral-Small-2-24B-Instruct-2512 (Mistral AI) | 24B | 384 000 | Apache 2.0 | Hugging Face y ecosistema Mistral | Modelo base original; benchmarks publicados por Mistral |
| Modelos de codificación de 20-30B de otros proveedores | no disponible | no disponible | variable | variable | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- No es un modelo entrenado ni ajustado por Thox-ai: los pesos son idénticos a los del modelo base de Mistral, por lo que cualquier mejora respecto al original no está respaldada por la documentación.
- La model card contiene un aviso de corrección: versiones anteriores atribuían a esta release benchmarks del modelo base, afirmaban cumplimiento ITAR y citaban ahorros económicos. Esas afirmaciones han sido retiradas y no deben considerarse válidas.
- La licencia declarada anteriormente como MIT era incorrecta; Thox-ai no puede otorgar términos MIT sobre pesos de Mistral. Rige Apache 2.0 con los términos upstream, que conviene verificar antes de un uso comercial.
- Idiomas: el modelo está declarado para inglés; no se documenta soporte de castellano ni de otras lenguas naturales.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión; no debe asumirse soporte multimodal sin verificación.
- Riesgo de alucinación y sesgos: no documentados por el autor; son los inherentes al modelo base de Mistral.
- El repositorio de Hugging Face no contiene pesos (tamaño 0.0 GB); la única vía de ejecución documentada es Ollama.
- El componente MeshStack se distribuye por separado y no forma parte de esta descarga; sus prestaciones no están verificadas de forma independiente.
- Sin métricas publicadas de latencia, throughput ni concurrencia, no es posible dimensionar un despliegue en producción a partir de la documentación.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/Thox-ai/thox-pro-24b
- Modelo base en Hugging Face: https://huggingface.co/mistralai/Devstral-Small-2-24B-Instruct-2512
- Ejecución en Ollama: `ollama run Thox-ai/thox-pro-24b`
- Sitio del ecosistema THOX: https://thox.ai
