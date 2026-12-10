# steppi/Ling-3.2-flash-EXL3-3.4bpw

## Resumen

Ling-3.2-flash-EXL3-3.4bpw es una cuantizacion EXL3 del modelo de texto inclusionAI/Ling-3.2-flash, publicada por el usuario steppi. No es un modelo entrenado desde cero, sino un empaquetado de pesos cuantizados a una media de 3,36 bits por peso (objetivo 3,4 bpw) pensado especificamente para desplegarse en un cluster de tres NVIDIA DGX Spark (GB10) con paralelismo tensorial de 3. El modelo base es un transformer hibrido de tipo `bailing_hybrid` con 63 capas KDA (atención lineal) y 9 capas MLA, 512 expertos con top-8 en un esquema MoE y una capa MTP (multi-token prediction) para decodificacion especulativa.

El pack completo ocupa 227 GB repartidos en 35 shards, lo que deja unos 76 GB de pesos por nodo y margen para contextos largos. La ventana nativa es de 262.144 tokens, ampliable hasta 430.080 con YaRN factor 4. La cuantizacion se genero con exllamav3 1.6.6 a partir del release oficial en FP8, con receta por tensor: expertos enrutados a 3 bits, proyecciones de atencion y down_proj a 4 bits, cabeza a 6 bits y capa MTP a 3 bits.

Es relevante ahora porque demuestra que un MoE de 121.000 millones de parametros puede servirse en hardware de consumo profesional de gama alta (tres estaciones GB10 con memoria unificada de 128 GB cada una) con velocidades de decodificacion de 42 tok/s en un chat y 89 tok/s agregados en 8 conversaciones, gracias a la combinacion de cuantizacion agresiva, MTP exacto y un kit de servicio TensorFold incluido. La licencia MIT del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `BailingMoeV3ForCausalLM` / `bailing_hybrid`: 63 capas KDA (atención lineal) + 9 capas MLA, MoE con 512 expertos top-8, capa MTP |
| Parametros totales | 121.236.691.776 (121,2 mil millones, segun safetensors) |
| Parametros activos | no disponible (top-8 sobre 512 expertos, cifra exacta no publicada) |
| Longitud de contexto | 262.144 nativo; hasta 430.080 con YaRN factor 4 |
| Tipos de cuantizacion | EXL3 3,4 bpw (media real 3,36 bpw); expertos enrutados 3 bits, down_proj y proyecciones de atencion 4 bits, cabeza 6 bits, capa MTP 3 bits |
| Idiomas soportados | en, it, zh |
| Licencia | MIT |
| Formato de pesos | safetensors (EXL3, 35 shards, 227 GB) |

## Arquitectura y entrenamiento

El modelo base Ling-3.2-flash emplea una arquitectura hibrida denominada `bailing_hybrid`, que combina 63 capas de atencion lineal KDA con 9 capas de atencion MLA (multi-head latent attention). Sobre ese tronco se monta un MoE con 512 expertos y enrutamiento top-8, ademas de una capa MTP (multi-token prediction) que actua como cabecera de borrador para decodificacion especulativa. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

La innovacion principal de este pack es la cuantizacion EXL3 con receta por tensor: las capas densas (0-3) y las proyecciones de atencion (qkv_proj, f_proj, g_proj, o_proj) se mantienen a 4 bits, los expertos compartidos y la cabeza a 6 bits, mientras que los expertos enrutados bajan a 3 bits en gate/up y 4 bits en down_proj, donde el error de cuantizacion pesa mas. La capa MTP se cuantiza a 3 bits e incluye el borrador que permite acelerar la decodificacion sin alterar la salida: segun el autor, con temperatura 0 la salida con MTP activo es identica token a token a la de MTP desactivado en las 7 pruebas realizadas.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles, italiano y chino.
- Codigo y matematicas: el modelo base es un LLM generalista, aunque no se publican benchmarks especificos en este pack.
- Tool calling / function calling: el autor menciona una prueba de ida y vuelta de tool-call entre los prompts de validacion de MTP.
- Razonamiento multi-paso y agentes: la ventana de contexto de hasta 430.080 tokens con YaRN permite mantener conversaciones o trazas de agente largas.
- Decodificacion especulativa exacta mediante la capa MTP incluida en el pack (1 borrador por defecto).
- Procesamiento de contextos muy largos: se verifico needle-in-the-haystack a 161K y 400.474 tokens.
- Capacidad de vision: no incluida; el pack es solo texto y omite la torre de vision del modelo original.
- Capacidades de audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens nativos (hasta 430.080 con YaRN) y 4 slots de servicio recomendados, el modelo puede mantener conversaciones multi-turno con historial extenso sin re-prefill en cada turno gracias a la cache de prompt.
- Asistente de codigo en produccion: el soporte de tool calling y la ventana larga permiten integrarlo en pipelines que necesitan leer repositorios o logs extensos; el throughput de 42 tok/s en un chat es suficiente para autocompletado interactivo.
- Procesamiento de documentos largos: resumen y extraccion sobre contratos, informes o expedientes de decenas de miles de tokens, aprovechando la ventana de 430.080 tokens y la capacidad multilingue en en, it y zh.
- Agentes multi-paso: la combinacion de tool calling, contexto largo y decodificacion MTP exacta permite orquestar tareas con muchas llamadas encadenadas sin degradar la salida.
- Despliegue on-premise en pequenos clusters: tres DGX Spark con ConnectX-7 ofrecen una alternativa de bajo consumo frente a GPUs de centro de datos para servir un MoE de 121B a equipos de investigacion o empresas con requisitos de soberania de datos.
- Servicio multiusuario ligero: con 8 slots a contexto 262.144 el sistema decodifica 89 tok/s agregados (~11 por chat), adecuado para equipos pequenos que comparten un unico endpoint OpenAI-compatible.
- Traduccion y localizacion entre ingles, italiano y chino: el soporte nativo de esos tres idiomas cubre flujos de traduccion tecnica con contexto largo.
- Analisis de trazas y logs: la ventana extendida permite ingerir volcados de logs de cientos de miles de tokens para diagnostico, aunque el prefill lento (28,6 minutos para 400K) limita la interactividad en ese extremo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que aun no hay comparacion de perplejidad ni divergencia KL frente al modelo original en FP8. Los unicos datos de rendimiento publicados son de velocidad en el hardware objetivo:

| Configuracion | 1 chat (tok/s) | 4 chats total (tok/s) | 4 chats a ~16K contexto (tok/s) |
|---|---:|---:|---:|
| MTP off | 27,0 | 54,9 | 52,7 |
| MTP on (1 borrador) | ~42,0 | 71,4 | 68,9 |

| Metrica adicional | Valor |
|---|---|
| 8 chats a contexto 262.144 (PARALLEL=8) | 89 tok/s totales (~11 por chat) |
| Prefill en prompt de 35K tokens (MTP on) | ~600 tok/s (58 s) |
| Prefill en prompt de 161K tokens | ~7 minutos |
| Prefill en prompt de 400K tokens | 28,6 minutos (~234 tok/s) |
| MTP con 2 borradores, 1 chat | 42,9 tok/s (mas lento con varios chats) |

## Requisitos de hardware

- VRAM/memoria: 227 GB de pesos en total, unos 76 GB por nodo en un despliegue de 3 nodos; la cache latente MLA se replica en cada rank (4,37 GiB por slot de 430K en cada nodo).
- GPU recomendadas: exactamente tres NVIDIA DGX Spark (GB10, 128 GB de memoria unificada cada una), arquitectura aarch64, enlazadas con ConnectX-7 (probado en triangulo sin switch).
- GPU de consumo: no cabe en una sola GPU consumer; el diseno asume tres nodos GB10 y otros numeros de nodos no han sido probados.
- Software: Docker con runtime NVIDIA e imagen `nvcr.io/nvidia/pytorch:26.07-py3`; kit de servicio TensorFold incluido en `serving/` con API compatible con OpenAI en el nodo 0.
- Almacenamiento: 227 GB de disco por nodo (NVMe local para carga mas rapida).
- Memoria libre: con 6-8 chats activos el minimo observado fue de 4-7 GiB por nodo; el autor recomienda no ejecutar otras cargas grandes y usar un guardia OOM como earlyoom.
- Configuracion recomendada: `CONTEXT=430080`, `PARALLEL=4`, `MTP=1`, `MOE_EXTRA=11,25,32`, `RESERVE_GIB=4`, `PREFILL_SHARE=0.85`, `YARN=auto`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos de la misma categoria, y no se dispone de cifras verificables para construir una tabla comparativa fiable.

## Limitaciones y advertencias

- Prefill lento en prompts largos: minutos para 100K+ tokens y 28,6 minutos para 400K; la cache de prompt evita repetir el coste en el siguiente turno de la misma conversacion.
- Memoria ajustada: 8 slots a 430.080 tokens no caben en tres nodos; como maximo 6 slots a esa longitud (4 recomendados). La configuracion de 7 slots a 327.680 esta calculada pero no probada.
- Calidad mas alla de 262.144 tokens verificada solo con needle-in-the-haystack (aguja encontrada a 161K y 400.474 tokens); no hay evaluacion amplia de contexto largo.
- Sin comparacion formal de perplejidad o divergencia KL frente al FP8 original; la calidad se valido por uso y por las pruebas mencionadas.
- Solo texto: la torre de vision del modelo original no esta incluida.
- Idiomas limitados a ingles, italiano y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion y sesgos del modelo base no cuantificados en la informacion disponible.
- Licencia MIT, lo que permite uso comercial, pero el pack depende de software EXL3/TensorFold y de una topologia de tres nodos concreta; otros despliegues no estan soportados ni probados.
- El modelo base es inclusionAI/Ling-3.2-flash; cualquier limitacion de ese modelo (sesgos, datos de entrenamiento) se hereda en esta cuantizacion.

## Enlaces

- Hugging Face del pack: https://huggingface.co/steppi/Ling-3.2-flash-EXL3-3.4bpw
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Kit de servicio: carpeta `serving/` dentro del repositorio del pack (incluye `serving/README.md` y `serving/settings.env.example`)
- TensorFold (runtime de servicio): repositorio `ajensenwaud/TensorFold`, commit `536eb68b` (referenciado en la model card)
- exllamav3 1.6.6, commit `bd1f5191` (herramienta de cuantizacion)
