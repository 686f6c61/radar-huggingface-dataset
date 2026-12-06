# Xylolabs/KORMo-Web-11B-GGUF

## Resumen

KORMo-Web-11B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal KORMo-Web-11B, desarrollado por Xylolabs a partir del modelo base KORMo-VL/KORMo-Web-11B. Se trata de un modelo de vision-lenguaje especializado en tareas de agente web y GUI (interaccion con interfaces graficas y paginas web), empaquetado para su ejecucion con llama.cpp en CUDA, Metal o CPU. Con 10.756.624.384 parametros (aproximadamente 10,76 mil millones) y licencia Apache 2.0, esta pensado para despliegues locales y en produccion sin dependencia de infraestructura propietaria.

El modelo resuelve el problema de automatizar la comprension y operacion de entornos web: dado un pantallazo de una pagina o interfaz, puede describirla, razonar sobre ella y ejecutar acciones de agente. La distribucion GGUF incluye ocho niveles de cuantizacion (desde Q8_0 de 11,44 GB hasta IQ3_M de 4,98 GB) y un proyector de vision separado (mmproj) en F16 y Q8_0, lo que permite ajustar el consumo de memoria al hardware disponible.

Su relevancia actual radica en que combina capacidades multimodales y de agente web en un tamano que cabe en GPUs de consumo (RTX 4090/3090 con 24 GB) y en equipos con memoria unificada (Mac Studio, DGX Spark), con contexto configurable hasta 128K tokens en configuraciones de alta memoria. La model card reporta metricas de fidelidad de cuantizacion (KL y top-1 frente a BF16) y velocidades medidas, lo que facilita la seleccion del archivo segun el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; pesos en formato GGUF para llama.cpp) |
| Parametros totales | 10.756.624.384 (aprox. 10,76 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128K tokens en configuraciones de alta memoria (32K en RTX 4090/3090; 64K en RTX 5090) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M; proyector de vision en F16 y Q8_0 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un archivo por cuantizacion con modelo de texto, tokenizador y plantilla de chat; mmproj separado) |

## Arquitectura y entrenamiento

No se dispone en la informacion proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, composicion del dataset de entrenamiento, numero de tokens ni si se aplicaron tecnicas de RLHF/DPO). La model card de esta distribucion GGUF se centra en el proceso de cuantizacion y en las instrucciones de ejecucion, no en la arquitectura del modelo original.

Lo que si se documenta es el proceso de cuantizacion: se generaron ocho variantes mediante cuantizacion con imatrix (se incluye el archivo `KORMo-Web-11B.imatrix.gguf` de 13,23 MB), y se reportan metricas de divergencia KL y precision top-1 frente al modelo BF16 sobre WikiText-2, un conjunto de chat y un conjunto held-out. El proyector de vision se distribuye por separado en F16 (871,52 MB) y Q8_0 (592,85 MB). Para ejecutar la parte visual es necesario aplicar el parche `llava-onevision.patch` sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333` de llama.cpp.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto (pipeline image-text-to-text) para describir y razonar sobre contenido visual.
- Agente web y GUI: etiquetado como `gui-agent` y `web-agent`, orientado a interpretar interfaces y paginas web para automatizar acciones.
- Modo de razonamiento (thinking) activado por defecto: el modelo "piensa" antes de responder; puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas.
- Soporte bilingue: coreano e ingles.
- Integracion con llama.cpp: compatible con `llama-server` y `llama-mtmd-cli` para servir el modelo con vision.
- Plantilla de chat incluida en cada archivo GGUF, lo que facilita el uso conversacional multi-turno.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, audio ni otros modos adicionales.

## Casos de uso

- Automatizacion de navegacion web: dado un pantallazo de una pagina, el modelo la describe y razona sobre los elementos para guiar acciones de un agente web, aprovechando su especializacion en tareas GUI.
- Testing de interfaces de usuario: analisis automatico de capturas de pantalla para detectar elementos, validar layouts o generar descripciones de estado de la UI en pipelines de QA.
- Asistentes de accesibilidad: descripcion de contenido visual de paginas web para usuarios con discapacidad visual, con salida en coreano o ingles.
- Extraccion de informacion de capturas: procesamiento de imagenes de documentos o pantallas para transcribir y estructurar contenido textual.
- Despliegue local en estaciones de trabajo: con Q4_K_M (6,56 GB) cabe en GPUs de consumo y permite prototipar agentes web sin enviar datos a la nube.
- Servicio de inferencia en produccion con llama.cpp: `llama-server` con `--jinja` y contexto de 32K permite atender conversaciones multi-turno con imagenes en infraestructura propia.
- Investigacion en agentes multimodales: base cuantizada para experimentar con razonamiento visual y planificacion sobre entornos web en hardware asequible.

## Benchmarks y rendimiento

La model card no reporta resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Si se publican metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 11,44 GB | 0,001357 | 98,30% | 0,004699 | 98,40% | 0,000973 | 98,52% |
| Q6_K | 8,83 GB | 0,002771 | 97,58% | 0,006418 | 97,77% | 0,002077 | 97,82% |
| Q5_K_M | 7,66 GB | 0,006964 | 95,99% | 0,010319 | 96,52% | 0,004865 | 96,88% |
| Q4_K_M | 6,56 GB | 0,016915 | 94,06% | 0,028158 | 94,45% | 0,013323 | 94,48% |
| Q4_K_S | 6,23 GB | 0,022264 | 93,11% | 0,034518 | 93,80% | 0,017122 | 93,84% |
| IQ4_XS | 5,90 GB | 0,027927 | 92,33% | 0,042670 | 92,99% | 0,021583 | 92,86% |
| Q3_K_M | 5,31 GB | 0,051346 | 89,69% | 0,070909 | 90,91% | 0,038036 | 90,66% |
| IQ3_M | 4,98 GB | 0,085897 | 87,25% | 0,127902 | 87,67% | 0,067227 | 88,11% |

Velocidad medida en un Mac mini M4 de 32 GB con llama-bench 0.9.0 (b12110), Metal, archivo Q4_K_M:

| Hardware | Runtime | Archivo | Prompt processing | Generacion | Contexto |
|---|---|---|---|---|---|
| Mac mini M4, 32 GB | llama-bench 0.9.0, Metal | Q4_K_M | pp512: 156,77 ± 0,12 tok/s | tg128: 15,16 ± 0,06 tok/s | profundidad 0 tokens |
| Mac mini M4, 32 GB | llama-bench 0.9.0, Metal | Q4_K_M | pp512: 133,67 ± 0,08 tok/s | tg128: 13,64 ± 0,06 tok/s | profundidad 4096 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: desde 4,98 GB (IQ3_M) hasta 11,44 GB (Q8_0) solo para el modelo de texto; anadir 0,59 GB (mmproj Q8_0) o 0,87 GB (mmproj F16) si se usa vision.
- GPU recomendadas segun la model card: RTX 4090/3090 (24 GB) con Q8_0 y contexto 32K; RTX 5090 (32 GB) con contexto 64K; RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), H200 (141 GB), B200 (192 GB) y B300 (288 GB) con contexto 128K.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q8_0 (32K) o RTX 5090 (64K); con cuantizaciones menores (Q4_K_M, 6,56 GB) cabe en GPUs de 8-12 GB.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256/512 GB) con contexto 128K.
- Opciones de despliegue: llama.cpp (compilado con `-DGGML_CUDA=ON` para NVIDIA, Metal en Apple Silicon o CPU), mediante `llama-server` y `llama-mtmd-cli`; requiere aplicar `llava-onevision.patch` en el commit indicado para la parte de vision.
- Latencia y throughput medidos: en Mac mini M4 de 32 GB con Q4_K_M, 15,16 tok/s de generacion a profundidad 0 y 13,64 tok/s a profundidad 4096; prompt processing de 156,77 tok/s (pp512) a profundidad 0 y 133,67 tok/s a profundidad 4096. No se reportan mediciones en GPU.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento del modelo base ni de modelos alternativos de la misma categoria, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el modelo se posiciona en el segmento de modelos vision-lenguaje de aproximadamente 11 B de parametros con licencia Apache 2.0 y distribucion GGUF para llama.cpp; no obstante, no se aportan parametros, contexto ni benchmarks de alternativas comparables.

## Limitaciones y advertencias

- Idiomas limitados: solo se declaran coreano e ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir descripciones inexactas de imagenes o contenido web; conviene validar sus salidas en tareas de agente.
- Dependencia de un parche especifico de llama.cpp: la vision requiere `llava-onevision.patch` sobre el commit `e4b620af19f02960dea7a3a81de7c5805aa3a333`; otras versiones pueden no ser compatibles.
- Perdida de fidelidad en cuantizaciones bajas: IQ3_M cae a 87,25% de top-1 en WikiText-2 frente a 98,30% de Q8_0; para produccion se recomienda Q5_K_M o superior.
- Modo thinking activado por defecto: incrementa la latencia; debe desactivarse explicitamente si se requieren respuestas directas.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- El repositorio no registra likes (0) y la informacion sobre el modelo base es escasa; conviene contrastar con la model card original de KORMo-VL/KORMo-Web-11B.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/blob/main/LICENSE
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/e4b620af19f02960dea7a3a81de7c5805aa3a333
- Parche de vision: https://huggingface.co/Xylolabs/KORMo-Web-11B-GGUF/resolve/main/llava-onevision.patch
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
