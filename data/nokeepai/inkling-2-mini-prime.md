# nokeepai/Inkling-2-Mini-Prime

## Resumen

Inkling-2-Mini-Prime es un ajuste fino (finetune) del modelo de razonamiento multimodal Inkling-2-Mini, desarrollado por Thinking Machines Lab y publicado por el usuario nokeepai (nokeep.ai). El modelo parte de los pesos originales y aplica un paso adicional de entrenamiento denominado "Prime add-on", un adaptador LoRA entrenado exclusivamente sobre tareas consideradas inocuas, con el objetivo de reducir el exceso de razonamiento privado y hacer que el modelo responda de forma mas breve y decisiva, escribiendo codigo en lugar de solo describirlo. La version aqui documentada es la v1.1, que incide en la reduccion de bucles repetitivos respecto a la v1.0.

Arquitectonicamente se trata de un transformer de tipo mezcla de expertos (MoE) con capacidad de entrada texto-imagen y decodificacion con etiquetas think para el razonamiento interno. Cuenta con 26.388.646.440 parametros totales segun los pesos en safetensors, un repositorio de 39,7 GB y licencia Apache 2.0. Es relevante ahora porque ofrece un reemplazo directo del modelo base (misma arquitectura, mismos ficheros y misma plantilla de chat), lo que permite sustituirlo sin cambios en el pipeline de inferencia.

El modelo esta pensado para agentes y trabajo multi-turno, donde completa depuraciones de varios pasos en lugar de estancarse, y para usuarios que quieren reducir la latencia asociada al razonamiento. No es un modelo sin censura: rechaza peticiones con una frecuencia similar al original, y la v1.1 es ligeramente mas cauta en solicitudes sensibles que la v1.0. El idioma declarado es unicamente el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), multimodal imagen-texto |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las sesiones de agente documentadas alcanzan 110k tokens) |
| Tipos de cuantizacion | 8-bit (modelopt); existen ficheros GGUF comprimidos |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Tipo de ajuste | finetune con adaptador LoRA ("Prime add-on") |
| Biblioteca | transformers |
| Tamano del repositorio | 39,7 GB |
| Etiquetas | reasoning, moe, conversational, endpoints_compatible |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini de Thinking Machines Lab: un transformer de mezcla de expertos que procesa entradas de texto e imagen y emplea un modo de razonamiento privado (etiquetas think) antes de emitir la respuesta visible. El ajuste Prime no modifica la arquitectura, los ficheros ni la plantilla de chat; unicamente anade un conjunto reducido de cambios de pesos mediante un adaptador LoRA entrenado sobre tareas inocuas. La v1.1 entrena ese adaptador 20 pasos adicionales orientados especificamente a mitigar bucles.

Los bucles se definen en la model card como respuestas cuyo razonamiento o texto repite un fragmento de 32 palabras tres veces, o una frase de 30 palabras veinte veces, o que alcanzan el limite de razonamiento privado. Segun la documentacion, los bucles provienen del propio modelo y no de la compresion GGUF, ya que los pesos a plena precision tambien los presentan. No se detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado (etiquetas think) antes de responder.
- Capacidad multimodal imagen-texto: acepta imagenes junto con texto como entrada.
- Generacion de codigo, con enfasis en escribir codigo ejecutable en lugar de solo describirlo.
- Razonamiento multi-paso y trabajo en sesiones de agente largas (documentadas hasta 110k tokens).
- Uso de herramientas (tool calling) en sesiones de agente, con soporte para llamadas repetidas.
- Conversacion multi-turno.
- Capacidad de razonamiento reducida respecto al base, orientada a respuestas mas breves y decisivas.
- Soporte unicamente en ingles.

## Casos de uso

- Agentes de depuracion de codigo: el modelo completa tareas de depuracion de varios pasos en lugar de estancarse, lo que lo hace adecuado para agentes que iteran sobre errores y ejecutan correcciones.
- Asistentes de programacion en produccion: al escribir codigo en lugar de solo describirlo, puede integrarse en flujos donde se espera salida ejecutable directamente.
- Sesiones de agente de contexto largo: soporta conversaciones de hasta 110k tokens documentadas, util para tareas que acumulan mucho historial, como refactorizaciones extensas o auditorias de repositorios.
- Automatizacion con tool calling: su capacidad de invocar herramientas de forma repetida lo hace apto para pipelines que consultan APIs o ejecutan comandos de forma encadenada.
- Analisis de imagenes con texto: al ser un modelo image-text-to-text, puede emplearse para describir o razonar sobre capturas, diagramas o documentacion visual combinada con instrucciones textuales.
- Reduccion de latencia en asistentes conversacionales: el ajuste Prime acorta el razonamiento privado, lo que resulta util en aplicaciones interactivas donde el tiempo de espera del modo think es un cuello de botella.
- Sustitucion directa en infraestructuras existentes: al compartir arquitectura, ficheros y plantilla de chat con Inkling-2-Mini, puede desplegarse como reemplazo sin cambios en el pipeline.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si incluye una evaluacion especifica de tasas de bucle comparando la v1.0 con la v1.1:

| Comprobacion | Prime v1.0 | Prime v1.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0,6 | 1,6% [0,8; 2,9] | 0,8% [0,3; 1,8] | -0,8 [-1,9; +0,2] | 640 |
| Prompts reservados, temperatura 1,0 | 1,2% [0,6; 2,5] | 0,2% [0,0; 0,9] | -1,1 [-2,0; -0,3] | 640 |
| Prompts propensos a bucles, ambas temperaturas | 19,3% [12,4; 28,8] | 4,5% [1,8; 11,1] | -14,8 [-23,9; -6,8] | 88 |
| Sesiones largas de agente: misma llamada de herramienta repetida | 5,6% [2,2; 13,4] | 2,8% [0,8; 9,6] | -2,8 [-8,3; +2,8] | 72 |
| Sesiones largas de agente: turno con texto en bucle | 0,0% [0,0; 5,1] | 0,0% [0,0; 5,1] | +0,0 [+0,0; +0,0] | 72 |
| Sesiones largas de agente: detenido en el limite de razonamiento | 0,0% [0,0; 5,1] | 0,0% [0,0; 5,1] | +0,0 [+0,0; +0,0] | 72 |

La propia model card senala que la regla de publicacion no se cumplio del todo: la tasa de bucles en prompts reservados bajo (-0,9 puntos [-1,6; -0,2], fuera del ruido), pero una metrica de publicacion quedo por debajo de la v1.0 mas alla del ruido, y la version se publico declarandolo. No se aportan resultados de benchmarks de razonamiento o codigo en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 26.388 millones de parametros, en precision 8-bit se requieren aproximadamente 26-30 GB de VRAM solo para los pesos, mas memoria para el contexto; en cuantizaciones GGUF mas agresivas (4-bit) puede reducirse a unos 14-16 GB, aunque no se especifican los niveles exactos en la informacion disponible.
- GPU recomendadas: A100 (40/80 GB) o H100 para precision completa o 8-bit con contexto largo; en consumer, una RTX 4090 (24 GB) puede alojar versiones cuantizadas en 4-bit, no asi los pesos en 8-bit completos.
- Cabe en consumer GPU solo en cuantizaciones GGUF reducidas; no en 8-bit ni en precision completa.
- Opciones de despliegue: transformers (biblioteca declarada), vLLM, llama.cpp u Ollama para GGUF; la etiqueta endpoints_compatible sugiere compatibilidad con endpoints de inferencia gestionados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-Prime v1.1 | 26,39B | no disponible (sesiones hasta 110k) | Apache 2.0 | Finetune LoRA del base, reduce bucles y razonamiento excesivo |
| Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Modelo original de Thinking Machines Lab, razona mas y mas lento |
| Inkling-2-Mini-Prime v1.0 | 26,39B | no disponible | Apache 2.0 | Version anterior, con mas bucles que v1.1 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo sin censura: rechaza solicitudes con una frecuencia similar al original, y la v1.1 es ligeramente mas cauta en peticiones sensibles que la v1.0.
- Sigue presentando bucles ocasionales: la v1.1 los reduce pero no los elimina, especialmente en prompts de codigo, arquitectura y planes de construccion.
- Las llamadas repetidas de herramienta en sesiones largas no mejoran de forma estadisticamente concluyente (intervalo de la diferencia pareada incluye el cero).
- Una metrica de publicacion quedo por debajo de la v1.0 mas alla del ruido, segun reconoce la propia model card.
- Idioma limitado al ingles; no se declara soporte multilingue.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones del modelo base de Thinking Machines Lab.
- El limite de razonamiento privado puede truncar respuestas en tareas muy complejas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Version v1.0: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime/tree/v1.0
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Sitio del autor: https://nokeep.ai/?ref=huggingface
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
