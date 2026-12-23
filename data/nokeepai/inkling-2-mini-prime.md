# nokeepai/Inkling-2-Mini-Prime

## Resumen

Inkling-2-Mini-Prime v1.1 es un ajuste fino (finetune) del modelo de razonamiento multimodal con pesos abiertos Inkling-2-Mini, desarrollado por Thinking Machines Lab y adaptado por nokeep. Mantiene exactamente la misma arquitectura, ficheros y plantilla de chat que el modelo base, por lo que funciona como reemplazo directo ("drop-in replacement") en cualquier pipeline que ya ejecute Inkling-2-Mini. Su pipeline declarado es image-text-to-text, con etiquetas que indican arquitectura MoE (mixture of experts) y modo de razonamiento con etiquetas think.

El objetivo del ajuste es reducir el "sobrepensamiento": el modelo produce razonamiento interno mas corto y decisivo, escribe codigo en lugar de limitarse a describirlo, y en la version v1.1 reduce la tendencia a entrar en bucles (repeticion de fragmentos de texto o de llamadas identicas a herramientas) respecto a v1.0. El cambio se implementa mediante un unico paso adicional de entrenamiento sobre un conjunto de tareas inofensivas, aplicado como adaptador LoRA, sin modificar el resto del modelo.

Es relevante ahora porque aborda un fallo practico frecuente en modelos de razonamiento desplegados en agentes de larga duracion: sesiones de decenas o cientos de miles de tokens donde el modelo repite el mismo bloque de razonamiento o invoca la misma herramienta con los mismos argumentos hasta agotar el limite de pensamiento. La licencia Apache 2.0 y el formato safetensors con cuantizacion de 8 bits (modelopt) facilitan su integracion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con razonamiento interno; familia inkling2_loop |
| Parametros totales | no disponible (el recuento no esta verificado; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones de agentes usan sesiones de 30k, 80k y 110k tokens) |
| Tipos de cuantizacion | 8-bit (modelopt); existen ficheros GGUF comprimidos mencionados en la model card |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); GGUF disponible como opcion comprimida |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base thinkingmachines/Inkling-2-Mini: un transformer con mezcla de expertos (MoE) que procesa texto e imagenes y ejecuta razonamiento interno antes de emitir la respuesta visible, usando etiquetas think. La model card no detalla numero de tokens de entrenamiento, composicion del dataset ni si el base uso RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada.

El ajuste de nokeep consiste en un "Prime add-on": un conjunto pequeno de cambios de pesos implementado como adaptador LoRA, entrenado exclusivamente sobre tareas inofensivas. No se modifico ningun otro componente. La version v1.1 amplia ese adaptador con 20 pasos adicionales de entrenamiento orientados especificamente a los bucles de repeticion. Los resultados declarados comparan v1.0 y v1.1 con semillas y prompts identicos: en prompts reservados a temperatura 0.6 la tasa de bucles baja de 1.6% a 0.8% (diferencia pareada -0.8 puntos, intervalo 95% [-1.9, +0.2], n=640); a temperatura 1.0 baja de 1.2% a 0.2% (-1.1 puntos [-2.0, -0.3]); en prompts propensos a bucles baja de 19.3% a 4.5% (-14.8 puntos [-23.9, -6.8], n=88). En sesiones de agente largas, la repeticion de la misma llamada a herramienta pasa de 5.6% a 2.8% (-2.8 puntos [-8.3, +2.8], n=72), intervalo que incluye cero, por lo que el autor no afirma que v1.1 lo resuelva. Un criterio de publicacion predefinido no se cumplio del todo: una metrica de release quedo por debajo de v1.0 mas alla del ruido, y el autor lo declara explicitamente.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento interno (etiquetas think) y respuesta posterior.
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Generacion de codigo: el ajuste prioriza escribir codigo ejecutable frente a describirlo.
- Soporte de tool calling y function calling, orientado a agentes que encadenan llamadas a herramientas.
- Razonamiento multi-paso en sesiones largas de agente (evaluado con contextos de 30k, 80k y 110k tokens).
- Conversacion multi-turno con plantilla de chat compatible con la del modelo base.
- Capacidades multilingues limitadas al ingles (unico idioma declarado).
- Endpoints compatibles (etiqueta endpoints_compatible) para despliegue como servicio.

## Casos de uso

- Depuracion automatica multi-paso en agentes de codigo: el modelo encadena lecturas de ficheros, ejecucion de tests y edicion hasta cerrar el fallo, con menos probabilidad de quedarse en bucle que v1.0 (tasa de bucles en prompts propensos reducida de 19.3% a 4.5%).
- Asistentes de desarrollo integrados en IDE: genera parches y codigo real en lugar de explicaciones, con razonamiento interno mas corto que reduce la latencia percibida.
- Pipelines de CI/CD con agentes: la compatibilidad de plantilla de chat y ficheros con Inkling-2-Mini permite sustituir el modelo sin cambiar la infraestructura.
- Analisis de capturas y diagramas tecnicos: al aceptar imagen y texto, puede interpretar diagramas de arquitectura o errores en pantalla y proponer cambios de codigo.
- Atencion tecnica multi-turno con herramientas: soporta tool calling para consultar documentacion o sistemas internos durante conversaciones largas.
- Sesiones de agente de larga duracion (30k-110k tokens): pensado para tareas donde el contexto crece y el riesgo de repetir llamadas identicas a herramientas es alto.
- Generacion de planes de build y arquitectura: aunque es el tipo de prompt mas propenso a bucles, v1.1 reduce esa tasa de forma medible en prompts reservados.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos cuantitativos disponibles son las tasas de bucles comparando v1.0 y v1.1:

| Comprobacion | Prime v1.0 | Prime v1.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0.6 | 1.6% [0.8, 2.9] | 0.8% [0.3, 1.8] | -0.8 [-1.9, +0.2] | 640 |
| Prompts reservados, temperatura 1.0 | 1.2% [0.6, 2.5] | 0.2% [0.0, 0.9] | -1.1 [-2.0, -0.3] | 640 |
| Prompts reservados propensos a bucles, ambas temperaturas | 19.3% [12.4, 28.8] | 4.5% [1.8, 11.1] | -14.8 [-23.9, -6.8] | 88 |
| Sesiones de agente largas: misma llamada a herramienta repetida | 5.6% [2.2, 13.4] | 2.8% [0.8, 9.6] | -2.8 [-8.3, +2.8] | 72 |
| Sesiones de agente largas: turno con texto en bucle | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |
| Sesiones de agente largas: corte por limite de pensamiento | 0.0% [0.0, 5.1] | 0.0% [0.0, 5.1] | +0.0 [+0.0, +0.0] | 72 |

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar de razonamiento, codigo o matematicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de parametros no esta verificado y la model card advierte explicitamente de no inferir tamano de pesos ni VRAM a partir de el. El repositorio ocupa 39.7 GB, lo que da una cota superior del almacenamiento en pesos de alta precision, no de la memoria necesaria en ejecucion.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no se puede determinar sin el numero de parametros; los ficheros GGUF comprimidos mencionados en la model card son la via prevista para reducir la huella.
- Opciones de despliegue: transformers (libreria declarada), ficheros GGUF para runtimes compatibles, y endpoints compatibles segun la etiqueta endpoints_compatible. No se confirma soporte especifico de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible. El ajuste reduce la longitud del razonamiento interno, lo que deberia reducir el tiempo hasta la primera respuesta visible, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime v1.1 | no disponible | no disponible | Tasas de bucles: 0.8% en prompts reservados a T=0.6; 4.5% en prompts propensos | apache-2.0 | Hugging Face (nokeepai/Inkling-2-Mini-Prime) |
| Inkling-2-Mini (base) | no disponible | no disponible | Modelo de referencia; sin datos de bucles publicados en esta informacion | no disponible en esta ficha | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| Inkling-2-Mini-Prime v1.0 | no disponible | no disponible | Tasas de bucles: 1.6% (T=0.6); 19.3% en prompts propensos | apache-2.0 | Version anterior del mismo repositorio |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no es "sin censura": rechaza peticiones sensibles aproximadamente con la misma frecuencia que el original, y v1.1 es ligeramente mas cauteloso que v1.0 en solicitudes sensibles.
- Los bucles no se eliminan por completo: v1.1 los reduce, pero siguen ocurriendo. En sesiones de agente largas la mejora en llamadas repetidas a herramientas no es estadisticamente concluyente (intervalo pareado que incluye cero).
- Los bucles provienen del modelo, no de la cuantizacion: los pesos en precision completa tambien los producen.
- Un criterio de publicacion predefinido no se cumplio en su totalidad: una metrica de release quedo por debajo de v1.0 mas alla del ruido, y el autor lo declara.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Riesgo de alucinacion: no se publican evaluaciones de veracidad ni de tasas de alucinacion.
- Recuento de parametros no verificado: no se debe planificar memoria de GPU a partir de el.
- Las evaluaciones de bucles usan prompts reservados y semillas fijas, pero los intervalos de confianza son amplios en las muestras pequenas (n=72 y n=88).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones de campo de uso, pero conviene revisar las obligaciones de la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- API del autor: https://nokeep.ai/api?ref=hf-prime
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Grafico de tasas de bucles v1.0 vs v1.1: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/loops_prime_v31.png
- Banner del modelo: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/resolve/main/charts/banner_prime_v31.png
