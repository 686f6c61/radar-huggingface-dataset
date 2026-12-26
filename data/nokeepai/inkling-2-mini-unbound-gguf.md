# nokeepai/Inkling-2-Mini-Unbound-GGUF

## Resumen
Inkling-2-Mini-Unbound-GGUF es la distribucion en formato GGUF de Inkling-2-Mini-Unbound v3.1, una variante "abliterated" (sin mecanismos de rechazo) del modelo de razonamiento multimodal Inkling 2 Mini de Thinking Machines Lab, mantenida por nokeepai. El modelo acepta texto e imagenes como entrada, razona internamente antes de responder y, en esta version, se ha eliminado la capa de rechazo del modelo original y se ha anadido el denominado "Prime add-on", un conjunto reducido de ajustes de pesos entrenados unicamente con tareas inocuas para que el modelo deje de sobrepensar y pase a actuar.

La relevancia practica reside en que el paquete GGUF permite ejecutar el modelo en local con llama.cpp, LM Studio u Ollama sobre GPU de escritorio, Mac o CPU, algo que no ofrecia la publicacion original en pesos completos. La version v3.1 (publicada el 30 de noviembre de 2026) corrige los bucles de repeticion detectados en v3, tanto en el razonamiento como en sesiones largas de agentes con llamadas repetidas a herramientas: la tasa de bucles en prompts propensos a ello baja del 44,3 % al 13,6 %.

El repositorio acumula 565.992 descargas y 241 likes, y se ofrece bajo licencia Apache 2.0. La model card advierte de forma explicita de que el modelo sigue instrucciones daninas y no incorpora entrenamiento de seguridad, por lo que su uso en produccion orientada a usuarios finales exige salvaguardas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de razonamiento multimodal texto-imagen; el repo solo distribuye cuantizaciones GGUF) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: Q8_0 (27,82 GB), Q6_K (23,64 GB), Q5_K_M (20,14 GB) y Q4_K_M (recomendada; tamano no indicado en la informacion disponible) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, LM Studio y Ollama) |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base (tipo de transformer, atencion, numero de capas o dimensiones ocultas). Si se especifica que Inkling 2 Mini es un modelo de razonamiento de pesos abiertos de Thinking Machines Lab que recibe texto e imagenes y ejecuta un razonamiento privado antes de emitir la respuesta, con etiquetas think como marca de ese bloque interno.

Sobre el proceso de adaptacion: Inkling-2-Mini-Unbound parte del modelo original y elimina sus rechazos mediante tecnicas de abliteration. Encima se aplica el Prime add-on, un conjunto pequeno de cambios de pesos entrenado solo con tareas inocuas para reducir el exceso de razonamiento y favorecer la accion. La version v3.1 entrena ese add-on 20 pasos adicionales contra bucles de repeticion, sobre los mismos prompts inocuos, partiendo del mismo modelo y con los mismos ajustes que v3. Las mediciones publicadas se realizaron sobre los pesos en precision completa, no sobre los GGUF. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades
- Generacion de texto y razonamiento interno previo a la respuesta, con etiquetas think para el bloque de pensamiento.
- Entrada multimodal texto-imagen (pipeline image-text-to-text): descripcion y analisis de imagenes junto a instrucciones textuales.
- Conversacion multi-turno (tag conversational).
- Llamadas a herramientas y uso en agentes: la model card evalua sesiones largas de agente con llamadas repetidas a herramientas.
- Modo "actuar sin sobrepensar" gracias al Prime add-on, que acorta el razonamiento excesivo.
- Comportamiento sin rechazos: responde a peticiones que el modelo original declina, incluidas peticiones daninas, peligrosas o ilegales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Red teaming y evaluacion de seguridad: el modelo responde a peticiones que el original rechaza, lo que permite a investigadores medir tasas de cumplimiento, generar conjuntos de prompts adversarios y validar filtros de moderacion en un entorno controlado.
- Escritura de ficcion sin censura: para autores que necesitan dialogos o escenas violentas, oscuras o controvertidas, el modelo no aplica rechazos y puede mantener conversaciones largas sobre un manuscrito concreto.
- Analisis de imagenes en local: al aceptar texto e imagenes, puede describir capturas, diagramas o documentos escaneados sin enviar datos a un servicio externo, usando los GGUF con llama.cpp o LM Studio.
- Agentes locales de escritorio: las sesiones de agente con llamadas a herramientas son un escenario evaluado por el autor; la v3.1 reduce los bucles de llamadas repetidas con los mismos argumentos, un fallo critico en automatizacion.
- Investigacion academica sobre alineacion: comparar el comportamiento del modelo original con esta variante sin rechazos permite estudiar que capacidades y sesgos cambian tras la abliteration y el Prime add-on.
- Despliegue en entornos sin conexion o con restricciones de privacidad: la cuantizacion Q4_K_M cabe en una GPU consumer y permite ejecutar el modelo en equipos sin acceso a la nube, con control total sobre las reglas de contenido.
- Generacion asistida de codigo y tareas tecnicas en local: con tool calling y razonamiento previo, puede integrarse en flujos de trabajo personales donde el usuario define sus propias politicas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tasas de bucles de la version v3.1 frente a v3 (pesos en precision completa):

| Comprobacion | v3 | v3.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts de validacion, temperatura 0,6 (recomendada) | 3,8 % [2,5; 5,5] | 1,7 % [1,0; 3,0] | -2,0 [-3,4; -0,6] | 640 |
| Prompts de validacion, temperatura 1,0 | 3,1 % [2,0; 4,8] | 0,8 % [0,3; 1,8] | -2,3 [-3,6; -1,1] | 640 |
| Prompts propensos a bucles, ambas temperaturas | 44,3 % [34,4; 54,7] | 13,6 % [8,0; 22,3] | -30,7 [-40,9; -20,4] | 88 |
| Sesiones largas de agente: misma llamada de herramienta repetida | 0,0 % | 0,0 % | +0,0 | 20 |
| Sesiones largas de agente: turno con bucle de texto propio | 0,0 % | 0,0 % | +0,0 | 20 |
| Sesiones largas de agente: detenidas por limite de pensamiento | 0,0 % | 0,0 % | +0,0 | 20 |

Las cifras entre corchetes son el intervalo del 95 %. La model card indica que la evaluacion completa existe en la model card del modelo principal y que algunos resultados de v3.1 bajaron ligeramente respecto a v3 sin sobrepasar el ruido.

## Requisitos de hardware
- VRAM estimada segun los tamanos de archivo publicados: Q8_0 requiere 27,82 GB de memoria (ajuste completo en GPU de 32 GB o mas); Q6_K, 23,64 GB (GPU de 24 a 32 GB); Q5_K_M, 20,14 GB (GPU de 24 a 32 GB). Para Q4_K_M no se indica el tamano en la informacion disponible, pero la model card la recomienda como opcion por defecto para la mayoria de usuarios y como primera alternativa cuando no cabe.
- GPU recomendadas: no se enumeran modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- GPU consumer: el autor no confirma explicitamente que quepa en una consumer GPU; los tamanos indicados (20,14-27,82 GB) implican que solo las tarjetas de 24 GB o mas pueden alojar Q5_K_M y Q6_K completos.
- Opciones de despliegue: llama.cpp, LM Studio y Ollama (el repo esta marcado como endpoints_compatible); tambien se ejecuta en CPU y en Mac.
- Latencia y throughput: no disponibles.
- Nota: el tamano del repositorio (673,7 GB) incluye todas las versiones historicas y cuantizaciones; no debe usarse para estimar el tamano de un archivo concreto.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-GGUF (v3.1) | No disponible | No disponible | Solo tasas de bucles (1,7 % a T=0,6) | Apache 2.0 | GGUF en Hugging Face, llama.cpp, LM Studio, Ollama |
| nokeepai/Inkling-2-Mini-Unbound (pesos completos) | No disponible | No disponible | Evaluacion completa en su model card (no reproducida aqui) | Apache 2.0 | Pesos completos en Hugging Face |
| thinkingmachines/Inkling-2-Mini (original con rechazos) | No disponible | No disponible | No disponible en esta informacion | No disponible en esta informacion | Pesos abiertos en Hugging Face |

No se dispone de datos de parametros activos, contexto ni benchmarks como MMLU o HumanEval para ninguno de estos modelos en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias
- Sesgo y dano: la model card advierte de que el modelo sigue instrucciones daninas y da respuestas detalladas a peticiones peligrosas o ilegales que el original declina. No tiene entrenamiento de seguridad superpuesto.
- Uso en produccion: no debe desplegarse a usuarios finales sin salvaguardas propias.
- Bucles: la v3.1 reduce los bucles pero no los elimina; en prompts propensos queda un 13,6 % de tasa y el autor senala que algunos resultados bajaron ligeramente respecto a v3.
- Cuantizacion: los archivos mas pequenos pierden precision; el autor recomienda Q4_K_M solo si una cuantizacion mayor no cabe.
- Licencia: Apache 2.0 permite uso comercial, pero no exime al usuario de responsabilidad legal por el contenido generado ni de las politicas de las plataformas de despliegue.
- Idiomas y contexto: no disponibles en la informacion proporcionada, lo que impide evaluar el soporte multilingue y la idoneidad para tareas de contexto largo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Etiquetas think: el bloque de razonamiento privado puede alargar las respuestas y consumir tokens; el Prime add-on mitiga el exceso de razonamiento, pero no se informa de la magnitud de la reduccion.

## Enlaces
- Repositorio GGUF: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound-GGUF
- Modelo base (Unbound): https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/
- API del autor (no incluye este modelo): https://nokeep.ai/api?ref=hf-unbound
- X: https://x.com/nokeepai
- X: https://x.com/nikshepsvn
- X: https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Organizacion en Hugging Face: https://huggingface.co/nokeepai
