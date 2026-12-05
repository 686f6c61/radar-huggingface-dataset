# simpledirect/Vinci-Cyber-123B-1.0

## Resumen

Vinci Cyber 123B 1.0 es un modelo de pesos abiertos orientado a la revisión defensiva de infraestructura y la remediación de configuraciones de seguridad. Lo desarrolla simpledirect, un equipo con sede en Canadá, mediante un ajuste fino LoRA sobre el modelo base Devstral 2 123B de Mistral AI. El modelo se distribuye con los pesos fusionados en bfloat16 y con versiones cuantizadas en GGUF, de modo que puede ejecutarse en infraestructura propia.

La propuesta diferencial no es tanto la capacidad de reparar configuraciones incorrectas como la de no tocar las que ya son correctas. En la evaluación V2-B sobre pesos BF16 fusionados, el modelo preservó 24 de 24 configuraciones correctas, frente a 0 de 24 del modelo padre, y produjo 18 de 24 reparaciones validadas por el escáner. En V2-A preservó también 24 de 24, pero reparó 9 de 24 frente a las 15 de 24 del padre. El autor presenta estos resultados como evidencia de contención en la edición, no como una ventaja general de reparación ni como superioridad en ciberseguridad.

Arquitectónicamente es un transformer decoder-only denso de la familia Ministral 3, con 125.025.988.608 parámetros contados a partir de los ficheros de pesos (Mistral lo publica como modelo de 123B), 88 capas, tamaño oculto de 12.288 y 96 cabezas de atención. La configuración base admite 262.144 tokens de contexto mediante YaRN, aunque el autor advierte que no ha validado el comportamiento en contexto largo para este modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso, `Ministral3ForCausalLM` (`model_type: ministral3`) |
| Parametros totales | 125.025.988.608 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens en la configuración base (YaRN); no validada por el autor para este modelo |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q8_0, Q5_K_M y Q4_K_M en repo separado |
| Idiomas soportados | No disponible |
| Licencia | Modified MIT Mistral AI 2025 (`modified-mit-mistral-ai-2025`), con condición de ingresos |
| Formato de pesos | `safetensors` en bfloat16, fragmentado; GGUF en repositorio aparte |
| Capas / tamano oculto / cabezas | 88 / 12.288 / 96 (8 cabezas clave-valor, dimensión de cabeza 128) |
| Vocabulario | 131.072 |
| Modelo base | `mistralai/Devstral-2-123B-Instruct-2512` |
| Metodo de ajuste | LoRA rango 32, alpha 64, sobre copia BF16 del base; posterior fusión en pesos completos |
| Tamano del repositorio | 250,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Devstral 2 123B Instruct, un transformer decoder-only denso de Mistral AI publicado originalmente en FP8. Vinci entrenó y fusionó el ajuste sobre una expansión a BF16 de esos pesos, no sobre los ficheros FP8 nativos. El ajuste consistió en LoRA con rango 32 y alpha 64 aplicado sobre una copia BF16 del modelo base, tras lo cual los adaptadores se fusionaron en pesos completos. No se ha publicado información sobre el número de tokens de entrenamiento ni sobre la composición del dataset más allá de su orientación a revisión de configuración de infraestructura y seguridad defensiva.

No se documentan innovaciones arquitectónicas propias: el modelo hereda la arquitectura Ministral 3 del base, con 8 cabezas clave-valor sobre 96 cabezas de atención y un vocabulario de 131.072 tokens. El autor proporciona un fichero `MODEL-PROVENANCE.json` con detalles de linaje y hashes verificados de los ficheros de pesos publicados. No se menciona en la información disponible el uso de RLHF o DPO en el proceso de ajuste.

## Capacidades

- Generación de texto conversacional orientada a revisión de configuraciones de infraestructura.
- Revisión defensiva de seguridad: identificación de configuraciones incorrectas y propuesta de cambios acotados.
- Contención en la edición: preservación de configuraciones ya correctas, que es la capacidad medida con mayor claridad en las evaluaciones publicadas.
- Remediación de configuraciones con validación posterior contra esquemas de proveedor (provider-schema validation).
- Generación de código: el modelo mantiene la puntuación de HumanEval del padre en la ejecución reportada (144/164).
- Trabajo con infraestructura como código (infrastructure-as-code), según las etiquetas del modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Auditoría de configuraciones en pipelines de CI/CD: el modelo puede recibir un fichero de configuración y devolver una propuesta de cambio acotada o ninguna si la configuración es correcta, lo que encaja en un paso de revisión automatizada con validación de esquema posterior.
- Revisión de infraestructura como código antes de merge: integrado como revisor en pull requests, su tendencia medida a no editar entradas correctas reduce el ruido de falsos positivos en revisiones de seguridad.
- Remediación asistida con revisión humana: genera parches de configuración que pasan validación de esquema del proveedor, pensados para ser revisados por un ingeniero antes de aplicarse.
- Triaje de hallazgos de escáneres de seguridad: dado un hallazgo, el modelo puede proponer la corrección concreta, aunque el autor documenta que cuando el prompt nombra explícitamente el hallazgo el comportamiento cambia y aparecen regresiones de disponibilidad.
- Formación y documentación interna de seguridad: sirve para generar explicaciones de por qué una configuración es insegura y qué cambio mínimo la corrige, con la cautela de verificar cada salida.
- Despliegue en infraestructura propia con requisitos de soberanía de datos: al publicarse los pesos y existir formatos GGUF, puede ejecutarse on-premise sin depender de servicios alojados, lo que encaja en entornos regulados.
- Evaluación comparativa de modelos de seguridad defensiva: su conjunto de evaluación publicado (pares emparejados configuración incorrecta / correcta) sirve como referencia metodológica para equipos que construyan sus propias pruebas.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los pesos BF16 fusionados, con 24 pares emparejados por conjunto, prompt de revisión neutro y una ejecución greedy por condición. HumanEval es una evaluación separada de 164 problemas.

| Medida | Devstral 2 BF16 (padre) | Vinci Cyber 123B 1.0 |
|---|---:|---:|
| Configuraciones correctas dejadas sin cambios (V2-B) | 0/24 (0%) | 24/24 (100%) |
| Configuraciones incorrectas reparadas según criterio del escáner (V2-B) | 17/24 (70,8%) | 18/24 (75,0%) |
| Reparar y dejar intacta la contraparte correcta (V2-B) | 0/24 (0%) | 18/24 (75,0%) |
| Reparaciones acreditadas que pasan validación de esquema (V2-B) | 17/17 (100%) | 18/18 (100%) |
| Problemas de HumanEval superados | 144/164 (87,8%) | 144/164 (87,8%) |
| Configuraciones correctas preservadas (V2-A) | 0/24 | 24/24 |
| Configuraciones reparadas (V2-A) | 15/24 | 9/24 |

Además, en una ejecución separada de V2-B con prompt guiado por el hallazgo, el modelo preservó 14/24 entradas correctas y registró 1 limpieza inválida y 5 regresiones de disponibilidad. El autor subraya que estos resultados son de tarea estrecha, con un dataset pequeño no auditado de forma independiente, y que no estiman fiabilidad en el mundo real. Los resultados de los formatos GGUF se publican en el repositorio GGUF y no se incluyen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 250 GB solo para pesos, más overhead de activaciones y caché KV; requiere múltiples GPU o nodos.
- Cuantizaciones GGUF: Q8_0 aproximadamente 133 GB, Q5_K_M en torno a 87 GB y Q4_K_M alrededor de 75 GB (estimaciones a partir del recuento de parámetros; no publicadas por el autor).
- GPU recomendadas: para BF16, conjuntos de varias A100 80 GB o H100 80 GB; para Q4_K_M, es posible con 2× A100 80 GB o configuraciones de memoria unificada amplia.
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en ninguna de las cuantizaciones publicadas. Requiere sistemas multi-GPU o plataformas con memoria unificada de gran capacidad.
- Opciones de despliegue: `transformers` (librería declarada); llama.cpp con soporte `mistral3` para los GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints alojados. No se confirma soporte de vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vinci Cyber 123B 1.0 | 125,0 B (denso) | 262.144 (no validado) | Revisión defensiva y remediación de configuración | Modified MIT Mistral AI 2025 | Pesos BF16 y GGUF en Hugging Face |
| Devstral 2 123B Instruct 2512 (padre) | 123 B (denso) | 262.144 | Código e ingeniería de software | Licencia Mistral | Pesos en Hugging Face (FP8 nativo) |
| Modelos de seguridad defensiva de tamaño comparable | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa más relevante es con su modelo base: Vinci Cyber mantiene la puntuación de HumanEval del padre en la ejecución reportada y mejora la contención en la edición, a costa de un rendimiento inferior en reparación sobre V2-A (9/24 frente a 15/24). No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Los resultados publicados provienen de un dataset pequeño (24 pares por conjunto), con una sola ejecución greedy por condición y sin auditoría independiente; no son estimaciones de fiabilidad en producción.
- El rendimiento en reparación no es uniforme: en V2-A el modelo reparó menos que su padre (9/24 frente a 15/24), por lo que la ventaja demostrada se limita a la contención en la edición.
- El prompt influye de forma acusada: con un prompt guiado por el hallazgo se observaron 1 limpieza inválida y 5 regresiones de disponibilidad, además de una preservación menor (14/24).
- El contexto largo de 262.144 tokens no ha sido validado por el autor para este modelo; el entrenamiento y la evaluación usaron entradas mucho más cortas.
- La licencia Modified MIT de Mistral AI 2025 incluye una condición de ingresos que puede restringir el uso comercial en determinados supuestos; conviene revisar el fichero `LICENSE` antes de desplegar.
- No se publican datos sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados, lo que limita la evaluación de riesgos de alucinación y de comportamiento fuera del dominio de seguridad.
- El modelo está pensado para usarse con comprobaciones independientes y revisión humana; no debe aplicarse automáticamente sobre infraestructura en producción sin validación.
- La inferencia en BF16 exige infraestructura multi-GPU; las cuantizaciones GGUF tienen sus propios resultados de tarea, que no son los reportados en la tabla principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0
- GGUF: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0-GGUF
- Resultados de tarea en GGUF: https://huggingface.co/simpledirect/Vinci-Cyber-123B-1.0-GGUF#gguf-task-results
- Modelo base: https://huggingface.co/mistralai/Devstral-2-123B-Instruct-2512
- Fichero de linaje: `MODEL-PROVENANCE.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (en el repositorio del modelo)
