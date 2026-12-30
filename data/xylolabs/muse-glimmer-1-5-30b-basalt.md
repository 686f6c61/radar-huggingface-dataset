# Xylolabs/Muse-Glimmer-1.5-30B-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Basalt es un pack cuantizado en NVFP4 del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y distribuido por Xylolabs. El modelo base es un transformer causal denso de aproximadamente 29,6 mil millones de parametros con un encoder de percepcion ViT-G/14 de unos 1,8 mil millones de parametros, disenado para flujos de trabajo agenticos y generacion de codigo con enfasis en despliegue local eficiente. Acepta entradas de texto, imagen y video, y produce salida de texto con una longitud de contexto de mas de 1 millon de tokens.

La version Basalt es una cuantizacion W4A16/W4A4 en formato NVFP4 que reduce el peso del modelo a 19,31 GB, pensada para GPUs NVIDIA Blackwell con 24 GB o mas de VRAM. Segun la model card, la cuantizacion se obtiene mediante destilacion consciente de cuantizacion (QAD) y mantiene una divergencia KL media de 0,0239 frente a BF16 en decodificacion W4A16, con un 94,4 % de acuerdo top-1.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con capacidades multimodales y contexto de 1M+ tokens en hardware de consumo Blackwell, usando el runtime Basalt v0.11.0 y un drafter DFlash 2 para decodificacion especulativa. La licencia es Apache 2.0, con una politica de uso adicional en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con encoder de percepcion (ViT-G/14) |
| Parametros totales | ~29,6B (incluye ~1,8B del encoder visual) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | NVFP4 (W4A16 en decodificacion, W4A4 en prefill) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional) |
| Formato de pesos | Basalt (`.basalt`), cuantizado NVFP4; el modelo base en BF16 |

Otros datos tecnicos del modelo base: dimension oculta 6656, 52 capas, patron de atencion [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atencion con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimension de cabeza 128, FFN SwiGLU con dimension intermedia 19.968, RoPE con theta 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), maximo 4.096 tokens visuales por imagen y corte de conocimiento el 2026-02-28.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Muse Glimmer 1.0: un transformer causal denso con atencion hibrida local/global (tres capas locales con ventana de 2048 por cada capa global), atencion con compuerta y GQA con ratio 16:1. El encoder de percepcion es un ViT-G/14 de 50 capas y anchura 1536 con patch de 14, que aporta hasta 4.096 tokens visuales por imagen. La codificacion posicional RoPE (theta 500.000) se aplica unicamente en las capas locales.

Los datos de entrenamiento son contenido multimodal de fuentes publicas, datos de terceros e informacion de productos y servicios de Meta, curados y enriquecidos por proveedores externos y personal de Meta. La model card no detalla el numero de tokens de entrenamiento ni si hubo RLHF o DPO. La innovacion destacable en esta version cuantizada es la destilacion consciente de cuantizacion (QAD) para recuperar precision en NVFP4, combinada con decodificacion especulativa mediante el drafter DFlash 2 incluido en Basalt v0.11.0 (desactivable con `--spec 0`).

## Capacidades

- Generacion de texto y razonamiento con trazas mas concisas que la version 1.0.
- Generacion y edicion de codigo, orientada a tareas agenticas de varios pasos.
- Entrada multimodal: texto, imagen y video; salida exclusivamente de texto.
- Manejo de contexto largo de 1M+ tokens, reforzado con entrenamiento en contexto extendido.
- Uso de herramientas y llamadas a funciones con secuencias de tool-call mas breves.
- Flujos agenticos multi-paso con menor sobrecarga computacional.
- Decodificacion especulativa integrada en el runtime Basalt.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en repositorios grandes: con 1M+ tokens de contexto puede cargar varios ficheros y mantener el estado de una tarea de refactorizacion larga sin perder referencias, algo adecuado para agentes que editan codigo en varios pasos.
- Revision de codigo en CI/CD: integrado via tool calling en un pipeline que analiza diffs y llama a herramientas de test o linters, aprovechando la brevedad de las secuencias de tool-call para reducir coste por ejecucion.
- Asistente de documentacion tecnica con capturas: al aceptar imagen y video puede describir diagramas de arquitectura, capturas de interfaz o grabaciones de errores y generar texto asociado.
- Analisis de video para soporte tecnico: extrae informacion de grabaciones de pantalla o demos de producto y produce resumenes o pasos de reproduccion en texto.
- Despliegue local en estacion de trabajo: con 19,31 GB en NVFP4 cabe en una GPU Blackwell de 24 GB, lo que permite uso privado sin enviar datos a la nube.
- Procesamiento por lotes de imagenes y texto: el prefill W4A4 reduce el coste de entrada en cargas con muchas imagenes, util para clasificacion o extraccion de informacion a escala.
- Agentes de investigacion multi-paso: combinando contexto de 1M+ tokens y tool calling puede encadenar busquedas, lectura de documentos y sintesis final.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16 (divergencia KL y acuerdo top-1), no benchmarks de tareas estandar como MMLU o HumanEval.

| Quant | Modo | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 (decode) | 19,31 GB | 0,0260 | 0,0119 | 0,0337 | 0,0239 | 94,4 % |
| Xylolabs NVFP4 | W4A4 (prompt) | 19,31 GB | 0,0525 | 0,0245 | 0,0590 | 0,0453 | 92,1 % |

La model card advierte que por debajo de 4,5 bpw la cuantizacion esta pensada para entornos con memoria limitada. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,31 GB de pesos en NVFP4; con cache KV en int8 y vision dinamica el consumo real es mayor, por lo que se recomienda margen sobre 24 GB.
- GPU recomendadas: NVIDIA Blackwell (serie RTX 50 y datacenter Blackwell); la model card indica 24 GB+ de VRAM para el quickstart.
- Cabe en GPU de consumo: si, en Blackwell de 24 GB o mas (por ejemplo RTX 5090); no se menciona soporte para generaciones anteriores.
- Opciones de despliegue: runtime Basalt v0.11.0 (`basalt serve ... --kv int8 --vision dynamic`), con drafter DFlash 2 incluido. No se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card enlaza BENCHMARKS.md con resultados en RTX 5090, pero los numeros no estan en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Basalt (NVFP4) | ~29,6B | 1M+ | Texto, imagen, video -> texto | Apache 2.0 | Hugging Face, runtime Basalt |
| Muse-Glimmer-1.5-30B (BF16) | ~29,6B | 1M+ | Texto, imagen, video -> texto | Apache 2.0 | Hugging Face (meta-models) |
| Muse Glimmer 1.0 | No disponible | No disponible | No disponible | No disponible | Coleccion Muse Glimmer 1.5 enlazada |

No se dispone de datos sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida de precision: KL media de 0,0239 en W4A16 y 0,0453 en W4A4, con top-1 de 94,4 % y 92,1 % respectivamente.
- Por debajo de 4,5 bpw el pack esta orientado a entornos con memoria limitada, no a maxima fidelidad.
- Dependencia de hardware NVIDIA Blackwell; no hay rutas de despliegue documentadas para otras GPUs ni para runtimes estandar.
- Requiere Basalt v0.11.0 y, hasta que el soporte nativo llegue a los motores upstream, seguir la guia de inicio del modelo base.
- Idiomas soportados no documentados, por lo que el comportamiento multilingue no esta garantizado.
- Riesgo de alusinacion no cuantificado en la informacion disponible; como modelo generativo de 30B es esperable en tareas factuales.
- La licencia Apache 2.0 va acompanada de una politica de uso (USAGE_POLICY.md) que debe revisarse antes de uso comercial.
- El corte de conocimiento es el 2026-02-28, por lo que no conoce eventos posteriores.
- La salida es solo de texto: no genera imagenes ni video.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-basalt/
- Runtime Basalt: https://github.com/jesdga95/basalt
- Release Basalt v0.11.0: https://github.com/jesdga95/basalt/releases/tag/v0.11.0
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del encoder de percepcion: https://arxiv.org/abs/2504.13181
- Paper adicional referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
- Documentacion de QAD en NVIDIA: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Benchmarks del pack (BENCHMARKS.md): https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt/blob/main/BENCHMARKS.md
- Politica de uso (USAGE_POLICY.md): https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Basalt/blob/main/USAGE_POLICY.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
