# wecvte/Qwen3.8-27B-SensiLLM-GGUF

## Resumen
Qwen3.8-27B-SensiLLM-GGUF es una cuantizacion no oficial del modelo Qwen/Qwen3.8-27B (familia Qwen3 de Alibaba Cloud) en formato GGUF, publicada por el usuario wecvte. No se ha reentrenado ni ajustado: el autor convierte los pesos originales a GGUF y elige el tipo de cuantizacion de cada matriz mediante la puntuacion de importancia SensiLLM, que combina error de peso, actividad RMS de la entrada y sensibilidad de la salida.

El modelo promete un equilibrio ajustado de tamano y fidelidad frente al original en bf16: el archivo ocupa 16,16 GB y alcanza un 94,9 % de acuerdo en el siguiente token frente al modelo sin comprimir, ligeramente por encima de los 93,2 % del Q4_K_M de Ollama y con 0,85 GB menos que el Q4_K_M con imatrix de llama.cpp. Es una propuesta interesante para quien despliega el modelo Qwen3.8-27B en GPUs de consumo o servidores con VRAM limitada y quiere reducir el peso manteniendo calidad; el propio autor advierte de que la ventaja es pequena y medida con una metodologia concreta.

El paquete es solo texto: se excluye la parte de vision del modelo base. El codigo del metodo esta disponible bajo licencia MIT, mientras que los pesos heredan Apache 2.0 del modelo original. Los parametros totales registrados en el Hub son 27.320.697.856 (unos 27,3 mil millones).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.8-27B; detalle de bloques no disponible) |
| Parametros totales | 27.320.697.856 (~27,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la info (el autor cita una prueba de 4096 tokens) |
| Tipos de cuantizacion | Mezcla per-tensor: 2 IQ3_S, 185 IQ4_XS, 40 Q4_K, 160 Q5_K, 13 Q6_K (400 matrices) |
| Idiomas soportados | no disponible (calibracion con textos en ingles y espanol) |
| Licencia | Apache 2.0 (pesos); MIT (codigo en `code/`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3.8-27B, del que se hereda la arquitectura transformer. Esta version GGUF no introduce cambios arquitectonicos: el autor convierte los pesos originales con llama.cpp (commit `b3c478156041f545dc4f36a036e1a283ccac62b2`) y asigna un tipo de cuantizacion distinto a cada matriz.

El metodo SensiLLM estima el dano de un error de cuantizacion con `damage = (weight error x RMS activity of its input x sensitivity of its output)^2`, midiendo actividad y sensibilidad (aproximacion de Fisher diagonal con objetivos muestreados de las propias predicciones del modelo). Con esas medidas se evalúan cinco tipos de cuantizacion (IQ3_S, IQ4_XS, Q4_K, Q5_K y Q6_K) por matriz y una busqueda lagrangiana reparte los tipos con el minimo dano total dentro de un presupuesto de tamano del 95 % respecto al Q4_K_M con imatrix. Los gradientes solo se usan para medir: no hay entrenamiento ni fine-tuning. El presupuesto final arroja 16,16 GB de archivo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO, que corresponden al modelo base Qwen/Qwen3.8-27B y no se detallan en esta model card.

## Capacidades
- Generacion de texto conversacional en formato GGUF (pipeline `text-generation`, etiqueta `conversational`).
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).
- Razonamiento, codigo, matematicas y capacidades multilingues: no documentadas explicitamente en esta model card (dependen del modelo base Qwen3.8-27B).
- Solo texto: se excluye el modulo de vision del modelo original.
- No se menciona soporte de tool calling, function calling ni agentes multi-paso en la informacion disponible.
- No se menciona modo "thinking" ni etiquetas think en la informacion disponible.
- Uso previsto con `llama-cli` y `ollama` via `Modelfile` proporcionado en el repositorio.

## Casos de uso
- Despliegue en GPUs de consumo con VRAM ajustada: el archivo de 16,16 GB permite cargar un modelo de 27 B en GPUs de 24 GB o 48 GB consumiendo menos VRAM que el Q4_K_M/16,81 GB de Ollama; el autor reporta 16,56 GB de memoria en Ollama con contexto 4096 en una RTX 3060 de 12 GB (no cabe entero en 12 GB).
- Sustitucion de pesos por defecto en pipelines de llama.cpp: el archivo se ejecuta con `llama-cli -m` sin modificaciones, por lo que se puede sustituir un GGUF Q4_K_M por este sin tocar la aplicacion.
- Prototipado local de asistentes conversacionales en espanol o ingles: la calibracion incluye textos en ciencia, codigo, enciclopedias y novelas en esos idiomas; el modelo soporta conversacion multi-turno (formato `conversational`), aunque no se documenta longitud de contexto.
- Investigacion sobre cuantizacion y fidelidad: el autor distribuye el codigo (MIT) y las instrucciones para reproducir el metodo SensiLLM, por lo que es un caso de uso para reproducir o portar la tecnica a otros modelos.
- Evaluacion de trade-offs de despliegue: sirve para estudiar el compromiso entre tamano (16,16 GB) y acuerdo con el original (94,9 %), como referencia frente a Q4_K_M con imatrix.
- Inferencia offline con Ollama: el repo incluye un `Modelfile`; el flujo `ollama create`/`ollama run` facilita desplegar una instancia local sin conexion a Internet en entornos de laboratorio o desarrollo.

## Benchmarks y rendimiento
Tabla publicada por el autor. El acuerdo es la proporcion de posiciones donde el modelo predice el mismo siguiente token que el modelo bf16 original, medido sobre 1280 secuencias de 128 tokens no utilizadas para la calibracion. Menor perplejidad es mejor.

| Modelo | Tamano (GB) | Acuerdo | Perplejidad |
|---|---:|---:|---:|
| Original sin comprimir (bf16) | 54,66 | 100 % | 11,35 |
| **Este archivo** | **16,16** | **94,9 %** | 11,41 |
| Ollama `qwen3.8:27b-q4_K_M` | 16,81 | 93,2 % | 11,48 |
| llama.cpp Q4_K_M con imatrix | 17,01 | 94,7 % | 11,41 |

El autor indica que no se ha comparado con el modo automatico per-tensor de llama.cpp (`--target-size`), que en un modelo pequeno (Qwen2.5-1.5B) empató con su metodo. No hay datos de benchmarks de razonamiento, programacion ni seguimiento de instrucciones.

## Requisitos de hardware
- VRAM estimada para inferencia: el archivo GGUF ocupa 16,16 GB en disco; en Ollama el autor midio 16,56 GB de memoria con contexto de 4096, y 17,23 GB para el archivo Q4_K_M de Ollama en las mismas condiciones.
- No cabe entero en una GPU de 12 GB (probado con RTX 3060 de 12 GB, con descarga a RAM/CPU). Es necesario dividir capas parcialmente o usar una GPU de 24 GB.
- GPUs recomendadas: no especificadas por el autor; por tamano, encajan tarjetas con 24 GB o mas (no se citan modelos concretos). Con RTX 3060 de 12 GB funciona con capas en CPU, aunque ralentizado.
- Opciones de despliegue: llama.cpp (`llama-cli -m Qwen3.8-27B-SensiLLM-95.gguf`) y Ollama mediante el `Modelfile` incluido en el repositorio. No se mencionan vLLM, TGI ni otros motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano (GB) | Acuerdo vs bf16 | Perplejidad | Licencia | Notas |
|---|---:|---:|---:|---|---|
| Qwen3.8-27B-SensiLLM-95 (este) | 16,16 | 94,9 % | 11,41 | Apache 2.0 | Mezcla per-tensor por importancia SensiLLM |
| Ollama `qwen3.8:27b-q4_K_M` | 16,81 | 93,2 % | 11,48 | Apache 2.0 | Cuantizacion Q4_K_M de Ollama |
| llama.cpp Q4_K_M con imatrix | 17,01 | 94,7 % | 11,41 | Apache 2.0 | Cuantizacion Q4_K_M con matriz de importancia |
| Qwen/Qwen3.8-27B (bf16 original) | 54,66 | 100 % | 11,35 | Apache 2.0 | Referencia sin comprimir |

No se dispone de comparacion con otros modelos de familia distinta (Llama, Mistral, etc.) en la informacion proporcionada.

## Limitaciones y advertencias
- El autor advierte que el beneficio es modesto (0,65 GB, un 3,9 %, menos que Ollama Q4_K_M) y que no se ha comparado contra el modo automatico per-tensor `--target-size` de llama.cpp; no debe leerse como "mejor que llama.cpp".
- La calibracion y la mayoria de secuencias de prueba provienen de las mismas fuentes (ciencia en ingles y espanol, codigo, enciclopedias y novelas), lo que puede favorecer a este archivo frente a cuantizaciones calibradas con otros datos, como la de Ollama.
- El acuerdo y la perplejidad miden proximidad al original bf16; no hay benchmarks de razonamiento, programacion ni seguimiento de instrucciones, por lo que no se puede garantizar el mismo comportamiento en esas tareas.
- Solo texto: la parte de vision del modelo Qwen original no esta incluida.
- Modelo no oficial y ajeno a Qwen o Alibaba Cloud; no cuenta con soporte del fabricante.
- La licencia Apache 2.0 se hereda del modelo original (copyright 2026 Alibaba Cloud); el código en `code/` es MIT. Hay que revisar los terminos de uso del modelo base antes de produccion.
- Riesgo de alucinacion y sesgos: no se documentan en la model card; al ser una cuantizacion de Qwen, hereda los riesgos del modelo base.
- Idiomas soportados no documentados; aunque la calibracion usa ingles y espanol, no hay uso de tokenizador ni lista oficial.
- Longitud de contexto: no se documenta en la ficha; el autor solo prueba con 4096 tokens.
- El proceso que genera este archivo no ha sido reejecutado completo en 27B con el programa de `code/`; el autor indica que selecciona las mismas matrices y tipos con las mismas medidas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wecvte/Qwen3.8-27B-SensiLLM-GGUF
- Codigo del metodo (en el propio repo): https://huggingface.co/wecvte/Qwen3.8-27B-SensiLLM-GGUF/tree/main/code
- Repositorio GitHub de SensiLLM-GGUF: https://github.com/Andres-PC3901/SensiLLM-GGUF
- Repositorio GitHub de SensiLLM: https://github.com/Andres-PC3901/SensiLLM
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Archivo de tipos de tensores: https://huggingface.co/wecvte/Qwen3.8-27B-SensiLLM-GGUF/blob/main/tensor_types.txt
