# nokeepai/Inkling-2-Mini-Unbound

## Resumen

Inkling-2-Mini-Unbound es un ajuste fino (finetune) del modelo de razonamiento multimodal Inkling 2 Mini de Thinking Machines Lab, publicado por el usuario nokeepai bajo licencia Apache 2.0. Se trata de una variante "abliterated" o "refusal-removed": el autor ha eliminado el entrenamiento de seguridad del modelo original para que responda a peticiones que la versión base rechaza. La arquitectura, los ficheros y la plantilla de chat son idénticos a los del modelo base, por lo que cualquier infraestructura que ejecute Inkling 2 Mini puede ejecutar Unbound sin cambios.

El modelo es de tipo Mixture of Experts (MoE), con 26.388 millones de parámetros totales, y procesa entradas de texto e imagen (pipeline image-text-to-text). Incorpora un modo de "pensamiento" privado antes de emitir la respuesta final, herencia directa del modelo base. La versión actual es la v3.1 (publicada el 30 de noviembre de 2026), que añade el denominado "Prime add-on", un adaptador LoRA entrenado únicamente con tareas inocuas para reducir la tendencia del modelo a entrar en bucles repetitivos, tanto en el razonamiento como en sesiones de agente largas.

La relevancia de esta ficha radica en dos factores: por un lado, documenta un caso de eliminación de rechazos sobre un modelo de razonamiento reciente; por otro, la v3.1 introduce una metodología de evaluación de bucles (loop rate) con intervalos de confianza pareados, un enfoque poco habitual en finetunes comunitarios. El modelo está pensado para investigadores, equipos de red teaming, escritores de ficción y desarrolladores que operan sistemas bajo sus propias reglas de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal texto-imagen (tag `inkling2_loop`) |
| Parametros totales | 26.388.646.440 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (tag `modelopt`); cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Thinking Machines Inkling-2-Mini: un transformer con mezcla de expertos (MoE) que acepta entradas multimodales de texto e imagen y opera con un modo de razonamiento interno ("thinking") antes de generar la respuesta. El pipeline declarado es image-text-to-text, y la etiqueta `inkling2_loop` sugiere una variante arquitectónica orientada a la gestión de bucles de razonamiento. No se dispone de información sobre el número de parámetros activos por token, la longitud de contexto ni la composición del dataset de preentrenamiento del modelo base.

El proceso de ajuste del autor consta de dos fases. La primera produce el modelo "uncensored" (v2.1), en el que se eliminan los rechazos mediante técnicas de abliteration sobre los pesos. La segunda, denominada "Prime add-on", es un adaptador LoRA entrenado exclusivamente con prompts inocuos y orientado a corregir el exceso de razonamiento y los bucles repetitivos. En la v3.1 este adaptador se entrenó durante 20 pasos adicionales sobre prompts propensos a bucles, penalizando pasajes repetidos en el pensamiento y respuestas descontroladas, mezclados con los prompts de entrenamiento de la v3 para no degradar el resto de comportamientos. El adaptador es único (no se apilan varios) y parte siempre del mismo modelo v2.1. No se documenta el uso de RLHF o DPO en el proceso.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento privado antes de la respuesta final.
- Procesamiento de imágenes junto con texto (image-text-to-text).
- Respuesta a peticiones sensibles, peligrosas o ilegales que el modelo base rechaza, sin capa de seguridad superpuesta.
- Soporte de tool calling y function calling, con sesiones de agente multi-paso (el autor documenta sesiones con historiales de 30k tokens).
- Capacidad multilingüe limitada al inglés según la model card.
- Reducción de bucles repetitivos en el razonamiento y en las llamadas a herramientas respecto a la v3 (tasas medidas, ver benchmarks).
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo permite generar contenido que el base rechaza, lo que lo hace útil para probar filtros, clasificadores y salvaguardas de otros sistemas desplegados en producción.
- Investigación sobre alineación y abliteration: sirve para estudiar qué comportamientos se pierden o se conservan al eliminar el entrenamiento de rechazo, comparando directamente con Inkling-2-Mini.
- Escritura de ficción sin restricciones: para autores que necesitan narrativa con violencia, contenido adulto o temas delicados sin que el modelo interrumpa la generación con negativas.
- Agentes autónomos controlados por el desarrollador: gracias al soporte de tool calling y a la reducción de bucles de la v3.1, puede integrarse en pipelines internos donde el operador aplica sus propias reglas de contenido y monitoriza las llamadas a herramientas.
- Asistentes multimodales internos: al aceptar texto e imagen, puede emplearse en herramientas de análisis de documentos o capturas dentro de entornos privados donde no se requiere moderación automática.
- Generación de datos sintéticos para entrenamiento: útil para producir corpus que incluyan temáticas que los modelos alineados evitan, siempre que el equipo asuma la responsabilidad legal y ética del dataset resultante.
- Despliegue en infraestructura propia con cuantización 8-bit: el tag `modelopt` y el soporte de transformers permiten servirlo en entornos controlados sin depender de APIs externas.

## Benchmarks y rendimiento

El autor publica únicamente métricas de bucles (loop rate) comparando v3 con v3.1 sobre prompts retenidos, con intervalos de confianza al 95% y diferencia pareada:

| Prueba | Unbound v3 | Unbound v3.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts retenidos, temperatura 0,6 | 3,8% [2,5; 5,5] | 1,7% [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompts retenidos, temperatura 1,0 | 3,1% [2,0; 4,8] | 0,8% [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompts propensos a bucles, ambas temperaturas | 44,3% [34,4; 54,7] | 13,6% [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: turno con texto en bucle | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |
| Sesiones de agente largas: corte por límite de pensamiento | 0,0% [0,0; 16,1] | 0,0% [0,0; 16,1] | +0,0 | 20 |

El autor indica que las sesiones de agente mostraron demasiadas pocas repeticiones para demostrar mejora y no reclama que la v3.1 corrija los bucles en llamadas a herramientas. No se han publicado resultados de benchmarks de razonamiento (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 26,4 mil millones de parámetros en safetensors, en FP16 se requieren aproximadamente 53 GB de VRAM solo para pesos; en 8-bit (cuantización soportada vía modelopt) baja a unos 27 GB, más overhead de activaciones y caché KV.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para FP16; una RTX 4090 (24 GB) no es suficiente en 8-bit sin offloading, y en 4-bit (no documentado oficialmente) quedaría al límite.
- Cabe en GPU de consumo: solo con cuantizaciones agresivas no documentadas y offloading a RAM; no es un modelo apto para GPU de consumo estándar.
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles; no se documenta soporte explícito de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Rechazos |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound v3.1 | 26,4 mil M (MoE) | no disponible | texto + imagen | Apache 2.0 | eliminados |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | texto + imagen | no disponible | presentes |
| Otras variantes abliterated de la familia Inkling | no disponible | no disponible | texto + imagen | no disponible | eliminados |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: proporciona respuestas detalladas a peticiones de contenido peligroso, ilegal o dañino que el modelo base rechaza. No debe desplegarse ante usuarios finales sin salvaguardas propias.
- No tiene entrenamiento de seguridad superpuesto; el autor lo advierte explícitamente en la model card.
- Los bucles no están eliminados: la v3.1 los reduce (de 3,8% a 1,7% en prompts retenidos a temperatura 0,6), pero siguen produciéndose, y en sesiones de agente largas no se ha demostrado mejora.
- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es un riesgo inherente a los modelos de razonamiento sin verificación externa.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad legal sobre el contenido generado; la licencia no exime de cumplir la normativa aplicable sobre contenido dañino.
- El modelo base es de Thinking Machines Lab; conviene revisar los términos del modelo original antes de un despliegue comercial.
- La model card advierte de que las métricas de bucles se obtuvieron con prompts y semillas concretos; la reproducibilidad en otros dominios no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión v3.0: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v3.0
- Versión v2.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v2.1
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
