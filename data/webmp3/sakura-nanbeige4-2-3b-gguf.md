# webmp3/Sakura-Nanbeige4.2-3B-GGUF

## Resumen

Sakura-Nanbeige4.2-3B-GGUF es una cuantizacion comunitaria del modelo Nanbeige4.2-3B, desarrollado por Nanbeige LLM Lab. El modelo original es un modelo de lenguaje compacto orientado a razonamiento y uso como agente, con aproximadamente 4,2 mil millones de parametros, 22 capas ejecutadas dos veces en bucle y entrenado principalmente en ingles y chino. Esta publicacion, mantenida por el usuario webmp3 dentro de la linea Sakura Mini, ofrece dos archivos GGUF de distinto tamano generados mediante una asignacion de bits por tensor basada en sensibilidad medida con divergencia KL real.

El problema que aborda esta ficha es el de la eficiencia en el despliegue: el modelo base en BF16 ocupa alrededor de 8 GB, lo que limita su uso en hardware de consumo. Los dos GGUF publicados (1,65 GiB a 3,40 bpw y 2,38 GiB a 4,89 bpw) permiten ejecutar el modelo en llama.cpp estandar con perdidas de calidad medidas y documentadas, lo que resulta relevante para desarrolladores que necesitan un modelo de razonamiento y agentes en entornos con VRAM limitada.

La relevancia actual radica en su metodo de cuantizacion: en lugar de aplicar recetas fijas, asigna el presupuesto de bits por matriz de pesos segun la sensibilidad medida de cada grupo de tensores, logrando una divergencia KL inferior a la de las recetas por defecto de llama.cpp en tamanos comparables. Es una cuantizacion independiente, no una publicacion oficial de Nanbeige LLM Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 22 capas ejecutadas dos veces en bucle (arquitectura nanbeige en llama.cpp) |
| Parametros totales | 4.169.800.704 (4,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: IQ3_S, Q3_K, IQ3_XXS, Q4_K, Q5_K, IQ4_XS, Q6_K (combinaciones por archivo) |
| Idiomas soportados | ingles y chino (modelo base); no disponible para esta cuantizacion |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Tamano de los archivos | 1,65 GiB (3,40 bpw) y 2,38 GiB (4,89 bpw) |
| Tamano del repositorio | 6,7 GB |
| Libreria | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.2-3B emplea una arquitectura transformer de 22 capas que se ejecutan dos veces en bucle, un esquema de reutilizacion de capas que aumenta la profundidad efectiva sin incrementar el numero de parametros. El modelo esta orientado a razonamiento y a uso como agente, con soporte para etiquetas think y prediccion multi-token. El conteo de bucles se almacena en el archivo GGUF y requiere una compilacion de llama.cpp con soporte para la arquitectura nanbeige (oficial b11259 o posterior).

Esta publicacion concreta no entrena el modelo, sino que lo cuantiza. El proceso parte de los pesos BF16 convertidos con convert_hf_to_gguf.py de llama.cpp. Se calculo una importance matrix con llama-imatrix sobre 96 fragmentos de 512 tokens (mezcla de texto aleman e ingles mas el texto de calibracion publico de bartowski). Cada matriz de pesos grande se cuantizo una vez por cada tipo candidato (Q2_K, IQ2_S, IQ3_XXS, IQ3_S, Q3_K, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0) y el error de cada opcion se escalo por un factor de sensibilidad medido con divergencia KL real: cada grupo de tensores se degradaba de forma aislada y se comparaba la KL resultante con su error de cuantizacion. Finalmente, una asignacion exacta de presupuesto (mochila multiple sobre bytes) eligio un tipo por matriz para cada tamano objetivo, ensamblando el modelo a partir de los tensores ya almacenados sin recuantizar. Las normas, los tensores pequenos y las capas de prediccion multi-token se mantienen en alta precision. No se publican las elecciones por tensor.

## Capacidades

- Generacion de texto conversacional y razonamiento, con soporte de etiquetas think para cadenas de razonamiento.
- Prediccion multi-token, con capas dedicadas mantenidas en alta precision en la cuantizacion.
- Uso como agente y razonamiento multi-paso, segun la orientacion del modelo base.
- Capacidades multilingues limitadas a ingles y chino en el modelo original.
- Compatibilidad con endpoints (tag endpoints_compatible) y con llama.cpp estandar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Razonamiento en local con VRAM limitada: el archivo de 1,65 GiB permite ejecutar el modelo completo en GPUs de consumo de 4 GB o menos, adecuado para prototipos de razonamiento paso a paso con etiquetas think.
- Agentes conversacionales en produccion ligera: el archivo de 2,38 GiB, con solo un 8,3 % de divergencia en el token mas probable respecto al BF16, sirve para asistentes multi-turno donde la fidelidad al modelo original importa mas que el ahorro de memoria.
- Despliegue en CI/CD y herramientas de desarrollo: el texto de calibracion incluye conjuntos de texto de desarrollador, y el modelo base esta orientado a agentes, por lo que encaja en tareas de generacion asistida de codigo y automatizacion de flujos.
- Evaluacion comparativa de cuantizaciones: los datos de KLD y perplejidad publicados permiten usar este repositorio como referencia metodologica para medir el impacto de distintas recetas en modelos de 4B.
- Inferencia en CPU o en dispositivos sin GPU dedicada: los archivos GGUF estandar funcionan en llama.cpp con backend CPU, lo que habilita el modelo en portatiles y servidores sin acelerador.
- Prototipado de pipelines de agentes con presupuesto de memoria estricto: la opcion de 1,65 GiB permite levantar varias instancias en paralelo en una sola GPU para pruebas de enrutamiento o ensembles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente que solo se midieron divergencia KL y perplejidad sobre textos cortos reservados, y que no deben interpretarse como una afirmacion de calidad en tareas.

Metricas de cuantizacion publicadas (KLD menor es mejor; mismo token superior es mejor):

| Cuantizacion | Fuente | Tamano | KLD de | KLD en | KLD dev | KLD wiki | PPL de | Mismo token (media) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Sakura 1,66 GiB | este repositorio | 1,66 GiB | 0,3776 | 0,2101 | 0,1704 | 0,6095 | 5,108 | 81,7 % |
| IQ3_XXS | receta por defecto llama.cpp | 1,66 GiB | 0,4899 | 0,2390 | 0,1979 | 0,7472 | 5,073 | 80,5 % |
| IQ4_XS | receta por defecto llama.cpp | 2,21 GiB | 0,1348 | 0,0437 | 0,0345 | 0,1762 | 4,176 | 91,1 % |
| Sakura 2,38 GiB | este repositorio | 2,38 GiB | 0,0969 | 0,0357 | 0,0518 | 0,1412 | 4,151 | 91,7 % |
| Q4_K_M | receta por defecto llama.cpp | 2,40 GiB | 0,0951 | 0,0437 | 0,0558 | 0,1382 | 4,165 | 91,8 % |

Referencia BF16: PPL de 3,938 (aleman), 2,314 (ingles), 2,134 (dev) y 23,541 (wiki). Medicion con 12 fragmentos de 512 tokens por texto, una sola maquina. El autor senala que las diferencias pequenas de KLD a tamano similar no constituyen un ranking de calidad.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para el archivo de 1,65 GiB y unos 2,8-3 GB para el de 2,38 GiB, incluyendo overhead de contexto y cache KV.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el archivo pequeno; 6 GB o mas para el grande con contexto amplio. Funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin aprovechar su capacidad completa.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: llama.cpp (requiere build b11259 o posterior por la arquitectura nanbeige), Ollama si admite la arquitectura, y servidores compatibles con endpoints. vLLM y TGI no soportan GGUF de forma nativa para esta arquitectura.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Sakura-Nanbeige4.2-3B (esta ficha) | 4,2 B | no disponible | GGUF 1,65 / 2,38 GiB | Apache-2.0 | Cuantizacion comunitaria con asignacion por sensibilidad |
| Nanbeige4.2-3B (base) | 4,2 B | no disponible | BF16 safetensors | Apache-2.0 | Modelo original, referencia de calidad |
| IQ3_XXS / Q4_K_M de llama.cpp sobre el mismo base | 4,2 B | no disponible | GGUF 1,66 / 2,40 GiB | Apache-2.0 | Recetas por defecto; el archivo Sakura de 1,66 GiB logra un 17 % menos de KLD y el de 2,38 GiB un 5 % menos que Q4_K_M |

No se dispone de datos para comparar con modelos de otros laboratorios de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se midio con divergencia KL y perplejidad sobre textos cortos reservados; no hay evaluacion en benchmarks de tareas, por lo que no debe interpretarse como garantia de calidad funcional.
- La cuantizacion siempre degrada la calidad; el archivo de 1,65 GiB presenta una perdida visible (KLD wiki de 0,6095 frente a 0,1412 del grande) y el autor lo desaconseja cuando la memoria no es un limite estricto.
- Cada archivo se asigno con la mejor de dos ejecuciones de calibracion (aleman + ingles, o codigo + ingles); el texto aleman y el de enciclopedia quedaron reservados para ambos.
- El modelo base esta entrenado principalmente en ingles y chino; el rendimiento en castellano no esta documentado y puede ser deficiente.
- Requiere una compilacion de llama.cpp con soporte de la arquitectura nanbeige (b11259 o posterior); versiones anteriores no cargaran el archivo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero son inherentes a un modelo de 4B entrenado con datos mayoritariamente en ingles y chino.
- La licencia Apache-2.0 permite uso comercial, pero al ser una cuantizacion no oficial conviene verificar la licencia del modelo base y citar adecuadamente a Nanbeige LLM Lab.
- No se publican las elecciones de tipo por tensor, lo que limita la reproducibilidad exacta del proceso.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Sakura-Nanbeige4.2-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Coleccion Sakura Mini: https://huggingface.co/collections/webmp3/sakura-mini-6aba73f6a5a41296a3540373
- Texto de calibracion publico de bartowski: no disponible como enlace directo en la informacion proporcionada
- Repositorio de llama.cpp (herramientas llama-imatrix, llama-quantize, llama-perplexity): no disponible como enlace directo en la informacion proporcionada
