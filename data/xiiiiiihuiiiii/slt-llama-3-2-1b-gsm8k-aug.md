# xiiiiiihuiiiii/SLT-Llama-3.2-1B-GSM8K-Aug

## Resumen

SLT-Llama-3.2-1B-GSM8K-Aug es un checkpoint experimental del metodo Selective Latent Thinking (SLT), presentado en el articulo ICLR 2027 "Selective Latent Thinking: Adaptive Compression of LLM Reasoning Chains". Lo publica el usuario xiiiiiihuiiiii en Hugging Face y parte de meta-llama/Llama-3.2-1B-Instruct como modelo base. El objetivo del metodo es comprimir cadenas de razonamiento: en lugar de generar todos los tokens intermedios de un chain-of-thought, un decoder de caracteristicas pequeno propone los siguientes tokens de razonamiento, una puerta de confianza conserva el prefijo mas largo en el que confia y lo pliega en un unico vector latente; si la puerta no confia en ningun prefijo, el modelo escribe el siguiente token de forma convencional.

El checkpoint se ha entrenado con SLT-RL sobre el conjunto GSM8k-Aug a partir de Llama-3.2-1B. Es relevante porque aborda uno de los cuellos de botella practicos del razonamiento explicito en modelos pequenos: el coste en tokens de salida y latencia asociado a las cadenas de pensamiento largas. Al reducir la longitud de razonamiento (por ejemplo, 5,68 tokens de media en MultiArith o 13,23 en GSM8k segun los resultados del articulo), permite obtener precision en tareas aritmeticas con un presupuesto de generacion mucho menor.

El repositorio ocupa 3,6 GB e incluye, ademas del modelo objetivo completo y su tokenizer, un draft model (decoder de caracteristicas y cabecera de confianza) y un compresor latente en `compress_model.pt`. No es un modelo autonomo de transformers al uso: requiere el codigo del repositorio SLT para ejecutar el bucle de decodificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 1B) con modulo SLT de razonamiento latente (draft model + puerta de confianza + compresor latente) |
| Parametros totales | 1B (modelo base Llama-3.2-1B); parametros del draft model y del compresor: no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (modelo objetivo y draft model) y PyTorch (`compress_model.pt`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-1B-Instruct, un transformer decoder-only de 1.000 millones de parametros con atencion causal estandar. Sobre esa base, SLT anade tres componentes: un draft model que es un decoder de caracteristicas pequeno encargado de proponer los siguientes tokens de razonamiento; una puerta de confianza (`confidence_head_new.safetensors`) que decide cuanto prefijo propuesto merece confianza; y un compresor latente (`compress_model.pt`) que pliega ese prefijo en un unico vector latente. Cuando la puerta no confia en ningun prefijo, el modelo emite el siguiente token de forma normal, de modo que el mecanismo degrada de manera segura a decodificacion estandar.

El entrenamiento del checkpoint corresponde a SLT-RL sobre GSM8k-Aug, partiendo de Llama-3.2-1B. El articulo describe el metodo como una compresion adaptativa de cadenas de razonamiento: el numero de tokens de razonamiento que se emiten explicitamente depende dinamicamente de la confianza de la puerta. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas adicionales como RLHF o DPO mas alla de lo indicado por el nombre SLT-RL. La innovacion tecnica destacable es precisamente el mecanismo de razonamiento latente selectivo, que sustituye parte del chain-of-thought explicito por representaciones latentes.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados del modelo base (no se detalla la lista de idiomas soportados).
- Razonamiento aritmetico y resolucion de problemas matematicos de tipo escolar (GSM8k, GSM-Hard, SVAMP, MultiArith), con cadenas de razonamiento comprimidas mediante SLT.
- Razonamiento con presupuesto reducido de tokens: el mecanismo SLT decide dinamicamente cuantos tokens de razonamiento se escriben de forma explicita.
- Decodificacion con etiquetas think y modo de razonamiento latente controlado por la puerta de confianza.
- Capacidad de continuar la generacion de forma estandar cuando la puerta no confia en ningun prefijo propuesto.
- No se indica soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Evaluacion de investigacion en compresion de razonamiento: el checkpoint sirve para reproducir los experimentos del articulo SLT sobre GSM8k-Aug y comparar precision frente a longitud de razonamiento con el script `scripts/eval.sh`.
- Sistemas de tutoria matematica en dispositivos con recursos limitados: un modelo de 1B con razonamiento comprimido puede resolver problemas aritmeticos escolares generando menos tokens intermedios, lo que reduce latencia y coste en entornos de bajos recursos.
- Prototipado de pipelines de razonamiento eficiente: util para medir el compromiso entre exactitud y numero de tokens de salida en tareas de aritmetica antes de escalar el metodo a modelos mayores.
- Generacion de explicaciones breves para problemas de matematicas basica: al plegar parte de la cadena en vectores latentes, el modelo puede producir respuestas finales con menos texto intermedio, adecuado para interfaces donde se quiere la respuesta y no el desarrollo completo.
- Base para experimentos de destilacion de razonamiento: el par modelo objetivo + draft model + compresor permite estudiar como transferir cadenas de razonamiento a representaciones latentes en modelos pequenos.
- Evaluacion comparativa de metodos de razonamiento latente: sirve como referencia publica para comparar SLT con chain-of-thought estandar en Llama-3.2-1B sobre los cuatro benchmarks reportados.

## Benchmarks y rendimiento

Resultados del articulo con umbral de puerta 0,0 (precision en % / longitud de razonamiento en tokens):

| Benchmark | Precision (%) | Longitud de razonamiento |
|---|---|---|
| GSM8k | 47,23 | 13,23 |
| GSM-Hard | 10,77 | 21,03 |
| SVAMP | 60,80 | 5,86 |
| MultiArith | 98,89 | 5,68 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en estos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en precision completa (fp16/bf16) requiere aproximadamente 2-3 GB para los pesos, mas memoria para el draft model, el compresor latente y el KV cache; en cuantizacion de 4 bits el modelo base cabria en torno a 1 GB, aunque no se proporcionan datos de cuantizacion del checkpoint.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM deberia poder cargar el modelo base en fp16; para el flujo completo con draft model y compresor se recomienda al menos 6-8 GB.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se ejecute el codigo SLT con el checkpoint completo.
- Opciones de despliegue: el checkpoint esta pensado para el repositorio SLT (clonar el repo, descargar con `hf download` y ejecutar `scripts/eval.sh`). No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que el bucle de decodificacion SLT requiere logica personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLT-Llama-3.2-1B-GSM8K-Aug | 1B | No disponible | SLT (latente selectivo), GSM8k 47,23 % | llama3.2 | Hugging Face, requiere repo SLT |
| Llama-3.2-1B-Instruct | 1B | 128K (segun model card oficial) | Chain-of-thought estandar | llama3.2 | Hugging Face, ampliamente soportado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K | Chain-of-thought estandar | Apache 2.0 | Hugging Face, vLLM/llama.cpp |

La comparativa se limita a caracteristicas generales: no se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada para comparar precision en GSM8k, GSM-Hard, SVAMP o MultiArith.

## Limitaciones y advertencias

- Checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion.
- La precision en GSM8k (47,23 %) y especialmente en GSM-Hard (10,77 %) es baja en terminos absolutos, coherente con un modelo base de 1B; no es adecuado para tareas aritmeticas que requieran alta fiabilidad.
- Requiere el codigo del repositorio SLT para funcionar: no es un checkpoint de transformers estandar y no se indica compatibilidad con servidores de inferencia habituales.
- La licencia llama3.2 impone las restricciones de la Llama 3.2 Community License, incluida la politica de uso aceptable; conviene revisarla antes de cualquier uso comercial.
- No se detallan los idiomas soportados ni la longitud de contexto efectiva del checkpoint.
- Riesgo de alucinacion inherente a modelos de 1B, no cuantificado en la informacion disponible.
- El articulo esta fechado en ICLR 2027, por lo que se trata de un trabajo muy reciente y sin replicacion independiente conocida.
- El metodo depende de una puerta de confianza cuyo comportamiento fuera de las tareas aritmeticas de entrenamiento no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/xiiiiiihuiiiii/SLT-Llama-3.2-1B-GSM8K-Aug
- Articulo (arXiv): https://arxiv.org/abs/2605.25745
- Codigo: https://github.com/hunshi34/SLT
- Pagina del proyecto: https://hunshi34.github.io/SLT/
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
