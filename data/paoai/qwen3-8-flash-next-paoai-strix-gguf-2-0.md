# PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0

## Resumen

Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0 es una cuantizacion GGUF de tipo comunitario del modelo Qwen/Qwen3.8-Flash-Next, publicada por PaoAI y optimizada especificamente para el hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151) con 128 GB de memoria unificada. El modelo base es un Mixture-of-Experts de aproximadamente 180.000 millones de parametros totales con 512 expertos, y esta cuantizacion emplea un esquema Q4-2.0 con precision dinamica por capas que ocupa 106,4 GB, acompanado de una cabeza de borrador compartida shared-Q5_K de 1,88 GB para decodificacion especulativa.

La relevancia de esta ficha radica en que demuestra que un MoE de 180B con una ventana de contexto de 261.888 tokens puede ejecutarse integramente en un PC con memoria unificada de 128 GB, con velocidades de lectura de prompt de entre 1.429 y 1.584 tokens por segundo y generacion de hasta 61,6 tokens por segundo en tareas de edicion de ficheros. El autor reporta una divergencia media KLD de 0,0904 frente al modelo BF16 original, un 72,2 % menor que su cuantizacion Q4-1.0 previa, y un 92,05 % de coincidencia en el token siguiente mas probable.

Se trata de una cuantizacion de terceros, no afiliada al equipo Qwen, distribuida bajo licencia qwen-community-1.0 y pensada para desplegarse mediante un contenedor sellado (paoai-engine) que aprovecha aceleracion NPU y GPU de forma automatica, con alternativa de ejecucion solo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, 512 expertos, precision dinamica por capas |
| Parametros totales | 176.943.899.520 (aproximadamente 180B segun la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | 261.888 tokens |
| Tipos de cuantizacion | Q4-2.0 (106,4 GB) como cuantizacion principal; shared-Q5_K (1,88 GB) como cabeza de borrador para decodificacion especulativa; existe una variante Q2-1.0 de 78,3 GB en otro repositorio del mismo autor |
| Idiomas soportados | Ingles (en) |
| Licencia | qwen-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (libreria llama.cpp), con imatrix |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un Mixture-of-Experts de aproximadamente 180.000 millones de parametros con 512 expertos y una ventana de contexto nativa de 261.888 tokens. La cuantizacion de PaoAI introduce una innovacion propia: un esquema de precision dinamica por capas denominado Q4-2.0, que asigna distintos niveles de cuantizacion a capas concretas en lugar de aplicar un Q4 uniforme. Segun el autor, esto reduce la divergencia KLD media frente al modelo BF16 de 0,3256 (Q4-1.0) a 0,0904, es decir, un 72,2 % menos, y baja la perplejidad de 2,402 a 2,134 sobre un conjunto de referencia de 4 x 4.096 tokens en cinco dominios (BF16 de referencia: 2,081).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La cuantizacion incorpora decodificacion especulativa sin perdida mediante una cabeza de borrador compartida shared-Q5_K de 1,88 GB, un 54,5 % mas pequena que un Q8_0 independiente, con tasas de aceptacion de borradores entre el 41,1 % y el 88,5 % segun la tarea. El autor reporta una deriva maxima de 0,000000 en la distribucion de muestreo al activar la verificacion especulativa (PAOAI_PD_VERIFY=1) sobre 989 tokens, lo que indica que el acelerador no altera la distribucion de salida.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento profundo (Thinking-ON) que reduce la velocidad de generacion a 37,0 t/s pero mantiene la lectura en 1.531,8 t/s.
- Generacion y edicion de codigo: el autor reporta 48,1 t/s en tareas de codigo y 61,6 t/s en ediciones y reescrituras de ficheros a 8K de contexto.
- Razonamiento multi-paso y uso de herramientas: se reporta una prueba de 17 herramientas con 29K de contexto que supera 16 de 16 casos, y paridad determinista en aritmetica (391*7 = 2737 exacto).
- Recuperacion exacta en contexto largo: pruebas needle-in-a-haystack superadas a 64K, 128K y 245K tokens.
- Soporte de decodificacion especulativa con verificacion sin perdida.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se declaran capacidades de vision, audio ni generacion de imagenes.

## Casos de uso

- Asistente de programacion local con contexto de repositorio completo: con 261.888 tokens de ventana y 1.541 t/s de lectura de prompt a 8K, el modelo puede ingerir ficheros y dependencias extensas y responder con 48,1 t/s, lo que lo hace viable para un flujo de trabajo interactivo en una estacion de trabajo Strix Halo sin GPU dedicada.
- Edicion y reescritura automatizada de ficheros: la tasa de 61,6 t/s con un 88,5 % de aceptacion de borradores en tareas de edicion lo situa como candidato para pipelines de refactorizacion por lotes ejecutados en local.
- Analisis de documentos largos con recuperacion exacta: las pruebas needle superadas a 64K, 128K y 245K tokens permiten usarlo para consulta sobre contratos, informes o bases de codigo de gran tamano sin truncar el contexto.
- Agentes multi-paso con uso de herramientas: la prueba de 17 herramientas con 29K de contexto y 16 de 16 aciertos respalda su uso en agentes que encadenan llamadas a funciones, aunque conviene validar el comportamiento en el dominio concreto de produccion.
- Razonamiento tecnico en modo Thinking-ON: para tareas de matematicas, diseno de algoritmos o diagnostico de errores donde prima la precision sobre la latencia (37,0 t/s de generacion).
- Servidor de inferencia local para un equipo pequeno: el contenedor paoai-engine expone una API compatible con endpoints y aprovecha NPU y GPU de forma automatica, con un consumo sostenido de 98,54 GiB de RAM en una prueba de 10 minutos a 120 W sin throttling termico.
- Evaluacion de cuantizaciones y reproducibilidad: el autor publica metricas KLD, perplejidad y coincidencia de token superior frente a BF16, lo que permite usar el repositorio como referencia para comparar esquemas de cuantizacion en hardware de memoria unificada.

## Benchmarks y rendimiento

Metricas de calidad de la cuantizacion frente al modelo BF16 original (conjunto de referencia de 5 dominios, 4 x 4.096 tokens):

| Metrica | BF16 original | Q4-1.0 | Q4-2.0 (NPU+GPU) | Q4-2.0 (solo GPU) |
|---|---:|---:|---:|---:|
| KLD media | 0 | 0,3256 | 0,0904 | 0,0936 |
| Perplejidad | 2,081 | 2,402 (+15,44 %) | 2,134 (+2,54 %) | 2,126 (+2,15 %) |
| Coincidencia token superior | 100 % | 84,6 % | 92,05 % | 91,92 % |
| Huella modelo + borrador | 329,7 GiB | 102,8 GB + 4,14 GB | 106,4 GB + 1,88 GB | no disponible |

Rendimiento medido en contenedor paoai-engine 2.0.0 sobre un PC Strix Halo de 128 GB (contexto 261.888):

| Prueba | Lectura (pp) | Escritura (tg) | Aceptacion borrador |
|---|---:|---:|---:|
| 8K codigo | 1.541,3 t/s | 48,1 t/s | 82,6 % |
| 8K edicion de ficheros | 1.583,7 t/s | 61,6 t/s | 88,5 % |
| 8K razonamiento profundo (Thinking-ON) | 1.531,8 t/s | 37,0 t/s | 56,1 % |
| 8K probabilistico (temp=0,6) | 1.555,3 t/s | 30,7 t/s | 41,1 % |
| 8K prosa (primera peticion en frio) | 1.113,3 t/s | 38,4 t/s | 59,7 % |
| 64K needle exacto (65.472 tok) | 1.553,7 t/s | 46,3 t/s | 75,0 % |
| 128K needle exacto (131.003 tok) | 1.528,9 t/s | 49,4 t/s | 81,3 % |
| 245K needle exacto (245.672 tok) | 1.429,0 t/s | 49,2 t/s | 81,3 % |

Prueba de saturacion termica sostenida a 120 W durante 616,4 s con 12 peticiones de aproximadamente 65,4K de contexto: 1.471,1 t/s de lectura, 40,0 t/s de escritura, estabilidad inicio/fin de 0,9971, pico de RAM de 98,54 GiB y cero eventos de throttling termico.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: 106,4 GB para el modelo Q4-2.0 mas 1,88 GB para la cabeza de borrador shared-Q5_K; el autor reporta un pico sostenido de 98,54 GiB sobre 128 GB de memoria unificada.
- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con 128 GB de memoria unificada. No se documenta soporte en GPU NVIDIA o AMD de escritorio.
- Cabe en GPU de consumo: no en tarjetas graficas convencionales; el modelo requiere el entorno de memoria unificada de 128 GB del Strix Halo.
- Opciones de despliegue: contenedor paoai-engine 2.0.0 (imagen ghcr.io/guevae2/paoai-engine:2.0.0, tambien compatible con 2.3.0) con aceleracion NPU y GPU automatica y fallback a solo GPU; el repositorio esta etiquetado como llama.cpp y GGUF, por lo que cabe esperar compatibilidad con el ecosistema llama.cpp, aunque no se documentan otros servidores.
- Latencia y throughput: lectura de 1.429 a 1.584 t/s y escritura de 30,7 a 61,6 t/s segun la tarea; la primera peticion en frio de al menos 128 tokens paga una inicializacion de XRT y conversion de 144 pesos de aproximadamente 1,9 s.
- Existe una variante Q2-1.0 de 78,3 GB en PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF para equipos con menos memoria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0 (Q4-2.0) | ~180B MoE, 512 expertos | 261.888 tokens | qwen-community-1.0 | GGUF, contenedor paoai-engine |
| Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF (Q2-1.0) | ~180B MoE | no disponible | qwen-community-1.0 | GGUF, 78,3 GB |
| Qwen/Qwen3.8-Flash-Next (BF16) | ~180B MoE | no disponible | no disponible | pesos originales, 329,7 GiB con borrador |
| Qwen3.8-27B Q4-1.1 | 27B | no disponible | no disponible | GGUF, 952,0 pp / 41,6 tg en el mismo motor |

La comparativa con modelos de otras familias (Llama, DeepSeek, Mixtral) no esta disponible en la informacion proporcionada. Dentro del mismo autor, la Q4-2.0 mejora la Q4-1.0 en KLD (0,0904 frente a 0,3256) y perplejidad (2,134 frente a 2,402) manteniendo una huella similar (106,4 GB frente a 102,8 GB).

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; no se documenta comportamiento en castellano ni en otros idiomas.
- Es una cuantizacion de terceros no afiliada al equipo Qwen; la calidad y el soporte dependen del autor de la cuantizacion.
- La licencia qwen-community-1.0 impone condiciones que deben revisarse antes de cualquier uso comercial; el repositorio la etiqueta como "other".
- Las metricas de rendimiento y calidad proceden de pruebas del propio autor sobre un unico tipo de hardware (Strix Halo con 128 GB); no hay verificacion independiente.
- El despliegue documentado depende de un contenedor concreto (paoai-engine) y de una configuracion especifica de memoria unificada; no se documentan alternativas de servidor como vLLM o TGI.
- La cuantizacion Q4 introduce una divergencia no nula frente a BF16 (KLD 0,0904, perplejidad +2,54 %), relevante en tareas sensibles a la precision.
- No hay datos publicados de benchmarks estandar, por lo que no es posible comparar su rendimiento en tareas de razonamiento o codigo con modelos de referencia.
- El riesgo de alucinacion no esta cuantificado en la informacion disponible; como en cualquier modelo de lenguaje, conviene validar salidas en produccion.
- La primera peticion tras el arranque del servidor incurre en una penalizacion de inicializacion de aproximadamente 1,9 s.
- El repositorio tiene 594 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF-2.0
- Variante Q2-1.0: https://huggingface.co/PaoAI/Qwen3.8-Flash-Next-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Motor paoai-engine (MIT): https://github.com/guevae2/paoai-engine/tree/engine-fn2
- Imagen de contenedor: ghcr.io/guevae2/paoai-engine:2.0.0
