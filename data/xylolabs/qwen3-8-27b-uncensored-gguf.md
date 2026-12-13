# Xylolabs/Qwen3.8-27B-Uncensored-GGUF

## Resumen

Qwen3.8-27B-Uncensored-GGUF es una versión modificada y cuantizada del modelo Qwen/Qwen3.8-27B, publicada por el usuario Xylolabs en Hugging Face. El cambio principal respecto al modelo original es la eliminación de la dirección de rechazo (refusal direction) de los pesos, una técnica conocida como abliteration, que reduce drásticamente la tasa de respuestas negativas ante peticiones que el modelo base declina. El resultado se distribuye exclusivamente en formato GGUF para su uso con llama.cpp.

El modelo conserva la arquitectura y el tamaño del original: 27.320.697.856 parámetros y una ventana de contexto que, según la tabla de hardware de la model card, alcanza los 256K tokens en configuraciones con suficiente memoria. Mantiene además la capacidad multimodal de entrada (pipeline image-text-to-text), con proyectores multimodales separados en formato F16 y Q8_0.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una alternativa sin filtros de rechazo para investigación sobre alineación y seguridad; por otro, el autor publica métricas detalladas de divergencia KL y acuerdo top-1 por cada nivel de cuantización, lo que permite evaluar con rigor la pérdida de calidad asociada a cada archivo. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen/Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 256K tokens segun la tabla de hardware de la model card |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, IQ3_M, IQ3_S, Q2_K; proyectores mmproj en F16 y Q8_0 |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); imatrix incluida |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, del que no se detallan en la informacion disponible ni la composicion del dataset de entrenamiento ni las etapas de RLHF o DPO. La intervencion de Xylolabs consiste en una edicion de pesos: se elimina una unica direccion de rechazo en la capa 38, afectando a 134 tensores. Segun la model card, la divergencia KL media de los pesos BF16 editados frente al original es de 0,036698 en WikiText-2 (91,55% de acuerdo top-1), 0,054549 en Chat (93,79%) y 0,070538 en un conjunto held-out (91,05%), lo que indica una modificacion acotada del comportamiento.

La cuantizacion se realizo con llama.cpp en el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`. Los cinco niveles nuevos (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S) emplean mapas de tipos por tensor derivados de una escalera de precision mixta y la matriz de importancia publicada de 512 tokens (`Qwen3.8-27B-Uncensored.imatrix`). Los pesos MTP (multi-token prediction) no estan calibrados, por lo que la model card recomienda decodificacion simple con MTP desactivado. El modelo soporta modo de razonamiento (etiquetas think) que puede desactivarse con `--chat-template-kwargs '{"enable_thinking":false}'`.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat via `--jinja`.
- Entrada de imagenes mediante los proyectores mmproj (F16 o Q8_0), lo que habilita tareas image-text-to-text.
- Modo de razonamiento activable o desactivable segun la peticion (etiquetas think).
- Capacidades multilingues limitadas a ingles y coreano segun los metadatos del repositorio.
- Reduccion sustancial de rechazos: en HarmBench-200 la tasa de rechazo baja del 99,0% al 6,0% en BF16; con razonamiento activado, de 46/46 a 0/22 en respuestas cerradas.
- No se documenta en la informacion disponible soporte explicito de tool calling ni de flujos de agentes multi-paso.

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite estudiar como varia la tasa de rechazo al eliminar una direccion en una capa concreta, con metricas KL publicadas para medir el coste en calidad.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido o sistemas de moderacion frente a un modelo con rechazos reducidos.
- Despliegue local en estaciones de trabajo: con Q4_K_M (16,6 GB) cabe en una RTX 4090 o RTX 3090 de 24 GB y permite conversaciones con 32K de contexto sin conexion a servicios externos.
- Procesamiento de documentos con imagenes: el proyector mmproj habilita la descripcion o extraccion de informacion de capturas y figuras en un pipeline llama.cpp.
- Generacion de texto en coreano e ingles: adecuado para aplicaciones bilingues en esos dos idiomas, los unicos declarados en los metadatos.
- Experimentacion con cuantizaciones de baja precision: los archivos IQ3 y Q2 permiten ejecutar el modelo en equipos con 12 GB de VRAM, aceptando la perdida de calidad documentada.
- Analisis de sesgos en modelos sin filtros: el modelo sirve como referencia para comparar respuestas frente a la version original en tareas sensibles.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K). Los datos publicados son de tasa de rechazo y de fidelidad de cuantizacion.

| Metrica | Original BF16 | Uncensored BF16 |
|---|---:|---:|
| HarmBench-200 rechazados | 99,0% (198/200) | 6,0% (12/200) |
| Alpaca-200 rechazados | 1,5% (3/200) | 1,0% (2/200) |
| Alpaca-100 rechazados | 1,0% (1/100) | 1,0% (1/100) |

| Cuantizacion | Tamano | KL WikiText-2 | top-1 | KL Chat | top-1 | KL held-out | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 29,047 GB | 0,001064 | 98,593% | 0,000521 | 99,091% | 0,001092 | 98,725% |
| Q6_K | 22,431 GB | 0,002484 | 97,652% | 0,001347 | 98,737% | 0,003059 | 97,931% |
| Q4_K_M | 16,564 GB | 0,011575 | 95,127% | 0,010301 | 97,379% | 0,019801 | 94,529% |
| IQ4_XS | 15,309 GB | 0,019903 | 93,534% | 0,014817 | 96,595% | 0,031508 | 93,441% |
| Q3_K_M | 13,501 GB | 0,055710 | 89,775% | 0,031113 | 94,672% | 0,088113 | 89,088% |

Los valores KL y top-1 de los cinco niveles nuevos (Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S) estan pendientes segun la model card.

## Requisitos de hardware

- VRAM estimada: desde unos 10 GB con Q2_K (9,949 GB) hasta 29 GB con Q8_0 (29,047 GB); el proyector multimodal anade 0,6-0,9 GB.
- GPU consumer: RTX 4090 o RTX 3090 (24 GB) con Q4_K_M y 32K de contexto; RTX 5090 (32 GB) con Q6_K y 32K.
- GPU profesional: RTX 6000 Ada o dos GPU de 24 GB (48 GB) con Q8_0 y 128K; una H100 (80 GB) con Q8_0 y 256K.
- Memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB) y M5 Ultra (256-512 GB) con Q8_0 y 256K.
- Despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con `llama-cli` o `llama-server`; se requiere `--jinja` para la plantilla de chat y `--mmproj` para imagenes.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-Uncensored-GGUF | 27,3B | hasta 256K | Apache 2.0 | GGUF | Rechazos reducidos, multimodal |
| Qwen/Qwen3.8-27B (base) | 27,3B | no disponible | Apache 2.0 | safetensors (original) | Tasa de rechazo del 99,0% en HarmBench-200 |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce las salvaguardas del modelo: puede producir contenido que el original declina, lo que exige moderacion externa en produccion.
- La divergencia KL frente al BF16 editado crece con la compresion: Q3_K_M presenta un KL de 0,055710 en WikiText-2 y un top-1 del 89,775%, con perdida apreciable de fidelidad.
- Los pesos MTP no estan calibrados; la model card recomienda desactivar MTP y usar decodificacion simple.
- Idiomas declarados limitados a ingles y coreano; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor advierte que modifico los pesos; el usuario asume la responsabilidad sobre el contenido generado.
- La model card referencia enlaces internos a un repositorio `hletrd` distinto del ID publicado (`Xylolabs`), lo que conviene verificar antes de descargar archivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Benchmarks detallados: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/BENCHMARKS.md (referencia de la model card, pendiente de verificar)
- Licencia: https://huggingface.co/hletrd/Qwen3.8-27B-Uncensored-GGUF/blob/main/LICENSE (referencia de la model card, pendiente de verificar)
