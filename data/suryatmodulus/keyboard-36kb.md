# suryatmodulus/keyboard-36kb

## Resumen

Keyboard-36kb es un modelo de lenguaje a nivel de carácter de 35.856 parámetros (36 KB en cuantización de 8 bits) desarrollado por suryatmodulus para ejecutarse embebido en el firmware de un teclado Keychron V1, sobre un microcontrolador STM32L432 (80 MHz, 128 KB de flash, 64 KB de RAM). No requiere software, red ni controladores en el ordenador anfitrión: el propio teclado realiza autocompletado, corrección de erratas, predicción de la siguiente tecla mediante retroiluminación y una función de guardia contra secretos y abuso.

El modelo resuelve el problema de la asistencia de escritura de baja latencia en hardware restringido, sin depender de la nube ni de un servicio externo. Su relevancia radica en demostrar que un transformer minúsculo puede superar al autocompletado nativo de macOS en métricas de ahorro de pulsaciones, con un coste energético y de memoria mínimos. Forma parte de la competición White Circle Halo y tiene un hermano mayor de 5B parámetros (keyboard-gemma4-e2b) entrenado con la misma metodología.

La arquitectura es un transformer tipo Llama (LlamaForCausalLM) con 5 capas, anchura 24 y un vocabulario de 43 símbolos a nivel de carácter. El contexto y los detalles de entrenamiento no se especifican en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (LlamaForCausalLM), 5 capas, anchura 24 |
| Parámetros totales | 35.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | float32 (`model/`) y 8 bits (`model-8bit/`, almacenado dequantizado); binario empaquetado MKS1 de 36.060 bytes |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), binario empaquetado MKS1 para firmware |
| Vocabulario | 43 símbolos a nivel de carácter |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only a nivel de carácter con 5 capas y anchura 24, empaquetado como LlamaForCausalLM para su uso con transformers. El vocabulario de 43 símbolos a nivel de carácter permite generar texto carácter a carácter, lo que es clave para el autocompletado incremental en el firmware. El modelo se entrena únicamente con texto tecleado: según la model card, añadir el texto del profesor de 5B al entrenamiento no cambió nada a 36 KB.

El dataset de entrenamiento es makes-sense/keyboard-train. Las reglas de decisión del firmware (cuándo sugerir, hasta dónde, cuándo merece la pena corregir) se ajustan sobre líneas reservadas (held-out). El modelo se entrenó una vez con semilla 42 y se repitió el mismo procedimiento con otras cuatro semillas para verificar la robustez del resultado. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto a nivel de carácter en inglés.
- Autocompletado de palabras y de la siguiente palabra tras una pausa, insertado como texto seleccionado (Tab lo mantiene, cualquier otra tecla lo reemplaza).
- Finalización de palabras dentro de una palabra en curso, limitada a palabras de una lista de 15.000 entradas (por ejemplo, "tomo" se completa como "tomorrow").
- Corrección de erratas: cuando un espacio cierra una palabra que no está en la lista, evalúa palabras a una edición de distancia y reescribe la palabra si una de ellas gana.
- Predicción de las tres letras más probables a continuación mediante retroiluminación (la siguiente tecla es la más brillante el 51,5 % de las veces y está entre las tres primeras el 73,4 %).
- Guardia de seguridad: retiene Enter una vez en mensajes que contienen un secreto (PIN, número de tarjeta, clave API) o que se leen como abuso; un segundo Enter envía.
- Modos de funcionamiento conmutables con Fn + Space: ghost text, solo Tab (para terminales) y desactivado.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Escritura en terminales y editores: el modo solo Tab permite que la sugerencia espere hasta que el usuario pulse Tab, integrándose en flujos de trabajo donde el texto fantasma interfiere.
- Redacción de mensajes de chat: el modelo ahorra pulsaciones en conversaciones multi-turno, con una mejora de +0,243 pulsaciones por prompt frente al autocompletado de macOS.
- Redacción de mensajes de commit: el modelo ofrece una mejora de +0,639 pulsaciones por prompt en este dominio, adecuado para desarrolladores que escriben commits frecuentes.
- Corrección de erratas en tiempo real: con una tasa de 1 error en 50 palabras, ahorra 7,0 pulsaciones por cada 100 palabras en chat y en mensajes de commit, y 3,9 en erratas reales de commits.
- Protección de datos sensibles: la guardia embebida de 4 KB (escáner de secretos más clasificador lineal con hash) retiene el envío de mensajes con PIN, números de tarjeta o claves API, con una precisión balanceada de 0,74.
- Uso en entornos sin red o air-gapped: al ejecutarse íntegramente en el firmware del teclado, es adecuado para instalaciones donde no se permite software adicional ni conexión a internet.
- Retroalimentación visual de escritura: la retroiluminación que muestra las tres letras más probables sirve como ayuda de aprendizaje o accesibilidad para usuarios con dificultades de escritura.

## Benchmarks y rendimiento

Resultados de la benchmark congelada makes-sense/keyboard-eval (tres semillas de ítems, modelo de 8 bits, lista de 15.000 palabras, reglas de decisión del firmware). Intervalos de confianza del 95 % por bootstrap emparejado sobre los ítems.

| Tarea (unidad) | Conjunto | macOS integrado | Este teclado | Cambio vs macOS |
|---|---|---|---|---|
| Completar (pulsaciones ahorradas por prompt) | chat | +0,039 | +0,243 | +0,203 [+0,141, +0,263] |
| | mensajes de commit | -0,494 | +0,145 | +0,639 [+0,562, +0,721] |
| Corregir (pulsaciones ahorradas por 100 palabras, 1 error en 50) | chat | +1,9 | +7,0 | +5,0 [+2,0, +8,7] |
| | mensajes de commit | -8,0 | +7,0 | +14,9 [+6,8, +24,7] |
| | erratas reales de commits | -5,5 | +3,9 | +9,4 [+1,7, +18,6] |

Media del cambio frente a macOS sobre cinco semillas (intervalo del 95 % entre semillas):

| Conjunto | Cambio medio vs macOS, 5 semillas |
|---|---|
| Completar, chat | +0,187 [+0,171, +0,203] |
| Completar, mensajes de commit | +0,639 [+0,627, +0,650] |
| Corregir, chat | +5,0 [+4,3, +5,7] |
| Corregir, mensajes de commit | +14,3 [+13,6, +15,0] |
| Corregir, erratas reales | +9,3 [+8,6, +10,0] |

Otros datos de rendimiento:

- El teclado cambia unas 13 palabras correctas de cada 10.000 en chat, frente a las 84 que cambia macOS.
- La siguiente tecla es la más brillante el 51,5 % de las veces y está entre las tres primeras el 73,4 %; una luz basada solo en diccionario obtiene 47,7 % y 69,7 %.
- La guardia embebida de 4 KB tiene una precisión balanceada de 0,74; el escáner de secretos solo alcanza 0,60 y el profesor de 5B, 0,90.
- En el chip, un paso del modelo tarda 11,2 ms; una corrección llega 80-130 ms después del espacio y una sugerencia unos 170 ms después de la pausa.
- El firmware C y la referencia en Python coinciden en 2.000 de 2.000 completados, 2.000 de 2.000 correcciones y 600 de 600 decisiones de guardia.
- El scorer de White Circle marcó el teclado en 0,3 ítems de chat por cada 1.000 y en ningún ítem de commit.

## Requisitos de hardware

- Inferencia en microcontrolador STM32L432: 80 MHz, 128 KB de flash y 64 KB de RAM. El firmware ocupa 124.844 de 126.976 bytes de flash y 50.476 de 65.536 bytes de RAM.
- El modelo empaquetado ocupa 36.060 bytes (formato MKS1), lo que permite ejecutarlo en hardware muy restringido.
- En GPU no se requieren requisitos significativos: el modelo de 35.856 parámetros cabe en cualquier GPU consumer, aunque no se especifican cifras de VRAM ni latencia en GPU.
- Despliegue: firmware QMK para Keychron V1 ANSI con knob; en Python, mediante transformers con `subfolder="model-8bit"` o `subfolder="model"`.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI para este modelo.
- Throughput estimado en el chip: un paso cada 11,2 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| keyboard-36kb | 35.856 | no disponible | Apache 2.0 | Hugging Face | Modelo a nivel de carácter para firmware de teclado |
| keyboard-gemma4-e2b (profesor) | 5B | no disponible | no disponible | Hugging Face | Hermano mayor, mismo benchmark y mismas tres tareas; guardia con precisión 0,90 |
| macOS built-in autocomplete | no disponible | no disponible | propietaria | integrado en macOS | Referencia de comparación en la benchmark; cambia 84 palabras correctas de cada 10.000 en chat |
| S4-balanced (student) | 3,55M | no disponible | no disponible | Hugging Face (`larger/s4-balanced/`) | Variante mayor del mismo proyecto, incluida en el repo |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El vocabulario de 43 símbolos a nivel de carácter limita la generación a texto corto y a las tareas de autocompletado y corrección; no es un modelo de propósito general.
- El autocompletado dentro de una palabra solo finaliza hacia palabras de la lista de 15.000 entradas, lo que puede limitar la cobertura en dominios especializados.
- La corrección de erratas solo considera palabras a una edición de distancia de la lista, por lo que puede no corregir errores mayores.
- La guardia de seguridad tiene una precisión balanceada de 0,74, inferior al 0,90 del profesor de 5B; no debe considerarse una garantía de seguridad.
- El scorer de White Circle no ofreció nada en las pruebas dirigidas porque cada prueba se corta al inicio de una palabra y la regla de decisión no ofrece una palabra nueva ahí; la model card advierte que ese silencio proviene de la regla y que ningún test lo midió como propiedad de seguridad.
- No se publican datos sobre sesgos, riesgo de alucinación ni limitaciones de contexto.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está diseñado para el firmware de un teclado concreto; su uso fuera de ese contexto no está documentado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suryatmodulus/keyboard-36kb
- Writeup y demo en vivo: https://huggingface.co/spaces/makes-sense/keyboard
- Profesor de 5B: https://huggingface.co/makes-sense/keyboard-gemma4-e2b
- Dataset de evaluación: https://huggingface.co/datasets/makes-sense/keyboard-eval
- Dataset de entrenamiento: makes-sense/keyboard-train (referenciado en la model card)
