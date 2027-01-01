# SLM-Quant/Supra-50M-Instruct-GGUF

## Resumen

Supra-50M-Instruct-GGUF es el repositorio de cuantizaciones en formato GGUF del modelo SupraLabs/Supra-50M-Instruct, publicado por SLM-Quant. Se trata de una conversión destinada a ejecución con llama.cpp y herramientas compatibles, no de un modelo entrenado desde cero: el trabajo de SLM-Quant se limita a generar los ficheros cuantizados a partir de los pesos originales de SupraLabs.

Con 51.786.240 parámetros (~51,8 M) en los metadatos del Hub y un tamaño de repositorio de 0,1 GB, el modelo pertenece a la categoría de small language models (SLM) orientados a inferencia en CPU y hardware de muy bajos recursos. El sufijo "Instruct" indica que el modelo base ha pasado por un proceso de ajuste para seguir instrucciones, aunque la model card de esta conversión no detalla dicho proceso.

Su relevancia práctica es acotada pero clara: permite ejecutar un modelo conversacional ligero en entornos sin GPU, con tres niveles de cuantización (Q4_K_M, Q5_K_M y Q8_0) que ocupan entre 35,7 MB y 53,6 MB en disco. La licencia Apache 2.0 facilita su integración en proyectos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: SupraLabs/Supra-50M-Instruct) |
| Parametros totales | 51.786.240 (~51,8 M) |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no especifica la arquitectura del modelo original SupraLabs/Supra-50M-Instruct: no se indica si es un transformer denso, un modelo hibrido, ni detalles de atencion, capas o dimensiones. Dado el tamano de 51,8 millones de parametros y el uso del pre-tokenizador `gpt-2` en la conversion, cabe esperar un transformer de tipo GPT, pero esto es una inferencia y no un dato confirmado en la model card.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Lo unico conocido sobre el proceso es que SLM-Quant convirtio los pesos originales a GGUF mediante la herramienta de llama.cpp con el pre-tokenizador `gpt-2`, y que los IDs de token coincidieron con los de Hugging Face en las entradas de prueba realizadas. La model card advierte que algunos tensores pueden usar un tipo distinto al que sugiere el nombre del fichero, detalle consultable en `quant_manifest.json`.

## Capacidades

- Generacion de texto autoregresiva mediante llama.cpp y librerias compatibles (`llama-cpp-python`, `llama-completion`).
- Ajuste para seguir instrucciones (sufijo "Instruct" en el modelo base), aunque no se detalla el formato de prompt ni la plantilla de chat.
- Ejecucion en CPU sin GPU, con velocidades de generacion de decenas a cientos de tokens por segundo en el hardware de referencia.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub), lo que permite servir el modelo con la infraestructura de Hugging Face si el formato es aceptado.
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, audio, tool calling, agentes ni multilingueismo. Cualquier asuncion al respecto carece de respaldo en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de texto en local: con 35,7 MB en Q4_K_M, el modelo cabe en cualquier maquina moderna y puede usarse para completar prompts o generar borradores en aplicaciones de escritorio sin conexion.
- Prototipado rapido de pipelines de inferencia: sirve para validar integraciones con llama.cpp, `llama-cpp-python` o servidores compatibles antes de desplegar modelos mayores, gracias a su baja huella de memoria.
- Clasificacion o etiquetado ligero por generacion: en escenarios donde la latencia importa mas que la precision maxima, puede generar respuestas cortas prefijadas con plantillas para tareas de etiquetado simple.
- Educacion y formacion en LLM: su tamano permite inspeccionar cuantizacion, tokenizacion y flujos de conversion GGUF en practicas docentes sin requerir GPU.
- Generacion de texto en dispositivos con recursos muy limitados: Raspberry Pi, mini-PCs o sistemas embebidos de CPU pueden ejecutar el fichero Q4_K_M con llama.cpp.
- Pruebas de conversion de formatos: util para comparar el comportamiento de las cuantizaciones Q4_K_M, Q5_K_M y Q8_0 dentro de un mismo backend antes de decidir una estrategia de cuantizacion para modelos mas grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de velocidad medidas con `llama-bench` en CPU (Intel Xeon a 2,00 GHz, 2 hilos):

| Fichero | Cuantizacion | Tamano | Generacion (tokens/s) | Prompt (tokens/s) |
|---|---|---|---|---|
| Supra-50M-Instruct-Q4_K_M.gguf | Q4_K_M | 35.7 MB | 203.7 | 991.2 |
| Supra-50M-Instruct-Q5_K_M.gguf | Q5_K_M | 39.1 MB | 105.1 | 605.4 |
| Supra-50M-Instruct-Q8_0.gguf | Q8_0 | 53.6 MB | 148.1 | 618.8 |

El autor advierte que estas cifras no miden calidad de salida y que variaran en otro hardware.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el fichero Q4_K_M ocupa 35,7 MB en disco y su requisito de memoria es de decenas de megabytes, por lo que la inferencia es viable indistintamente en GPU o CPU.
- GPU recomendadas: cualquier GPU con mas de 1 GB de memoria sirve, incluidas integradas; no se requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU de consumo y en CPU de gama baja (la medicion se hizo en un Xeon a 2 GHz con 2 hilos).
- Opciones de despliegue: llama.cpp (`llama-completion`), `llama-cpp-python`, y cualquier runtime compatible con GGUF. No se detallan instrucciones para vLLM, TGI, Ollama u otros, aunque el formato GGUF es compatible con Ollama si existe un Modelfile adapado.
- Latencia y throughput: segun `llama-bench` en el entorno citado, 203,7 tokens/s de generacion y 991,2 tokens/s de prompt para Q4_K_M; 105,1 y 605,4 para Q5_K_M; 148,1 y 618,8 para Q8_0.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de tamano o categoria equivalentes de los cuales se dispongan datos verificables.

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo base; dado su tamano y la ausencia de documentacion, la probabilidad de sesgos y alucinaciones es alta y no puede cuantificarse.
- No se especifican idiomas soportados; la unica pista (pre-tokenizador `gpt-2`) sugiere un enfoque predominantemente en ingles, pero no esta confirmado.
- No se indica longitud de contexto; no asumir ventanas largas en produccion.
- La model card advierte que la coincidencia de IDs de token con Hugging Face se comprobo en entradas de prueba, lo cual no es prueba para cualquier entrada posible; pueden existir discrepancias de tokenizacion en casos limite.
- Algunos tensores pueden estar cuantizados con un tipo distinto al indicado en el nombre del fichero; revisar `quant_manifest.json` si la precision exacta es critica.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base SupraLabs/Supra-50M-Instruct por si hubiera restricciones adicionales no reflejadas en esta conversion.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el mismo dia; no hay historial de uso que sirva de referencia.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Quant/Supra-50M-Instruct-GGUF
- Modelo base: https://huggingface.co/SupraLabs/Supra-50M-Instruct
- Grafica de tamano y velocidad: https://huggingface.co/SLM-Quant/Supra-50M-Instruct-GGUF/resolve/main/size_vs_speed.png
- Manifiesto de cuantizacion: https://huggingface.co/SLM-Quant/Supra-50M-Instruct-GGUF/resolve/main/quant_manifest.json
