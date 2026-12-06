# XformAI-india/SmolLM2-135M-xrt

## Resumen

SmolLM2-135M-xrt es un paquete de pesos cuantizados del modelo HuggingFaceTB/SmolLM2-135M-Instruct, empaquetado en formato propietario `.xrt` para el runtime de inferencia de XformAI, orientado a dispositivos de borde y moviles. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion del checkpoint original de SmolLM2-135M-Instruct a distintas anchuras de cuantizacion (q16, q8, q6, q5, q4 y q3), generadas directamente desde el checkpoint original y no por recuantizacion sucesiva entre paquetes.

El modelo subyacente, SmolLM2-135M-Instruct, es un transformer decoder-only de 135 millones de parametros desarrollado por Hugging Face, disenado para ejecucion en dispositivos con recursos muy limitados. Este empaquetado anade valor practico al permitir elegir entre seis niveles de compresion (de 270 MB a 72 MB) con un equilibrio documentado entre fidelidad de prediccion y velocidad de generacion en CPU.

Su relevancia actual radica en la creciente demanda de LLMs ejecutables en telefonos y hardware embebido sin GPU dedicada. El autor reporta velocidades de 74 a 159 tokens por segundo en un SoC MediaTek Dimensity 1200 usando solo CPU, lo que lo situa como una opcion viable para prototipos de asistentes locales, clasificacion de texto o generacion corta en el propio dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 (formato `.xrt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime XformAI); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde integramente a SmolLM2-135M-Instruct, un transformer decoder-only de 135 millones de parametros con atencion causal estandar. Este repositorio no documenta ningun entrenamiento adicional: los pesos son los del checkpoint base bajo su licencia Apache 2.0, unicamente reformateados y cuantizados a seis anchuras distintas para el runtime XformAI.

La innovacion tecnica del paquete es el proceso de empaquetado: cada anchura se genera directamente desde el checkpoint original, evitando la degradacion acumulativa que sufre la recuantizacion encadenada. La model card reporta la tasa de coincidencia del siguiente token respecto al modelo publicado (100% en q16, 95% en q8, 92,5% en q6, 86% en q5, 61% en q4 y 62,5% en q3), lo que permite al usuario elegir el compromiso entre tamano, fidelidad y velocidad. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO; esa informacion pertenece a la model card de SmolLM2-135M-Instruct, no a este repositorio.

## Capacidades

- Generacion de texto autoregresiva y respuestas a preguntas simples (la model card verifica respuestas correctas a "Capital of France?" y "12 plus 30?" en q16, q8, q6 y q5).
- Instruccion basica y conversacion de un turno, heredadas del ajuste instructivo del modelo base.
- Ejecucion en CPU pura sobre dispositivos moviles (probado en MediaTek Dimensity 1200).
- Seleccion de anchura de cuantizacion segun el compromiso fidelidad/velocidad requerido.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el modelo base SmolLM2 se entreno principalmente en ingles, pero este repositorio no lo declara).

## Casos de uso

- Asistentes locales en aplicaciones moviles: el paquete q8 (137 MB) ofrece 152-159 tokens por segundo en CPU de un Dimensity 1200, suficiente para autocompletado o respuestas cortas sin conexion y sin depender de la nube.
- Clasificacion y etiquetado de texto en el dispositivo: con q5 (102 MB) y un 86% de coincidencia con el modelo original, se puede integrar en pipelines de moderacion o enrutamiento de mensajes con latencia minima.
- Prototipado rapido de funciones de chat: el paquete q16 (270 MB) replica el comportamiento del modelo publicado al 100%, util para validar prompts y flujos antes de optimizar el tamano.
- Demos educativas de LLMs en hardware embebido: el rango de 72 MB a 270 MB permite desplegar el modelo en placas con poca memoria y mostrar el efecto de la cuantizacion en la calidad de salida.
- Generacion de texto auxiliar en herramientas de escritura: q6 (119 MB) mantiene respuestas correctas a preguntas factuales simples con un 92,5% de fidelidad, adecuado para sugerencias de frases o resumenes muy breves.
- Pruebas de integracion del runtime XformAI: los seis paquetes permiten medir throughput y precision del runtime en distintas anchuras antes de adoptarlo en produccion.
- Filtrado previo en pipelines de datos: usar q4 o q3 (85 MB y 72 MB) para descartar contenido obvio con bajo coste computacional, aceptando la perdida de precision documentada en estos paquetes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks academicos (MMLU, HumanEval, GSM8K). Si incluye metricas propias de fidelidad y velocidad:

| Paquete | Tamano | Coincidencia siguiente token | "Capital of France?" | "12 plus 30?" | Tokens/s (Dimensity 1200, CPU) |
|---|---|---|---|---|---|
| q16 | 270 MB | 100% | correcto | correcto | 74-75 |
| q8 | 137 MB | 95% | correcto | correcto | 152-159 |
| q6 | 119 MB | 92,5% | correcto | correcto | 149-157 |
| q5 | 102 MB | 86% | correcto | correcto | 151-156 |
| q4 | 85 MB | 61% | correcto | incorrecto | 135-143 |
| q3 | 72 MB | 62,5% | correcto | incorrecto | 137-142 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el escenario documentado; el modelo esta pensado para CPU. En GPU, los paquetes de 72 MB a 270 MB caben en cualquier tarjeta con mas de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) puede alojar el modelo con holgura, aunque el runtime XformAI esta optimizado para CPU movil.
- Consumer GPU: si, en todas las tarjetas actuales, dado el tamano reducido de los pesos.
- Opciones de despliegue: exclusivamente el runtime XformAI (formato `.xrt`). No hay pesos en safetensors, GGUF ni compatibilidad documentada con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 74-159 tokens por segundo en CPU de MediaTek Dimensity 1200, segun anchura. No se reportan datos para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-xrt (este) | 135 M | no disponible | `.xrt` | Apache 2.0 | Solo runtime XformAI; seis anchuras de cuantizacion; 74-159 tok/s en CPU movil |
| SmolLM2-135M-Instruct | 135 M | no disponible | safetensors | Apache 2.0 | Modelo original; compatible con transformers, llama.cpp y GGUF |
| Qwen2.5-0.5B-Instruct | 500 M | 32 768 | safetensors, GGUF | Apache 2.0 | Mayor capacidad pero requiere mas memoria; ecosistema amplio |
| TinyLlama-1.1B-Chat | 1,1 B | 2048 | safetensors, GGUF | Apache 2.0 | Mas parametros y contexto documentado; no orientado a movil de gama media |

La ventaja diferencial de este paquete es el tamano minimo (72 MB en q3) y la integracion con un runtime movil; su desventaja es la dependencia de un formato propietario sin ecosistema de herramientas.

## Limitaciones y advertencias

- Con 135 millones de parametros, la capacidad de razonamiento, matematicas y conocimiento factual es muy limitada; los fallos en aritmetica simple aparecen ya en q4 y q3.
- La cuantizacion a 4 y 3 bits degrada la fidelidad al 61-62,5% de coincidencia con el modelo original, con errores en preguntas basicas.
- Solo es ejecutable con el runtime XformAI; no hay conversion documentada a GGUF, safetensors ni integracion con frameworks estandar.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue en este repositorio.
- Riesgo de alucinacion alto, inherente al tamano del modelo base; no debe usarse para tareas que requieran precision factual sin verificacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el soporte del runtime.
- El repositorio no registra descargas ni likes y no incluye pipeline declarado, lo que sugiere un proyecto experimental sin validacion externa.
- Las fechas de creacion y actualizacion del repositorio (noviembre y diciembre de 2026) son posteriores a la fecha de referencia habitual; conviene verificar su vigencia antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/SmolLM2-135M-xrt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
