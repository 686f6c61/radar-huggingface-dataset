# Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-MLX-2bit es una cuantizacion a 2 bits en formato MLX del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por Xylolabs para ejecucion en Apple Silicon. El modelo base es un mixture-of-experts (MoE) de 95,2 mil millones de parametros totales con 6,7 mil millones activos, disenado para servir en una sola GPU, y forma parte de la familia Mistral 5 Nano Preview (identificador de arquitectura mistral_large5 en las etiquetas del repositorio). Esta variante reduce el peso en disco a 32,478 GB, frente a los 48,163 GB de la version de 3 bits y los 56,618 GB de la de 4 bits, a cambio de una degradacion de calidad medible: un KL medio de 0,2322 y una concordancia top-1 del 81,5 % frente al modelo nativo en MXFP4 + BF16.

La relevancia de esta publicacion radica en que permite ejecutar localmente en Mac un modelo de 95,2B con ventana de contexto de 1M tokens y entrada de texto e imagen, algo impracticable con los pesos sin cuantizar. Para desarrolladores que quieran evaluar el modelo sin infraestructura de datacenter, o construir prototipos de agentes de largo alcance, la variante MLX 2-bit es el punto de entrada mas ligero disponible del autor, con la contrapartida de errores de cuantizacion apreciables.

El modelo supera los 375 descargas y se actualizo el 26 de diciembre de 2026, diez dias despues de su creacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), identificador mistral_large5 |
| Parametros totales | 95,2 B |
| Parametros activos | 6,7 B |
| Longitud de contexto | 1.000.000 de tokens (1M) |
| Tipos de cuantizacion | 2 bits (este repositorio), con versiones derivadas en 3 y 4 bits de MLX; el modelo base usa MXFP4 |
| Idiomas soportados | Aproximadamente 50 idiomas segun el autor del modelo base |
| Licencia | mistral-5-ecosystem-open-weight-license (campo license:other) |
| Formato de pesos | safetensors en formato MLX (repo de 32,5 GB), tokenizador tekken.json |

Otros datos disponibles: pipeline image-text-to-text, tokenizador n4-v6 con vocabulario de aproximadamente 262.000 entradas (implementado como tekken.json en este repositorio), y esfuerzo de razonamiento configurable en tres niveles (low, high, max).

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos: 95,2B de parametros totales de los que solo 6,7B se activan por token, lo que reduce el coste de inferencia a alta concurrencia. El contexto alcanza 1M de tokens, pensado para documentos largos y sesiones agente extendidas. El modelo original se entrenó en MXFP4 y fue el primero entrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition, segun la documentacion del autor.

Esta publicacion concreta no es un entrenamiento nuevo, sino una cuantizacion a 2 bits del modelo base en el formato MLX (libreria de Apple para Apple Silicon). Xylolabs reporta la calidad frente al modelo nativo (MXFP4 + BF16) evaluada en WikiText-2, Mistral v15 chat y prosa reservada, con un KL medio de 0,2322 y una concordancia top-1 del 81,5%. No se dispone de mas informacion sobre el metodo de cuantizacion empleado (ni sobre datos de preentrenamiento, RLHF o DPO del modelo base) en la informacion proporcionada.

## Capacidades

- Generacion de texto con modo de razonamiento configurable por peticion: low (respuesta rapida), high (por defecto, equilibrio) y max (razonamiento mas profundo para tareas complejas).
- Entrada multimodal: texto e imagen como entrada, texto como salida (pipeline image-text-to-text).
- Procesamiento de documentos y contextos muy largos gracias a la ventana de 1M de tokens.
- Flujos agente: la guia del autor recomienda descomponer la tarea en pasos explicitos y definir las herramientas que el modelo puede invocar; la model card pide usar los ejemplos y mensajes de sistema apropiados.
- Soportes de razonamiento multi-paso y conversacion con modo de razonamiento.
- Multilingue en aproximadamente 50 idiomas, segun la documentacion del modelo base.
- Generacion de codigo y copilotos de programacion, citados explicitamente entre los casos de uso del modelo base.

## Casos de uso

- Chat y copilotos en produccion de alto volumen: los 6,7B de parametros activos mantienen el coste por token bajo en despliegues con mucha concurrencia.
- Generacion y asistencia de codigo: el modelo base se cita explicitamente para esta tarea; en local con MLX permite prototipar asistentes de programacion sin GPU de datacenter.
- Resumen de documentos literature muy largos: 1M de tokens de contexto permite introducir informes completos o colecciones de documentos en una sola peticion.
- Agentes de multiples pasos: el modo de razonamiento low/high/max y la recomendacion de descomponer tareas en pasos lo orientan a flujos agente con herramientas.
- Traduccion y tareas multilingues en aproximadamente 50 idiomas.
- Evaluacion e investigacion local en Apple Silicon: es una forma de probar un modelo fronterizo de 95B y ajustarlo en un Mac sin infraestructura de datacenter.
- Analisis de imagenes con salida de texto: la entrada imagen-texto permite describir, consultar o resumir imagenes adicionalmente a la parte textual.
- Prototipado rapido con el ahorro de memoria de la cuantizacion a 2 bits: el peso ocupa 32,478 GB, lo que reduce el requisito de memoria unificada en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo publica metricas de fidelidad de cuantizacion frente al modelo base:

| Fichero | Tamano (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs 2-bit (este) | 32,478 | 0,2322 | 81,5% |
| Xylolabs 3-bit | 48,163 | 0,0374 | 92,7% |
| Xylolabs 4-bit | 56,618 | 0,0018 | 98,4% |

Las metricas se midieron frente a MXFP4 + BF16 nativo en WikiText-2, Mistral v15 chat y prosa reservada. Fuente y metodo: BENCHMARKS.md del repositorio.

## Requisitos de hardware

- Memoria estimada: el repositorio ocupa 32,5 GB, por lo que la inferencia requiere al menos ~33-40 GB de memoria unificada en Apple Silicon mas margen para la cache KV y el propio modelo en ejecucion.
- Compatibilidad con Apple Silicon: MLX es la libreria de Apple para sus chips (serie M); se ejecuta en Mac con arquitectura Apple Silicon.
- Cabe en GPUs de consumo: el modelo base MXFP4 se disena para un H100 o H200 (FP8), requisito de datacenter; esta variante 2-bit esta orientada a Mac con memoria unificada alta.
- Opciones de despliegue: este repositorio usa el script bundled `mlx_mistral_large5.py` con `tekken.json`, librerias `mlx`, `mistral-common` y `huggingface-hub`. El modelo base puede desplegarse con vLLM u otras herramientas de inferencia para el formato nativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk Nano 95B A7B, MLX 2-bit (este) | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | MLX, 32,5 GB |
| NemoChonk Nano 95B A7B, MLX 3-bit | 95,2B / 6,7B activos | 1M | misma licencia | MLX, 48,2 GB, 92,7% top-1 |
| NemoChonk Nano 95B A7B, MLX 4-bit | 95,2B / 6,7B activos | 1M | misma licencia | MLX, 56,6 GB, 98,4% top-1 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B activos | 1M | misma licencia | MXFP4, 1x H100/H200 |

El autor no documenta modelos competidores de otros proveedores en la informacion disponible. La eleccion dentro de la familia se reduce a compromisos de calidad y tamano: la variante de 2 bits ocupa 16-24 GB menos que la de 3 y 4 bits pero pierde unos 11 y 17 puntos porcentuales de concordancia top-1, respectivamente.

## Limitaciones y advertencias

- Degradacion de cuantizacion apreciable: con KL medio de 0,2322 y concordancia top-1 del 81,5%, una de cada cinco predicciones de siguiente token no coincide con el modelo base; es la variante de menor fidelidad de las tres publicadas por Xylolabs.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto riesgo sin revision humana, segun la model card.
- Riesgo de alucinacion inherente a modelos de lenguaje y agravado por la cuantizacion agresiva a 2 bits.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia propia de Mistral (campo license:other), no una licencia abierta estandar; conviene revisar LICENSE.md antes de uso comercial.
- Solo ejecutable en el ecosistema MLX de Apple Silicon en esta distribucion; no es un GGUF ni un safetensors estandar para vLLM/llama.cpp.
- Documentacion escasa en el modelo base sobre datos de entrenamiento, sesgos y evaluaciones academicas.
- El esfuerzo de razonamiento bajo reduce calidad; el modo high es el predeterminado y el max aumenta el coste de latencia.
- Las etiquetas de razonamiento se invierten a peticion del autor y no estan documentadas en todos los flujos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-2bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Version MLX 3-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-3bit
- Version MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-MLX-4bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nemochonk-nano-95b-a7b-preview-mlx-2bit/
- ml-explore/mlx: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark de cuantizacion local: BENCHMARKS.md (en el repositorio de Hugging Face del modelo)
