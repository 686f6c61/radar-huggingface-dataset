# Xylolabs/gemma-4-E4B-it-GGUF

## Resumen
Xylolabs/gemma-4-E4B-it-GGUF es un reempaquetado en formato GGUF del modelo google/gemma-4-E4B-it, publicado por Xylolabs con cuantizaciones pensadas para llama.cpp y llama-cli. El modelo base es de Google, con arquitectura Gemma 4 en variante E4B e instrucción (IT), orientado a generación de texto y a inferencia conversacional, e incorpora además proyectores multimodales (mmproj) en Q8_0 y BF16, lo que permite entrada de imágenes y otro tipo de contenido multimodal a través de llama-mtmd-cli.

La relevancia de este repomodelo es doble: por un lado, aporta un abanico muy amplio de cuantizaciones (desde Q8_0 hasta IQ1_S) con métricas objetivas de divergencia KL frente a BF16, algo poco habitual en repos de cuantización; por otro, el autor revisa periódicamente los ficheros para mejorar la fidelidad a igualdad de tamaño (última actualización el 29 de diciembre de 2026), lo que lo hace útil para despliegues locales con VRAM muy limitada.

Con 7.518.069.290 parámetros completos (según metadatos del Hub) y un tamaño de repositorio de 84,0 GB, el conjunto cubre desde entornos de 12 GB de VRAM (Q8_0 con contexto de 32K) hasta configuraciones por debajo de 3 GB de pesos con cuantizaciones de 1 a 2 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); arquitectura interna detallada no disponible |
| Parametros totales | 7.518.069.290 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la documentacion; la guia de uso de llama-cli emplea `-c 8192` y el autor indica que Q8_0 cabe en una GPU de 12 GB con 32K de contexto |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_S, IQ3_M, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S; proyectores multimodales Q8_0 y BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, llama-cli, llama-mtmd-cli); proyectores mmproj en Q8_0 y BF16 |

## Arquitectura y entrenamiento
El modelo base google/gemma-4-E4B-it pertenece a la arquitectura Gemma 4 de Google. De los metadatos se deduce una arquitectura transformer y el sufijo "E4B" se asocia en la familia a un modelo eficiente en parametros (no se dispone de la ficha tecnica exacta de parametros activos ni de tipo MoE, por lo que este dato queda como no disponible). El modelo GGUF conserva el comportamiento del modelo base entrenado para instrucciones (IT), con un formato conversacional compatible con plantilla de chat Jinja.

El punto diferencial del entrenamiento/derivacion del paquete es el proceso de cuantizacion. Xylolabs declara un proceso de cuantizacion orientado a imatrix (etiqueta `imatrix` en el Hub) y publica una tabla de divergencia KL frente a BF16 respecto a tres referencias: respuestas conversacionales del modelo BF16 (120 preguntas), WikiText-2 y texto reservado en coreano y codigo. Además, el autor indica que llama.cpp lee los embeddings por capa desde el propio fichero y que las cuantizaciones pequeñas (IQ2_S a IQ1_S) requieren aproximadamente 0,6 GB extra de VRAM tras la revisión del 29 de diciembre de 2026.

No se detalla informacion sobre el dataset de entrenamiento del modelo base (tokens, composicion, uso de RLHF/DPO, etc.) porque no figura en la informacion disponible de esta model card.

## Capacidades
- Generación de texto conversacional multilingüe: el modelo declara soporte para ingles y coreano, con formato conversacional de chat.
- Razonamiento y respuestas directas mediante modo "thinking" activable: la guia indica que es posible usar `--chat-template-kwargs '{"enable_thinking":false}'` para responder directamente sin proceso de pensamiento (etiquetas think).
- Multimodalidad: soporte de proyectores (mmproj) en Q8_0 y BF16 para llevar al modelo entrada multimodal con `llama-mtmd-cli`.
- Generación de código: aparece como evaluacion reservada en las metricas KL (texto reservado en coreano y codigo), aunque no se publica un benchmark de HumanEval.
- Inferencia local en llama.cpp: compatible con llama-cli, llama-mtmd-cli y llama.cpp b12531 o posterior, y con endpoints compatibles (`endpoints_compatible` en tags).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-tramo: no disponible de forma especifica; la model card menciona un flujo de "agent prompt" para la descarga y ejecucion, pero no describe capacidades de agente del modelo.
- Capacidades de vision: la existencia de proyectores mmproj indica soporte multimodal, aunque las tareas concretas de vision no estan detalladas en la informacion disponible.
- Audio: no disponible.

## Casos de uso
- Despliegue local en portatiles o workstations con 12 GB de VRAM: usar la cuantizacion Q8_0 (7,346 GB de pesos, 5,018 GB en GPU segun el autor) con contexto de hasta 32K para asistentes conversacionales de largo alcance.
- Entornos con muy poca memoria: cuantizaciones IQ3_XXS o IQ2_M (3,6-3,5 GB de peso, 2,7-2,6 GB en GPU) permiten ejecutar el modelo en GPUs de gama media (8-10 GB) con perdida acotada de fidelidad respecto a BF16 (KL de 0,05-0,07 en chat).
- Inferencia embebida o dispositivos tipo Raspberry/Apple Silicon: cuantizaciones IQ2_XS/IQ2_XXS/IQ1_M por debajo de 3,5 GB de pesos para pruebas de concepto, aceptando un aumento de divergencia KL de 0,10-0,21.
- Asistentes conversacionales con contexto largo: usar Q8_0 o Q6_K (7,0-7,3 GB de pesos) con `-c 8192` o superior para tareas de atencion al cliente y procesado de documentos donde interesa preservar fidelidad del modelo base.
- Procesado de entradas multimodales: pasar `--mmproj mmproj-gemma-4-E4B-it-Q8_0.gguf` a `llama-mtmd-cli` para experimentar con entrada de imagenes junto a texto en local, sin depender de infraestructura en la nube.
- Integracion en pipelines CI/CD de pruebas de inferencia: bajar el GGUF con `hf download` y validar salidas conversacionales contra patrones fijos, usando cuantizaciones Q4_K_M o Q5_K_M (4,9-5,5 GB) para acelerar las pruebas.
- Flujos de agente en codigo: la model card propone entregar una cadena concreta a un agente de programacion para que ejecute llama.cpp y descargue el modelo, lo que puede servir como plantilla de automatizacion de despliegue.
- Experimentacion en investigacion de cuantizacion: comparar la tabla KL publicada (Chat / WikiText-2 / held-out) con tus propios datos para elegir la cuantizacion minima aceptable para una evaluacion concreta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica, sin embargo, metricas de fidelidad de cuantizacion (divergencia KL respecto a BF16) que se recogen a continuacion.

| Cuantizacion | Tamano | En GPU (`-ngl 99`) | Chat KL | WikiText-2 KL | Held-out KL |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 7,346 GB | 5,018 GB | 0,0007 | 0,0020 | 0,0017 |
| Q6_K | 7,073 GB | 4,745 GB | 0,0010 | 0,0024 | 0,0021 |
| Q5_K_M | 5,480 GB | 3,967 GB | 0,0040 | 0,0078 | 0,0081 |
| Q5_K_S | 5,405 GB | 3,891 GB | 0,0045 | 0,0087 | 0,0093 |
| Q4_K_M | 4,977 GB | 3,464 GB | 0,0097 | 0,0169 | 0,0173 |
| Q4_K_S | 4,845 GB | 3,332 GB | 0,0123 | 0,0207 | 0,0208 |
| IQ4_XS | 4,715 GB | 3,488 GB | 0,0111 | 0,0201 | 0,0236 |
| IQ4_NL | 4,417 GB | 3,322 GB | 0,0174 | 0,0314 | 0,0364 |
| Q3_K_M | 4,058 GB | 2,963 GB | 0,0301 | 0,0509 | 0,0544 |
| IQ3_S | 3,897 GB | 2,956 GB | 0,0355 | 0,0634 | 0,0691 |
| IQ3_M | 3,717 GB | 2,776 GB | 0,0463 | 0,0816 | 0,0866 |
| Q2_K | 3,643 GB | 2,702 GB | 0,0538 | 0,0934 | 0,0964 |
| IQ3_XXS | 3,619 GB | 2,679 GB | 0,0563 | 0,0961 | 0,0994 |
| IQ2_M | 3,545 GB | 2,604 GB | 0,0702 | 0,1159 | 0,1190 |
| IQ2_S | 3,316 GB | 2,376 GB | 0,1054 | 0,1638 | 0,1640 |
| IQ2_XS | 3,267 GB | 2,326 GB | 0,1158 | 0,1803 | 0,1808 |
| IQ2_XXS | 3,150 GB | 2,209 GB | 0,1517 | 0,2398 | 0,2259 |
| IQ1_M | 3,013 GB | 2,073 GB | 0,2081 | 0,3237 | 0,3046 |
| IQ1_S | 2,932 GB | 1,991 GB | 0,2585 | 0,3948 | 0,3688 |

Notas de la tabla: el autor indica que estas metricas corresponden a los pesos que `-ngl 99` coloca en VRAM, sin contar contexto, y que dos preguntas del conjunto de chat estaban en el texto de calibracion (hay puntuaciones adicionales sin ellas en BENCHMARKS.md).

## Requisitos de hardware
- VRAM estimada (pesos en GPU segun `-ngl 99`): 5,0 GB (Q8_0), 4,7 GB (Q6_K), 4,0 GB (Q5_K_M), 3,5 GB (Q4_K_M), 3,0 GB (Q3_K_M), 2,6 GB (IQ2_M), 2,0 GB (IQ1_S). Hay que sumar el tramo de contexto KV cache y los proyectores multimodales si se usan.
- GPU recomendadas: el autor indica explicitamente que Q8_0 cabe en una GPU de 12 GB con contexto de 32K; para cuantizaciones Q4/Q5 es razonable esperar 8-10 GB de VRAM efectiva con contexto moderado, y para cuantizaciones de 1-2 bits es posible correr en GPUs de 8 GB o menos segun contexto y backend.
- Cabe en GPU consumer: si, en tarjetas consumer de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070, RTX 5070 y superiores) para las cuantizaciones Q5/Q6/Q8; las cuantizaciones IQ2/IQ3 estan pensadas para entornos de menos de 8 GB.
- Opciones de despliegue: llama.cpp (b12531 o posterior), llama-cli, llama-mtmd-cli para multimodal y cualquier frontend compatible con GGUF. Tambien es compatible con endpoints compatibles segun tags del Hub. Otras integraciones (Ollama, vLLM, TGI) no se mencionan en la informacion disponible para este modelo concreto.
- Latencia y throughput: no disponible. El autor no publica tokens por segundo ni tiempos de respuesta.
- Nota de VRAM: la revision del 29 de diciembre de 2026 indica que IQ2_S a IQ1_S necesitan unos 0,6 GB adicionales de VRAM respecto a la version anterior del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-GGUF | 7.518.069.290 (metadatos) | 8K en uso de ejemplo; 32K con Q8_0 segun autor | Apache-2.0 | GGUF + mmproj | Cuantizaciones desde Q8_0 a IQ1_S con metricas KL publicadas |
| google/gemma-4-E4B-it | No disponible en la informacion | No disponible | No especificada en la informacion | Pesos originales del modelo base | Modelo base; el paquete es una cuantizacion derivada |
| Otras cuantizaciones GGUF del mismo modelo base | No disponibles | No disponibles | Apache-2.0 (heredada) | GGUF | No se dispone de datos de repositorios terceros en la busqueda |

No se dispone en la informacion proporcionada de resultados de benchmark estandar ni de datos detallados de modelos alternativos de la misma categoria para una comparativa numerica. Se recomienda consultar la tabla de divergencia KL del autor como referencia comparativa interna entre cuantizaciones.

## Limitaciones y advertencias
- Idiomas: el modelo declara soporte unicamente para ingles y coreano; no hay evidencia de buen rendimiento en castellano o en otros idiomas, por lo que no es adecuado para produccion en espanol sin evaluacion especifica.
- Alucinacion: no se han publicado evaluaciones de tasas de alucinacion; al tratarse de un modelo de ~7,5B parametros y cuantizado, el riesgo puede incrementarse respecto a BF16, especialmente en cuantizaciones por debajo de Q4.
- Perdida de fidelidad por cuantizacion: las cuantizaciones IQ2 e IQ1 presentan divergencias KL altas (0,07-0,39); no son recomendables para tareas de produccion sensibles a la exactitud.
- Espacio de contexto: no se ha publicado la longitud de contexto oficial del modelo; el uso de `-c 8192` en la guia es un ejemplo y no una cota maxima.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base google/gemma-4-E4B-it, que no se detalla en la informacion disponible.
- Dependencia de version de llama.cpp: la guia exige llama.cpp b12531 o posterior; versiones anteriores pueden no cargar correctamente la plantilla de chat o los proyectores.
- VRAM en cuantizaciones pequenas: la revision del 29 de diciembre de 2026 incrementa en ~0,6 GB el requisito para IQ2_S a IQ1_S; si se copio la version anterior puede haber diferencias de fidelidad y de memoria.
- Calibracion: dos preguntas del conjunto de evaluacion por KL de chat estaban incluidas en el texto de calibracion, lo que puede inflar ligeramente las metricas de chat en cuantizaciones cercanas al limite; el autor detalla las puntuaciones sin ellas en BENCHMARKS.md.
- Compatibilidad multimodal: los proyectores mmproj se han probado en llama-mtmd-cli; otras herramientas (por ejemplo, servidores HTTP de terceros) pueden no soportarlos.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF
- Modelo base en Hugging Face: https://huggingface.co/google/gemma-4-E4B-it
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e4b-it-gguf/
- Tabla de benchmarks del autor: https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/BENCHMARKS.md
- Licencia (archivo del repositorio): https://huggingface.co/Xylolabs/gemma-4-E4B-it-GGUF/blob/main/LICENSE
- Repositorio del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
