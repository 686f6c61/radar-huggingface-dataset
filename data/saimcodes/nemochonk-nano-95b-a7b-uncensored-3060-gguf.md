# saimcodes/NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF es una cuantizacion GGUF del modelo OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, preparada por Muhammad Saim (@saimcodes, FAST NUCES). El artefacto recomendado, `NemoChonk-160E-Q3_K-Q4_K_M-v3.gguf`, contiene 33,15B parametros almacenados en 15,33 GB y esta pensado para ejecutarse en una GPU de 12 GB junto con offloading de expertos MoE a CPU en un equipo con 16 GB o mas de RAM.

El modelo deriva de un MoE de 95,19B parametros de texto con 512 expertos enrutados por capa. La version publicada aplica poda de expertos (seleccion de subconjuntos mas pequenos mediante una matriz de importancia multidominio) y cuantizacion Q3_K para los pesos enrutados con Q4_K_M en el resto, reduciendo el almacenamiento hasta niveles compatibles con hardware de consumo.

Es relevante porque demuestra una via practica para ejecutar modelos MoE de decenas de miles de millones de parametros en local sobre una RTX 3060 de 12 GB, sacrificando cobertura de expertos a cambio de caber en memoria, con artefactos complementarios de vision (proyector multimodal), cabeza draft MTP para decodificacion especulativa y un parche que reconstruye la variante de 192 expertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con expertos enrutados, poda de expertos y decodificacion especulativa opcional (cabeza MTP) |
| Parametros totales | 95,19B en el modelo padre (512 expertos enrutados por capa); 33,15B almacenados en el GGUF de 160E Q3_K; 38,79B en la variante reconstruida de 192E Q3_K |
| Parametros activos | no disponible |
| Longitud de contexto | 8192 tokens en la configuracion de referencia de `llama-server` (`-c 8192`) |
| Tipos de cuantizacion | Q3_K / Q4_K_M (tier Q3_K), MXFP4-Q8_0 (tier de comparacion 224E, 26,33 GB), MXFP4-Q4_K_M (160E, 18,19 GB); cache K/V en q8_0 en la configuracion de referencia |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`, ver `MODEL_LICENSE.md`); version 5 en modelo padre; el codigo del repo companion es Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`), con parches `NCD` incrementales para reconstruir variantes |

## Arquitectura y entrenamiento

El modelo padre es un transformer Mixture-of-Experts con 95,19B parametros de texto y 512 expertos enrutados por capa en su configuracion original. Crafted por OpenUncensored, el backbone deriva de la familia Mistral en version 5 (la licencia y el tag `mistral` asi lo indican). No se detallan en la model card los datos de entrenamiento del padre (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO).

El trabajo de Muhammad Saim consiste en podar el espacio de expertos a 224, 192 o 160 expertos por capa usando una matriz de importancia multidominio (`calibration/imatrix_224_v3.gguf`, 0,25 GB) y cuantizar los pesos enrutados con Q3_K y el resto con Q4_K_M. Los arquetipos publicados permiten reconstruir la variante de 192E aplicando un parche de 2,51 GB sobre el archivo de 160E, y pasar de 224E MXFP4 a 160E MXFP4 con un parche de 3,20 GB. Son destacables dos componentes opcionales: un proyector multimodal (`mmproj-F16.gguf`, 3,34 GB) y una cabeza MTP en MXFP4-Q8_0 (3,53 GB) pensada para decodificacion especulativa. La inferencia se realiza con `llama.cpp` en el commit fijado `c6a808e3`, con offloading de expertos a CPU (`--n-cpu-moe`) y sin flash offload (`-fa on`).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Modo sin censura derivado del modelo base, orientado a responder a practicamente cualquier prompt no bloqueado.
- Soporte de tool calling: el modelo evalua correctamente la prueba `Tools-8` (8/8) y la prueba no vista `Tools-24` (22/24 en 160E, 24/24 en 192E).
- Razonamiento de codigo y trazas CUDA en evaluacion, aunque con agotamiento del presupuesto de salida en 21 de 50 prompts.
- Capacidad de vision opcional mediante el proyector `mmproj-F16.gguf` (verificacion smoke de 3/3 en colores sobre 160E Q3_K).
- Decodificacion especulativa opcional con la cabeza MTP `mtp-MXFP4-Q8_0.gguf`.
- Soporte de agentes y razonamiento multi-paso: disponible en tanto que el modelo hereda las capacidades del padre, no documentadas explicitamente para la version podada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente local en estacion de trabajo con RTX 3060 de 12 GB: el perfil recomendado (160E Q3_K, 15,33 GB, `--n-cpu-moe 16`) permite mantener un agente conversacional con 8192 tokens de contexto sin salir del equipo del usuario, siempre que el host cuente con 16 GB o mas de RAM.
- Chatbot de caracter general sin filtros de contenido: el modelo se presenta como "uncensored" y admite conversacion abierta; adecuado para experimentacion con prompts sin filtro editorial, con las salvedades legales descritas en limitaciones.
- Prototipado de agentes con tool calling: la evaluacion `Tools-24` (22/24 en 160E, 24/24 en 192E) indica capacidad solida para enrutar llamadas a funciones, lo que permite construir prototipos de agentes sobre `llama-server` con `--jinja`.
- Pipelines offline de generacion de codigo o diseno de kernels CUDA: el modelo se ha probado especificamente en trazas de codigo CUDA (50 prompts) y puede integrarse en tareas offline donde se tolere el agotamiento ocasional del presupuesto de salida.
- Evaluacion comparativa de tecnicas de poda de expertos: el repositorio companion y los parches NCD permiten trabajar con distintos niveles de retencion de expertos (160E, 192E, 224E) para estudiar el compromiso entre memoria y capacidad (ARC-250: 80,4% -> 84,8% -> 90,0%).
- Vision multimodal ligera: agregando `mmproj-F16.gguf` se obtiene descripcion de imagenes en local; util para tareas de clasificacion o QA sobre imagenes en un entorno sin conectividad.
- Despliegue en entornos con RAM/BVRAM restringidas: la disponibilidad de perfiles Q3_K (15,33 GB) y MXFP4 (18,19 GB / 26,33 GB) permite elegir el nivel de compresion segun la maquina destino, aunque el 224E MXFP4 no esta verificado para caber en 24 GB independiente.

## Benchmarks y rendimiento

Resultados publicados por el autor (ARC-250 y pruebas de tool calling; cifras exactas solo disponibles parcialmente):

| Artefacto | Parametros almacenados | Tamano | ARC-250 | Tools-8 / Tools-24 (no vista) |
|---|---|---|---|---|
| 160E · Q3_K (recomendado) | 33,15B | 15,33 GB | 80,4% | 8/8 y 22/24 (91,7%) |
| 192E · Q3_K (via parche) | 38,79B | 17,76 GB | 84,8% | 8/8 y 24/24 (100%) |
| 224E · MXFP4 (comparacion) | 44,43B | 26,33 GB | 90,0% | 8/8 y pendiente |
| 160E · MXFP4 (via parche) | 33,15B | 18,19 GB | 44-45/50 en dos ejecuciones CPU (ARC-50) | 8/8 y pendiente |

Comparacion 160E vs 192E en pruebas emparejadas en CPU: 192E acerto 11 preguntas mas de ARC y 15 mas de HellaSwag; empataron en MMLU. Ambos agotaron el presupuesto de salida en 21 de 50 prompts de trazas de codigo CUDA. No se han publicado resultados de MMLU, HumanEval ni GSM8K numericos en la informacion disponible.

## Requisitos de hardware

- VRAM recomendada: 12 GB o mas (RTX 3060 12 GB es el objetivo declarado) para el perfil 160E Q3_K con `--n-cpu-moe 16`; 17,76 GB para 192E con `--n-cpu-moe 20/22`.
- RAM del sistema: 16 GB minimo para 160E (el autor advierte de 123 MiB de margen libre en un escritorio de 16 GB durante la ejecucion completa) y 24-32 GB recomendados (estimacion) para 192E (un equipo de 16 GB bajo a 0,95 MiB libres).
- GPU recomendadas: RTX 3060 12 GB o superior para el perfil Q3_K; el 224E MXFP4 se evaluo en Colab T4 con offload CPU (`--n-cpu-moe 26`) y no esta verificado que quepa independiente en GPU de 24 GB.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB en adelante, siempre apoyado en RAM considerable con `--n-cpu-moe`.
- Opciones de despliegue: `llama.cpp` (commit `c6a808e3`, servidor `llama-server` y scripts auxiliares `headroom.py`), con flags `-ngl 99 --n-cpu-moe 16 --fit off -lm none`, cache K/V q8_0, `-fa on`, `-b 256 -ub 128`, `--jinja`. No hay soporte declarado para vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles numericamente; existe el limite conocido de 21/50 prompts CUDA divergiendo del presupuesto de salida.

## Comparativa con modelos similares

| Modelo | Parametros (almacenados) | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-160E-Q3_K-Q4_K_M-v3.gguf (este) | 33,15B | 8192 | ARC-250 80,4%, Tools-24 22/24 | mistral-5-ecosystem-open-weight-license | GGUF, 15,33 GB |
| NemoChonk-192E-Q3_K (parche 2,51 GB) | 38,79B | 8192 | ARC-250 84,8%, Tools-24 24/24 | misma | GGUF reconstruido, 17,76 GB |
| NemoChonk-224E-MXFP4-Q8_0-v2.gguf | 44,43B | 8192 | ARC-250 90,0%, Tools-8 8/8 | misma | GGUF, 26,33 GB, evaluado en Colab T4 + CPU offload |
| NemoChonk-Nano-95B-A7B-Uncensored (padre) | 95,19B | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | pesos completos en Hugging Face |

Nota: los tres primeros son variantes del mismo trabajo y no modelos independientes; los rangos de tamano y memoria son los principales diferenciadores.

## Limitaciones y advertencias

- La cuantizacion Q3_K y la poda de expertos implican perdida medible de calidad frente al padre (ARC-250: 80,4% en 160E frente a 90,0% en el 224E MXFP4; HellaSwag y MMLU empeoran igualmente en 160E frente a 192E).
- El modelo se declara "uncensored": sin alineacion de seguridad estricta, por lo que puede generar contenido sensible y no es apto para despliegues al publico sin filtros propios.
- La licencia `mistral-5-ecosystem-open-weight-license` (`other`) impone condiciones de uso especificas que deben revisarse en `MODEL_LICENSE.md` antes de uso comercial; el codigo companion es Apache-2.0, pero eso no cubre los pesos.
- El paquete utiliza `llama.cpp` en un commit especifico (`c6a808e3`) y flags especiales (`--n-cpu-moe`, `-fit off`, `-lm none`); otras compilaciones pueden dar comportamiento distinto.
- Requisito de memoria ajustado: 16 GB de RAM es insuficiente en ejecuciones largas para 160E (margen de 123 MiB) y claramente insuficiente para 192E, que recomienda 24-32 GB.
- Agotamiento del presupuesto de salida en 21 de 50 prompts de codigo CUDA: el modelo puede degradar en tareas de razonamiento extenso o generacion de codigo larga.
- No hay datos de idiomas soportados; se asume dominio principal de ingles por procedencia, sin confirmacion.
- El artefacto de vision (proyector F16) solo se ha validado con un smoke check de colores; rendimiento multimodal real no documentado.
- La cabeza MTP de decodificacion especulativa solo se ha verificado con una prueba de compatibilidad en CPU, no con ganancias de velocidad documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/NemoChonk-Nano-95B-A7B-Uncensored-3060-GGUF
- Modelo padre: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Repositorio de codigo companion: https://github.com/saim-x/nemochonk-compression
- Resultados de evaluacion emparejados: https://github.com/saim-x/nemochonk-compression/blob/main/results/v3/summary_v3.json
- Metodos de evaluacion: https://github.com/saim-x/nemochonk-compression/blob/main/docs/methods.md
- Guia de reproduccion Linux: https://github.com/saim-x/nemochonk-compression/blob/main/docs/reproduce.md
- Checksums SHA-256: https://github.com/saim-x/nemochonk-compression/blob/main/SHA256SUMS
- Licencia del modelo: https://github.com/saim-x/nemochonk-compression/blob/main/MODEL_LICENSE.md
- Revision fijada de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/c6a808e3c4b9dfd7f1691a891137490d6046c223
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
