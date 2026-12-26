# nokeepai/Inkling-2-Mini-Prime

## Resumen

Inkling-2-Mini-Prime es un ajuste fino (finetune) del modelo de razonamiento multimodal de pesos abiertos Inkling-2-Mini, desarrollado por Thinking Machines Lab y adaptado por nokeep. El modelo base es un transformer con mezcla de expertos (MoE) que acepta texto e imagenes como entrada y genera texto con razonamiento interno en fases separadas antes de responder, orientado a agentes y tareas de varios turnos. Prime mantiene la misma arquitectura, los mismos archivos y la misma plantilla de chat que Inkling-2-Mini, de modo que es una sustitucion directa en cualquier pipeline que ya ejecute el modelo base.

La contribucion de nokeep es una unica etapa adicional de entrenamiento con un adaptador LoRA sobre tareas sin contenido sensible, denominada Prime add-on, que busca reducir el sobre-razonamiento, acortar la fase de pensamiento y favorecer que el modelo escriba codigo en lugar de limitarse a describirlo. La version v1.1 amplia ese adaptador durante 20 pasos adicionales para atacar los bucles de repeticion detectados en v1.0, tanto en bloques de pensamiento como en llamadas repetidas a herramientas en sesiones largas.

El modelo se publica con licencia Apache 2.0, en formato safetensors y en una variante cuantizada a 8 bits (modelopt), con un repositorio de 39,7 GB. Tiene 1989 descargas y 26 likes en Hugging Face y esta etiquetado como compatible con endpoints. Su relevancia actual radica en que reduce la latencia asociada al pensamiento extenso del modelo base manteniendo su comportamiento de razonamiento multimodal y su licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), tipo `inkling2_loop` |
| Parametros totales | no disponible (recuento de parametros sin verificar; no se infiere del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (las sesiones de agente evaluadas parten de 30k, 80k y 110k tokens, lo que implica soporte de al menos 110k tokens) |
| Tipos de cuantizacion | 8-bit (modelopt) entre las etiquetas del repositorio; tambien se mencionan archivos GGUF comprimidos |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Datos adicionales del repositorio: ID `nokeepai/Inkling-2-Mini-Prime`, pipeline `image-text-to-text`, modelo base `thinkingmachines/Inkling-2-Mini`, creado el 2026-11-26 y actualizado el 2026-12-26, tamano del repositorio 39,7 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Inkling-2-Mini: un transformer con mezcla de expertos (tag `moe`) y un tipo de arquitectura especifico denominado `inkling2_loop`, que procesa entradas de texto e imagen y produce una fase de razonamiento interno (pensamiento) antes de la respuesta visible, gestionada mediante etiquetas think y una plantilla de chat propia. El adaptador Prime se aplica sobre los pesos del modelo base sin modificar la topologia, el tamano de la ventana de contexto ni el esquema de archivos.

El proceso de ajuste consiste en una unica etapa adicional sobre un conjunto pequeno de cambios de pesos (un adaptador LoRA) entrenado exclusivamente con tareas sin contenido sensible. Para v1.1 el adaptador se entreno 20 pasos mas, dirigidos especificamente a suprimir bucles: repeticiones de un fragmento de 32 palabras tres veces, de una frase de 30 palabras veinte veces, agotamiento del limite de pensamiento y llamadas identicas a la misma herramienta en sesiones largas de agente. No se modifico ningun otro elemento del modelo y las recomendaciones de ajuste (por ejemplo, temperatura 0,6) son las mismas que las de la version base.

## Capacidades

- Generacion de texto y razonamiento en fases separadas, con modo de pensamiento privado y limite configurable de tokens de pensamiento.
- Comprension de imagenes combinada con texto (pipeline `image-text-to-text`): respuesta a preguntas sobre imagenes y entradas multimodales.
- Generacion de codigo, con enfasis declarado en escribir codigo ejecutable en lugar de describirlo.
- Llamada a herramientas y funciones (tool calling), con soporte para sesiones de agente de multiples pasos.
- Razonamiento multi-turno y tareas de depuracion de varios pasos en agentes.
- Capacidad multilingue limitada al ingles (`language: en`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con la plantilla de chat de Inkling-2-Mini.
- Menor tendencia a bucles de repeticion que la version v1.0 (reduccion de 19,3 % a 4,5 % en avisos propensos a bucles a temperatura 1,0, segun los datos del autor).
- No es un modelo sin censura: rechaza solicitudes sensibles con una frecuencia similar a la del modelo original.

## Casos de uso

- Sesiones de agente de largo alcance: el modelo gestiona conversaciones que parten de 30k, 80k y 110k tokens y completa tareas de depuracion en varios pasos sin bloquearse, reduciendo las llamadas repetidas a herramientas.
- Escritura de codigo en herramientas de desarrollo: genera parches y ficheros de codigo reales a partir de prompts de arquitectura o construccion, con una tasa de bucles del 0,8 % a temperatura 0,6 en prompts reservados.
- Agentes de codigo en integracion continua: el soporte de tool calling permite conectar el modelo a editores, compiladores y ejecutores de pruebas dentro de pipelines automatizados.
- Asistencia multimodal sobre documentos e imagenes: con el pipeline `image-text-to-text` puede responder preguntas sobre capturas, diagramas o figuras incluidas en una conversacion.
- Atencion al cliente tecnica en ingles: la combinacion de contexto de al menos 110k tokens y razonamiento multi-turno permite mantener historiales largos de incidencias con datos de herramientas.
- Asistentes de analisis y planificacion: para tareas de plan de construccion y arquitectura, donde v1.0 fallaba por repeticion, v1.1 reduce el riesgo de agotar el presupuesto de pensamiento.
- Evaluacion comparativa de razonamiento en investigacion: al compartir arquitectura con Inkling-2-Mini, sirve para medir el efecto de un ajuste LoRA minimo sobre la calidad y la latencia del razonamiento visible frente al pensamiento original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos aportados por el autor son las tasas de bucles de la comparacion entre Prime v1.0 y Prime v1.1, con diferencias pareadas e intervalos de confianza del 95 %:

| Prueba | Prime v1.0 | Prime v1.1 | Diferencia pareada (puntos) | n |
|---|---|---|---|---|
| Prompts reservados, temperatura 0,6 (recomendada) | 1,6 % [0,8; 2,9] | 0,8 % [0,3; 1,8] | -0,8 [-1,9; +0,2] | 640 |
| Prompts reservados, temperatura 1,0 | 1,2 % [0,6; 2,5] | 0,2 % [0,0; 0,9] | -1,1 [-2,0; -0,3] | 640 |
| Prompts reservados propensos a bucles, ambas temperaturas | 19,3 % [12,4; 28,8] | 4,5 % [1,8; 11,1] | -14,8 [-23,9; -6,8] | 88 |
| Sesiones largas de agente: llamada identica repetida a herramienta | 5,6 % [2,2; 13,4] | 2,8 % [0,8; 9,6] | -2,8 [-8,3; +2,8] | 72 |
| Sesiones largas de agente: turno con texto en bucle (sin contar llamadas a herramientas) | 0,0 % [0,0; 5,1] | 0,0 % [0,0; 5,1] | +0,0 [+0,0; +0,0] | 72 |
| Sesiones largas de agente: detenido en el limite de pensamiento | 0,0 % [0,0; 5,1] | 0,0 % [0,0; 5,1] | +0,0 [+0,0; +0,0] | 72 |

Definiciones del autor: un bucle es una respuesta cuyo pensamiento o texto repite un fragmento de 32 palabras tres veces, repite una frase de 30 palabras veinte veces o alcanza el limite de pensamiento. Las sesiones de agente parten de conversaciones de 30k, 80k y 110k tokens. No se aporto comparativa frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 39,7 GB y la ficha del autor no publica el recuento de parametros ni el tamano de los pesos, por lo que no se infiere el requisito de VRAM. Con una cuantizacion a 8 bits, el espacio de pesos seria aproximadamente la mitad del de una variante de 16 bits, pero esa estimacion depende de un dato ausente.
- GPU recomendadas: no disponible por parte del autor; por el tamano del repositorio, el despliegue completo en 16 bits no cabe en GPUs de consumo de 24 GB, mientras que la variante de 8 bits requiere comprobacion empirica en tarjetas de 24-48 GB. Para mayor holgura y sesiones de 110k tokens habria que considerar A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: no confirmado; solo viable potencialmente con cuantizaciones 8-bit o GGUF agresivas, sin datos oficiales de memoria.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles con Hugging Face (tag `endpoints_compatible`) y archivos GGUF mencionados por el autor para despliegue cuantizado. No se documenta soporte explicito de vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. El objetivo declarado del ajuste es reducir el tiempo de pensamiento, pero no se publican mediciones de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Prime v1.1 (nokeepai) | no disponible (MoE, safetensors) | al menos 110k tokens segun las pruebas de sesion | Tasa de bucles del 0,8 % en prompts reservados a temperatura 0,6; sin benchmarks clasicos | Apache 2.0 | Hugging Face, compatible con endpoints |
| Inkling-2-Mini (thinkingmachines) | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada (heredada por el finetune, permisiva) | Hugging Face |
| Inkling-2-Mini-Prime v1.0 (nokeepai) | no disponible | al menos 110k tokens | Tasa de bucles del 1,6 % a temperatura 0,6 y 19,3 % en prompts propensos a bucles | Apache 2.0 | Sustituida por v1.1 en el mismo repositorio |

No se han proporcionado modelos comparables de otros autores. La unica altemativa clara identificada es el propio modelo base Inkling-2-Mini, del que Prime es una sustitucion directa con menor tendencia a bucles y pensamiento mas corto.

## Limitaciones y advertencias

- El modelo no es sin censura: rechaza solicitudes sensibles con una frecuencia comparable a la del original, y la version v1.1 es ligeramente mas cauta que v1.0 en peticiones delicadas.
- Riesgo de bucle persistente: aunque la tasa baja, v1.1 sigue generando bucles en un 0,8 % de los prompts reservados a temperatura 0,6 y en el 4,5 % de los prompts especialmente propensos. Los bucles provienen del modelo, no de los archivos GGUF.
- Riesgo de alucinacion y de repeticion en llamadas a herramientas: no se publican evaluaciones de correccion factual ni tasas de alucinacion; en sesiones largas persiste un 2,8 % de llamadas identicas repetidas a la misma herramienta.
- Cobertura linguistica limitada: solo ingles. El castellano no esta soportado de forma declarada.
- Contexto no documentado oficialmente: el limite exacto de la ventana no se indica en la informacion disponible; las pruebas llegan a 110k tokens de entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con las obligaciones habituales de atribucion y aviso de licencia; conviene revisar las condiciones del modelo base en el repositorio de Thinking Machines.
- Caveats de produccion: el fundamento del ajuste es un LoRA entrenado solo con tareas sin contenido sensible, por lo que el comportamiento fuera de ese dominio puede degradarse; no se publican metricas de calidad fuera de las pruebas de bucles.
- Ausencia de datos de hardware y rendimiento: no hay cifras verificadas de VRAM, latencia o throughput, lo que obliga a medir en el entorno destino antes de desplegar.
- El recuento de parametros esta marcado como sin verificar por Hugging Face, por lo que no deben derivarse de el estimaciones de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nokeepai/Inkling-2-Mini-Prime
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Sitio del autor: https://nokeep.ai/
- API de nokeep (otros modelos de chat con facturacion por token): https://nokeep.ai/api?ref=hf-prime
- Cuenta de nokeep en Hugging Face: https://huggingface.co/nokeepai
- X de nokeep: https://x.com/nokeepai
- X de nikshepsvn: https://x.com/nikshepsvn
- X de mad3man0: https://x.com/mad3man0
- Comunidad en Discord: https://discord.gg/DPyCnbFE6b
