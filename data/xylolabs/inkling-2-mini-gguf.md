# Xylolabs/Inkling-2-Mini-GGUF

## Resumen

Inkling 2 Mini GGUF es la version cuantizada en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado por Thinking Machines y distribuido por Xylolabs. Se trata de un modelo MoE (mixture of experts) de 26.070.390.272 parametros totales capaz de procesar imagen y texto (pipeline image-text-to-text) y de ejecutarse localmente con llama.cpp, con un proyector de vision independiente para las tareas con imagen.

Xylolabs publica ocho niveles de cuantizacion (desde NVFP4 a 22,92 GB hasta IQ2_XXS a 8,49 GB), todos derivados del fichero NVFP4 original y calibrados con matrices de importancia propias, incluyendo GPTQ por bloques en IQ3_XXS. El modelo base es thinkingmachines/Inkling-2-Mini y la distribucion se ampara en Apache 2.0, con la politica de uso aceptable de Thinking Machines como restriccion adicional.

Su relevancia practica radica en que permite desplegar un modelo multimodal de ~26.000 millones de parametros en hardware de consumo mediante cuantizacion agresiva, con metricas de fidelidad frente a F32 publicadas por cada nivel (KL y top-1 agreement) y un binario concreto de llama.cpp (b12611 o posterior) necesario para interpretar correctamente las escalas NVFP4 por experto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts); multimodal image-text-to-text con proyector de vision separado |
| Parametros totales | 26.070.390.272 (~26,1 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4, NVFP4-Lite, NVFP4-XL, IQ4_XS, Q3_K_M, IQ3_XXS, Q2_K, IQ2_XXS |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la politica de uso aceptable de Thinking Machines) |
| Formato de pesos | GGUF para llama.cpp; proyector de vision en GGUF Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo es un MoE que combina procesamiento de imagen y texto: el pipeline declarado es image-text-to-text y en llama.cpp se usa un fichero `mmproj` (proyector multimodal) independiente que se carga con `--mmproj`. La cuantizacion se ha realizado por tensores con tipos mixtos a partir del fichero NVFP4 original, y los niveles IQ3_XXS, IQ4_XS, Q3_K_M, Q2_K e IQ2_XXS emplean la matriz de importancia propia del autor de la cuantizacion (con GPTQ por bloques en IQ3_XXS). No se publica informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Los detalles de arquitectura interna (atencion, capas, esquema de enrutamiento de expertos) y la longitud de contexto no se documentan en la informacion disponible. Un detalle tecnico relevante es que llama.cpp debe ser la release `b12611` o posterior: las versiones anteriores omiten las escalas NVFP4 por experto y producen salidas incorrectas con estos ficheros.

## Capacidades

- Generacion de texto y conversacion multimodal (imagen + texto) mediante el proyector de vision.
- Uso en modo solo texto omitiendo `--mmproj`.
- Compatible con agentes y con el pipeline conversational (etiqueta `conversational`) usando la plantilla de chat con `--jinja`.
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- Etiquetas de razonamiento: no disponible.
- Tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de audio o modo thinking: no disponible.

## Casos de uso

- Analisis de imagenes en local con privacidad: cargando `mmproj-Inkling-2-Mini-Q8_0.gguf` junto al fichero cuantizado se pueden describir, clasificar y extraer informacion de imagenes sin enviar datos a servicios externos; el proyector Q8_0 pesa 345,91 MB, lo que hace viable el despliegue completo en una estacion de trabajo.
- Servidor conversacional en llama-server: la combinacion `llama-server -m ... --mmproj ... --jinja` expone una API HTTP compatible con aplicaciones de chat existentes, util para prototipos de asistentes con entrada de imagen y texto.
- Demos y evaluacion en portatiles o equipos con pocos recursos: con IQ2_XXS (8,49 GB) o Q2_K (9,14 GB) el modelo cabe en GPU de consumo de 12-16 GB, lo que permite validar casos de uso antes de invertir en infraestructura mayor.
- Procesamiento por lotes de documentos con imagen en CPU: los ficheros GGUF se ejecutan con llama.cpp en CPU, por lo que es posible usar IQ3_XXS o Q3_K_M en servidores sin GPU para tareas de clasificacion o extraccion de informacion a gran escala, aceptando la perdida de fidelidad de esos niveles.
- Integracion en agentes de codigo: la model card ofrece un aviso reutilizable para que un agente programador descargue el repositorio y levante llama.cpp siguiendo los pasos de despliegue, lo que simplifica la incorporacion del modelo en flujos automatizados de desarrollo.
- Banco de pruebas de cuantizacion: las tablas de KL y top-1 por nivel permiten elegir el tamano en funcion del presupuesto de VRAM y la perdida tolerada, por ejemplo IQ4_XS (15,73 GB, top-1 97,4% en WikiText-2) como compromiso o NVFP4 (22,92 GB, top-1 98,0%) cuando prima la fidelidad.

## Benchmarks y rendimiento

La model card publica fidelidad frente a F32 por nivel de cuantizacion (KL y porcentaje de acuerdo top-1). No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 | 22,92 GB | 0,0023 | 98,0% | 0,0219 | 97,4% | 0,0021 | 98,1% |
| NVFP4-Lite | 17,63 GB | 0,0030 | 97,6% | 0,0194 | 97,3% | 0,0027 | 97,9% |
| NVFP4-XL | 17,61 GB | 0,0026 | 97,8% | 0,0214 † | 97,2% | 0,0024 | 97,9% |
| IQ4_XS | 15,73 GB | 0,0037 | 97,4% | 0,0232 † | 96,9% | 0,0035 | 97,5% |
| Q3_K_M | 13,63 GB | 0,0153 | 94,9% | 0,0450 † | 95,1% | 0,0134 | 95,3% |
| IQ3_XXS | 11,66 GB | 0,0193 | 94,1% | 0,0511 | 94,1% | 0,0154 | 94,9% |
| Q2_K | 9,14 GB | 0,0857 | 87,9% | 0,1470 † | 88,8% | 0,0733 | 89,1% |
| IQ2_XXS | 8,49 GB | 0,1086 | 86,2% | 0,1962 † | 87,9% | 0,0900 | 87,8% |

† En estos ficheros el texto de calibracion comparte formulaciones con el texto de prueba de chat (alrededor del 2% de sus ventanas de 48 caracteres), por lo que su KL de chat resulta artificialmente baja; deben compararse en WikiText-2 y en held-out. Existe un fichero BENCHMARKS.md en el repositorio con todos los niveles y rivales.

## Requisitos de hardware

- VRAM orientativa para inferencia segun el fichero: 22,92 GB (NVFP4), 17,63 GB (NVFP4-Lite), 17,61 GB (NVFP4-XL), 15,73 GB (IQ4_XS), 13,63 GB (Q3_K_M), 11,66 GB (IQ3_XXS), 9,14 GB (Q2_K) y 8,49 GB (IQ2_XXS); hay que anadir el proyector de vision (345,91 MB en Q8_0 o 641,81 MB en BF16) y las estructuras de contexto y memoria adicional de llama.cpp.
- GPU recomendadas: no disponibles en la informacion; por tamano de memoria, los ficheros de menor cuantizacion (IQ2_XXS, Q2_K) son los unicos que pueden caber en GPU de consumo de 12-16 GB, mientras que los niveles de 4 bits o mas exigen 16-24 GB o GPU de datacenter.
- Cabe en GPU de consumo: si, con IQ2_XXS o Q2_K en tarjetas de 12-16 GB; en 24 GB cabe IQ4_XS o NVFP4-XL con holgura limitada por el contexto.
- Opciones de despliegue: llama.cpp (release b12611 o posterior) mediante `llama-server`, `llama-cli` y librerias ggml; tambien es ejecutable en CPU. vLLM, TGI u Ollama no se mencionan en la informacion disponible.
- Descarga de ficheros: `hf download Xylolabs/Inkling-2-Mini-GGUF Inkling-2-Mini-NVFP4-XL.gguf mmproj-Inkling-2-Mini-Q8_0.gguf --local-dir .`
- Latencia y throughput: no disponibles. El repositorio completo ocupa 118,1 GB, de modo que conviene descargar solo los ficheros necesarios en lugar de clonar todo.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. La unica comparacion objetiva disponible es frente al propio modelo sin cuantizar (F32) en la tabla de fidelidad anterior, y frente a los propios ficheros entre si (NVFP4 frente a IQ4_XS, Q3_K_M, etc.). No hay informacion sobre modelos comparables en parametros activos, contexto o benchmarks de tarea.

## Limitaciones y advertencias

- Los niveles de 2 bits (Q2_K, IQ2_XXS) degradan la fidelidad de forma marcada: KL de 0,0857 y 0,1086 en WikiText-2 y top-1 de 87,9% y 86,2%, lo que los hace poco recomendables para tareas sensibles a la exactitud.
- Es obligatorio usar llama.cpp b12611 o posterior: las builds anteriores ignoran las escalas NVFP4 por experto y generan salida incorrecta.
- En los ficheros marcados con † la KL de chat es optimista por solapamiento entre calibracion y prueba; hay que evaluar la calidad en WikiText-2 y held-out.
- Riesgo de alucinacion: no hay informacion sobre evaluaciones de veracidad; el modelo es de tipo conversacional y generativo, por lo que se aplican los riesgos habituales y debe validarse en produccion.
- Sesgos e idiomas: la lista de idiomas soportados no esta disponible, por lo que no se puede garantizar calidad multilingue ni cobertura concreta de castellano.
- Licencia: Apache 2.0, pero sujeta a la Model Acceptable Use Policy de Thinking Machines, que limita ciertos usos; revisar ambas antes de un despliegue comercial.
- No hay datos publicados de longitud de contexto, parametros activos ni benchmarks de tarea, lo que dificulta dimensionar memoria de contexto y estimar rendimiento por caso de uso.
- El proyector de vision es un fichero separado: sin `--mmproj` el modelo solo procesa texto.
- El peso total del repositorio (118,1 GB) contiene varios sidecars y matrices de importancia; para ejecutar solo hace falta descargar el GGUF elegido y el proyector.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/inkling-2-mini-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Politica de uso aceptable de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas por cuantizacion: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/BENCHMARKS.md
- Grafico de KL medio por tamano: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1 por tamano: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/Xylolabs/Inkling-2-Mini-GGUF/blob/main/LICENSE
