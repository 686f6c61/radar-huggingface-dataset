# yasakani-dev/Gemma-4-31B-YASAKANI-3bit

## Resumen

Gemma-4-31B-YASAKANI-3bit es una conversión cuantizada a 3 bits del modelo denso google/gemma-4-31B-it, empaquetada con un modelo borrador (draft) auxiliar también cuantizado, derivado de RedHatAI/gemma-4-31B-it-speculator.dflash2. El autor es yasakani-dev y el paquete está pensado exclusivamente para su runtime propietario YASAKANI, en versión 0.4.3 o superior. No se trata de un modelo nuevo entrenado desde cero, sino de una distribución de pesos optimizada para inferencia local en GPUs de consumo con decodificación especulativa.

El problema que resuelve es el de ejecutar un modelo de 31.000 millones de parámetros en tarjetas de 24 GB de VRAM sin renunciar a una ventana de contexto amplia. Según las mediciones del autor, el paquete ocupa entre 20,2 y 20,9 GB de VRAM con 32.768 tokens de contexto, y el runtime ajusta automáticamente el contexto hasta 49.152 tokens en GPUs de 24 GB y hasta 65.536 en GPUs de 32 GB. La relevancia actual reside en que combina cuantización agresiva (3 bits) con un esquema de look-ahead que acelera la generación entre 1,35 y 4,37 veces según la tarea, manteniendo invariancia bit a bit en la distribución de salida.

La arquitectura subyacente es la del Gemma 4 de 31B en variante densa (no MoE), con atención transformer estándar y capacidades de razonamiento. El repositorio pesa 14,3 GB y contiene los pesos cuantizados en formato propietario `.yskn`, junto con los ficheros de tokenizador y plantilla de chat originales de Google sin modificar. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4), con decodificacion especulativa mediante modelo borrador auxiliar |
| Parametros totales | 31 000 millones (modelo objetivo); modelo borrador: no disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 768 tokens configurados en las pruebas; auto-contexto hasta 49 152 en GPU de 24 GB y 65 536 en GPU de 32 GB |
| Tipos de cuantizacion | 3 bits (pesos objetivo, fichero `gemma4_31b_k6.yskn`); cuantizacion del borrador en `gemma4_bdraft2_k8.yskn` (profundidad no especificada) |
| Idiomas soportados | No disponible en la informacion proporcionada (la model card menciona pruebas en ingles y japones) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.yskn` propietario de YASAKANI; tokenizador y config en JSON/Jinja originales |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-31B-it, un transformer denso de 31.000 millones de parámetros ajustado con instrucciones. Sobre esa base, yasakani-dev aplica una cuantizacion a 3 bits de los pesos y la empaqueta junto a un modelo borrador cuantizado derivado de RedHatAI/gemma-4-31B-it-speculator.dflash2. El borrador reutiliza la cabeza de salida del modelo objetivo, lo que reduce su huella a 1,65 GB. El conjunto se distribuye con checksums SHA-256 y una comprobación de referencia sobre RTX 5090 en `selfcheck.json`.

No se detallan en la informacion disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset, fases de RLHF o DPO), ni el proceso exacto de cuantizacion más allá de la profundidad de bits. La innovación técnica destacable es el esquema de look-ahead con decodificación especulativa: el autor reporta invariancia exacta de anchura bit a bit para `M = 2..64` frente a `M = 16` (con `max |dNLL| = 0.0`) y una coincidencia del 100 % de tokens en decodificación greedy entre el modo 3 bits simple y el modo look-ahead activado. Es decir, la aceleración no altera la salida.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (la model card lo cita como "thinking ON").
- Generacion y edicion de codigo, con soporte de copia ancha ("wide copy") para tareas de modificacion de ficheros.
- Implementacion de algoritmos en Python y explicaciones tecnicas en ingles y japones (medidas reportadas).
- Razonamiento matematico con demostraciones (prueba matematica como caso de prueba de throughput).
- Lectura de prompts largos a alta velocidad (hasta 1.869 tok/s reportados en fase de prefill).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion en local: el paquete cabe en una RTX 4090 o RTX 5090 y permite editar codigo con el modo de copia ancha activado, alcanzando 299,5 tok/s en tareas de edicion segun el autor. Adecuado para desarrolladores que quieren un asistente sin enviar codigo a la nube.
- Razonamiento matematico y demostraciones: con thinking activado el modelo rinde a 394,2 tok/s en pruebas de demostracion, lo que lo hace util para iterar rapido sobre problemas formales en un entorno de escritorio.
- Generacion de algoritmos en Python: a 278,0 tok/s en la implementacion de algoritmos, sirve para prototipado interactivo dentro de un IDE con el runtime YASAKANI.
- Documentacion tecnica y explicaciones: con 218,9 tok/s en explicaciones tecnicas en ingles, es viable para redactar documentacion o resumir especificaciones en flujos de trabajo locales.
- Procesamiento de contexto largo: con 32.768 tokens configurados y auto-contexto hasta 65.536 en GPUs de 32 GB, permite analizar repositorios, contratos o documentacion extensa en una sola pasada.
- Atender consultas en japones: el autor reporta 121,9 tok/s en explicaciones en japones, lo que lo hace util para equipos que trabajan con contenido en ese idioma.
- Prefill de prompts largos: la lectura de prompts a hasta 1.869 tok/s acelera la primera respuesta en asistentes conversacionales con historiales extensos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta mediciones de throughput e invariancia sobre una RTX 5090 con Windows 11, `--max-ctx 32768` y temperatura 0:

| Tarea | Throughput (tok/s) | Aceleracion frente a 3 bits simple |
|---|---:|---:|
| Decodificacion 3 bits simple (referencia) | 90,2 | 1,00x |
| Demostracion matematica (thinking ON) | 394,2 | 4,37x |
| Edicion de codigo (wide copy) | 299,5 | 3,35x |
| Implementacion de algoritmo Python | 278,0 | 3,09x |
| Explicacion tecnica en ingles | 218,9 | 2,41x |
| Explicacion en japones | 121,9 | 1,35x |
| Lectura de prompt (prefill) | hasta 1.869 | no disponible |

| Metrica de exactitud | Resultado |
|---|---|
| Invariancia de anchura `M = 2..64` vs `M = 16` | `max |dNLL| = 0.0` |
| Coincidencia greedy 3 bits simple vs look-ahead | 100 % en todas las tareas probadas |

## Requisitos de hardware

- VRAM estimada: 20,2–20,9 GB en uso con 32.768 tokens de contexto.
- GPU recomendadas: RTX 5090 32 GB (probada por el autor); el build soporta RTX 30/40/50 de 24 GB o más, aunque el autor indica que no están probadas.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más (RTX 4090, RTX 3090, RTX 5090). El auto-contexto elige hasta 49.152 tokens en 24 GB y 65.536 en 32 GB.
- Opciones de despliegue: exclusivamente el runtime YASAKANI 0.4.3 o superior (Windows 11). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.yskn` es propietario, por lo que no son compatibles sin conversión.
- Latencia y throughput: 90,2 tok/s en decodificacion simple y hasta 394,2 tok/s con look-ahead en RTX 5090; prefill de hasta 1.869 tok/s.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas cuantizadas comparables en la informacion proporcionada. La siguiente tabla recoge solo los datos disponibles:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-YASAKANI-3bit | 31B (denso) | 32K configurado, hasta 65K auto | Apache 2.0 | `.yskn` (YASAKANI) | Cuantizado a 3 bits, con borrador especulativo |
| google/gemma-4-31B-it (base) | 31B (denso) | no disponible | Apache 2.0 | safetensors (presumible) | Modelo original sin cuantizar |
| RedHatAI/gemma-4-31B-it-speculator.dflash2 | no disponible | no disponible | no disponible | no disponible | Modelo borrador para decodificacion especulativa |

## Limitaciones y advertencias

- Dependencia total del runtime YASAKANI: los pesos en formato `.yskn` no se pueden cargar en vLLM, llama.cpp, Ollama ni TGI sin conversion, y el autor no documenta el formato.
- Plataforma limitada: las instrucciones de inicio rapido son para Windows 11; no se documenta soporte para Linux ni macOS.
- Validacion empirica restringida a una sola GPU: todas las mediciones son sobre RTX 5090; el resto de tarjetas de 24 GB o más están "soportadas pero no probadas".
- Cuantizacion a 3 bits: aunque el autor demuestra invariancia en decodificacion greedy, no se reportan metricas de calidad (perplejidad, benchmarks) frente al modelo de 16 bits, por lo que el impacto en calidad no está cuantificado.
- Riesgo de alucinacion: no evaluado en la informacion disponible; aplica el riesgo habitual de los modelos de lenguaje.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas: la model card solo aporta mediciones en ingles y japones; el resto de idiomas no está evaluado.
- Soporte de tool calling y agentes: no confirmado en la informacion proporcionada.
- Licencia Apache 2.0 declarada, pero conviene revisar `LICENSE` y `NOTICE` del repositorio por si el empaquetado anade condiciones adicionales sobre los pesos derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yasakani-dev/Gemma-4-31B-YASAKANI-3bit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Modelo borrador: https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- Runtime YASAKANI (GitHub): https://github.com/yasakani-dev/yasakani
- Pagina de releases de YASAKANI: https://github.com/yasakani-dev/yasakani/releases
