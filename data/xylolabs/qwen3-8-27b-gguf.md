# Xylolabs/Qwen3.8-27B-GGUF

## Resumen

Xylolabs/Qwen3.8-27B-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen/Qwen3.8-27B, publicada por Xylolabs para su uso con llama.cpp sobre CUDA, Metal o CPU. El modelo base es un transformer multimodal de 27.320.697.856 parametros (27,3 mil millones) con capacidad image-text-to-text, es decir, acepta entradas de imagen y texto y genera texto. Esta ficha describe la version cuantizada, que es la que se distribuye en este repositorio.

El repositorio resuelve un problema practico: ejecutar un modelo de 27B en hardware de consumo y estaciones de trabajo sin GPU de centro de datos. Ofrece diez niveles de cuantizacion entre 9,949 GB (Q2_K) y 29,047 GB (Q8_0), ademas de dos proyectores de vision (mmproj) en F16 (0,928 GB) y Q8_0 (0,629 GB) para habilitar la entrada de imagenes. El repositorio completo ocupa 169,7 GB e incluye ficheros imatrix para guiar la cuantizacion.

Es relevante ahora porque combina tres factores poco frecuentes en un mismo paquete: licencia Apache 2.0 (uso comercial sin restricciones adicionales), soporte multimodal via mmproj y un conjunto de cuantizaciones con metricas de divergencia KL y acuerdo top-1 publicadas frente a los pesos BF16 de referencia, lo que permite elegir el nivel de compresion con datos objetivos en lugar de a ciegas. El modelo tiene 79.529 descargas y 3 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.8-27B; el repositorio solo documenta el formato GGUF) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K segun la tabla de hardware del autor; 32K en configuraciones de 24 GB; 8192 en los ejemplos de llama-cli |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS-imat, Q3_K_M, IQ3_M, IQ3_S, Q2_K; mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores de vision mmproj en GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen/Qwen3.8-27B en la documentacion proporcionada: no se detalla si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de tokens de entrenamiento, la composicion del dataset o si hubo fases de RLHF o DPO. El pipeline declarado es image-text-to-text, lo que confirma que el modelo base integra un codificador de vision acoplado a un decodificador de lenguaje, y el repositorio incluye proyectores mmproj separados que materializan ese acoplamiento en llama.cpp.

La innovacion tecnica documentada por Xylolabs esta en el proceso de cuantizacion, no en el modelo. El autor publica ficheros imatrix (matrices de importancia) de 13,64 MB y 27,30 MB que se usan para guiar la cuantizacion de tipo IQ y de tipo K, y proporciona metricas de fidelidad frente a BF16 sobre WikiText-2, sobre un conjunto de chat y sobre un conjunto held-out. La model card menciona un modo de razonamiento que puede desactivarse pasando `--chat-template-kwargs '{"enable_thinking":false}'` a llama.cpp, lo que implica que el modelo base usa etiquetas think durante la generacion; la version cuantizada conserva ese comportamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, con plantilla de chat compatible con `--jinja`.
- Entrada de imagenes (image-text-to-text) mediante los proyectores mmproj F16 o Q8_0, con preguntas y respuestas sobre el contenido visual.
- Modo de razonamiento activable o desactivable: por defecto el modelo puede emitir un paso de razonamiento con etiquetas think, y con `enable_thinking: false` responde de forma directa.
- Soporte bilingue limitado a ingles y coreano segun los metadatos del Hub.
- Ejecucion en llama.cpp sobre CUDA, Metal y CPU, lo que habilita despliegue en GPU de consumo, Apple Silicon y servidores sin acelerador.
- Servidor HTTP mediante `llama-server`, con la misma interfaz de flags que `llama-cli`.
- No se documenta soporte explicito de tool calling, function calling ni de razonamiento agente multi-paso en la informacion disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y permite 32K de contexto, suficiente para sesiones de chat largas sin salir del equipo del usuario.
- Analisis de documentos con imagenes: usando `llama-server` con `--mmproj mmproj-Qwen3.8-27B-Q8_0.gguf`, se pueden enviar capturas, diagramas o paginas escaneadas y pedir descripciones o extraccion de informacion, manteniendo los datos en local.
- Procesamiento por lotes en CPU: con Q2_K (9,949 GB) el modelo se puede ejecutar en servidores sin GPU, adecuado para tareas de clasificacion o resumen donde el throughput no es critico y el coste por inferencia importa mas que la calidad maxima.
- Despliegue en Apple Silicon: en un Mac Studio con memoria unificada de 128 GB o superior, Q8_0 (29,0 GB) con contexto de 256K permite trabajar con documentos muy largos o conversaciones extensas en un equipo de sobremesa.
- Prototipado de aplicaciones multimodales: el par de ficheros (modelo + mmproj) se integra en pipelines de llama.cpp sin dependencias de servicios en la nube, lo que simplifica el desarrollo y las pruebas de aplicaciones image-text-to-text.
- Investigacion sobre cuantizacion: los ficheros imatrix y las metricas KL/top-1 publicadas permiten reproducir y comparar el efecto de cada nivel de cuantizacion sobre la fidelidad, util para estudiar el compromiso tamano-calidad en modelos de 27B.
- Generacion de codigo y texto en produccion con requisitos de licencia laxa: al ser Apache 2.0, el modelo puede incorporarse a productos comerciales sin obligaciones de atribucion mas alla de las de la propia licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente a los pesos BF16, medidas sobre WikiText-2, un conjunto de chat y un conjunto held-out:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,000867 | 98,672% | 0,002304 | 99,059% | 0,001067 | 98,794% |
| Q6_K | 24,168 GB | 0,001277 | 98,446% | 0,002421 | 98,431% | 0,002040 | 98,431% |
| Q5_K_M | 19,869 GB | 0,003144 | 97,559% | 0,006818 | 97,569% | 0,006067 | 97,255% |
| Q4_K_M | 16,564 GB | 0,007451 | 96,123% | 0,014151 | 96,510% | 0,018714 | 95,804% |
| Q4_K_S | 15,342 GB | 0,011513 | 95,225% | 0,017392 | 95,912% | 0,027577 | 94,667% |
| IQ4_XS-imat | 15,309 GB | 0,017617 | 94,157% | 0,032862 | 94,598% | 0,032699 | 93,775% |
| Q3_K_M | 13,142 GB | 0,024496 | 93,088% | 0,035113 | 94,569% | 0,061258 | 92,108% |
| IQ3_M | 12,595 GB | 0,027598 | 92,863% | 0,039330 | 94,078% | 0,066934 | 91,686% |
| IQ3_S | 12,041 GB | 0,034623 | 92,000% | 0,049603 | 93,931% | 0,080145 | 90,618% |
| Q2_K | 9,949 GB | 0,083321 | 87,824% | 0,106677 | 89,608% | 0,182746 | 85,578% |

Lectura practica: Q4_K_M mantiene un acuerdo top-1 del 95,8-96,5% frente a BF16 con una reduccion de tamano del 43% respecto a Q8_0, y Q2_K cae por debajo del 90% en held-out, por lo que no es recomendable para tareas sensibles a la calidad.

## Requisitos de hardware

- VRAM para inferencia: entre 9,9 GB (Q2_K) y 29,0 GB (Q8_0) para los pesos del modelo; anadir 0,6-0,9 GB si se usa entrada de imagen con mmproj. El contexto consume VRAM adicional que no se cuantifica en la tabla del autor.
- GPU de consumo: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K de contexto.
- GPU de estacion de trabajo: RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 128K de contexto.
- GPU de centro de datos: una H100 (80 GB), una B200 (192 GB), una B300 (288 GB) o una GPU de 141 GB con Q8_0 y hasta 256K de contexto.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB o 512 GB) con Q8_0 y 256K de contexto.
- Opciones de despliegue: llama.cpp (compilacion con `-DGGML_CUDA=ON` para NVIDIA), binarios `llama-cli` y `llama-server`; se requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior. La model card no menciona vLLM, TGI ni Ollama, aunque el formato GGUF es compatible con herramientas que lo consumen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---:|---|---|---|---|
| Xylolabs/Qwen3.8-27B-GGUF | 27,3B | hasta 256K (segun hardware) | Si (mmproj) | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Si | Apache 2.0 | safetensors (no confirmado) |
| Alternativas de ~27B en GGUF | no disponible | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Idiomas: los metadatos solo declaran ingles y coreano. El rendimiento en castellano no esta garantizado ni documentado, lo que es un riesgo directo para productos dirigidos a usuarios hispanohablantes.
- Alucinacion: no se publican evaluaciones de veracidad ni de tasa de alucinacion; como en cualquier modelo generativo, las salidas deben validarse en produccion.
- Cuantizacion agresiva: Q2_K presenta una divergencia KL de 0,083 en WikiText-2 y un acuerdo top-1 del 85,6% en held-out; para tareas de razonamiento o codigo conviene usar Q4_K_M o superior.
- Contexto real: la tabla de hardware del autor asocia 32K de contexto a configuraciones de 24 GB y 256K a configuraciones de 80 GB o mas, pero no se detalla el consumo de VRAM del KV cache a esas longitudes, por lo que el contexto maximo efectivo puede ser menor en la practica.
- Modo de razonamiento: por defecto el modelo puede emitir un paso de razonamiento con etiquetas think, lo que incrementa la latencia y el consumo de tokens; es necesario desactivarlo explicitamente para respuestas directas.
- Tool calling y agentes: no se documenta soporte de function calling ni de razonamiento agente multi-paso, por lo que no debe asumirse en disenos de produccion.
- Licencia: Apache 2.0 permite uso comercial, pero el autor solo declara haber convertido y cuantizado los pesos; las condiciones del modelo base Qwen/Qwen3.8-27B deben verificarse por separado.
- Version de llama.cpp: se exige un commit concreto o posterior; versiones anteriores pueden no cargar correctamente los ficheros GGUF generados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen3.8-27B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp requerido: `cd959bae99ff4bed22bef2604f45241c09bbb8c8`
- Repositorio de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
