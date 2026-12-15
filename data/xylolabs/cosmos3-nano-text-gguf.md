# Xylolabs/Cosmos3-Nano-Text-GGUF

## Resumen

Cosmos3-Nano-Text-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo base nvidia/Cosmos3-Nano, publicada por Xylolabs. Se trata de la torre de texto extraida del modelo multimodal original, convertida a GGUF y cuantizada para su ejecucion con llama.cpp en CUDA, Metal o CPU. El modelo cuenta con 8.190.735.360 parametros y esta orientado a generacion de texto conversacional en ingles y coreano.

La relevancia de esta publicacion radica en que permite desplegar un modelo de 8.200 millones de parametros en hardware de consumo, con opciones de cuantizacion que van desde 8,71 GB (Q8_0) hasta 4,56 GB (IQ4_XS), manteniendo una fidelidad medida frente a BF16 mediante divergencia KL y acuerdo top-1. El repositorio incluye cuatro niveles de cuantizacion y una matriz de importancia (imatrix) para los niveles cuantizados.

El modelo base procede de la familia Cosmos 3 de NVIDIA, y segun la model card del cuantizador, el modelo parte de Qwen3-VL-8B, del que se extrajo la torre de texto. La licencia es OpenMDW-1.1, con la licencia Apache 2.0 del equipo Qwen incluida como aviso adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (torre de texto extraida de Qwen3-VL-8B, segun la model card) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | Hasta 256K segun la tabla de hardware de la model card; el ejemplo de llama-cli usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, IQ4_XS |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | OpenMDW-1.1 (con aviso de Apache 2.0 del equipo Qwen) |
| Formato de pesos | GGUF (un archivo por cuantizacion) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base en la informacion proporcionada. La model card del cuantizador indica que el modelo parte de Qwen3-VL-8B, del que se extrajo la torre de texto, se convirtio a GGUF y se cuantizo. No se especifican detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable de esta publicacion es el proceso de cuantizacion: se genero una matriz de importancia (imatrix, 10,70 MB) que se utilizo para los niveles cuantizados, y se publicaron metricas de fidelidad frente a BF16 en texto en ingles y coreano. Los archivos GGUF incluyen el modelo de lenguaje completo, el tokenizador original y la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de texto general (pipeline text-generation).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Ejecucion mediante llama.cpp en CUDA, Metal y CPU.
- Soporte de plantilla de chat con `--jinja` en llama.cpp.
- Capacidades multimodales: no disponibles en esta version, ya que se trata unicamente de la torre de texto extraida del modelo original.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional en ingles o coreano: el modelo puede gestionar conversaciones multi-turno con una ventana de contexto configurable (hasta 256K en hardware con memoria suficiente), adecuado para aplicaciones de chat desplegadas en GPU de consumo.
- Despliegue en estaciones de trabajo con GPU de 24 GB: con la cuantizacion Q8_0 (8,71 GB) cabe en una RTX 4090 o RTX 3090 con contexto de 64K, lo que permite ejecutar el modelo localmente sin infraestructura en la nube.
- Inferencia en CPU o Apple Silicon: las cuantizaciones IQ4_XS (4,56 GB) y Q5_K_M (5,85 GB) permiten ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, con la penalizacion de fidelidad documentada (KL de 0,0222 y 0,0090 respectivamente).
- Integracion en pipelines de generacion de texto: al ser compatible con llama-server, puede exponerse como API HTTP para integrarse en aplicaciones existentes que consuman endpoints de generacion de texto.
- Evaluacion y prototipado de modelos: la disponibilidad de cuatro niveles de cuantizacion con metricas KL y top-1 permite comparar el impacto de la cuantizacion en la calidad de salida antes de decidir el despliegue en produccion.
- Aplicaciones de bajo consumo de memoria en servidores con multiples GPU: la tabla de hardware de la model card documenta configuraciones desde una H100 (80 GB, contexto 256K) hasta Mac Studio M5 Ultra (512 GB unificados), lo que facilita planificar el despliegue segun los recursos disponibles.
- Procesamiento de documentos largos en coreano o ingles: con contexto de hasta 256K en hardware de alta memoria, el modelo puede emplearse en tareas de resumen o analisis de textos extensos en esos idiomas.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a BF16 en texto en ingles y coreano:

| Cuantizacion | Tamano | KL medio vs BF16 | Mismo top-1 vs BF16 |
|---|---|---|---|
| Q8_0 | 8,71 GB | 0,0013 | 97,84% |
| Q6_K | 6,73 GB | 0,0044 | 96,10% |
| Q5_K_M | 5,85 GB | 0,0090 | 94,79% |
| IQ4_XS | 4,56 GB | 0,0222 | 92,26% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 4,56 GB (IQ4_XS) y 8,71 GB (Q8_0) solo para los pesos; hay que anadir la memoria para la cache KV segun el contexto configurado.
- GPU recomendadas segun la model card:
  - RTX 4090 / RTX 3090 (24 GB): Q8_0, contexto 64K.
  - RTX 5090 (32 GB): Q8_0, contexto 64K.
  - RTX 6000 Ada o 2 x 24 GB (48 GB): Q8_0, contexto 128K.
  - H100 (80 GB): Q8_0, contexto 256K.
  - RTX PRO 6000 Blackwell (96 GB): Q8_0, contexto 256K.
  - DGX Spark (128 GB unificados): Q8_0, contexto 256K.
  - Mac Studio M5 Max (128 GB unificados): Q8_0, contexto 256K.
  - B200 (192 GB): Q8_0, contexto 256K.
  - Mac Studio M5 Ultra (256 GB y 512 GB unificados): Q8_0, contexto 256K.
  - B300 (288 GB HBM3e): Q8_0, contexto 256K.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con Q8_0 y contexto de 64K; con cuantizaciones inferiores cabe en GPU con menos memoria.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), con soporte para CUDA, Metal y CPU. Se mencionan llama-cli y llama-server.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-GGUF | 8.190.735.360 | Hasta 256K (segun hardware) | OpenMDW-1.1 | GGUF | Torre de texto extraida de Qwen3-VL-8B, cuantizada |
| nvidia/Cosmos3-Nano (modelo base) | No disponible | No disponible | No disponible | No disponible | Modelo original multimodal del que se extrajo la torre de texto |
| Qwen3-VL-8B | No disponible | No disponible | Apache 2.0 (segun la model card del cuantizador) | No disponible | Modelo del que parte la torre de texto segun la model card |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa detallada con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo se soportan dos idiomas: ingles y coreano. El rendimiento en castellano u otros idiomas no esta documentado y es previsible que sea inferior.
- Esta version contiene unicamente la torre de texto; las capacidades multimodales del modelo base nvidia/Cosmos3-Nano no estan disponibles.
- La cuantizacion introduce perdida de fidelidad frente a BF16, cuantificada en la tabla de KL y top-1: con IQ4_XS el acuerdo top-1 baja al 92,26%.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia OpenMDW-1.1: es necesario revisar los terminos del archivo `LICENSE` del repositorio para determinar las restricciones de uso comercial. Ademas, se incluye la licencia Apache 2.0 del equipo Qwen como aviso.
- Requiere una version concreta o posterior de llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8`); versiones anteriores pueden no soportar el modelo.
- El contexto maximo de 256K depende del hardware; en GPU de consumo el contexto practico se reduce a 64K segun la tabla de la model card.
- No se dispone de informacion sobre tool calling, modo thinking ni capacidades de agentes en esta version.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del cuantizador: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-GGUF/blob/main/BENCHMARKS.md
