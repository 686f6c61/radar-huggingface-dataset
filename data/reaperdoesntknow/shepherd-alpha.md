# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de generacion de texto de 1.720.040.448 parametros (1,72 mil millones) desarrollado por Convergent Intelligence LLC: Research Division y publicado en Hugging Face bajo el identificador `reaperdoesntknow/Shepherd-Alpha`. Es un fine-tuning de Qwen/Qwen3-1.7B orientado al razonamiento tactico y al analisis de escenarios militares desde una doble perspectiva: el modelo genera, para un mismo escenario, una cadena de razonamiento de ataque (como lo explotaria un adversario) y otra de defensa (como contrarrestarlo y sobrevivir). El autor lo presenta como el primer modelo de razonamiento para defensa publicado en Hugging Face.

El modelo resuelve el problema de obtener analisis estructurado y contrastado en dominios de planificacion y seguridad, donde interesa anticipar la accion del adversario antes de disenar la respuesta. Su relevancia actual es sobre todo metodologica: introduce "BiCell Depth Dispersal", una tecnica de SFT que particiona las 28 capas del transformer en dos zonas de abstraccion (capas 0-13 y 14-27) y las entrena de forma asimetrica y congelando bloques alternos, antes de una fase final de integracion conjunta.

El modelo se distribuye en formato safetensors con libreria transformers, licencia Apache 2.0, y solo declara soporte de ingles. Es un checkpoint de investigacion en fase alpha, entrenado sobre un conjunto de 150 escenarios, por lo que su profundidad tactica es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 28 capas, atencion completa (full attention) en todas las capas |
| Parametros totales | 1.720.040.448 (1,72 mil millones) |
| Parametros activos | No aplica (modelo denso, no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repositorio en bfloat16, 3,5 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3-1.7B, un transformer decoder-only de 28 capas con atencion completa. Sobre esa base se aplica SFT con la metodologia BiCell Depth Dispersal, que divide la red en Zone Lo (capas 0-13) y Zone Hi (capas 14-27) y ejecuta tres fases: en la fase 1 se congelan las capas superiores (14-27) y se entrenan las inferiores (0-13); en la fase 2 se congelan las inferiores y se entrenan las superiores; en la fase 3 se entrenan todas las capas de forma conjunta. Las tres pasadas hacia atras acumulan gradientes antes de un unico paso del optimizador, de modo que cada zona de profundidad se especializa de forma independiente antes de la integracion.

El autor reporta un hallazgo durante el entrenamiento: las capas inferiores producen aproximadamente 1,7 veces la magnitud de gradiente de las superiores durante la adaptacion al dominio, lo que sugiere que, para SFT de dominio especifico, el cuello de botella esta en las capas de representacion y no en las de razonamiento. Los hiperparametros declarados son: dataset ZennyKenny/tactical-military-reasoning-v.1.0 (150 escenarios tacticos de doble perspectiva con cadenas de razonamiento de ataque y defensa, licencia MIT), 3 epocas, batch size 2, learning rate 2e-5 con AdamW y weight decay 0,01, precision bfloat16, hardware NVIDIA A100 y enmascarado de etiquetas de modo que la perdida se calcula solo sobre los tokens del asistente (razonamiento) y no sobre los del escenario.

## Capacidades

- Generacion de texto y razonamiento estructurado en dos perspectivas (ataque y defensa) sobre un mismo escenario tactico.
- Cadenas de razonamiento (chain-of-thought) de dominio militar: evaluacion de amenazas, reconocimiento de patrones de ataque y propuesta de contramedidas.
- Formato conversacional compatible con `apply_chat_template` de transformers, con roles user/assistant.
- Soporte de los modos de generacion de Qwen3; el autor recomienda `enable_thinking=False` para obtener una salida limpia, ya que el patron de generacion de etiquetas think del modelo base puede imponerse al formato estructurado.
- Capacidad multilingue: solo ingles declarado.
- No se declaran capacidades de vision, audio, tool calling, function calling ni uso como agente multi-paso.

## Casos de uso

- Analisis de escenarios de planificacion defensiva: el modelo recibe una descripcion textual de una situacion (por ejemplo, un peloton mecanizado en terreno urbano con enjambres de drones) y devuelve dos secciones separadas, una de explotacion por parte del adversario y otra de mitigacion, lo que acelera la revision de planes por parte de analistas.
- Formacion y simulacion en academias: generar material de discusion a partir de escenarios sinteticos, usando la salida de ataque como ejercicio de red team y la de defensa como rubrica de correccion.
- Redaccion asistida de informes de evaluacion de vulnerabilidades: producir borradores estructurados que un analista humano revisa y completa, aprovechando la separacion ataque/defensa para no pasar por alto vectores alternativos.
- Investigacion sobre metodologias de SFT: el modelo y su reparto de capas sirven como referencia reproducible para estudiar el efecto de la congelacion asimetrica de capas y el reparto de gradientes por profundidad en modelos pequenos.
- Prototipado de asistentes de analisis en entornos con restricciones de recursos: al ser un modelo de 1,72 mil millones de parametros y licencia Apache 2.0, puede ejecutarse en una unica GPU consumer para pruebas internas antes de escalar a modelos mayores.
- Evaluacion comparativa de tecnicas de adaptacion al dominio: usar el mismo dataset de 150 escenarios con fine-tuning estandar frente a BiCell Depth Dispersal permite medir diferencias de especializacion por capa sin infraestructura de entrenamiento distribuida.
- Generacion de conjuntos de datos de entrenamiento aumentados: producir variantes de razonamiento de ataque y defensa que luego se filtran manualmente para ampliar el corpus de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,5 y 4 GB en bfloat16, incluido el peso de los 1.720.040.448 parametros y el margen para la cache KV; la cifra exacta no esta publicada.
- Fine-tuning: el autor declara haber entrenado sobre una NVIDIA A100 con batch size 2 y precision bfloat16; no se indica el modelo exacto de A100 (40 GB o 80 GB).
- GPU recomendadas: A100 para entrenamiento; para inferencia cabe en cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 3070, RTX 4060, RTX 4070, RTX 4090), dado que el peso en bfloat16 ronda los 3,5 GB.
- Opciones de despliegue: transformers (metodo documentado por el autor); el repositorio esta etiquetado con text-generation-inference y endpoints_compatible. No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1.720.040.448 | No disponible | Razonamiento tactico en doble perspectiva (ataque/defensa) | Apache 2.0 | Hugging Face, libre |
| Qwen/Qwen3-1.7B (base) | 1.700 millones (aprox.) | No disponible | Modelo generalista multilingue con modo de razonamiento | Apache 2.0 | Hugging Face, libre |
| Alternativas de razonamiento en doble perspectiva | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico punto de comparacion directo disponible es el propio modelo base: Shepherd-Alpha mantiene el tamano y la licencia de Qwen3-1.7B, pero restringe el idioma declarado a ingles y especializa el formato de salida en analisis tactico de ataque y defensa. No hay datos de benchmarks que permitan comparar calidad.

## Limitaciones y advertencias

- Es un checkpoint de investigacion en fase alpha; el autor lo describe explicitamente como no apto para produccion.
- El conjunto de entrenamiento es muy pequeno (150 escenarios), lo que proporciona formato y anclaje de dominio pero una profundidad tactica limitada.
- El patron de generacion de etiquetas think de Qwen3 puede imponerse al formato de salida estructurado; se recomienda desactivar el modo de pensamiento en la configuracion de generacion.
- Solo ingles declarado; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- No hay benchmarks publicados, por lo que no existe evidencia cuantitativa de calidad frente al modelo base.
- Riesgo de alucinacion en contenidos tecnicos o tacticos: no hay mecanismo declarado de verificacion factual en el pipeline.
- Sesgos: no se documentan analisis de sesgos por parte del autor; el dominio y el dataset de origen pueden sesgar el razonamiento hacia patrones militares concretos.
- Uso dual: el modelo solo genera analisis textual y no controla ni actua sobre sistemas, pero sus salidas incluyen razonamiento de ataque, por lo que conviene filtrar y auditar su uso antes de desplegarlo en cualquier contexto operativo o de seguridad.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; deben revisarse las condiciones del dataset de entrenamiento (MIT) por separado.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Sitio del desarrollador: https://convergentintel.com
- Paper relacionado, Structure Over Scale: https://doi.org/10.57967/hf/5165
- Paper relacionado, DualMind Methodology: https://doi.org/10.57967/hf/5184
- Paper relacionado, Discrepancy Calculus: https://doi.org/10.57967/hf/5194
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
