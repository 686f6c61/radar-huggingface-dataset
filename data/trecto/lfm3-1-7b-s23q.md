# Trecto/LFM3-1.7B-S23Q

## Resumen

LFM3-1.7B-S23Q es una cuantizacion no oficial en formato S23Q de LiquidAI/LFM3-1.7B, el modelo de instrucciones de 1.700 millones de parametros de Liquid AI, convertida por el usuario Trecto para ejecutarse en la NPU Hexagon v73 del Snapdragon 8 Gen 2 del Samsung Galaxy S23. Incluye tambien una version cuantizada del modelo borrador DFlash2 de Liquid AI, que acelera la decodificacion mediante propuestas que el modelo principal verifica.

El formato S23Q es nativo de la aplicacion S23-Star y no es compatible con GGUF ni con llama.cpp: emplea un codec de 5 bits (`nf5g`, 32 niveles, 5,05 bits por peso con las escalas) con cuantizacion GPTQ sobre los pesos BF16 originales. El resultado ocupa 1,10 GB para el modelo principal y 0,21 GB para el borrador, frente a los 2,4 GB del repositorio completo. La cuantizacion de 5 bits reduce la divergencia KL respecto a BF16 de 0,080 (version de 4 bits) a 0,016, con una coincidencia top-1 del 95,3 % sobre 5.153 tokens de respuesta generados a partir de 24 prompts.

Su relevancia es doble: demuestra que un modelo de 1.700 millones de parametros puede ejecutarse en la NPU de un telefono con 40,4 tokens por segundo en decodificacion (70,0 tokens por segundo con el borrador) y cerca de 1.885 tokens por segundo en prefill, y documenta un pipeline completo de cuantizacion hardware-aware para un acelerador movil concreto. Es un modelo de texto unicamente, orientado a inferencia local en dispositivo, con soporte de razonamiento, chat y llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada de LiquidAI/LFM3-1.7B (arquitectura exacta no detallada en la model card) |
| Parametros totales | 1.700 millones (modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | Unos 16.000 tokens probados como maximo |
| Tipos de cuantizacion | S23Q de 5 bits (`nf5g`, 32 niveles, 5,05 bits por peso con escalas) para el modelo principal; S23Q de 4 bits (`nf4g`) para el borrador DFlash2 y para un archivo anterior |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (campo `license_name: lfm1.0`, `license: other`) |
| Formato de pesos | S23Q nativo (no es GGUF); un archivo por modelo con pesos, tokenizador y plantilla de chat integrados |

Otros datos tecnicos: los archivos son `lfm3-1.7b-nf5g-gptq.s23q` (modelo principal, 1,10 GB), `lfm3-1.7b-dflash2-nf4g.s23q` (borrador, 0,21 GB) y `lfm3-1.7b-nf4g-gptq.s23q` (version anterior de 4 bits, solo para S23-Star 1.5 o 1.6). Con contexto de 4.000 tokens y el modelo borrador, el estado necesita 227 MB adicionales a los archivos de pesos. Version minima del motor S23-Star: 1.7.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Lo que si documenta es el proceso de cuantizacion: los pesos BF16 de LiquidAI/LFM3-1.7B se cuantizaron con GPTQ a 5 bits usando un texto de calibracion de 65.000 tokens compuesto por respuestas generadas por LFM3-1.7B. Antes de cuantizar, cada bloque de 64 columnas recibe un patron de signos y una transformada de Walsh-Hadamard que dispersa los valores grandes y facilita la cuantizacion.

El layout de pesos se organiza en super-tiles de 32 filas por 128 columnas, que es la forma que multiplica la unidad matricial HMX de la NPU Hexagon. Una escala cubre una fila de 2.048 columnas. La capa de salida comparte tabla con los embeddings de entrada, de forma que el archivo de 5 bits resulta mas pequeno que el de 4 bits pese a tener mas precision. El modelo borrador DFlash2 propone hasta 15 tokens cada vez y el modelo principal los verifica, un esquema de decodificacion especulativa incrustado en el motor S23-Star.

## Capacidades

- Generacion de texto en chat multi-turno: conversacion guiada con plantilla de chat integrada en el archivo de pesos.
- Modo de razonamiento: la model card menciona chat, pensamientos y llamadas a herramientas, con etiquetas think que la aplicacion muestra u oculta de forma selectiva.
- Llamadas a herramientas (tool calls): integradas en el motor; en la app las herramientas disponibles incluyen archivos, paginas web y comandos en Termux.
- Resolucion de tareas de codigo y matematicas: los prompts de evaluacion cubren codigo, matematicas, relatos y chat; los menores KL se dan en matematicas (0,005) y codigo (0,013).
- Exposicion de una API compatible con OpenAI en `http://127.0.0.1:11436/v1/chat/completions` mientras la app esta en ejecucion, para que otras aplicaciones del telefono usen el modelo.
- Decodificacion acelerada con modelo borrador: hasta 15 tokens propuestos por paso, con mayor ganancia en texto predecible como codigo y matematicas.
- Entrada unicamente de texto: sin vision ni audio.
- Multiples idiomas: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en el telefono: la app S23-Star expone el modelo a traves de una API compatible con OpenAI en localhost, de modo que cualquier aplicacion del dispositivo puede enviar conversaciones multi-turno sin conexion externa ni coste por token.
- Agente con acceso al dispositivo: con las herramientas de archivos, paginas web y comandos de Termux integradas en S23-Star, el modelo puede ejecutar tareas encadenadas (leer un archivo, resumirlo y lanzar un comando) con un contexto de hasta unos 16.000 tokens.
- Revision y generacion de codigo en movilidad: el prefill de 1.885 tokens por segundo con 768 tokens y la decodificacion de 70 tokens por segundo con borrador permiten pegar un fragmento de codigo y obtener una propuesta en segundos, sin salir del telefono.
- Ayuda con matematicas paso a paso: es la categoria con menor divergencia frente a BF16 (KL 0,005), lo que indica que la cuantizacion apenas degrada este tipo de salida; util para resolver ejercicios con razonamiento visible.
- Automatizacion de tareas personales en Termux: el modelo puede emitir llamadas a herramientas que ejecuten comandos en el terminal del telefono, por ejemplo renombrar archivos o consultar paginas web, aprovechando la API local.
- Evaluacion de tecnicas de cuantizacion hardware-aware: investigadores que trabajen en inferencia en NPU pueden usar los datos publicados (KL 0,016, top-1 95,3 %, throughput con y sin borrador) como referencia reproducible para comparar codecs y layouts.
- Prototipado de aplicaciones Android con IA on-device: desarrolladores pueden integrar la API local del puerto 11436 en una app propia para validar flujos de chat, razonamiento y tool calling antes de decidir una solucion de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card indica explicitamente que no se ejecuto ninguna suite de benchmarks sobre esta cuantizacion y que la prueba de calidad es pequena: 24 prompts y 5.153 tokens de respuesta.

Calidad de la cuantizacion frente al modelo BF16 (divergencia KL menor es mejor):

| Pesos | KL a BF16 | Coincidencia top-1 |
|---|---:|---:|
| S23Q 5 bits (este modelo) | 0,016 | 95,3 % |
| QAD Q4_0 (de Liquid AI, entrenado para cuantizar) | 0,027 | 94,1 % |
| Q4_0 (llama.cpp, sin calibracion) | 0,078 | 90,1 % |
| S23Q 4 bits (archivo anterior) | 0,080 | 90,1 % |

KL por tipo de respuesta:

| Pesos | Codigo | Matematicas | Relato | Chat |
|---|---:|---:|---:|---:|
| S23Q 5 bits | 0,013 | 0,005 | 0,022 | 0,022 |
| QAD Q4_0 | 0,024 | 0,010 | 0,035 | 0,037 |

La comparacion no es a igual tamano: S23Q tiene 5 bits y los Q4_0 tienen 4. Los valores de 5 bits provienen de la referencia CPU del motor; en el telefono, 1.663 de esos tokens dieron 0,0176 frente a 0,0172 de la referencia CPU.

Velocidad medida el 2026-12-28 en un Galaxy S23 con el motor NPU de S23-Star 1.7:

| Prueba | S23Q 5 bits | llama.cpp con QAD Q4_0 |
|---|---:|---:|
| Prefill, 768 tokens | 1.885 t/s | 2.569 t/s |
| Prefill, 4.096 tokens | 1.712 t/s | 2.382 t/s |
| Decodificacion sin borrador | 40,4 t/s | 41,2 t/s |
| Decodificacion con borrador | 70,0 t/s | no medido |

Los 70,0 t/s son la media armonica de 8 prompts de 160 tokens (codigo, matematicas, relatos y chat). Los valores de llama.cpp son ejecuciones unicas de `llama-bench` en el mismo telefono y NPU, y lee prompts mas rapido que S23-Star.

## Requisitos de hardware

- Hardware objetivo: Snapdragon 8 Gen 2 con NPU Hexagon v73; probado unicamente en un Galaxy S23.
- Almacenamiento: 1,10 GB para el modelo principal de 5 bits y 0,21 GB para el borrador DFlash2. El repositorio completo ocupa 2,4 GB.
- Memoria adicional: 227 MB de estado con contexto de 4.000 tokens y modelo borrador, ademas de los archivos de pesos.
- Compatibilidad con GPU de escritorio: no disponible; el formato S23Q solo se ejecuta en S23-Star sobre la NPU Hexagon, no en vLLM, llama.cpp, Ollama ni TGI.
- Software necesario: aplicacion S23-Star version 1.7 o superior, instalada desde GitHub, y `adb` para copiar los archivos a `/sdcard/Download/`.
- Rendimiento esperado: prefill de 1.885 t/s con 768 tokens, decodificacion de 40,4 t/s sin borrador y 70,0 t/s con borrador en un Galaxy S23.
- Factores que reducen la velocidad: el calor, el nivel de bateria y una pantalla apagada pueden ralentizar el telefono.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Rendimiento | Licencia |
|---|---|---|---|---|---|
| LFM3-1.7B-S23Q (este) | 1.700 M | unos 16.000 tokens | S23Q 5 bits | KL 0,016 a BF16; 40,4 t/s sin borrador, 70,0 t/s con borrador en Galaxy S23 | LFM Open License v1.0 |
| S23Q 4 bits (archivo anterior del mismo repo) | 1.700 M | no disponible | S23Q 4 bits | KL 0,080; 90,1 % top-1 | LFM Open License v1.0 |
| QAD Q4_0 en llama.cpp | 1.700 M | no disponible | GGUF Q4_0 | KL 0,027; 41,2 t/s en decodificacion, 2.569 t/s en prefill de 768 tokens | LFM Open License v1.0 |
| Q4_0 sin calibracion en llama.cpp | 1.700 M | no disponible | GGUF Q4_0 | KL 0,078; 90,1 % top-1 | LFM Open License v1.0 |
| LiquidAI/LFM3-1.7B (BF16) | 1.700 M | no disponible | no especificado | Referencia de calidad (KL 0 por definicion) | LFM Open License v1.0 |

No se dispone de datos de modelos comparables de otro fabricante en la informacion proporcionada.

## Limitaciones y advertencias

- Conversion no oficial: no esta hecha ni respaldada por Liquid AI, autora de los modelos base.
- Compatibilidad restringida: solo funciona en la aplicacion S23-Star (version 1.7 o superior) sobre la NPU Hexagon v73; no es ejecutable en llama.cpp, vLLM, Ollama ni TGI, ni en GPUs convencionales.
- Hardware no validado fuera del Galaxy S23: el motor no se ha probado en otros telefonos.
- Evaluacion de calidad limitada: la KL se calculo sobre 24 prompts y 5.153 tokens; no se ejecuto ninguna suite de benchmarks, por lo que no hay datos de MMLU, HumanEval ni GSM8K.
- Etiquetas think espurias: con el archivo anterior de 4 bits y los pensamientos desactivados, 1 de 12 respuestas emitio una etiqueta think de cierre suelta tras un resultado de herramienta; no se ha probado con el archivo de 5 bits. La aplicacion muestra solo el texto posterior a la etiqueta.
- Riesgo de alucinacion y sesgos: no disponible; no hay evaluaciones publicadas en la informacion proporcionada.
- Idiomas: no se detalla que idiomas soporta el modelo cuantizado.
- Contexto: el maximo probado es de unos 16.000 tokens; no se garantiza un comportamiento correcto por encima de esa longitud.
- Licencia: LFM Open License v1.0 restringe el uso comercial a empresas con ingresos de 10 millones de dolares o mas. Esta ficha trunca el aviso de la model card sobre la modificacion de los pesos.
- Rendimiento variable en dispositivo: el calor, la bateria y la pantalla apagada afectan a las cifras medidas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Trecto/LFM3-1.7B-S23Q
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Modelo borrador DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Aplicacion y motor S23-Star: https://github.com/Trecto34/S23-Star
- Documentacion del formato S23Q: https://github.com/Trecto34/S23-Star/blob/main/docs/s23q.md
