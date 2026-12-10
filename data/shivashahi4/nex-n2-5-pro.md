# Shivashahi4/Nex-N2.5-Pro

## Resumen

Nex-N2.5-Pro es un modelo multimodal de la familia Nex-N2.5 desarrollada por Nex-AGI, disenado especificamente para tareas agenticas de horizonte largo en entornos reales. Forma parte de una familia de tres tamanos (mini, Pro y Max) y se construye sobre la base multimodal de Nex-N2, con mejoras centradas en el uso de ordenador, navegacion web y capacidades agenticas con fundamento visual. El modelo combina generacion de texto con comprension de imagenes (pipeline image-text-to-text) y esta orientado a la ejecucion autonoma de tareas multi-paso.

El modelo utiliza una arquitectura de mezcla de expertos (MoE) segun el tag `qwen3_5_moe`, con aproximadamente 396.800 millones de parametros totales segun los pesos en safetensors. El repositorio ocupa 407,2 GB y los pesos estan en formato safetensors con cuantizacion mediante compressed-tensors. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales significativas.

La relevancia de este modelo radica en su enfoque en la agencia visual: la vision no es solo una modalidad de entrada, sino una interfaz critica mediante la cual el agente percibe su entorno, verifica resultados y avanza en la tarea. Esto lo posiciona para escenarios de automatizacion de escritorio, navegacion web autonoma y ejecucion de programas con verificacion visual de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), tag qwen3_5_moe |
| Parametros totales | 396.802.360.816 (~396,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | compressed-tensors (pesos cuantizados en el repo); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura de mezcla de expertos (MoE) identificada por el tag `qwen3_5_moe`, con aproximadamente 396,8 mil millones de parametros totales. La familia Nex-N2.5 se presenta como una evolucion de Nex-N2, manteniendo la base multimodal y anadiendo capacidades mejoradas de uso de ordenador, navegacion web y agencia con fundamento visual. El modelo Max de la misma familia se describe como un MoE de 1,6 billones de parametros solo texto, mientras que Pro y mini conservan la base multimodal.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las tecnicas de alineacion (RLHF, DPO) empleadas en este modelo concreto. La model card menciona que la familia ha sido sometida a post-entrenamiento sistematico a escala de billones de parametros por primera vez, con expansion de entornos de entrenamiento agentico, tipos de tarea y escenarios de productividad. La innovacion destacable es el uso de retroalimentacion visual como mecanismo de autocorreccion durante la ejecucion de tareas.

## Capacidades

- Generacion de texto y razonamiento multi-paso en tareas agenticas de horizonte largo.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text).
- Uso de ordenador: operacion de interfaces graficas y escritorio mediante percepcion visual.
- Navegacion web autonoma con verificacion visual de resultados.
- Ejecucion y prueba autonoma de programas.
- Autocorreccion basada en retroalimentacion visual del entorno.
- Capacidades de agente para tareas de investigacion cientifica, trabajo de conocimiento y productividad compleja.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de escritorio: el modelo puede operar interfaces graficas, interpretar capturas de pantalla y ejecutar secuencias de acciones para completar flujos de trabajo administrativos, aprovechando su capacidad de percibir el estado visual del entorno y autocorregirse ante errores.
- Navegacion web autonoma: adecuado para tareas de recopilacion de informacion, rellenado de formularios y extraccion de datos de portales, ya que combina comprension visual de la pagina con razonamiento multi-paso y verificacion de resultados.
- Ejecucion y prueba de programas: el modelo puede escribir codigo, ejecutarlo, observar la salida y corregir errores de forma iterativa, lo que lo hace util en pipelines de desarrollo y validacion automatizada.
- Investigacion cientifica asistida: para tareas de revision de literatura, extraccion de datos de figuras y tablas en articulos, y sintesis de resultados con verificacion visual de graficos.
- Trabajo de conocimiento complejo: generacion de informes, analisis de documentos con componentes visuales y automatizacion de tareas de productividad que requieren multiples pasos y consulta de fuentes heterogeneas.
- Agentes de soporte tecnico de nivel 2: diagnostico de incidencias mediante inspeccion visual de pantallas de error y ejecucion de pasos de remediacion en entornos controlados.
- Automatizacion de QA visual: verificacion de interfaces de usuario comparando el estado renderizado con el esperado, util en pipelines de integracion continua.

## Benchmarks y rendimiento

La model card incluye una tabla de benchmarks con resultados para Nex-N2.5-mini, Nex-N2.5-Pro y Nex-N2.5-Max frente a modelos como Claude Opus 5, GPT-5.6 Sol, Kimi-K3, GLM-5.3, DeepSeek-V4-Pro-0813 y Qwen3.8-Max. Los datos disponibles en la informacion proporcionada incluyen:

| Benchmark | Nex-N2.5-Pro | Nex-N2.5-Max | Claude Opus 5 | GPT-5.6 Sol | Kimi-K3 | GLM-5.3 | DeepSeek-V4-Pro | Qwen3.8-Max |
|---|---|---|---|---|---|---|---|---|
| Terminal-Bench 2.1 | 82,7 | 86,1 | 89,1 | 88,8 | 88,3 | 88,2 | 87,9 | 86,6 |
| SWE-Bench Pro | 61,2 | 65,7 | 79,2 | 64,6 | 63,3 | 64,6 | 55,4 | 67,7 |
| DeepSWE v1.1 | 55,8 | 65,6 | 73,7 | 72,7 | 67,5 | 66,9 | 62,8 | 69,3 |
| AutomationBench v1.0.6 | 44,2 | 50,2 | 50,3 | 45,8 | 46,7 | 48,2 | 43,2 | 39,8 |

Los resultados de Toolathlon Verified y otros benchmarks de la model card no estan disponibles en la informacion proporcionada. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 396,8 mil millones de parametros totales, en precision BF16 se requieren aproximadamente 794 GB de VRAM; en cuantizacion de 8 bits, unos 397 GB; en 4 bits, unos 198 GB. Estas estimaciones son orientativas y dependen del numero de parametros activos (no disponible) y de la implementacion.
- GPU recomendadas: para BF16 se necesitan multiples aceleradores de gama alta (varios H100 de 80 GB o A100 de 80 GB en configuracion multi-GPU). Para cuantizaciones de 4 bits podria desplegarse en 3-4 GPU de 80 GB.
- Cabe en GPU consumer: no en configuracion completa; las cuantizaciones extremas (4 bits o inferiores) requeririan multiples GPU consumer de 24 GB (por ejemplo, RTX 4090) y aun asi seria ajustado, con degradacion de calidad probable.
- Opciones de despliegue: transformers (libreria declarada), vLLM para inferencia de alto rendimiento, compressed-tensors para cargar los pesos cuantizados del repo. Compatibilidad con llama.cpp u Ollama no disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Nex-N2.5-Pro | ~396,8 mil millones (MoE) | no disponible | Apache 2.0 | Agente multimodal con fundamento visual | Pesos abiertos en Hugging Face y ModelScope |
| Nex-N2.5-Max | ~1,6 billones (MoE, solo texto) | no disponible | no disponible | Agente de texto a gran escala | Pesos abiertos en Hugging Face y ModelScope |
| Nex-N2.5-mini | no disponible | no disponible | no disponible | Agente multimodal ligero | Pesos abiertos en Hugging Face y ModelScope |
| Claude Opus 5 | no disponible | no disponible | Propietaria | Agente generalista | Solo API |
| GPT-5.6 Sol | no disponible | no disponible | Propietaria | Agente generalista | Solo API |

En los benchmarks publicados, Nex-N2.5-Pro queda por debajo de Claude Opus 5 en Terminal-Bench 2.1, SWE-Bench Pro y DeepSWE v1.1, y practicamente empatado en AutomationBench v1.0.6 (44,2 frente a 50,3 del Max y 50,3 de Opus 5). Frente a modelos abiertos como Kimi-K3, GLM-5.3 y DeepSeek-V4-Pro, el rendimiento es competitivo en tareas de terminal y agencia, con margen de mejora en SWE-Bench Pro.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo; se recomienda evaluacion especifica antes de desplegarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; en tareas agenticas con verificacion visual el riesgo puede mitigarse parcialmente, pero no eliminarse.
- Longitud de contexto no documentada, lo que dificulta planificar tareas que requieran ventanas extensas.
- Idiomas soportados no documentados; el soporte multilingue no esta confirmado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones de los datos de entrenamiento y de los componentes base (arquitectura qwen3_5_moe) para uso comercial.
- El modelo es extremadamente grande (~397 mil millones de parametros), lo que limita su despliegue a infraestructura multi-GPU de gama alta.
- Los pesos del repositorio estan cuantizados con compressed-tensors; la fidelidad respecto al modelo original en BF16 no esta documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Shivashahi4/Nex-N2.5-Pro
- Hugging Face (modelo oficial Pro): https://huggingface.co/nex-agi/Nex-N2.5-Pro
- Hugging Face (modelo oficial Max): https://huggingface.co/nex-agi/Nex-N2.5-Max
- Hugging Face (modelo oficial mini): https://huggingface.co/nex-agi/Nex-N2.5-mini
- Coleccion en Hugging Face: https://huggingface.co/collections/nex-agi/nex-n25
- ModelScope (Pro): https://modelscope.cn/models/nex-agi/Nex-N2.5-Pro
- ModelScope (Max): https://modelscope.cn/models/nex-agi/Nex-N2.5-Max
- ModelScope (mini): https://modelscope.cn/models/nex-agi/Nex-N2.5-mini
- GitHub: https://github.com/nex-agi/Nex-N2.5
- Sitio web: https://nex-agi.com/
- OpenRouter (Pro): https://openrouter.ai/nex-agi/nex-n2.5-pro
- OpenRouter (mini): https://openrouter.ai/nex-agi/nex-n2.5-mini
