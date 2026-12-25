# Xylolabs/Sico-GUI-2B-GGUF

## Resumen

Sico-GUI-2B-GGUF es la version cuantizada en formato GGUF de Sico-GUI-2B, un agente multimodal de interfaz grafica para Android desarrollado por Microsoft Research dentro del proyecto Sico. El modelo observa la pantalla del telefono mediante capturas y ejecuta acciones estructuradas (tap, type, scroll, navigate, answer) para completar tareas de extremo a extremo. Esta version, publicada por Xylolabs, convierte y cuantiza los pesos originales para su uso con llama.cpp, incluyendo los ficheros `mmproj` necesarios para el procesamiento de imagen.

El modelo base pertenece a la familia Sico-GUI (0,8B, 2B, 4B y 9B), derivada de Qwen3.5-2B mediante siete rondas de un bucle de co-evolucion datos-modelo en el que las interacciones del agente alimentan la siguiente iteracion de entrenamiento. Con 262.144 tokens de contexto y licencia MIT, resulta relevante para desarrolladores que quieren automatizar tareas en Android con un modelo pequeno que pueda ejecutarse en hardware modesto.

La contribucion de esta ficha es la version cuantizada: ocho variantes GGUF desde Q2_K (0,81 GB) hasta Q8_0 (2,01 GB), cuantizadas con OBS/GPTQ e imatrix, con metricas de divergencia KL y acuerdo top-1 frente al modelo BF16 original medidas en NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LM decoder-only multimodal (imagen + texto a texto) |
| Parametros totales | 1.881.825.088 (~2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Q2_K, IQ3_M, IQ4_XS, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (mas mmproj en BF16 y Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

Sico-GUI-2B es un modelo de lenguaje decoder-only multimodal que recibe como entrada la tarea del usuario en texto, la captura de pantalla actual y resumenes de los pasos previos. Su salida es un bloque de razonamiento y resumen del paso, seguido de un bloque de llamada a herramienta con una accion JSON etiquetada en XML. Deriva de Qwen3.5-2B y fue entrenado entre octubre y diciembre de 2026 sobre 8x NVIDIA H20, con un total de 3,2 dias de computo repartidos en siete rondas.

El entrenamiento sigue el paradigma de co-evolucion datos-modelo del proyecto Sico: en cada ronda, un modelo mas potente explora trayectorias adicionales que enriquecen el State Machine Graph (SMG) de cada aplicacion, generando nuevas tareas y datos de entrenamiento para la ronda siguiente. Esta version GGUF anade a lo anterior una cuantizacion con OBS/GPTQ e imatrix realizada por Xylolabs, con ficheros `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf` para el proyector multimodal.

## Capacidades

- Agente GUI para Android: interpreta capturas de pantalla y emite acciones estructuradas (tap, type, scroll, navigate, answer).
- Razonamiento en bloque previo al paso: genera un bloque de razonamiento y resumen antes de la accion.
- Tool calling / function calling: la accion final se emite como JSON etiquetado en XML, apto para ejecucion por un harness.
- Ejecucion de tareas de extremo a extremo en multiples pasos, con resumenes de los pasos previos como contexto.
- Procesamiento multimodal imagen + texto (entrada de screenshot mas instruccion textual).
- Contexto largo de 262.144 tokens, suficiente para historiales extensos de interaccion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Automatizacion de pruebas end-to-end en Android: el modelo actua sobre capturas de la app bajo prueba y ejecuta acciones genomicas sin necesidad de scripts especificos por aplicacion, gracias a su contexto de 262.144 tokens que permite arrastrar historiales largos de prueba.
- Asistentes de tareas moviles para usuarios: delegar tareas como navegar o rellenar formularios en el telefono; el modelo ve la pantalla y decide cada paso con salida estructurada apta para un ejecutor.
- RPA movil en entornos corporativos: integracion del modelo en un harness que recibe la accion JSON y la ejecuta sobre emuladores o dispositivos conectados por ADB.
- Investigacion en agentes de interfaz grafica: el modelo permite reproducir y extender la linea de trabajo de co-evolucion datos-modelo del proyecto Sico con un peso ligero y cuantizado.
- Despliegue en edge con llama.cpp: la variante Q4_K_M (1,23 GB) cabe en GPUs consumer y en equipos de desarrollo modestos, util para prototipar agentes sin infraestructura de datacenter.
- Evaluacion de cuantizacion: las metricas KL y top-1 publicadas frente a BF16 permiten elegir la variante optima segun el presupuesto de memoria, por ejemplo IQ4_XS (1,11 GB) con 88,95% de top-1 en WikiText-2.

## Benchmarks y rendimiento

Metricas de fidelidad frente a BF16 medidas en NVIDIA H200 con llama.cpp (`-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | Ans7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q2_K | 0,81 GB | 0,357883 | 70,90% | 0,508826 | 0,342310 | 72,34% | 5/7 |
| IQ3_M | 1,04 GB | 0,084936 | 84,62% | 0,114182 | 0,086560 | 84,42% | 6/7 |
| IQ4_XS | 1,11 GB | 0,044363 | 88,95% | 0,067400 | 0,047889 | 88,94% | 6/7 |
| IQ4_NL | 1,23 GB | 0,030678 | 90,86% | 0,046868 | 0,031341 | 90,56% | 6/7 |
| Q4_K_M | 1,23 GB | 0,026833 | 91,22% | 0,042757 | 0,027232 | 91,23% | 6/7 |
| Q5_K_M | 1,49 GB | 0,008156 | 95,02% | 0,012730 | 0,007880 | 95,38% | 6/7 |
| Q6_K | 1,64 GB | 0,003654 | 96,33% | 0,005114 | 0,003739 | 96,55% | 6/7 |
| Q8_0 | 2,01 GB | 0,001676 | 97,54% | 0,002638 | 0,001901 | 97,36% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~1,0 GB en Q4_K_M hasta ~2,3 GB en Q8_0, incluyendo el proyector multimodal (`mmproj-Q8_0.gguf` o `mmproj-BF16.gguf`).
- GPU recomendadas: las metricas publicadas se midieron en NVIDIA H200, pero el tamano permite ejecutar en cualquier GPU consumer; cabe en RTX 3060, RTX 4060, RTX 4090 y similares.
- Despliegue con llama.cpp: `llama-server -hf Xylolabs/Sico-GUI-2B-GGUF:Q4_K_M --mmproj mmproj-Q8_0.gguf --jinja`.
- Otras opciones compatibles: vLLM, TGI y Ollama no aparecen mencionadas en la informacion disponible; el autor documenta unicamente llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|
| Sico-GUI-2B-GGUF | ~2B (1,88B) | 262.144 | MIT | GGUF | Cuantizado por Xylolabs, con mmproj |
| Sico-GUI-0.8B | 0,8B | no disponible | no disponible | no disponible | Variante menor de la familia |
| Sico-GUI-4B | 4B | no disponible | no disponible | no disponible | Variante mayor de la familia |
| Sico-GUI-9B | 9B | no disponible | no disponible | no disponible | Variante mayor de la familia |
| Qwen3.5-2B (base) | 2B | 262.144 | no disponible | safetensors | Modelo base sin ajuste a tarea GUI |

No se dispone de modelos externos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; se trata de un agente que emite acciones estructuradas, por lo que las alucinaciones pueden traducirse en acciones erroneas sobre el dispositivo.
- Ambito limitado a Android; el modelo esta disenado y ajustado exclusivamente para ese sistema operativo.
- Idiomas soportados sin especificar: la model card no documenta que idiomas cubre.
- Licencia MIT: permite uso comercial y modificaciones; se recomienda conservar los avisos de copyright del autor original (Microsoft) y del cuantizador (Xylolabs).
- Las metricas de cuantizacion son de fidelidad frente a BF16 (KL, top-1, Ans7), no de rendimiento en la tarea GUI; no hay evidencia publicada de la calidad de ejecucion de tareas tras la cuantizacion.
- La variante Q2_K muestra una degradacion notable (top-1 70,90% en WikiText-2 y 5/7 en Ans7); no recomendada para uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Sico-GUI-2B-GGUF
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-2B
- Coleccion Sico-GUI: https://huggingface.co/collections/microsoft/sico-gui-6b1266389a3bc20e7a9c1de4
- Paper Sico-GUI: https://github.com/microsoft/Sico/blob/main/docs/papers/sico-gui.pdf
- Repositorio Sico: https://github.com/microsoft/Sico
- Harness Sico-GUI: https://github.com/microsoft/Sico/tree/main/evolution/model-evolver/sico-gui
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/sico-gui-2b-gguf/
- Publicacion Microsoft Research: https://www.microsoft.com/en-us/research/publication/agentic-evolution-from-self-improving-agents-to-co-evolving-human-ai-systems/
