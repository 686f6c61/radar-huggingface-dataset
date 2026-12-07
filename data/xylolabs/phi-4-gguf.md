# Xylolabs/phi-4-GGUF

## Resumen

phi-4-GGUF es una distribucion cuantizada en formato GGUF del modelo microsoft/phi-4, publicada por Xylolabs. El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) desarrollado originalmente por Microsoft, y esta version empaqueta los pesos en cuatro niveles de cuantizacion (Q5_K_M, Q4_K_M, IQ4_XS e IQ4_XS-imat) listos para ejecutarse con llama.cpp en CUDA, Metal o CPU.

La relevancia de esta ficha radica en que permite desplegar un modelo de 14,7B en hardware de consumo y en GPUs de centro de datos con un consumo de memoria contenido (entre 8,2 y 10,5 GB por fichero), manteniendo una fidelidad medible frente a la referencia BF16. El autor publica metricas de divergencia KL y de acuerdo top-1, asi como velocidades medidas en una H200, lo que facilita la evaluacion objetiva antes de integrar el modelo.

El modelo esta orientado a generacion de texto conversacional, con soporte declarado de ingles y coreano, licencia MIT y compatibilidad con endpoints. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion del phi-4 de Microsoft, por lo que sus capacidades heredadas dependen del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de microsoft/phi-4) |
| Parametros totales | 14.659.507.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 16K segun la tabla de hardware del autor; contexto nativo del modelo base no confirmado en la informacion disponible |
| Tipos de cuantizacion | Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat |
| Idiomas soportados | en, ko |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); matriz de importancia en formato imatrix |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base microsoft/phi-4, un transformer denso de aproximadamente 14,7B parametros. Esta ficha no aporta detalles sobre la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO en el modelo original; esos datos pertenecen a la model card de Microsoft y no se incluyen en la informacion proporcionada.

La contribucion tecnica de esta publicacion es la conversion a GGUF y la cuantizacion con niveles K-quant e I-quant. El autor incluye una matriz de importancia (`phi-4.imatrix`, 10,70 MB) utilizada para generar los niveles cuantizados, lo que permite aplicar quantizacion con informacion de calibracion. Los ficheros se ejecutan con llama.cpp a partir del commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior, y soportan aceleracion CUDA, Metal y CPU. El flag `--jinja` se emplea en los ejemplos de ejecucion para habilitar el uso de plantillas de chat.

## Capacidades

- Generacion de texto conversacional en ingles y coreano, segun los idiomas declarados.
- Razonamiento y matematicas: capacidades heredadas del modelo base phi-4 de Microsoft, si bien esta ficha no aporta benchmarks propios que las cuantifiquen.
- Generacion de codigo: no se documenta de forma especifica en la informacion disponible, aunque el modelo base esta orientado a tareas de razonamiento y codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas a en y ko segun los metadatos.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con infraestructuras de inferencia tipo endpoint.

## Casos de uso

- Asistente conversacional en local: con el fichero IQ4_XS (8,2 GB) el modelo cabe en GPUs de 12-16 GB y permite desplegar un chatbot multi-turno en estaciones de trabajo sin conexion, usando llama.cpp con `llama-server`.
- Procesamiento por lotes de documentos en ingles: el contexto de 16K permite resumir y extraer informacion de documentos de longitud media en pipelines offline, con Q5_K_M para maximizar fidelidad.
- Generacion de texto en coreano: unico par de idiomas declarado ademas del ingles, adecuado para tareas de redaccion y traduccion asistida en ese idioma.
- Prototipado rapido de aplicaciones de IA: la licencia MIT y el formato GGUF facilitan pruebas en portatiles con CPU o GPU de consumo antes de escalar a modelos mayores.
- Inferencia de alta concurrencia en centro de datos: con una H200 el autor mide 174,38 tok/s en generacion a profundidad 0 y 160,57 tok/s a profundidad 4096, lo que permite servir peticiones con latencia contenida.
- Despliegue en hardware Apple Silicon: los ficheros funcionan en Metal, y la tabla del autor contempla Mac Studio M5 Max y M5 Ultra con memoria unificada de 128 a 512 GB.
- Evaluacion comparativa de cuantizaciones: el autor publica divergencia KL y acuerdo top-1 por fichero, util para seleccionar el nivel de cuantizacion que equilibra tamano y fidelidad en un entorno concreto.

## Benchmarks y rendimiento

El autor no publica benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Si publica metricas de fidelidad de cuantizacion frente a BF16 y velocidades medidas.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q5_K_M | 10,500 GB | 0,005030 | 96,270% | 0,003265 | 97,118% |
| Q4_K_M | 9,059 GB | 0,016550 | 94,039% | 0,012006 | 94,725% |
| IQ4_XS | 8,259 GB | 0,018695 | 93,539% | 0,013586 | 94,412% |
| IQ4_XS-imat | 8,187 GB | 0,017889 | 93,598% | 0,012414 | 94,471% |

| Hardware | Runtime | Fichero | Generacion | Contexto medido |
|---|---|---|---:|---|
| NVIDIA H200 141 GB, 1 GPU | llama-bench b12360 (2d8a325), CUDA 12.8 | Q4_K_M | 174,38 ± 0,38 tok/s (profundidad 0) | batch 1, flash attention, f16 KV, `-ngl 99` |
| NVIDIA H200 141 GB, 1 GPU | llama-bench b12360 (2d8a325), CUDA 12.8 | Q4_K_M | 160,57 ± 0,27 tok/s (profundidad 4096) | batch 1, flash attention, f16 KV, `-ngl 99` |

## Requisitos de hardware

- VRAM estimada para inferencia: 8,2 GB (IQ4_XS-imat), 8,3 GB (IQ4_XS), 9,1 GB (Q4_K_M) y 10,5 GB (Q5_K_M) solo para pesos; hay que sumar la memoria de la cache KV segun contexto y precision.
- GPU recomendadas: RTX 4090 y RTX 3090 (24 GB) con Q5_K_M y contexto 16K; RTX 5090 (32 GB); RTX 6000 Ada o 2 x 24 GB (48 GB); H100 (80 GB); RTX PRO 6000 Blackwell (96 GB); H200 (141 GB); B200 (192 GB); B300 (288 GB).
- Cabe en GPU de consumo: si, en tarjetas de 12-16 GB con las cuantizaciones IQ4_XS o IQ4_XS-imat; en 24 GB cabe Q5_K_M con margen para contexto.
- Memoria unificada: Mac Studio M5 Max (128 GB) y M5 Ultra (256/512 GB) segun la tabla del autor; tambien DGX Spark con 128 GB unificados.
- Opciones de despliegue: llama.cpp (`llama-cli` y `llama-server`) con CUDA, Metal o CPU; el autor no menciona vLLM, Ollama ni TGI de forma explicita.
- Latencia y throughput: 174,38 tok/s en H200 con Q4_K_M a profundidad 0 y 160,57 tok/s a profundidad 4096, con batch 1, flash attention y KV en f16.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas en la informacion proporcionada. A continuacion se comparan parametros y disponibilidad con modelos de tamano similar, marcando como "no disponible" los datos no confirmados.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/phi-4-GGUF | 14,7B | 16K (segun tabla del autor) | MIT | GGUF | Cuantizaciones Q5_K_M a IQ4_XS-imat; metricas KL publicadas |
| microsoft/phi-4 | 14,7B | no disponible | MIT | safetensors | Modelo base original; referencia BF16 |
| Otros modelos de ~14B | no disponible | no disponible | no disponible | no disponible | No se aportan datos en la informacion disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; el modelo hereda los sesgos del phi-4 original.
- Riesgo de alucinacion: no cuantificado en esta ficha; debe evaluarse con pruebas propias antes de usar en produccion.
- Limitaciones de idioma: solo se declaran ingles y coreano; el rendimiento en castellano no esta garantizado.
- Contexto: la tabla del autor indica 16K, pero no se confirma el contexto nativo maximo del modelo base ni el comportamiento de la cache KV a esa longitud.
- Licencia: MIT, lo que permite uso comercial, pero conviene revisar las condiciones del modelo base microsoft/phi-4 y citar la release original de Microsoft.
- Fidelidad de cuantizacion: las cuantizaciones de 4 bits (IQ4_XS, Q4_K_M) muestran un acuerdo top-1 de aproximadamente 93,5-94,7% frente a BF16, con perdida medible respecto a Q5_K_M (96,3-97,1%).
- Compatibilidad: requiere llama.cpp en el commit indicado o posterior; versiones anteriores pueden no interpretar correctamente los ficheros.
- Rendimiento: las velocidades publicadas corresponden a una unica GPU H200 con batch 1; el throughput en otros hardware y con mayor concurrencia no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Licencia: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/LICENSE
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks completos: https://huggingface.co/Xylolabs/phi-4-GGUF/blob/main/BENCHMARKS.md
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/phi-4-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/phi-4-GGUF/resolve/main/accuracy-top1-dark.png
