# Reallexi-llc/lexi-5.5B

## Resumen

Lexi 5.447B es un modelo de lenguaje de tipo checkpoint base con 5.446.732.800 parametros, publicado por Reallexi LLC en Hugging Face bajo el identificador `Reallexi-llc/lexi-5.5B`. Segun la model card, se distribuye con pesos, configuracion y tokenizador propios para hacer inferencia o continuar el entrenamiento; no es, por tanto, un modelo afinado para una tarea concreta, sino una base. El autor indica que fue producido con Reallexi AI Model Builder (https://llm.reallexi.io), una plataforma de entrenamiento "local-first".

El dato tecnico mas relevante de su configuracion publicada es que el repositorio declara la arquitectura `phi3` en el campo `architectures`, con `custom_code` activo, ademas de los tags `transformers`, `safetensors`, `text-generation` y `text-generation-inference`. Conviene tomarlo como identificador de compatibilidad de carga y no como confirmacion de que el modelo sea un Phi-3 exacto: la propia model card avisa de que los identificadores de arquitectura de `config.json` "siguen siendo compatibles para carga" y remite a `model_surgery.json` para la evidencia de linaje y verificacion. El autor etiqueta el estado del checkpoint como "needs_healing" y recomienda revisar resultados retenidos antes de desplegarlo.

El checkpoint es relevante ahora por su caracter de base recien publicada (creado y actualizado el 26 de diciembre de 2026) y por el flujo de trazabilidad que propone: un fichero de linaje (`model_surgery.json`) y un paquete "Test & Compare" en HTML para revisar evidencias de entrenamiento. Para evaluadores tecnicos, el interes es sobre todo de investigacion y experimentacion controlada: el repo pesa 10.9 GB en safetensors, lo que es coherente con un modelo de ~5.5B en precision de 16 bits (unos 11 GB de pesos), y la informacion disponible sobre licencia, idiomas, datos de entrenamiento y rendimiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Identificador declarado en config.json: `phi3` (transformers, `custom_code`); arquitectura exacta no disponible |
| Parametros totales | 5.446.732.800 (~5,45 B) |
| Parametros activos | No aplica (no indicado como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles en el repo (pesos en safetensors, presuntamente fp16/bf16; no confirmado) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en los metadatos de Hugging Face; la model card indica "Copyright (c) 2026 Reallexi LLC. All rights reserved." y que los modelos y datasets upstream mantienen sus licencias |
| Formato de pesos | safetensors; repo de 10.9 GB; ficheros adicionales `config.json`, tokenizer, `model_surgery.json` y `test-and-compare.html` |
| Biblioteca / pipeline | transformers, text-generation; tags `text-generation-inference` y `endpoints_compatible` |
| Fecha de creacion / actualizacion | 26 de diciembre de 2026 (creado 21:35:54 UTC, actualizado 21:42:48 UTC) |

Nota: el recuento de parametros aparece sin verificar en la ficha de Hugging Face y el autor no detalla el desglose por capas; no se infiere tamano de pesos ni VRAM a partir de el.

## Arquitectura y entrenamiento

La informacion disponible es escasa y procede casi toda de los metadatos y de la model card. El autor describe un "standalone Lexi base checkpoint" con 5.446.732.800 parametros, entregado con pesos, configuracion y tokenizador. El campo `architectures` de `config.json` declara `phi3`, que en transformers corresponde a un transformer decoder-only con atencion por bloques y atencion de ventana deslizante; sin embargo, la propia model card matiza que los identificadores de arquitectura se conservan por compatibilidad de carga y que la evidencia de linaje y verificacion esta en `model_surgery.json`, lo que sugiere un proceso de transformacion ("model surgery") sobre un checkpoint upstream no identificado en la informacion proporcionada.

No hay datos publicos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras fases de alineamiento, ni innovaciones tecnicas como decodificacion especulativa o mecanismos de atencion lineal. El estado declarado es "needs_healing", con recomendacion expresa de revisar resultados en tareas representativas antes del despliegue. El modelo se enmarca en un flujo de plataforma propietaria (Reallexi AI Model Builder) y se distributed junto a un informe HTML de comparacion local.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`); es el unico uso explicitamente documentado.
- Checkpoint base: es apto teoricamente para continuar el preentrenamiento o aplicar afinamiento, segun indica la model card.
- Compatibilidad declarada con text-generation-inference y endpoints compatibles, lo que facilita su exposicion via OpenAI-like API.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas sin indicar).
- Capacidades especiales (modo pensamiento, vision, audio, codigo, matematicas): no disponibles; no se documenta ninguna.

## Casos de uso

- Experimentacion con checkpoints base: carga del modelo en un entorno de investigacion con transformers (con `trust_remote_code` dado el tag `custom_code`) para evaluar su perplejidad y su comportamiento en generacion libre antes de cualquier afinamiento.
- Afinamiento supervisado sobre datos propios: al ser un checkpoint base de 5,45B con pesos abiertos y tokenizador incluido, sirve como punto de partida (SFT/LoRA) para dominios especificos; la ventana de contexto debe verificarse en `config.json` tras descargar el repo.
- Auditoria de linaje y reproducibilidad: el paquete "Test & Compare" (`test-and-compare.html`) y `model_surgery.json` permiten a un equipo revisar evidencias de entrenamiento y comparar resultados locales frente a los datos retenidos antes de aprobar un despliegue interno.
- Prototipos de generacion de texto en entornos on-premise: el enfoque "local-first" del autor y los formatos safetensors encajan con despliegues en servidores propios mediante TGI o transformers, sin dependencia de API externa.
- Integracion en pipelines de evaluacion automatizada: el tag `endpoints_compatible` permite levantarlo detras de un servidor compatible con la API de chat completions para compararlo con modelos de referencia de tamano similar.
- Investigacion sobre "model surgery": dado el proceso de transformacion declarado, el repo es util como caso de estudio de como se fusionan, recortan o recomponen pesos entre checkpoints y que efectos tiene en metricas retenidas.
- Base para destilacion o cuantizacion experimental: el checkpoint puedeutilizarse para generar datos sinteticos o para probar recetas de cuantizacion, siempre que se validen sus salidas por el estado "needs_healing".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion; solo remite a revisar "resultados retenidos" y a ejecutar comparaciones locales mediante `test-and-compare.html`.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~5,45B parametros y pesos en safetensors de 10.9 GB en el repo, en fp16/bf16 se necesita del orden de 11-12 GB de VRAM mas la cache KV; la longitud de contexto no esta publicada, por lo que la cache KV no puede acotarse.
- En cuantizacion de 8 bits el requisito seria aproximadamente 6-7 GB y en 4 bits en torno a 4-5 GB, siempre como estimacion teorica: el autor no publica ficheros GGUF, AWQ ni GPTQ y no se confirma la existencia de cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S, A6000 y similares para inferencia en precision completa y mayor throughput; RTX 4090 (24 GB) es suficiente en fp16 para un solo usuario con contexto moderado, y GPUs consumer de 8-12 GB solo serian viables con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090, RTX 4080 (16 GB) y previsiblemente en GPUs de 12 GB en fp16 con contexto corto; en 8 GB solo con cuantizacion, no documentada oficialmente.
- Opciones de despliegue: transformers (requiere `custom_code`, es decir, `trust_remote_code=True`), text-generation-inference (el tag lo indica) y servidores compatibles con endpoints; llama.cpp, Ollama o vLLM no estan confirmados en la informacion disponible y dependerian de si la arquitectura `phi3` declarada es realmente compatible con esos backends.
- Latencia y throughput estimados: no disponibles. No se publican numeros de tokens por segundo ni de latencia, y sin longitud de contexto confirmada no es posible estimar coste de atencion.

## Comparativa con modelos similares

No hay benchmarks publicados del modelo, por lo que la comparacion es solo estructural y debe tratarse como orientativa.

| Aspecto | Lexi 5.447B | Phi-3-mini (3,8B) | Qwen2.5-7B | Llama 3.2 3B |
|---|---|---|---|---|
| Parametros | 5,45B | 3,8B | 7,6B | 3,2B |
| Contexto | No disponible | 4K nativo / 128K con variante larga | 128K (7B) | 128K |
| Licencia | Copyright Reallexi LLC, sin licencia estandar declarada | MIT | Apache 2.0 / licencia Qwen | Llama Community License |
| Arquitectura | `phi3` declarado + `custom_code` | Transformer decoder-only | Transformer decoder-only | Transformer decoder-only |
| Evidencia de evaluacion | No publicada; estado "needs_healing" | Benchmarks publicados | Benchmarks publicados | Benchmarks publicados |
| Formato de pesos | safetensors | safetensors, GGUF | safetensors, GGUF, AWQ/GPTQ | safetensors, GGUF |
| Disponibilidad | Repo publico en HF, 0 descargas en el momento de la consulta | Amplia en HF y ecosystems | Amplia | Amplia |

Conclusion de la comparativa: Lexi 5.447B se situa en el rango de tamano de Phi-3-mini y Qwen2.5-7B, pero, a diferencia de estos, no publica benchmarks, licencia ni contexto, y su linaje se documenta mediante un artificio propio (`model_surgery.json`) en lugar de una model card convencional. Para produccion seria preferible cualquiera de las alternativas citadas hasta que exista evidencia replicable del checkpoint.

## Limitaciones y advertencias

- Estado "needs_healing" declarado por el autor: revisar resultados retenidos y tareas representativas antes del despliegue; se recomienda usar como base experimental, no como servicio de produccion.
- Ausencia total de benchmarks: no hay evidencia cuantitativa de calidad en razonamiento, codigo, matematicas o multilingue.
- Riesgo elevado de alucinacion: al ser un checkpoint base sin fases de alineamiento documentadas (no consta RLHF ni DPO), la generacion puede ser incoherente o no seguir instrucciones.
- Licencia no disponible: los metadatos de Hugging Face no declaran licencia y la model card invoca "All rights reserved" con aviso de que los modelos y datasets upstream conservan sus propias licencias. No se puede asumir uso comercial permitido; habria que aclararlo con el autor antes de cualquier despliegue comercial, y verificar tambien la licencia heredada del checkpoint upstream.
- Idiomas no declarados: no hay garantia de calidad en castellano ni en ningun otro idioma concreto.
- Contexto desconocido: cualquier integracion que dependa de ventana larga debe validarse descargando `config.json`.
- Requiere codigo remoto: el tag `custom_code` implica cargar codigo Python del repo (`trust_remote_code`), lo que introduce superficie de seguridad en entornos gestionados; auditar los ficheros antes de ejecutarlos.
- Repositorio con 0 descargas y 1 "like" en el momento de la consulta: no hay comunidad que haya verificado su comportamiento real ni incidencias conocidas reportadas.
- El recuento de parametros esta marcado como no verificado en Hugging Face; usarlo con cautela en comparaciones y presupuestos de hardware.
- Linaje upstream no explicito: la model card remite a `model_surgery.json`, pero no identifica en el texto el modelo o modelos de origen, lo que complica evaluar obligaciones licenciais heredadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Reallexi-llc/lexi-5.5B
- Plataforma del autor (Reallexi AI Model Builder): https://llm.reallexi.io
- Requisito de evidencia de linaje: fichero `model_surgery.json` dentro del repositorio de Hugging Face
- Paquete de pruebas y comparacion local: fichero `test-and-compare.html` dentro del repositorio de Hugging Face
- Paper, blog tecnico, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada
