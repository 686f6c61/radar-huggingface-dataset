# Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF es una distribucion cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B, desarrollado por Meta Superintelligence Labs (publicado en diciembre de 2026). El modelo base es un transformer causal denso de unos 29.6B de parametros (27.854.794.240 pesos en los metadatos del Hub) con un codificador de percepcion dedicado para entradas de imagen y video. Esta reprocesado por Xylolabs mediante cuantizacion de precision mixta no uniforme denominada GSQ-RCO, pensada para `llama.cpp` y para despliegue local en equipos con memoria limitada.

La relevancia de esta ficha radica en que ofrece pesos de 10.7 a 14.1 GB para un modelo de casi 30B con contexto declarado de 1M+ tokens, algo que en BF16 exigiria alrededor de 60 GB solo en pesos. La variante incluye además un proyector multimodal `mmproj` en Q8_0 de 2.055 GB y un borrador de decodificacion especulativa (dflash, basado en el modelo asistente de Meta) en Q4_K_M de 1.697 GB, que acelera la inferencia entre 1.30x y 1.55x segun el informe del autor.

El repositorio acumula 5692 descargas y 7 likes, esta etiquetado como `image-text-to-text` y se distribuye bajo licencia Apache-2.0, heredada del modelo base junto con la politica de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (multimodal) |
| Parametros totales | 27.854.794.240 (~29.6B segun la model card del base, incluyendo el encoder de vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens (soporte declarado por el modelo base; en el ejemplo de ejecucion se usa `-c 8192`) |
| Tipos de cuantizacion | GSQ-RCO en Q3_K_XL (4.09 bpw), IQ3_XXS (3.60 bpw), IQ2_XS (3.33 bpw) e IQ2_XXS (3.09 bpw); proyector mmproj en Q8_0; borrador especulativo en Q4_K_M |
| Idiomas soportados | No disponible de forma explicita; la model card reporta mediciones de decodificacion especulativa en ingles, coreano y codigo |
| Licencia | Apache-2.0 (con politica de uso del modelo base de Meta) |
| Formato de pesos | GGUF para `llama.cpp` |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Muse Glimmer 1.0: transformer causal denso de 52 capas, dimension oculta de 6656 y un codificador de percepcion separado para imagen y video. La model card del base cita ~29.6B de parametros totales incluyendo el encoder visual, cifra coherente con los 27.854.794.240 pesos registrados en los metadatos del Hub. La cuantizacion GSQ-RCO aplicada aqui es de precision mixta no uniforme: no asigna el mismo numero de bits a todos los tensores, sino que reparte el presupuesto de bits por tensor, con las asignaciones documentadas en el directorio `tensor-allocation/`.

En cuanto al entrenamiento, la informacion disponible atribuye al modelo base las siguientes tecnicas: destilacion con reconocimiento de cuantizacion (quantization-aware distillation) y soporte de decodificacion especulativa, ademas de entrenamiento extendido en contexto para alcanzar 1M+ tokens. No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El autor declara mejoras en razonamiento mas eficiente y en secuencias de llamadas a herramientas mas concisas respecto a Muse Glimmer 1.0.

## Capacidades

- Generacion de texto y razonamiento en modalidad conversacional (etiqueta `conversational` en el Hub).
- Programacion y tareas de codigo, con enfasis declarado en flujos agenticos y multi-paso.
- Entrada de imagen y video a traves del codificador de percepcion y del fichero `mmproj`.
- Soporte de tool calling y uso de herramientas, con trazas de llamadas mas breves segun la model card del base.
- Flujos agenticos de varios pasos y tareas de larga duracion gracias al contexto de 1M+ tokens.
- Decodificacion especulativa mediante el borrador dflash (DFlash-2), con `--spec-type draft-dflash2`.
- Capacidades multilingues: solo hay evidencia indirecta de mediciones en ingles y coreano; no se publica la lista de idiomas.
- Compatible con `llama.cpp`/`llama-server` y con endpoints compatibles (`endpoints_compatible`).

## Casos de uso

- Asistente de codigo local en estacion de trabajo: con las variantes de 10.7-14.1 GB mas 2 GB de proyector, el modelo cabe en una GPU consumer de 24 GB y puede alimentar autocompletado y refactorizacion sin salida a la nube; la aceleracion de 1.30x en codigo con el borrador dflash reduce la latencia percibida.
- Agentes de varios pasos sobre repositorios largos: el contexto declarado de 1M+ tokens permite cargar varios ficheros y el historial de herramientas en una sola ventana, lo que evita segmentar tareas de navegacion y edicion de codigo.
- Analisis de capturas y diagramas tecnicos: el `mmproj` Q8_0 habilita preguntas sobre imagenes (diagramas de arquitectura, capturas de error) combinadas con contexto de texto en una misma conversacion.
- Revision de video corto o fotogramas para trazabilidad de incidencias: entrada de video nativa para resumir demos, informes de errores grabados o material de soporte.
- Atencion al cliente con contexto largo en despliegue on-premise: la cuantizacion IQ2_XXS (10.67 GB) permite ejecutar en GPU de 12-16 GB manteniendo un 88.70% de top-1 respecto a la referencia BF16, aceptable para tareas de clasificacion y respuesta guiada.
- Inferencia en servidor con alta concurrencia: `llama-server` con `-ngl 99 -fa on --jinja` soporta modo servidor; la version Q3_K_XL con 93.82% de top-1 ofrece el mejor compromiso calidad/memoria de la familia publicada.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling y el formato GGUF permiten integrarlo en un contenedor con `llama-server` y exponer una API compatible con OpenAI mediante los endpoints compatibles del repositorio.

## Benchmarks y rendimiento

Los datos publicados por el autor miden perplejidad y divergencia KL frente a la referencia BF16 con `llama-perplexity` (`-ngl 99 -fa on -fit off`) en NVIDIA H200, sobre WikiText-2 (80x512), chat con plantilla (40x512) y texto reservado (40x512). No hay resultados de benchmarks academicos tipo MMLU, HumanEval o GSM8K en la informacion disponible.

| Cuantizacion | Tamano | bpw | KL media | Top-1 medio | Respuestas |
|---|---:|---:|---:|---:|---:|
| GSQ-RCO Q3_K_XL | 14.102 GB | 4.09 | 0.054809 | 93.82% | 7/7 |
| GSQ-RCO IQ3_XXS | 12.422 GB | 3.60 | 0.083490 | 91.51% | 7/7 |
| GSQ-RCO IQ2_XS | 11.482 GB | 3.33 | 0.109842 | 89.93% | 7/7 |
| GSQ-RCO IQ2_XXS | 10.672 GB | 3.09 | 0.138154 | 88.70% | 7/7 |

Rendimiento de decodificacion especulativa: con longitud de borrador 7 en `llama-server` con CUDA, el objetivo Q3_K_XL alcanzo 1.49x en ingles, 1.43x en coreano, 1.30x en codigo y 1.55x en chat. El borrador `dflash` Q4_K_M (1.697 GB) mantiene una tasa de aceptacion equivalente al Q4_K de Meta (1.884 GB) con un 10% menos de tamano.

## Requisitos de hardware

- VRAM estimada: 10.67 GB (IQ2_XXS), 11.48 GB (IQ2_XS), 12.42 GB (IQ3_XXS), 14.10 GB (Q3_K_XL) solo para pesos; sumar 2.055 GB del `mmproj` Q8_0 si se usa entrada de imagen y 1.697 GB del borrador si se activa decodificacion especulativa. La cache KV para 8192 tokens y 52 capas anade varios GB adicionales; el requisito exacto no esta publicado.
- GPU recomendadas por perfil: H200 o H100 para evaluacion y servidores de alta concurrencia; A100 40/80 GB para despliegue en centro de datos; RTX 4090 o RTX 5090 (24 GB) para las variantes IQ2/IQ3 con margen para cache KV y proyector.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con IQ2_XXS, IQ2_XS o IQ3_XXS; en tarjetas de 16 GB solo IQ2_XXS con contexto reducido.
- Opciones de despliegue: `llama.cpp` (`llama-server`), con `--jinja` para plantilla de chat y `--mmproj` para multimodal; el repositorio esta marcado como `endpoints_compatible`. No se documentan otras opciones (vLLM, TGI, Ollama) en la informacion disponible.
- Latencia y throughput: no se publican valores absolutos de tokens/s; solo los factores de aceleracion relativos al usar el borrador dflash descritos en la seccion anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 27.85B (~29.6B con encoder) | 1M+ tokens | Top-1 88.70%-93.82% frente a BF16 segun cuantizacion | Apache-2.0 | Hugging Face, `llama.cpp` |
| Muse-Glimmer-1.5-30B (base BF16) | ~29.6B | 1M+ tokens | Referencia | Apache-2.0 | Hugging Face |
| Borrador dflash (Muse-Glimmer-1.5-30B-assistant) | No disponible | No disponible | Tasa de aceptacion equivalente, 10% mayor en Q4_K | Apache-2.0 (heredada) | Hugging Face |
| Muse Glimmer 1.0 | No disponible | No disponible | Inferior en tareas agenticas y codigo segun la model card | No disponible | coleccion Muse Glimmer 1.5 |

No se dispone de datos de modelos comparables de otros laboratorios (mismo tamano o misma tarea) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se publican datos de tasas de alucinacion ni evaluaciones de fiabilidad; como cualquier modelo generativo de ~30B, requiere validacion en produccion.
- Sesgos: no hay informacion sobre evaluaciones de sesgo en la documentacion disponible.
- Idioma: no se publica la lista de idiomas soportados; las unicas mediciones reportadas son en ingles, coreano y codigo, por lo que el rendimiento en castellano no esta verificado.
- Restricciones de licencia: los pesos heredan Apache-2.0 pero tambien la politica de uso del modelo base de Meta (`USAGE_POLICY.md`), que debe revisarse antes de uso comercial.
- Las cifras de calidad son internas al autor (divergencia KL y top-1 frente a BF16), no benchmarks academicos independientes.
- La decodificacion especulativa cambia el comportamiento de generacion: la salida greedy puede diferir de la decodificacion plana porque los logits del objetivo varian con el tamano de lote.
- Las distribuciones por debajo de 4.5 bpw estan declaradas por el autor como destinadas a entornos con memoria limitada, con perdida apreciable (KL media 0.138 y top-1 88.70% en IQ2_XXS).
- Requiere versiones de `llama.cpp` con soporte de `muse_glimmer`, `draft-dflash2` y `--jinja`; el propio autor remite a una guia temporal de inicio porque el soporte nativo en motores upstream aun no esta completo.
- El codificador de vision y el borrador especulativo se distribuyen como ficheros separados; olvidar descargarlos inhabilita la multimodalidad o la aceleracion.
- No se detalla la composicion del dataset de entrenamiento, lo que dificulta evaluar cobertura temporal y sesgos de datos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (borrador dflash): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Benchmarks del autor: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/resolve/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/resolve/main/accuracy-by-size.csv
- Grafica KL vs tamano: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Licencia: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/LICENSE
- Politica de uso: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF/blob/main/USAGE_POLICY.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Articulo arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Articulo arXiv 2609.19969: https://arxiv.org/abs/2609.19969
