# WangSenQWQ/Senova-4B-v3

## Resumen

Senova-4B-v3 es un ajuste fino del modelo Qwen/Qwen3.5-4B publicado por el usuario WangSenQWQ en Hugging Face. Con 4.539.265.536 parametros, se presenta como un modelo multimodal de tipo image-text-to-text, es decir, orientado a tareas que combinan imagenes y texto. El autor lo posiciona no como un modelo conversacional generico, sino como un sistema especializado para responder preguntas de opcion multiple dentro de un indice de evaluacion propio denominado Decision Index.

La propuesta tecnica se apoya en dos elementos diferenciadores. Por un lado, un entrenamiento con una mezcla revisada de aproximadamente 1,8 millones de ejemplos de alta calidad y etiquetas suaves sobre conjuntos de opciones. Por otro, una estrategia de inferencia llamada Read Twice, que repite el enunciado completo del usuario dos veces dentro de un mismo mensaje y fija el modo de pensamiento desactivado. El modelo se distribuye bajo licencia Apache-2.0 y en formato safetensors para la libreria transformers.

El modelo declara una puntuacion de 67,27 en el Public Decision Index 0.3, con 140.178 de 140.178 peticiones puntuables resueltas con exito. Es relevante advertir que el propio autor reconoce que el inventario de entrenamiento incluye fuentes derivadas de tests, por lo que la cifra debe interpretarse como un resultado de benchmark publico y no como una medida libre de contaminacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-4B; tag qwen3_5 |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (pesos); los derechos del dataset no se ceden con la licencia del modelo |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de aproximadamente 4,5 mil millones de parametros con capacidad de procesamiento de imagen y texto. El ajuste fino se ha realizado sobre una mezcla de entrenamiento revisada de unos 1,8 millones de ejemplos de alta calidad, con etiquetas suaves (soft labels) sobre conjuntos de opciones. No se detalla en la informacion disponible si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion posteriores, ni el numero total de tokens de entrenamiento.

La innovacion mas destacada es la inferencia Read Twice: el servidor de inferencia que acompana al modelo duplica el input renderizado del usuario dentro de un unico mensaje de usuario, fija el modo de pensamiento desactivado y utiliza una unica distribucion de siguiente token por pregunta. El modelo devuelve respuestas tipadas de tipo choice/noul a traves del endpoint POST /v1/systemone. El autor advierte explicitamente que los pesos han sido modificados por el entrenamiento con etiquetas suaves y no constituyen una version sin modificar de Qwen.

## Capacidades

- Respuesta a preguntas de opcion multiple dentro del esquema Decision Index, con salida tipada choice/noul.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Inferencia con Read Twice activado de forma fija, orientada a una unica distribucion de siguiente token por pregunta.
- Modo de pensamiento desactivado de forma fija en el servidor de inferencia incluido.
- Integracion mediante endpoint HTTP propio (POST /v1/systemone) en lugar de generacion conversacional generica.
- Compatibilidad declarada con endpoints (tag endpoints_compatible).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Evaluacion estandarizada de opcion multiple: el modelo se usaria a traves de su servidor de inferencia para responder baterias de preguntas con opciones, aprovechando las etiquetas suaves con las que fue entrenado y el formato de salida tipado.
- Investigacion sobre calibracion de respuestas: la salida de una unica distribucion de siguiente token por pregunta permite analizar la confianza del modelo sin sesgos de muestreo multiple.
- Benchmarking reproducible de modelos pequenos: al fijar Read Twice y el modo de pensamiento desactivado, el servidor ofrece un entorno controlado para comparar resultados entre ejecuciones.
- Experimentos academicos de vision-lenguaje: su naturaleza image-text-to-text permite integrarlo en pipelines que requieran responder preguntas sobre imagenes con opciones predefinidas.
- Prototipado de sistemas de decision asistida: el endpoint POST /v1/systemone devuelve respuestas tipadas que pueden encadenarse en aplicaciones que necesiten una eleccion entre alternativas cerradas.
- Analisis de contaminacion en benchmarks: dado que el autor reconoce fuentes derivadas de tests en el entrenamiento, el modelo puede servir como caso de estudio para metodologias de deteccion de contaminacion.
- Despliegue en entornos con recursos limitados: con 4,54 B de parametros y pesos en safetensors, es viable en infraestructura de una sola GPU para tareas de evaluacion acotadas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Public Decision Index 0.3 | 67,27 | complete=true; 140.178/140.178 peticiones puntuables resueltas con exito |
| Private Full score | no disponible | Determinado por los mantenedores del leaderboard |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano, un modelo de 4,54 B en fp16 requiere aproximadamente 9 GB solo para pesos, mas memoria para activaciones y cache KV.
- GPU recomendadas: no especificadas por el autor. Por tamano, una GPU con 16-24 GB (por ejemplo, RTX 4090, A10G, L4) seria suficiente en fp16; A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: previsiblemente si en modelos con 16 GB o mas en fp16, y en 8-12 GB con cuantizacion, aunque no se publican variantes cuantizadas.
- Opciones de despliegue: el autor indica usar el servidor de inferencia adjunto (repositorio Senova-4B-v3-inference) en lugar de generacion generica. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Senova-4B-v3 | 4,54 B | no disponible | Apache-2.0 | Ajuste fino multimodal para Decision Index con Read Twice | Hugging Face, 34 descargas |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | segun Qwen | Modelo multimodal generalista | Hugging Face |
| Alternativas de 4 B multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- El autor reconoce que el inventario de entrenamiento incluye fuentes derivadas de tests, por lo que la puntuacion publica no debe tratarse como rendimiento libre de contaminacion.
- Los pesos han sido modificados mediante entrenamiento con etiquetas suaves y no equivalen a una version oficial de Qwen.
- El modelo esta disenado para usarse con su servidor de inferencia especifico, no con generacion conversacional generica; usarlo de otra forma puede degradar los resultados.
- Read Twice y el modo de pensamiento desactivado estan fijados en el servidor, lo que limita la flexibilidad de configuracion.
- La licencia Apache-2.0 cubre los pesos, pero no concede derechos sobre el dataset de entrenamiento.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- La puntuacion privada (Private Full score) la determinan los mantenedores del leaderboard y no esta disponible publicamente.
- El numero de descargas (34) y de likes (0) es muy bajo, lo que sugiere escasa validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WangSenQWQ/Senova-4B-v3
- Codigo de inferencia y despliegue: https://github.com/wswsddd/Senova-4B-v3-inference
- Resultados publicos (scores.json): https://huggingface.co/datasets/WangSenQWQ/Senova-4B-v3-decision-index-results/blob/main/runs/senova_4b_v3_readtwice/scores.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
