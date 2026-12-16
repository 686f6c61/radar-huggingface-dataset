# Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-1B-Instruct-Tenstorrent-Tensix es una distribucion cuantizada de `meta-llama/Llama-3.2-1B-Instruct` publicada por Xylolabs, empaquetada como tiles Tensix nativos para los NPU de Tenstorrent (Blackhole y Wormhole). El objetivo no es mejorar el modelo base, sino hacer que sus pesos puedan ejecutarse directamente sobre el hardware de Tenstorrent con el stack `tt-metal`/`ttnn`, evitando la conversion en tiempo de carga.

El modelo conserva la arquitectura del Llama 3.2 1B Instruct original (transformer autorregresivo con Grouped-Query Attention y embeddings compartidos, 1.23B parametros) y aplica cuantizacion en bloque de punto flotante (block floating point): `bfloat4_b` y `bfloat8_b`. Se ofrecen dos variantes empaquetadas, BFP4 (atencion en `bfloat8_b`, MLP en `bfloat4_b`) y BFP8 (atencion y MLP en `bfloat8_b`), con embeddings, normas y cabeza en `bf16`.

Es relevante porque demuestra un flujo de cuantizacion especifico para aceleradores no-GPU, con metricas de fidelidad frente a BF16 (KL y top-1) y cifras de rendimiento y consumo energetico medidas en un TT-QuietBox 2 con un chip Blackhole. El repo ocupa 2.7 GB e incluye los dos conjuntos de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (Llama 3.2) con Grouped-Query Attention y embeddings compartidos |
| Parametros totales | 1.23B (1B nominal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k en el modelo base; 8k en la version cuantizada segun la model card de Llama 3.2 |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` y `bfloat8_b` (BFP4: atencion `bfloat8_b` + MLP `bfloat4_b`; BFP8: atencion y MLP `bfloat8_b`); embeddings, normas y cabeza en `bf16` |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y thai (oficialmente); el campo `language` del repo figura como no disponible |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: transformer autorregresivo con GQA para mejorar la escalabilidad en inferencia y embeddings compartidos entre entrada y salida. El modelo base fue entrenado por Meta sobre una mezcla nueva de datos publicos en linea, con hasta 9T tokens de preentrenamiento y corte de conocimiento en diciembre de 2023; el ajuste de instrucciones combina SFT y RLHF.

La innovacion de esta distribucion es el formato de pesos: Xylolabs aplica cuantizacion en bloque de punto flotante (block floating point) con precision por carpeta y empaqueta los tensores como tiles Tensix, de modo que el runtime `tensix-runner` los carga sin reempaquetado. La fidelidad frente a BF16 se mide con KL sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano (con plantilla de chat): BFP4 obtiene KL medio 0.07910 y top-1 84.59%, mientras que BFP8 obtiene KL 0.00119 y top-1 97.86%. La decodificacion greedy-32 coincide con `transformers` en 32/32 casos en ambas carpetas, con PCC por capa >= 0.999989.

## Capacidades

- Generacion de texto en modo chat e instrucciones, con plantilla de conversacion de Llama 3.2.
- Razonamiento basico, resumen y respuesta a preguntas de dominio general, limitado por el tamano de 1B parametros.
- Generacion de codigo y texto tecnico en el marco de las capacidades del modelo base.
- Capacidades multilingues en los 8 idiomas oficiales de Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol y thai).
- Soporte de conversaciones multi-turno mediante plantilla de chat; la model card de Llama 3.2 menciona casos de uso agenticos de recuperacion y resumen.
- Ejecucion sobre NPU Tenstorrent (Blackhole y Wormhole) con el stack `tt-metal`/`ttnn` y el runner de Xylolabs.
- No dispone de vision, audio ni modo de pensamiento explicito (es un modelo solo texto).

## Casos de uso

- Inferencia de bajo consumo en el borde: el modelo corre en un unico chip Blackhole con 59.2 W en BFP4 y 0.240 J/token, lo que lo hace adecuado para despliegues donde la eficiencia energetica importa mas que la capacidad bruta.
- Asistentes conversacionales ligeros: con 1.23B parametros y plantilla de chat, puede gestionar dialogos multi-turno de dominio acotado en entornos con recursos limitados.
- Clasificacion y extraccion de informacion: tareas de etiquetado, resumen corto y extraccion de campos sobre texto en los 8 idiomas soportados.
- Prototipado y evaluacion de hardware Tenstorrent: sirve como modelo de referencia para validar kernels, comparar BFP4 frente a BFP8 en fidelidad y rendimiento, y medir latencia en Blackhole/Wormhole.
- Generacion de codigo asistida en herramientas locales: el modelo base esta ajustado para instrucciones y puede integrarse en editores o scripts de autocompletado sin depender de GPU.
- Pipelines de preprocesado de datos: generacion de resumenes, reescritura o normalizacion de texto a gran volumen con coste energetico bajo por token.
- Demostraciones educativas de cuantizacion en bloque: las metricas KL y top-1 publicadas permiten ilustrar el compromiso entre precision y tamano (1.575 GB en BFP4 frente a 1.950 GB en BFP8).

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, `tensix-runner` b4c11bd y `tensix-kernels` 02d7470 sobre TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 11.894,71 | 292,88 | 244,07 | 251,41 | 59,2 | 0,240 |
| `bfp8-packed/` | 1 | 6.992,04 | 217,48 | 166,83 | 202,42 | 56,6 | 0,280 |

Fidelidad frente a BF16 (KL sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, con plantilla de chat):

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Top-1 |
|---|---:|---:|---:|
| BFP4 (`bfp4-packed/`) | 1,575 | 0,07910 | 84,59% |
| BFP8 (`bfp8-packed/`) | 1,950 | 0,00119 | 97,86% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Blackhole y Wormhole; las mediciones publicadas corresponden a un TT-QuietBox 2 con un chip Blackhole p300c.
- VRAM: no aplica en el sentido habitual; los pesos se cargan en memoria del NPU. El tamano empaquetado es de 1,575 GB (BFP4) y 1,950 GB (BFP8).
- GPU consumer: no hay soporte documentado para GPU en esta distribucion; los pesos estan empaquetados como tiles Tensix y requieren el stack `tt-metal`/`ttnn`.
- Despliegue: `tensix-runner` de Xylolabs con `tensix-kernels`, sobre TT-NN 0.83.0. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Rendimiento medido: prefill pp512 de 11.894,71 tok/s en BFP4 y 6.992,04 tok/s en BFP8; decode tg128 de 292,88 tok/s en BFP4 y 217,48 tok/s en BFP8; decode d4096 de 244,07 tok/s en BFP4 y 166,83 tok/s en BFP8.
- Consumo: 59,2 W en BFP4 (0,240 J/token) y 56,6 W en BFP8 (0,280 J/token), con limite de placa de 180 W y batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| Llama-3.2-1B-Instruct-Tenstorrent-Tensix (BFP4/BFP8) | 1,23B | 128k base / 8k cuantizado | Llama 3.2 Community License | Hugging Face, solo NPU Tenstorrent |
| meta-llama/Llama-3.2-1B-Instruct (BF16) | 1,23B | 128k | Llama 3.2 Community License | Hugging Face, GPU/CPU |
| Llama-3.2-3B-Instruct | 3,21B | 128k (8k cuantizado) | Llama 3.2 Community License | Hugging Face, GPU/CPU |
| Qwen2.5-1.5B-Instruct | 1,54B | 32k | Apache 2.0 | Hugging Face, GPU/CPU |

La diferencia clave frente al modelo base es el formato de pesos (tiles Tensix con block floating point) y el hardware objetivo; frente a alternativas como Qwen2.5-1.5B-Instruct, la licencia es mas restrictiva y el despliegue esta atado a NPU Tenstorrent. No hay datos de benchmarks de tareas para comparar calidad de forma directa.

## Limitaciones y advertencias

- El modelo base de 1B parametros tiene capacidad limitada en razonamiento complejo, matematicas y tareas de multiples pasos; el riesgo de alucinacion es apreciable en consultas factuales.
- La cuantizacion BFP4 reduce la fidelidad (top-1 84,59% frente a BF16, KL 0,07910); para tareas sensibles a la precision conviene BFP8 (top-1 97,86%).
- La version cuantizada de Llama 3.2 figura con contexto de 8k en la model card de Meta, muy por debajo de los 128k del modelo base.
- Los pesos estan empaquetados para Tenstorrent Tensix y no son directamente utilizables en GPU o CPU con `transformers`; requieren `tensix-runner` y `tt-metal`/`ttnn`.
- La licencia Llama 3.2 Community License es un acuerdo comercial personalizado con politica de uso aceptable; hay que revisar sus condiciones antes de uso comercial y de atribucion.
- El proyecto es comunitario y no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni soporte de la comunidad.
- El campo de idiomas del repo figura como no disponible; los idiomas oficiales son los del modelo base de Llama 3.2.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Licencia Llama 3.2: https://github.com/meta-llama/llama-models/blob/main/models/llama3_2/LICENSE
- README de Llama Models: https://github.com/meta-llama/llama-models/blob/main/README.md
- Referencias citadas en tags: arxiv:2204.05149, arxiv:2405.16406
