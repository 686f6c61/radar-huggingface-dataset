# Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen
Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es la distribucion en cuantizacion mixta no uniforme (GSQ-RCO) de los pesos GGUF del modelo multimodal Muse Glimmer 1.5 30B de Meta Superintelligence Labs, preparada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer causal de 30.000 millones de parametros (27.854.794.240 segun los metadatos del Hub) con un codificador de percepcion dedicado para entradas de imagen y video, disenado especificamente para flujos agenticos y generacion de codigo en entornos de despliegue local.

Esta variante GGUF ofrece cuatro splits con precision media entre 3,09 y 4,09 bits por peso (bpw), pensados para equipos con memoria limitada: desde IQ2_XXS (10,672 GB) hasta Q3_K_XL (14,102 GB). Se acompana de un proyector multimodal mmproj cuantizado a Q8_0 (2,055 GB) y de un drafter de decodificacion especulativa DFlash-2 en Q4_K_M (1,697 GB) que acelera la generacion entre 1,30x y 1,55x segun el idioma y la tarea.

La relevancia de esta publicacion es que pone al alcance de GPU de consumo un modelo agentico de 30B con ventana de contexto declarada de mas de un millon de tokens, soporte nativo de imagen y video y licencia Apache 2.0, todo empaquetado con metricas de fidelidad frente a la referencia BF16 (KL media y precision top-1) medidas de forma transparente en una GPU NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con codificador de percepcion dedicado (multimodal) |
| Parametros totales | 27.854.794.240 (denominado comercialmente 30B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1M+ tokens segun la model card del modelo base; el ejemplo de ejecucion usa -c 8192 |
| Tipos de cuantizacion | GSQ-RCO mixta no uniforme: Q3_K_XL (4,09 bpw), IQ3_XXS (3,60 bpw), IQ2_XS (3,33 bpw), IQ2_XXS (3,09 bpw); mmproj Q8_0; drafter Q4_K_M |
| Idiomas soportados | No disponible de forma explicita; la model card cita evaluaciones en ingles, coreano, codigo y chat |
| Licencia | Apache 2.0, con politica de uso heredada del modelo base (USAGE_POLICY.md) |
| Formato de pesos | GGUF (llama.cpp), con tensor-allocation/ por tensor |
| Tamanos de archivo | 14,102 GB / 12,422 GB / 11,482 GB / 10,672 GB (targets); 2,055 GB (mmproj); 1,697 GB (drafter); repo completo 52,4 GB |
| Quantizacion activa (imatrix) | Si, etiqueta imatrix en el Hub |
| Decodificacion especulativa | DFlash-2 drafter, draft length 7 en llama-server |

## Arquitectura y entrenamiento
El modelo base, Muse Glimmer 1.5 (publicado en diciembre de 2026 por Meta Superintelligence Labs), es una evolucion de la arquitectura Muse Glimmer 1.0: un transformer causal de 30.000 millones de parametros con un codificador de percepcion separate que permite procesar imagenes y video de forma nativa. La model card del autor no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset; si menciona que 1.5 incorpora entrenamiento con contexto extendido para soportar 1M+ tokens, distilacion con conciencia de cuantizacion (quantization-aware distillation) y decodificacion especulativa como palancas de eficiencia en hardware de consumo. No se indica si hubo fases de RLHF o DPO.

La contribucion propia de esta ficha es la metodologia GSQ-RCO: una cuantizacion mixta no uniforme con asignacion de precision por tensor, documentada en el directorio tensor-allocation/ del repositorio. El autor publica el impacto de la cuantizacion medido con llama-perplexity frente a la referencia BF16. Las evaluaciones se realizan sobre tres conjuntos (WikiText-2, chat con plantilla y texto reservado) en una NVIDIA H200 con -ngl 99 -fa on -fit off, reportando KL media y precision top-1. El drafter DFlash-2 se distribuye en Q4_K_M estandar (no GSQ-RCO) y mantiene sus dos tablas de seleccion de tokens en Q8_0 para no degradar la tasa de aceptacion.

## Capacidades
- Generacion de texto conversacional y razonamiento multi-paso en ingles y otros idiomas (coreano documentado en benchmarks de aceptacion del drafter).
- Generacion y edicion de codigo, con flujos agenticos complejos segun la model card.
- Uso de herramientas (tool calling) con secuencias de llamadas mas concisas que la version 1.0 segun el autor.
- Comportamiento de agente: completar tareas de codigo multi-paso y flujos de trabajo de larga duracion.
- Manejo de contexto muy largo (1M+ tokens declarados) para tareas de codigo y agentes prolongados.
- Multimodalidad nativa: entradas de imagen y video mediante el proyector mmproj Q8_0.
- Razonamiento mas eficiente: la model card afirma trazas de razonamiento mas cortas que reducen el coste computacional.
- Inferencia acelerada con decodificacion especulativa DFlash-2 integrada en llama-server.
- Compatible con endpoints (etiqueta endpoints_compatible del Hub).

## Casos de uso
- Asistente de codigo en local sobre GPU de consumo: con el split Q3_K_XL (14,102 GB) y -ngl 99 se puede ejecutar un modelo de 30B en tarjetas de 16-24 GB de VRAM; sirve para autocompletado, revision y refactorizacion sin depender de la nube.
- Agentes autonomos de largo aliento: la ventana declarada de 1M+ tokens permite mantener el estado de repositorios completos o sesiones de desarrollo extensas en un unico contexto sin resumir.
- Atencion al cliente multimodal: el soporte de imagen y video via mmproj permite recibir capturas o clips del usuario y responder con contexto conversacional en local, utl para entornos con requisitos de privacidad.
- Generacion de codigo en pipelines CI/CD: la combinacion de tool calling y ejecucion con llama-server expone una API compatible con el esquema de chat (--jinja), integrable en automatizaciones de revision o generacion de tests.
- Inferencia de bajo presupuesto de memoria: los splits IQ2_XXS (10,672 GB) e IQ2_XS (11,482 GB) estan disenados para configuraciones con menos de 16 GB de memoria, a cambio de una KL media algo mayor (0,138 y 0,110).
- Servicio de chat de baja latencia: con el drafter DFlash-2 se obtiene una aceleracion de 1,49x en ingles, 1,43x en coreano, 1,30x en codigo y 1,55x en chat respecto a la decodificacion normal, lo que hace viable un servidor de chat local con interaccion casi interactiva.
- Analisis de documentos con imagenes: clasificacion y resumen de capturas, diagramas y capturas de pantalla usando la entrada image-text-to-text sin necesidad de un pipeline OCR separado (segun la modalidad declarada).
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, utiles para que equipos de investigacion elijan el punto de la curva tamano-calidad antes de desplegar.

## Benchmarks y rendimiento

Fidelidad frente a la referencia BF16 (medida por el autor con llama-perplexity en NVIDIA H200, -ngl 99 -fa on -fit off, sobre WikiText-2 80x512, chat con plantilla 40x512 y texto reservado 40x512):

| Cuantizacion | Tamano (GB) | bpw | KL media | Top-1 medio | Respuestas |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO Q3_K_XL | 14,102 | 4,09 | 0,054809 | 93,82% | 7/7 |
| GSQ-RCO IQ3_XXS | 12,422 | 3,60 | 0,083490 | 91,51% | 7/7 |
| GSQ-RCO IQ2_XS | 11,482 | 3,33 | 0,109842 | 89,93% | 7/7 |
| GSQ-RCO IQ2_XXS | 10,672 | 3,09 | 0,138154 | 88,70% | 7/7 |

Aceleracion con decodificacion especulativa DFlash-2 (draft length 7, llama-server con CUDA, target Q3_K_XL, GPU compartida):

| Tarea | Aceleracion |
|---|---:|
| Chat | 1,55x |
| Ingles | 1,49x |
| Coreano | 1,43x |
| Codigo | 1,30x |

El drafter Q4_K_M (1,697 GB) obtiene una aceptacion equivalente a la del drafter Q4_K de Meta (1,884 GB) siendo un 10% mas pequeno, y mantiene sus dos tablas de seleccion de tokens en Q8_0.

No se han publicado en la informacion disponible resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K para este modelo; las unicas metricas aportadas son las de fidelidad de cuantizacion y aceleracion descritas arriba, junto a las afirmaciones cualitativas de la model card del modelo base.

## Requisitos de hardware
- VRAM estimada para los pesos: 10,672 GB (IQ2_XXS), 11,482 GB (IQ2_XS), 12,422 GB (IQ3_XXS) y 14,102 GB (Q3_K_XL); anadir 2,055 GB si se usa la entrada multimodal con mmproj y 1,697 GB si se activa el drafter especulativo.
- Margen adicional por cache KV y activaciones: el ejemplo de la model card usa -c 8192; con contextos de 1M+ tokens la cache KV dominara el consumo de memoria y requerira cuantizacion de cache o GPU de centro de datos.
- GPU recomendadas: Nvidia H200 (entorno de medida del autor); para los splits cuantizados, tarjetas de 16-24 GB de VRAM (RTX 4090, RTX 5090 o equivalentes profesionales) cubren Q3_K_XL, mientras que IQ2_XXS e IQ2_XS entran en tarjetas de 12-16 GB sin margen para contextos grandes.
- Cabe en GPU de consumo: si, con los splits IQ2_XXS/IQ2_XS/IQ3_XXS y Q3_K_XL segun la VRAM disponible, aceptando mayor degradacion de calidad en los de menor bpw.
- Opciones de despliegue: llama.cpp y llama-server (documentado, con --mmproj, -ngl 99, -fa on, --jinja); tambien compatible con Ollama por usar formato GGUF, aunque no se documenta explicitamente; no se indica soporte de vLLM o TGI para esta variante GGUF.
- Latencia y throughput: el autor solo publica ratios de aceleracion relativa con decodificacion especulativa (1,30x-1,55x segun tarea); no se facilitan tokens por segundo absolutos ni latencias.
- Precision funcional: la salida greedy puede diferir de la decodificacion normal porque los logits del modelo objetivo cambian con el tamano de lote (caveat del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF (esta ficha) | 27,85B | 1M+ tokens | GGUF cuantizado GSQ-RCO | Apache 2.0 | 10,7-14,1 GB, multimodal, drafter incluido |
| Muse-Glimmer-1.5-30B (base, Meta) | 27,85B | 1M+ tokens | BF16 safetensors | Apache 2.0 | Referencia de calidad; requiere ~56 GB de memoria |
| Muse Glimmer 1.0 (30B) | ~30B | No disponible | Varios | Apache 2.0 | Arquitectura predecesora; 1.5 mejora agentes, codigo y contexto |
| DFlash-2 drafter de Meta | no disponible | No disponible | GGUF Q4_K (1,884 GB) | Apache 2.0 | Misma aceptacion que el drafter Q4_K_M local (1,697 GB) |

No se dispone en la informacion proporcionada de resultados comparativos con modelos de terceros del mismo tamano (por ejemplo, series de 30B de otros fabricantes); las unicas comparaciones publicadas son internas frente al BF16 y frente al drafter de Meta.

## Limitaciones y advertencias
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; como modelo causal de 30B, la generacion de codigo y las llamadas a herramientas deben validarse en produccion.
- Sesgos: no se publica informacion sobre evaluaciones de sesgo o seguridad en la informacion disponible.
- Idiomas: la lista de idiomas soportados no esta disponible; solo hay evidencia de evaluacion en ingles y coreano, y no hay garantias de rendimiento en castellano.
- Contexto: aunque se declara soporte de 1M+ tokens, el ejemplo del repositorio usa 8192 de contexto y no se documenta el rendimiento real en contextos extremos en llama.cpp, donde la cache KV puede ser inviable en GPU de consumo.
- Degradacion por cuantizacion: los splits de menos de 4,5 bpw estan pensados para entornos con memoria limitada; IQ2_XXS cae hasta 88,70% de top-1 medio y KL media de 0,138, y son las cuantizaciones de las que advierte el propio autor.
- Decodificacion especulativa: la salida greedy puede diferir del decodificado plano porque los logits del objetivo cambian con el tamano de lote; no debe asumirse salida identica bit a bit.
- Licencia y uso: los pesos heredan Apache 2.0, pero tambien la politica de uso del modelo base; hay que revisar LICENSE y USAGE_POLICY.md antes de uso comercial.
- Soporte de motores: segun la model card del modelo base, el soporte nativo de Muse Glimmer 1.5 aun no habia llegado a los motores upstream en el momento de la publicacion, por lo que este paquete GGUF depende de llama.cpp y de los flags documentados.
- Repositorio de 52,4 GB: al descargar se recomienda seleccionar archivos concretos (split + mmproj + drafter) para evitar el peso completo.

## Enlaces
- Repositorio GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Drafter DFlash-2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Grafico KL media vs tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Repositorio de la metodologia (assets y enlaces): https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
- Articulos referenciados en las etiquetas del Hub: arxiv:2504.13181 y arxiv:2609.19969
- Archivos de referencia en el repositorio: BENCHMARKS.md, accuracy-by-size.csv, LICENSE, USAGE_POLICY.md y el directorio tensor-allocation/
