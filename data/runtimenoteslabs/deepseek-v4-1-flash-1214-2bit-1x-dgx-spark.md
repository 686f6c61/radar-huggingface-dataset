# runtimenoteslabs/DeepSeek-V4.1-Flash-1214-2bit-1x-DGX-Spark

## Resumen

DeepSeek-V4.1-Flash-1214-2bit-1x-DGX-Spark es una cuantizacion de 2 bits de los expertos del modelo DeepSeek-V4.1-Flash-1214, empaquetada por runtimenoteslabs para ejecutarse en una unica maquina NVIDIA DGX Spark (o cualquier equipo GB10 con 128 GB de memoria). Mantiene la atencion, los expertos compartidos, los routers y la capa de salida en los 8 bits originales de DeepSeek, mientras que los 15.360 expertos se almacenan a 2 bits en formato EXL3 y se leen desde SSD durante la inferencia.

El paquete incluye tambien DSpark, el modelo borrador de DeepSeek para decodificacion especulativa, y requiere un motor de inferencia especifico publicado en un repositorio de GitHub del mismo autor. Segun la model card, el resultado es de 37,3 tok/s para una peticion individual, frente a 12,4 tok/s con los pesos de 4 bits originales de DeepSeek, y alcanza un 92,9% en GPQA Diamond con el modo de razonamiento activado.

Su relevancia radica en que demuestra que un modelo MoE de gran tamano puede servirse en hardware de escritorio con 128 GB de memoria unificada mediante offloading a SSD y decodificacion especulativa, a costa de una perdida moderada de precision en tareas de conocimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con atencion, expertos compartidos, routers y capa de salida en 8 bits; 15.360 expertos a 2 bits |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 120.000 tokens (prompts) segun la model card |
| Tipos de cuantizacion | EXL3 a 2 bits para expertos; 8 bits para atencion, expertos compartidos, routers y salida |
| Idiomas soportados | en, zh (la model card reporta resultados en MMMLU en aleman) |
| Licencia | MIT |
| Formato de pesos | safetensors (rank0/layer*.safetensors, global.safetensors, mtp.safetensors) y binarios EXL3 (experts_exl3.bin, drafts_mx.bin) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un transformer de mezcla de expertos desarrollado por DeepSeek. Esta version es una cuantizacion derivada: los expertos provienen del trabajo de BobClawblaw (DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg) y se reempaquetan sin modificar los pesos. La mayor parte de los parametros (137 GB de expertos) se almacena a 2 bits en formato EXL3 y se lee desde SSD en tiempo de ejecucion; el resto de componentes se conserva a 8 bits.

El paquete incorpora DSpark, el modelo borrador de DeepSeek, para decodificacion especulativa, lo que explica la mejora de velocidad frente a los pesos de 4 bits originales. El motor de inferencia es un fork de spark-engine de fly9i, adaptado por runtimenoteslabs, y expone una API compatible con OpenAI. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en ingles y chino, con soporte adicional de otros idiomas (se reportan resultados en aleman).
- Razonamiento con modo de pensamiento activable (thinking), con 92,9% en GPQA Diamond segun la model card.
- Resolucion de problemas matematicos (97,0% en GSM8K con 200 problemas).
- Generacion de codigo (97,0% en HumanEval y 87,0% en MBPP).
- Tool calling y function calling (90,7% en BFCL con 150 llamadas).
- API compatible con OpenAI con soporte de prompts de hasta 120.000 tokens.
- Decodificacion especulativa mediante el modelo borrador DSpark incluido.
- Capacidades de agentes y razonamiento multi-paso derivadas del modelo base, aunque no se detallan en la model card.

## Casos de uso

- Asistente de codigo en local: el modelo puede generar y revisar codigo con 97,0% en HumanEval, ejecutandose integramente en una maquina GB10 sin depender de la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Razonamiento tecnico con modo thinking: para consultas complejas de ingenieria o ciencia, el modo de pensamiento activado alcanza 92,9% en GPQA Diamond, por lo que puede emplearse como asistente de analisis tecnico en una estacion de trabajo.
- Agentes con tool calling: con 90,7% en BFCL, el modelo puede integrarse en flujos de agentes que invocan funciones externas, como consultas a bases de datos o APIs internas, a traves de la API compatible con OpenAI.
- Procesamiento de documentos largos: la ventana de hasta 120.000 tokens permite analizar contratos, informes o codebases completos en una sola peticion, util para resumenes y extraccion de informacion.
- Atencion al cliente multilingue en ingles y chino: el soporte nativo de en y zh, junto con el rendimiento en MMMLU en aleman (74,8%), lo hace apto para equipos de soporte en organizaciones con clientes en esos idiomas.
- Prototipado e investigacion en hardware de escritorio: investigadores que necesitan evaluar un MoE grande sin acceso a clusters pueden desplegarlo en un DGX Spark con 128 GB de memoria, usando el offloading a SSD para los expertos.
- Generacion aumentada por recuperacion (RAG) local: la combinacion de contexto largo y despliegue local permite construir pipelines RAG sobre documentacion sensible sin enviar datos a terceros.

## Benchmarks y rendimiento

Resultados reportados en la model card con el modo thinking desactivado, comparando los expertos a 2 bits con los de 4 bits de DeepSeek:

| Test | 2 bits | 4 bits |
|---|---:|---:|
| GSM8K, 200 problemas de matematicas | 97,0% | 96,0% |
| HumanEval, 164 problemas de codigo | 97,0% | 96,3% |
| MBPP, 100 problemas de codigo | 87,0% | 87,0% |
| BFCL, 150 llamadas a herramientas | 90,7% | 89,3% |
| TriviaQA, 600 hechos | 87,2% | 88,2% |
| MMLU-Pro, primeros 300 | 66,0% | 69,3% |
| MMLU-Pro, otros 1.000 | 67,6% | 70,8% |
| MMMLU en aleman, 600 | 74,8% | 78,5% |

Con thinking activado se reporta un 92,9% en GPQA Diamond. Rendimiento de inferencia: 37,3 tok/s para una peticion individual, frente a 12,4 tok/s con los pesos de 4 bits originales de DeepSeek.

## Requisitos de hardware

- GPU: una unica NVIDIA DGX Spark o cualquier maquina GB10 con 128 GB de memoria.
- VRAM/memoria: 128 GB de memoria unificada; los expertos (137 GB) se leen desde SSD, por lo que se requiere aproximadamente 360 GB de disco libre segun la model card (151 GB de estos archivos y 203 GB de tablas de busqueda de DeepSeek).
- Software: CUDA 13.0 y Python 3.12; sin sesion de escritorio ni otros procesos en la GPU.
- No cabe en GPU de consumo convencionales (RTX 4090, etc.) por el requisito de 128 GB de memoria.
- Despliegue: motor propio del repositorio de GitHub del autor, con script `./serve.sh start` que expone una API compatible con OpenAI en http://127.0.0.1:8888/v1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,3 tok/s para una peticion individual; no se reportan datos de concurrencia ni de latencia por token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (4 bits, original) | no disponible | no disponible | 92,9% GPQA Diamond (thinking); 12,4 tok/s en GB10 | MIT | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg | no disponible | no disponible | no disponible | MIT | Hugging Face (BobClawblaw) |
| Este modelo (2 bits, 1x DGX Spark) | 15.360 expertos a 2 bits | 120.000 tokens | 37,3 tok/s; 92,9% GPQA Diamond (thinking); 97,0% GSM8K | MIT | Hugging Face (runtimenoteslabs) |

## Limitaciones y advertencias

- Perdida de precision en conocimiento general: MMLU-Pro baja de 69,3% a 66,0% y de 70,8% a 67,6%, y MMMLU en aleman cae de 78,5% a 74,8% respecto a los expertos de 4 bits.
- Dependencia de un motor especifico: los archivos solo funcionan con el engine del repositorio de GitHub del autor, lo que limita la portabilidad y complica el mantenimiento.
- Requisitos de disco elevados: aproximadamente 360 GB libres, con lectura de expertos desde SSD en tiempo de ejecucion, lo que puede afectar la latencia bajo carga.
- Entorno muy restringido: requiere CUDA 13.0, Python 3.12 y una maquina GB10 sin sesion de escritorio ni otros procesos en la GPU.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion a 2 bits puede agravarlo en tareas de conocimiento factual.
- Cobertura idiomatica limitada oficialmente a ingles y chino; el rendimiento en otros idiomas es inferior.
- Licencia MIT en este paquete y en los modelos base, sin restricciones comerciales conocidas, pero conviene verificar las condiciones del modelo original de DeepSeek.
- El paquete no incluye las tablas de busqueda de DeepSeek (203 GB), que deben descargarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/runtimenoteslabs/DeepSeek-V4.1-Flash-1214-2bit-1x-DGX-Spark
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion intermedia: https://huggingface.co/BobClawblaw/DeepSeek-V4.1-Flash-1214-EXL3-2.0bpw-dense6bpw-mcg
- Repositorio del motor: https://github.com/runtimenoteslabs/DeepSeek-V4.1-Flash-1214-1x-DGX-Spark
- Blog sobre el motor: https://runtimenotes.com/blog/optimizing-deepseek-v4-1-flash-1214-inference-on-a-single-gb10/
- Blog con benchmarks y receta: https://runtimenotes.com/blog/deepseek-v4-1-flash-1214-on-one-gb10-benchmarks-and-recipe/
- Formato EXL3: https://github.com/turboderp-org/exllamav3
- Motor base spark-engine: https://github.com/fly9i/spark-engine
