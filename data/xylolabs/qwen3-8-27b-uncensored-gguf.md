# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp de Qwen3.8-27B, un modelo denso de 27.320.697.856 parametros desarrollado por Alibaba (Qwen) y modificado por Xylolabs junto con hletrd para eliminar los rechazos del modelo de lenguaje. La adaptacion es posterior al entrenamiento y sin reentrenamiento: aplica una proyeccion sobre los pesos para suprimir las respuestas de negativa, mientras que el codificador de vision se mantiene sin cambios y se distribuye como proyector multimodal independiente (mmproj) en Q8_0 (0,629 GB) y F16 (0,928 GB).

El modelo base es un vision-language nativo con control flexible de razonamiento, orientado a programacion, trabajo profesional, investigacion y tareas agenticas de largo alcance. Esta variante cuantizada resuelve un problema practico: desplegar un modelo multimodal de 27B en GPUs de consumo o de gama media-alta sin necesitar el BF16 completo, ofreciendo diez builds desde Q2_K (10,8 GB) hasta Q8_0 (29,0 GB) con metricas de divergencia KL medidas frente al BF16 sin censura.

La relevancia actual radica en su disponibilidad bajo licencia Apache-2.0, su compatibilidad con llama.cpp (build b12343 o superior) y la publicacion de trazas de calidad de cuantizacion (KL media y concordancia top-1), lo que permite elegir el compromiso tamano/precision con datos. El repositorio acumula 27.479 descargas y fue actualizado el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (lenguaje + vision) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K segun memoria disponible (32K con 16 GB, 64K con 32 GB, 256K con 48 GB o mas) |
| Tipos de cuantizacion | Q2_K, IQ3_S, IQ3_M, Q3_K_M, Q4_K_S, IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0; proyector mmproj en Q8_0 y F16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos BF16 completos disponibles en hletrd/Qwen3.8-27B-Uncensored |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer denso de la familia Qwen3.8, construido sobre la base arquitectonica de Qwen3.5. Es un vision-language nativo que entiende imagenes y videos, con modo de razonamiento activado por defecto que puede desactivarse por peticion, ajuste de profundidad de razonamiento mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking`. La cuantizacion se realiza con llama.cpp usando una importance matrix propia (`Qwen3.8-27B-Uncensored.imatrix`).

La variante sin censura se obtiene mediante una pasada de eliminacion de rechazos sin entrenamiento (proyeccion sobre pesos), sin tocar el codificador de vision. Segun el changelog, la version del 22 de diciembre de 2026 reemplazo los diez GGUF y el proyector Q8_0 por una pasada que permanece mas cerca del modelo original; la matriz de importancia se reconstruyo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y multimodal (texto e imagen, pipeline image-text-to-text).
- Razonamiento con modo de pensamiento configurable (`reasoning_effort`, `preserve_thinking`; etiquetas think en el formato de chat).
- Programacion y trabajo profesional, con mejoras declaradas en tareas de codigo, investigacion y tareas agenticas de largo alcance.
- Planificacion autonoma y manejo de retroalimentacion del entorno para completar tareas de extremo a extremo.
- Ejecucion de agentes y razonamiento multi-paso.
- Soporte multilingue limitado a ingles y coreano en los metadatos del repositorio.
- Integracion con harnesses y herramientas de desarrollo populares, segun la model card del modelo base.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con el formato Jinja (`--jinja`).

## Casos de uso

- Asistente de programacion local: con Q4_K_M (16,876 GB) o Q5_K_M (19,866 GB) se puede ejecutar en una GPU de 24 GB y usar el modelo para autocompletado, revision de codigo y generacion de parches sin depender de una API externa.
- Agente autonomo de largo alcance: el modelo base declara mejoras en planificacion y manejo de retroalimentacion del entorno, y la ventana de hasta 256K con Q8_0 permite mantener historiales de herramientas y observaciones extensos.
- Analisis de documentos e imagenes: al incluir proyector multimodal (mmproj Q8_0 o F16), puede procesar capturas, diagramas o paginas escaneadas junto con texto en un mismo flujo conversacional.
- Investigacion con contenido sin filtros: la eliminacion de rechazos hace que el modelo sea adecuado para analisis de temas sensibles (seguridad, forense, redaccion tecnica) donde un modelo censurado bloquearia la respuesta.
- Despliegue en equipos con poca memoria: los builds Q2_K (10,803 GB) e IQ3_S (12,598 GB) permiten ejecutar el modelo en GPUs de 16 GB con 32K de contexto, utiles para prototipado y entornos de desarrollo.
- Generacion de codigo en pipelines de CI/CD: mediante `llama-server` con `--jinja` se puede exponer un endpoint compatible con clientes que esperan API de chat, integrandolo en revisiones automatizadas.
- Chat de atencion al cliente en ingles o coreano: el soporte de ambos idiomas y la ventana de contexto amplia permiten conversaciones multi-turno con historial largo.

## Benchmarks y rendimiento

Resultados del modelo sin censura en BF16 antes de cuantizar, con razonamiento desactivado (segun BENCHMARKS.md del autor):

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original (Qwen3.8-27B) | 82,63 % | 96,82 % | 72,78 % | 76,07 % | 80,41 % |
| Uncensored (BF16) | 82,92 % | 96,66 % | 72,44 % | 78,13 % | 82,62 % |

Calidad de las cuantizaciones medida con `llama-perplexity` frente al BF16 sin censura (WikiText-2 con 80 chunks, chat con 40 chunks y texto reservado con 40 chunks, 512 tokens por chunk):

| Build | Pesos (GB) | KL media | Top-1 |
|---|---:|---:|---:|
| Q2_K* | 10,803 | 0,133633 | 86,45 % |
| IQ3_S* | 12,598 | 0,063002 | 91,32 % |
| IQ3_M* | 13,117 | 0,051235 | 92,19 % |
| Q3_K_M* | 13,355 | 0,048001 | 92,33 % |
| Q4_K_S | 15,428 | 0,022991 | 94,91 % |
| IQ4_XS | 15,545 | 0,023005 | 94,68 % |
| Q4_K_M | 16,876 | 0,015501 | 95,95 % |
| Q5_K_M | 19,866 | 0,005761 | 97,49 % |
| Q6_K | 22,431 | 0,002642 | 98,06 % |
| Q8_0 | 29,047 | 0,001366 | 98,92 % |

\* Por debajo de 4,5 bpw; destinados a equipos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: segun tabla del autor. 16 GB permite Q2_K (10,8 GB) con 32K de contexto; 24 GB permite Q5_K_M (19,9 GB) con 32K; 32 GB permite Q6_K (22,4 GB) con 64K; 48 GB o mas permite Q8_0 (29,0 GB) con 256K. Cada archivo es el de menor KL media que cabe junto con su KV cache, el proyector de imagen y 1 GB de buffers.
- Q4_K_M con proyector Q8_0 ocupa 17,5 GB, por lo que cabe en una GPU de 24 GB con margen para contexto.
- GPU recomendadas: no se especifican modelos concretos en la informacion disponible; por memoria, encajan GPUs de 24 GB (gama RTX 4090/A6000), 32 GB (RTX 5090 o similares) y 48 GB o mas (A100 80 GB, H100, RTX A6000 de 48 GB).
- Cabe en GPU de consumo: si, con builds Q2_K, IQ3_S o IQ4_XS en tarjetas de 16 GB y con Q5_K_M o Q6_K en tarjetas de 24 GB, siempre que la memoria disponible coincida con las cifras indicadas.
- Opciones de despliegue: llama.cpp (build b12343 o superior), con `llama-server -hf hletrd/Qwen3.8-27B-Uncensored-GGUF:Q4_K_M -ngl 99 -fa on --jinja`. El modelo base tambien es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed en formato BF16.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se han proporcionado datos comparativos de otros modelos de la misma categoria en la informacion disponible. La unica comparacion directa documentada es el modelo base original frente a la variante sin censura en BF16 (vease la tabla de benchmarks), donde las diferencias son de ±1,7 puntos porcentuales como maximo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-27B (original) | 27.320.697.856 | Hasta 1M en Qwen Cloud; local segun memoria | Apache-2.0 | Hugging Face, Qwen Cloud |
| Qwen3.8-27B-Uncensored-GGUF (este) | 27.320.697.856 | Hasta 256K segun memoria | Apache-2.0 | Hugging Face |
| hletrd/Qwen3.8-27B-Uncensored | 27.320.697.856 | Depende del runtime (BF16) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada. El modelo base esta entrenado principalmente para ingles y coreano, lo que puede limitar la calidad en castellano.
- Riesgo de alucinacion: el modelo base es un modelo generativo con modo de razonamiento; no hay datos especificos de tasas de alucinacion en la informacion disponible.
- Limitaciones de contexto: la ventana efectiva depende de la cuantizacion y de la memoria (32K con 16 GB, 64K con 32 GB, 256K con 48 GB). Los builds por debajo de 4,5 bpw (Q2_K, IQ3_S, IQ3_M, Q3_K_M) tienen perdidas notables de precision (top-1 entre 86,45 % y 92,33 %).
- Restricciones de licencia: Apache-2.0, compatible con uso comercial; el autor cita como titular a Jiyong Youn (hletrd) y remite a LICENSE y NOTICE. Conviene conservar las atribuciones del modelo base Qwen.
- La eliminacion de rechazos puede degradar el cumplimiento de politicas de seguridad y la calidad en tareas que dependen de negativas: el modelo responde a peticiones que el original rechazaria, lo que exige filtros propios en produccion.
- El repositorio indica que el 22 de diciembre de 2026 se reemplazaron los diez GGUF y el proyector Q8_0; las descargas anteriores deben repetirse.
- El 28 de diciembre de 2026 se eliminaron las puntuaciones KL de chat del BF16 sin censura frente al original por haberse medido sobre textos de prueba incorrectos.
- El modelo base declara que la version alojada Qwen Cloud ofrecera 1M de contexto y herramientas integradas; esas capacidades no estan disponibles localmente con estos GGUF.
- No se documentan tasas de refusals residuales en la informacion proporcionada; la model card remite a BENCHMARKS.md para las cifras.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pesos BF16 sin censura: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored
- GGUF de referencia del mismo autor: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF
- Release de llama.cpp b12343: https://github.com/ggml-org/llama.cpp/releases/tag/b12343
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b
- Archivos de la model card: BENCHMARKS.md, accuracy-by-size.csv, Qwen3.8-27B-Uncensored.imatrix, mmproj-Qwen3.8-27B-Uncensored-Q8_0.gguf, mmproj-Qwen3.8-27B-Uncensored-F16.gguf, LICENSE y NOTICE (todos en el repositorio del autor)
