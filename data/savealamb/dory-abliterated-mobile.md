# savealamb/Dory-Abliterated-Mobile

## Resumen
Dory-Abliterated-Mobile es una cuantizacion GGUF en formato Q3_K_M del modelo NVIDIA Nemotron Labs Dory 2.0 4B, publicada por el usuario savealamb. No es un modelo entrenado desde cero, sino un derivado independiente que combina una cuantizacion agresiva orientada a dispositivos moviles con una modificacion de pesos destinada a reducir el comportamiento de rechazo (abliteration) y a acortar respuestas mediante 41 filas de salida ajustadas con 12 ejemplos sinteticos. Los pesos completos declarados suman 4.116.202.816 parametros y el archivo GGUF ocupa 2,03 GiB, 455 MiB menos que la variante Q4_K_M del mismo autor.

El modelo hereda la arquitectura `dory2` del modelo base de NVIDIA, con dos bucles recurrentes activados por defecto, y se ejecuta con compilaciones de llama.cpp que soporten dicha arquitectura. Su interes practico es que permite inferencia local en CPU con apenas 2,63 tokens por segundo en un test interno, a cambio de una perdida de precision frente a la cuantizacion Q4_K_M. La licencia es OpenMDW 1.1, con la advertencia explicita de que NVIDIA no respalda el derivado y de que la edicion puede debilitar las salvaguardas del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dory 2.0 (familia `dory2` de llama.cpp), con dos bucles recurrentes por defecto |
| Parametros totales | 4.116.202.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los tests internos se hicieron con 512 tokens) |
| Tipos de cuantizacion | Q3_K_M (este repositorio); Q4_K_M disponible en un repositorio hermano |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (archivo `Dory2-4B-Mobile-Lite-Q3_K_M.gguf`, 2,03 GiB) |

## Arquitectura y entrenamiento
El modelo parte de `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, sobre el que se ha aplicado una edicion orientada a modificar el comportamiento de rechazo y, posteriormente, un ajuste menor de 41 filas de la matriz de salida utilizando 12 ejemplos sinteticos para favorecer respuestas concisas. Segun la model card, no se realizo entrenamiento adicional especifico para la variante Lite: este archivo se cuantizo directamente desde los mismos pesos BF16 ajustados que la version Q4_K_M. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni el uso de tecnicas como RLHF o DPO.

La arquitectura se identifica en el ecosistema de llama.cpp como `dory2`, con dos bucles recurrentes configurados por defecto en ambas cuantizaciones. No se detalla en la informacion disponible si se trata de un transformer con atencion recurrente, un modelo hibrido o una variante SSM, ni sus dimensiones de capas, cabezas de atencion o vocabulario.

## Capacidades
- Generacion de texto conversacional en ingles, con plantilla de chat embebida en el GGUF.
- Razonamiento basico y respuesta a preguntas de opcion multiple: en las pruebas del autor obtuvo 18 de 24 aciertos.
- Generacion de respuestas abiertas breves: 4 de 4 comprobaciones manuales correctas, incluyendo traduccion de una frase, redaccion de un recordatorio, un problema de conteo de pasajeros y una pregunta de planificacion.
- Traduccion simple entre idiomas en frases cortas.
- Aritmetica elemental y resolucion de problemas de planificacion sencillos.
- Modo de razonamiento interno desactivable: la model card recomienda empezar con el pensamiento desactivado y un contexto corto.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso
- Asistente conversacional sin conexion en telefonos y dispositivos de baja memoria: el archivo de 2,03 GiB puede cargarse con llama.cpp en un entorno movil, dejando margen para el runtime, el contexto y los buffers de trabajo.
- Prototipado rapido en portatiles sin GPU: la inferencia en CPU con dos hilos y contexto de 512 tokens permite probar prompts y plantillas de chat antes de escalar a un modelo mayor.
- Generacion de respuestas cortas en aplicaciones de notas o recordatorios: el ajuste de 41 filas de salida con ejemplos sinteticos favorece salidas concisas, adecuadas para tareas de formato fijo.
- Traduccion de frases sueltas y reescritura breve en herramientas de escritorio: el modelo resolvio correctamente las dos tareas de traduccion y redaccion incluidas en las pruebas del autor.
- Clasificacion o seleccion entre opciones limitadas (A/B/C/D): la evaluacion del autor se basa precisamente en escoger el token de mayor puntuacion entre cuatro alternativas, lo que encaja con tareas de eleccion multiple.
- Entornos educativos y de investigacion sobre tecnicas de abliteration: el repositorio sirve como caso de estudio de como una edicion de pesos afecta al comportamiento de rechazo y a la calidad en preguntas de opcion multiple.
- Evaluacion comparativa de cuantizaciones: al existir una variante Q4_K_M del mismo autor con el mismo pipeline de pruebas, es util para medir el impacto de Q3_K_M frente a Q4_K_M en tamano, precision y velocidad.

## Benchmarks y rendimiento
La model card incluye una comparativa interna entre las dos cuantizaciones del autor, medida en CPU x86-64 compartida, con dos hilos, contexto de 512 tokens y pensamiento desactivado. La velocidad es la mediana de tres ejecuciones de 24 tokens fijos tras el procesamiento del prompt, excluyendo carga y preprocesado.

| Medida | Mobile Lite Q3_K_M | Mobile Q4_K_M |
|---|---:|---:|
| Tamano de archivo | 2,03 GiB | 2,47 GiB |
| Opcion multiple | 18/24 | 19/24 |
| Comprobaciones abiertas | 4/4 | 2/4 |
| Velocidad mediana de decodificacion | 2,63 tokens/s | 3,16 tokens/s |

El autor advierte de que estas pruebas son pequenas y personalizadas, con decodificacion greedy y limite de 32 tokens en las respuestas abiertas, y que no permiten establecer superioridad general. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM o RAM estimada: el archivo GGUF ocupa 2,03 GiB; hay que sumar memoria para el runtime de llama.cpp, la ventana de contexto y los buffers de trabajo. No se indica una cifra cerrada.
- GPU recomendadas: no disponible. El autor solo documenta pruebas en CPU x86-64 con dos hilos.
- Compatibilidad con GPU de consumo: no verificada. El formato GGUF es compatible con llama.cpp, pero no hay datos de ejecucion en RTX 4090, RTX 3090 u otras tarjetas.
- Opciones de despliegue: llama.cpp con soporte para la arquitectura `dory2`; el autor no menciona vLLM, Ollama, TGI ni otros motores.
- Latencia y throughput: 2,63 tokens/s de mediana en decodificacion sobre CPU x86-64 compartida con dos hilos, contexto de 512 tokens y pensamiento desactivado. No se midieron tiempos de carga ni de procesamiento de prompt.
- Compatibilidad movil: el autor indica explicitamente que la compatibilidad con telefonos, el consumo de memoria y bateria y la velocidad no han sido medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento declarado |
|---|---:|---|---|---|---|
| savealamb/Dory-Abliterated-Mobile (Q3_K_M) | 4.116.202.816 | no disponible | Q3_K_M, 2,03 GiB | OpenMDW 1.1 | 18/24 opcion multiple, 4/4 abiertas, 2,63 tok/s en CPU |
| savealamb/Dory2.0-4B-Abliterated-Mobile-Q4_K_M | 4.116.202.816 (mismo base) | no disponible | Q4_K_M, 2,47 GiB | OpenMDW 1.1 | 19/24 opcion multiple, 2/4 abiertas, 3,16 tok/s en CPU |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | no disponible en la informacion | no disponible | BF16 | OpenMDW 1.1 | no disponible |

No se dispone de datos para comparar con otros modelos de 4.000 millones de parametros de la misma categoria, como variantes de Llama, Qwen o Gemma, porque la informacion proporcionada no incluye sus cifras en este contexto de evaluacion.

## Limitaciones y advertencias
- La edicion de abliteration puede debilitar las salvaguardas del modelo original; el autor advierte de que las salidas pueden ser inexactas o inapropiadas.
- No se ha realizado una evaluacion de seguridad exhaustiva del derivado.
- Riesgo de alucinacion presente, agravado por una cuantizacion Q3_K_M que degrada la precision frente a BF16 y Q4_K_M (una respuesta menos en la prueba de opcion multiple).
- Soporte limitado al ingles: no hay capacidades multilingues documentadas, aunque en las pruebas se tradujo una frase correctamente.
- Longitud de contexto no documentada; las pruebas se hicieron con solo 512 tokens, por lo que no hay evidencia de comportamiento en ventanas largas.
- Requiere una compilacion de llama.cpp que soporte la arquitectura `dory2`; versiones sin ese soporte no podran cargar el archivo.
- La licencia OpenMDW 1.1 es la del modelo base; NVIDIA no respalda este derivado y el autor no ofrece garantias sobre su uso en produccion.
- No se han medido consumo de bateria, memoria total en ejecucion ni rendimiento en dispositivos moviles reales.
- Las pruebas de calidad son pequenas y personalizadas (24 preguntas de opcion multiple y 4 respuestas abiertas), insuficientes para estimar el rendimiento en tareas generales.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni validacion externa.
- Suma de control SHA-256 del GGUF: `1d886c8709f8ab7565d166d263b94d35f4859d3d3853a18fe5d5a36ed78dab09`.

## Enlaces
- Hugging Face: https://huggingface.co/savealamb/Dory-Abliterated-Mobile
- Variante Q4_K_M del mismo autor: https://huggingface.co/savealamb/Dory2.0-4B-Abliterated-Mobile-Q4_K_M
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
