# Xylolabs/Ornith-1.5-35B-A3B-GGUF

## Resumen

Ornith-1.5-35B-A3B-GGUF es la publicacion de cuantizaciones GGUF del modelo base ornith-ai/Ornith-1.5-35B-A3B, realizada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer MoE (la nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos sobre un total de 34.660.610.688 pesos segun los metadatos del Hub) desarrollado por Ornith Team, orientado a generacion de texto conversacional en ingles y coreano.

La relevancia de esta ficha radica en que permite ejecutar el modelo en hardware de consumo: la cuantizacion Q4_K_M ocupa 21,71 GB y, segun la model card, cabe en 24 GB de VRAM con offload a 32K de contexto, o en 32 GB con 128K completos. Xylolabs publica ademas metricas de fidelidad frente a la referencia BF16 en Transformers (KL medio de 0,079160 y top-1 del 87,63%), lo que facilita evaluar la perdida de calidad antes de desplegar.

La licencia MIT del modelo base se mantiene en la cuantizacion, lo que habilita uso comercial sin restricciones adicionales conocidas. El repo acumula 1.799 descargas y no tiene likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (inferida de la nomenclatura A3B; no detallada en la informacion disponible) |
| Parametros totales | 34.660.610.688 |
| Parametros activos | Aproximadamente 3.000 millones (indicado por A3B; cifra exacta no disponible) |
| Longitud de contexto | Hasta 128K segun la tabla de hardware de la model card (con 32 GB de memoria) |
| Tipos de cuantizacion | GGUF; Q4_K_M confirmado (21,71 GB); otros niveles no disponibles |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base: la nomenclatura 35B-A3B sugiere un transformer de mezcla de expertos con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, pero no se han publicado en esta ficha el numero de expertos, la dimension de atencion, el tipo de normalizacion ni si emplea atencion lineal o decodificacion especulativa.

Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica referencia al proceso de entrenamiento es la cita del articulo del equipo original, titulado "Ornith-1.5: From Self-Scaffolding to Self-Improvement", que sugiere tecnicas de autoandamiaje y auto-mejora, aunque sus detalles no estan incluidos en la informacion proporcionada. La cuantizacion se ha realizado con calibracion imatrix (etiqueta `imatrix` en el Hub).

## Capacidades

- Generacion de texto conversacional en ingles y coreano, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y respuesta multi-turno: la model card indica soporte de plantilla de chat via `--jinja` en llama.cpp.
- Contexto extenso: hasta 128K tokens con 32 GB de memoria, lo que permite conversaciones largas y procesamiento de documentos extensos.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere integracion con APIs compatibles con OpenAI en el Hub.
- Capacidades de tool calling, function calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues adicionales fuera de en y ko: no disponibles.

## Casos de uso

- Atencion al cliente automatizada en ingles y coreano: el modelo puede gestionar conversaciones multi-turno con hasta 128K tokens de contexto, lo que permite mantener el historial completo de una sesion larga sin truncar.
- Asistentes conversacionales locales en estaciones de trabajo: con la cuantizacion Q4_K_M (21,71 GB) se puede desplegar en una GPU de 24 GB con offload a 32K de contexto, evitando costes de API y manteniendo los datos en local.
- Procesamiento de documentos extensos en coreano o ingles: la ventana de 128K permite resumir o extraer informacion de contratos, informes o articulos largos en una sola pasada.
- Generacion de codigo asistida en entornos con llama.cpp: la integracion con `llama-server` y la plantilla jinja permiten exponer el modelo como endpoint compatible con clientes de chat y editores, aunque no hay evidencia publicada de tool calling.
- Traduccion y adaptacion entre ingles y coreano: el soporte nativo de ambos idiomas lo hace util para equipos que operan en mercados coreanos o para localizacion de contenido.
- Investigacion sobre cuantizacion GGUF: el repo incluye `BENCHMARKS.md` y `accuracy-by-size.csv` con metricas KL y top-1 frente a BF16, lo que sirve como referencia para estudiar el impacto de la cuantizacion en modelos MoE.
- Despliegue en CPU o Apple Silicon: la model card indica soporte para Metal y CPU, permitiendo ejecutar el modelo en portatiles Mac o servidores sin GPU dedicada, con contexto reducido.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a la referencia BF16 de Transformers, evaluadas en texto en ingles y coreano:

| Proveedor | Cuantizacion | Tamano | KL medio | Top-1 | KL ingles | Top-1 | KL coreano | Top-1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs | Q4_K_M | 21,71 GB | 0,079160 | 87,63% | 0,080474 | 88,32% | 0,077846 | 86,93% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repo incluye `accuracy-by-size.csv` con puntuaciones de otros publicadores, pero su contenido no esta incluido en esta ficha.

## Requisitos de hardware

- VRAM estimada: 21,71 GB para Q4_K_M; la model card indica que con 24 GB de memoria se puede usar offload con 32K de contexto, y con 32 GB se alcanza 128K de contexto.
- GPU recomendadas: no se especifican modelos concretos; por capacidad de memoria, encajan GPUs de 24 GB o mas (RTX 4090, A10G, L4, A100, H100) y, con offload, GPUs de 24 GB.
- GPU de consumo: cabe en una RTX 4090 (24 GB) con contexto de 32K y offload; no cabe en GPUs de 16 GB o menos sin cuantizaciones mas agresivas no listadas.
- Opciones de despliegue: llama.cpp (commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior), `llama-cli` y `llama-server`; compatible con CUDA, Metal y CPU. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. La unica comparacion disponible es interna al repo, entre la cuantizacion Q4_K_M de Xylolabs y la referencia BF16 (ver seccion de benchmarks).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-GGUF (Xylolabs) | 34.660.610.688 totales, ~3B activos | Hasta 128K | KL medio 0,079160; top-1 87,63% frente a BF16 | MIT | GGUF en Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones de veracidad; debe asumirse riesgo estandar en modelos generativos.
- Idiomas: el soporte se limita a ingles y coreano; el rendimiento en castellano u otros idiomas no esta evaluado.
- Contexto: la ventana de 128K solo es alcanzable con 32 GB de memoria; con 24 GB se reduce a 32K con offload.
- Licencia: MIT, sin restricciones conocidas para uso comercial; la cuantizacion mantiene la licencia del modelo base.
- Fidelidad de cuantizacion: el top-1 del 87,63% frente a BF16 implica una perdida de aproximadamente 12 puntos porcentuales en coincidencia de token; en tareas sensibles a precision conviene validar con la referencia o con cuantizaciones mayores no listadas.
- Versionado de llama.cpp: requiere el commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o posterior; versiones anteriores pueden no cargar correctamente el modelo.
- Detalles de arquitectura y entrenamiento ausentes: no se puede verificar el numero exacto de expertos ni el regimen de entrenamiento, lo que limita la evaluacion tecnica en produccion.
- Soporte de tool calling y agentes no confirmado: la ausencia de documentacion al respecto desaconseja asumir estas capacidades sin pruebas previas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Articulo del modelo original: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmark detallado (referenciado en la model card): BENCHMARKS.md y accuracy-by-size.csv dentro del repo de Hugging Face
