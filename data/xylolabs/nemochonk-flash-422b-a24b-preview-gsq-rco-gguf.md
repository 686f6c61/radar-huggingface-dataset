# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF

## Resumen

NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF es una coleccion de pesos GGUF cuantizados con precision mixta no uniforme del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por Xylolabs. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1 mil millones de parametros totales y 24,1 mil millones activos por token, desarrollado por Mistral AI en pretraining conjunto con NVIDIA a traves de la Nemotron Coalition. La cuantizacion emplea el esquema GSQ-RCO, que asigna precision de forma no uniforme por tensor mediante asignacion Fisher-KL de extremo a extremo y refinamiento discreto de pesos sobre los 72 tensores de expertos MoE enrutados.

El interes de esta publicacion reside en que permite ejecutar un modelo fronterizo de 422B en hardware con memoria limitada usando llama.cpp. El repositorio ofrece cuatro niveles de cuantizacion entre 124,7 GB y 192,1 GB, con tasas de 2,36 a 3,64 bits por peso (bpw), todos por debajo de 4,5 bpw. El modelo base destaca en cargas agenticas y de programacion, soporta ventana de contexto de 1M tokens, entrada multimodal de texto e imagen, y esfuerzo de razonamiento configurable (low, high, max).

La relevancia actual es doble: por un lado, demuestra tecnicas de cuantizacion mixta que preservan calidad (91,11% de acuerdo top-1 en la variante Q3_K_XL) a fracciones del tamano original; por otro, hace accesible un MoE de 422B a equipos que no disponen de 8xH100 o 4xH200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), 72 tensores de expertos enrutados |
| Parametros totales | 422.234.747.987 (422,1B) |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (modelo base); ejemplo de ejecucion con -c 8192 |
| Tipos de cuantizacion | GSQ-RCO Q3_K_XL (3,64 bpw), IQ3_XXS (3,32 bpw), IQ2_XS (2,62 bpw), IQ2_XXS (2,36 bpw); precision mixta no uniforme por tensor |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda del modelo base) |
| Formato de pesos | GGUF (llama.cpp), dividido en shards (ej. 5 shards para Q3_K_XL) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 422,1B parametros totales y 24,1B activos, con 72 tensores de expertos enrutados. El tokenizador es n4-v6 con un vocabulario de aproximadamente 262k tokens. El pretraining se realizo conjuntamente entre Mistral AI y NVIDIA en el marco de la Nemotron Coalition; no se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

La innovacion tecnica de esta publicacion es la cuantizacion GSQ-RCO: una asignacion de precision mixta no uniforme por tensor, con asignacion Fisher-KL de extremo a extremo y refinamiento discreto de pesos aplicado a los 72 tensores de expertos MoE enrutados. Las asignaciones por tensor se documentan en el directorio `tensor-allocation/`. El modelo base incorpora esfuerzo de razonamiento configurable (low, high, max) por peticion, y el autor recomienda muestreo con `temperature=1.0`, `top_p=1.0` y `min_p=0.005`.

## Capacidades

- Generacion de texto en modo conversacional y de instrucciones.
- Razonamiento con esfuerzo configurable: low (respuestas rapidas), high (por defecto) y max (razonamiento mas exhaustivo para tareas multi-paso).
- Programacion y cargas agenticas: el modelo base declara fortaleza particular en agentic y coding, incluido uso de herramientas multi-paso y tareas de horizonte largo.
- Soporte de tool calling / function calling y flujos de agente multi-paso.
- Entrada multimodal: texto e imagen de entrada, texto de salida (en el modelo base; esta publicacion GGUF es text-generation).
- Ventana de contexto de 1M tokens en el modelo base, adecuada para documentos largos y sesiones agenticas extendidas.
- Capacidades multilingues: no disponible (los idiomas no se especifican en la informacion proporcionada).

## Casos de uso

- Copilotos de programacion en produccion: el modelo base declara fortaleza en coding y soporta tool calling; cuantizado a Q3_K_XL (192 GB) puede servirse con llama-server e integrarse en pipelines de revision o generacion de codigo donde no hay acceso a un cluster de 8xH100.
- Flujos agenticos multi-paso: con esfuerzo de razonamiento max y 1M tokens de contexto (base), el modelo puede descomponer tareas, invocar herramientas y mantener estado a lo largo de sesiones largas; util en automatizacion de operaciones o asistentes de investigacion.
- Analisis de documentos extensos: la ventana de 1M tokens permite procesar contratos, informes o bases de codigo completas sin troceado agresivo; la variante IQ2_XS (138 GB) reduce el requisito de memoria para cargas de solo lectura.
- Atencion al cliente automatizada: conversaciones multi-turno con contexto largo y uso de herramientas para consultar sistemas internos, aprovechando el modo de razonamiento alto por defecto.
- Despliegue en entornos con memoria limitada: las variantes IQ2_XXS (124,7 GB) e IQ2_XS (138 GB) estan pensadas para setups con restricciones de VRAM, manteniendo 84,39% y 85,08% de acuerdo top-1 respectivamente frente a la referencia BF16 + MXFP4.
- Evaluacion e investigacion de cuantizacion: el repositorio incluye `BENCHMARKS.md`, `accuracy-by-size.csv` y asignaciones por tensor, utiles para estudiar el compromiso entre tamano, KL y acuerdo top-1 en MoE de gran escala.
- Procesamiento multimodal en el modelo base: entrada de texto e imagen para tareas de comprension documental o descripcion, siempre que se use el modelo base y no solo los pesos GGUF de text-generation.

## Benchmarks y rendimiento

Medido en NVIDIA H200 con llama.cpp (`MODEL_ARCH.NEMOCHONK`, `-ngl 99 -fa on -fit off`; offload a CPU de expertos enrutados de capas superiores en configuracion de una sola GPU para niveles por encima de 140 GB) frente a la referencia nativa BF16 + OCP MXFP4, sobre WikiText-2 (80x512), Mistral v15 chat (40x512) y texto retenido (40x512).

| Cuantizacion | Tamano | bpw | KL media | Top-1 medio | Answers | Sanity |
|---|---:|---:|---:|---:|---:|---:|
| GSQ-RCO Q3_K_XL | 192,104 GB | 3,64 | 0,103771 | 91,11% | 7/7 | 5/5 |
| GSQ-RCO IQ3_XXS | 175,192 GB | 3,32 | 0,154896 | 89,13% | 7/7 | 4/5 |
| GSQ-RCO IQ2_XS | 138,198 GB | 2,62 | 0,268870 | 85,08% | 7/7 | 5/5 |
| GSQ-RCO IQ2_XXS | 124,707 GB | 2,36 | 0,292692 | 84,39% | 7/7 | 5/5 |

Las cuatro variantes estan por debajo de 4,5 bpw y se declaran destinadas a setups con memoria limitada. No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para el modelo base ni para estas cuantizaciones; la model card del modelo base menciona el indice Artificial Analysis Intelligence Index v5.0.2 pero el contenido de la tabla comparativa aparece truncado.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 124,7 GB (IQ2_XXS) y 192,1 GB (Q3_K_XL) solo para pesos; hay que anadir overhead de contexto KV y buffers de llama.cpp.
- Hardware recomendado del modelo base: 8xH100, 4xH200, 2xB200 o 2xB300.
- Configuracion de medicion de esta publicacion: una NVIDIA H200 por nivel, con offload a CPU de expertos enrutados de capas superiores en niveles por encima de 140 GB.
- GPU consumer: no cabe en GPU consumer (RTX 4090 con 24 GB, etc.); requeriria offload masivo a CPU y RAM del orden de cientos de GB, con latencia muy alta.
- Opciones de despliegue: llama.cpp (`llama-server`), con flags `-ngl 99 -fa on -c 8192` en el ejemplo del autor; descarga selectiva por directorio de cuantizacion con `hf download --include 'Q3_K_XL/*'`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview (base) | 422,1B | 24,1B | 1M | Mistral 5 Ecosystem Open-Weight | safetensors (nativo) |
| NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF (esta ficha) | 422,1B | 24,1B | 1M (base) | Mistral 5 Ecosystem Open-Weight | GGUF, 124,7-192,1 GB |
| DeepSeek V4.1 Flash 1214 (Max) | 552B | 8B prefill / 16B decod | no disponible | no disponible | no disponible |

La comparativa con DeepSeek V4.1 Flash 1214 aparece iniciada en la model card del modelo base (indice Artificial Analysis Intelligence Index v5.0.2) pero el contenido esta truncado en la informacion proporcionada, por lo que no se dispone de cifras de rendimiento comparadas.

## Limitaciones y advertencias

- Las cuantizaciones estan todas por debajo de 4,5 bpw: el autor las declara destinadas a setups con memoria limitada, con degradacion creciente de KL y acuerdo top-1 a medida que baja el bpw (de 0,104 a 0,293 de KL media).
- El modelo base declara explicitamente que no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: no se documenta en la informacion proporcionada; aplica el caveat general de modelos generativos de gran escala.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Restricciones de licencia: los pesos heredan la Mistral 5 Ecosystem Open-Weight License; es necesario revisar `LICENSE.md` antes de uso comercial, ya que la licencia no es estandar y puede imponer condiciones adicionales.
- El ejemplo de ejecucion usa `-c 8192`, muy por debajo de la ventana de 1M tokens del modelo base; usar contexto largo con estas cuantizaciones incrementa considerablemente el consumo de KV cache.
- En niveles por encima de 140 GB, la medicion requirio offload a CPU de expertos enrutados de capas superiores, lo que implica penalizacion de latencia en produccion.
- La publicacion es una preview (tag Preview en el nombre) y el modelo base tambien lo es; no hay garantia de estabilidad de la arquitectura `MODEL_ARCH.NEMOCHONK` en versiones futuras de llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Repositorio de Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de KL media frente a tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1 frente a tamano: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GSQ-RCO-GGUF/resolve/main/accuracy-top1-dark.png
- Benchmarks detallados (referenciado en la model card): BENCHMARKS.md y accuracy-by-size.csv en el repositorio
- Asignaciones por tensor (referenciado en la model card): directorio `tensor-allocation/` en el repositorio
- Licencia (referenciado en la model card): LICENSE.md en el repositorio
