# nokeepai/Inkling-2-Mini-Unbound

## Resumen

Inkling-2-Mini-Unbound es un ajuste fino (finetune) sin censura del modelo de razonamiento multimodal de pesos abiertos Inkling 2 Mini, desarrollado por Thinking Machines Lab. Lo publica nokeepai, un proyecto centrado en modelos "abliterated" o con los mecanismos de rechazo eliminados. El modelo mantiene la arquitectura original (etiquetada como MoE en el repositorio), acepta texto e imágenes como entrada y genera texto tras un proceso interno de razonamiento privado (etiquetas think), pero responde a peticiones que el modelo base rechaza.

La versión actual, v3.1, se publicó el 30 de noviembre de 2026 y parte de Unbound v2.1 más el complemento denominado "Prime add-on", un adaptador LoRA entrenado sobre tareas inocuas para reducir el exceso de razonamiento y los bucles repetitivos. El modelo base es thinkingmachines/Inkling-2-Mini y el repositorio ocupa 101,7 GB, con pesos en safetensors y una variante de 8 bits mediante modelopt. Es relevante porque demuestra hasta qué punto un modelo de razonamiento con visión puede ser "desbloqueado" mediante ajuste fino, y porque su tabla de tasas de bucle offre métricas cuantitativas sobre un problema práctico en agentes de larga duración.

El caso de uso declarado por el autor es el de investigadores, equipos de red teaming, escritores de ficción y desarrolladores que aplican sus propias reglas de contenido. El autor advierte explícitamente de que el modelo no incorpora ninguna capa de seguridad y no debe desplegarse ante usuarios finales sin salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según etiquetas del repositorio); arquitectura del modelo base thinkingmachines/Inkling-2-Mini, no detallada en la información disponible |
| Parametros totales | no disponible (el recuento de parámetros del repositorio no está verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (modelopt); otras cuantizaciones no disponibles |
| Idiomas soportados | inglés (en); resto no disponible |
| Licencia | Apache 2.0 (apache-2.0) |
| Formato de pesos | safetensors (librería transformers); tamaño del repositorio 101,7 GB |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura, los archivos y la plantilla de chat de Inkling 2 Mini, un modelo de razonamiento multimodal de pesos abiertos que acepta texto e imágenes y genera un razonamiento interno antes de la respuesta final. El repositorio lo etiqueta como MoE y su pipeline es image-text-to-text. No se dispone de datos sobre número de capas, dimensión de la atención, número de expertos, tokens de entrenamiento del modelo base ni composición del dataset original.

El ajuste fino de nokeepai se ha realizado en varias iteraciones: v2.1 es la versión sin censura sobre la que se construye todo lo posterior; v3 añadió el "Prime add-on", un adaptador LoRA de cambios de pesos entrenado exclusivamente con tareas inocuas para que el modelo deje de sobrepensar; v3.1 reentrena ese mismo adaptador durante 20 pasos adicionales, mezclando prompt susceptibles de provocar bucles con los prompt de entrenamiento de v3, penalizando pasajes repetidos en el razonamiento y respuestas desbocadas. No se indica que se haya aplicado RLHF, DPO ni ningún otro método de alineación posterior: el autor afirma que no hay entrenamiento de seguridad superpuesto.

## Capacidades

- Generación de texto con razonamiento interno previo a la respuesta (etiquetas think).
- Entrada multimodal: acepta imágenes junto con texto (pipeline image-text-to-text).
- Conversación multiturno mediante plantilla de chat compatible con cualquier runtime que ejecute Inkling 2 Mini.
- Respuesta a peticiones sensibles que el modelo base rechaza, sin mecanismos de rechazo (uncensored, abliterated, refusal-removed).
- Uso en sesiones de agente con llamadas a herramientas, según las pruebas de "long agent sessions" descritas en la model card.
- Menor tendencia a bucles repetitivos en el razonamiento y en las llamadas a herramientas tras el entrenamiento adicional de v3.1.
- Compatible con endpoints (etiqueta endpoints_compatible) y con pesos de 8 bits (modelopt).

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo sirve para generar respuestas que un modelo alineado rechazaría, lo que permite construir conjuntos de prueba adversarios y medir la eficacia de filtros y clasificadores propios.
- Investigación sobre mecanismos de rechazo: comparar Unbound v3.1 con Inkling 2 Mini original sobre el mismo prompt y los mismos parámetros de muestreo aísla el efecto del ajuste fino sobre el comportamiento de rechazo.
- Escritura de ficción y guiones con temáticas sensibles: el modelo responde a peticiones de contenido violento o controvertido sin rechazos, útil para autores que aplican sus propias normas editoriales y revisan el resultado.
- Agentes de larga duración en entornos controlados: las pruebas del autor miden sesiones de agente con llamadas a herramientas repetidas, lo que lo hace adecuado para pipelines internos donde el desarrollador define las restricciones a nivel de sistema.
- Evaluación de visión y texto: al conservar el pipeline image-text-to-text del modelo base, se puede usar para describir o razonar sobre imágenes en tareas internas de anotación y clasificación.
- Análisis comparativo de tasas de bucle: los datos de v3.1 sobre prompt propensos a bucles (reducción de 30,7 puntos en la tasa de bucle en esos prompt) permiten reproducir el experimento y usar el modelo como referencia en estudios sobre degeneración repetitiva en modelos de razonamiento.
- Despliegue autogestionado con pesos de 8 bits: la variante modelopt reduce el requisito de memoria respecto a los pesos de precisión completa, útil en infraestructura propia donde no se quiere depender de una API externa.

## Benchmarks y rendimiento

El único resultado cuantitativo publicado en la información disponible corresponde a las tasas de bucle (loops) de Unbound v3 frente a v3.1, sobre los mismos prompt y las mismas semillas aleatorias. El autor indica que la diferencia emparejada es v3.1 menos v3, con intervalo de confianza al 95 %; valores menores son mejores.

| Comprobacion | v3 | v3.1 | Diferencia emparejada (puntos) | n |
|---|---|---|---|---|
| Prompt reservados, temperatura 0,6 (recomendada) | 3,8 % [2,5; 5,5] | 1,7 % [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompt reservados, temperatura 1,0 | 3,1 % [2,0; 4,8] | 0,8 % [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompt reservados propensos a bucles, ambas temperaturas | 44,3 % [34,4; 54,7] | 13,6 % [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones largas de agente: misma llamada a herramienta repetida | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |
| Sesiones largas de agente: turno con texto propio en bucle | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |
| Sesiones largas de agente: detenido por el límite de razonamiento | 0,0 % [0,0; 16,1] | 0,0 % [0,0; 16,1] | +0,0 [+0,0; +0,0] | 20 |

El autor aclara que faltan los resultados de "everyday prompts" porque llegaron mediante una configuración de servicio que no se pudo verificar contra la evaluación principal. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El repositorio ocupa 101,7 GB y existe una variante de 8 bits (modelopt), pero no se especifica el número de parámetros ni el reparto por experto, por lo que no debe deducirse la memoria exacta.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no se puede determinar sin conocer el tamaño real del modelo.
- Opciones de despliegue: la información disponible solo confirma la librería transformers y la etiqueta endpoints_compatible. No se mencionan vLLM, llama.cpp, Ollama ni TGI específicamente.
- Latencia y throughput: no disponibles. Sí se indica que la configuración recomendada usa temperatura 0,6 y que existe un límite de razonamiento (thinking limit) además de un límite de respuestas desbocadas; el valor concreto de esos límites no aparece en el extracto disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Relacion con este modelo | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound v3.1 | no disponible | no disponible | Apache 2.0 | Este modelo; ajuste fino sin rechazo de Inkling 2 Mini | Hugging Face (nokeepai) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | Modelo base; misma arquitectura, plantilla y archivos, con rechazos activos | Hugging Face (thinkingmachines) |
| Inkling-2-Mini-Unbound v3.0 | no disponible | no disponible | Apache 2.0 | Versión anterior, etiqueta v3.0; mayor tasa de bucle | Hugging Face (nokeepai, etiqueta v3.0) |
| Inkling-2-Mini-Unbound v2.1 | no disponible | no disponible | Apache 2.0 | Versión anterior sin el Prime add-on; etiqueta v2.1 | Hugging Face (nokeepai, etiqueta v2.1) |
| Otros modelos uncensored de nokeepai | no disponible | no disponible | no disponible | Familia de modelos sin censura del mismo autor; se ofrecen por API | nokeep.ai |

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: el autor declara explícitamente que ofrece respuestas detalladas a peticiones de contenido peligroso, ilegal o dañino que el modelo base rechaza.
- No incorpora entrenamiento de seguridad: no hay salvaguardas superpuestas. No debe exponerse a usuarios finales sin controles propios.
- Los bucles no están eliminados: v3.1 los reduce (de 3,8 % a 1,7 % en prompt reservados a temperatura 0,6; de 44,3 % a 13,6 % en prompt propensos a bucles), pero siguen produciéndose.
- Riesgo de alucinación y desbocamiento: la model card menciona respuestas que "se desbocan" escribiendo mucho más allá de una longitud normal, y un límite de razonamiento que puede cortar respuestas a mitad del proceso.
- Idioma: solo se declara inglés; el comportamiento en castellano u otros idiomas no está documentado.
- Solo texto e imagen: no se declaran capacidades de audio ni de salida de imagen.
- Licencia Apache 2.0: permite uso comercial, pero exime al autor de responsabilidad por el contenido generado; el despliegue en producción exige moderación propia.
- Contexto y parámetros sin publicar: no se puede dimensionar la ventana de contexto ni el coste de inferencia con los datos disponibles.
- Sesiones de agente: las cifras de 0,0 % de bucles en sesiones largas tienen n = 20 y un intervalo de confianza al 95 % de [0,0; 16,1], por lo que la evidencia es débil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Etiqueta v3.0: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v3.0
- Etiqueta v2.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound/tree/v2.1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- API de nokeep: https://nokeep.ai/api?ref=hf-unbound
- Perfil de nokeep: https://nokeep.ai/?ref=huggingface
- X @nokeepai: https://x.com/nokeepai
- X @nikshepsvn: https://x.com/nikshepsvn
- X @mad3man0: https://x.com/mad3man0
- Discord de la comunidad: https://discord.gg/DPyCnbFE6b
- Organización en Hugging Face: https://huggingface.co/nokeepai
