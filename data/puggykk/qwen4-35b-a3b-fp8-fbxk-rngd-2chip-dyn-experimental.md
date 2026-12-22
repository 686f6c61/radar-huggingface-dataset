# puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental

## Resumen

`puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental` es un paquete de despliegue experimental que sirve el modelo `Qwen/Qwen4-35B-A3B-FP8` (un transformer MoE de 35.000 millones de parametros totales y 3.000 millones activos, cuantizado en FP8) sobre dos chips NPU FuriosaAI RNGD en un mismo host, mediante `fbxk`, un servidor HTTP compatible con la API de OpenAI con streaming. El paquete no contiene pesos nuevos ni un fine-tune: es una distribucion empaquetada del checkpoint oficial de Qwen junto con el motor de inferencia y una cache de compilacion para el SDK de FuriosaAI.

Su interes tecnico reside en la gestion dinamica de la cache KV: un unico motor mantiene un pool compartido de 131.072 tokens y admite hasta 4 peticiones concurrentes, cada una de hasta 98.304 tokens (prompt + max_tokens), reservando rangos contiguos al admitir cada peticion. Esto sustituye el esquema de los dos paquetes certificados del mismo autor (4 slots a 32K y 1 slot a 98K), que requieren dos motores separados y suman 110,91 GB frente a los 45,3 GB de este.

El paquete esta marcado explicitamente como **experimental y no certificado**: no hay validacion de precision por clases de longitud de contexto, ni de muestreo, ni benchmark formal de rendimiento. Para produccion, el autor remite a los paquetes certificados de 32K y 98K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Qwen4-35B-A3B); motor de inferencia fbxk sobre NPU FuriosaAI RNGD |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | Pool KV compartido de 131.072 tokens; limite fisico por peticion de 98.304 tokens (prompt + max_tokens), no certificado |
| Tipos de cuantizacion | FP8 (checkpoint base `Qwen4-35B-A3B-FP8`); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 para el codigo fbxk y del motor; la cache de programas compilados y cuatro ficheros de kernel derivados del SDK son salida de FuriosaAI SDK, no Apache-2.0; el SDK es propietario |
| Formato de pesos | Paquete `.fbxk` (45.317.928.717 bytes, 842 ficheros mas `manifest.json`) que referencia y verifica 20 ficheros originales (22,8 GB) del checkpoint `Qwen/Qwen4-35B-A3B-FP8` en la revision `4d35041fcd017a5608bd83bb65388757919d029c` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B en su variante FP8: un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token, lo que reduce el coste de computo por token respecto a un modelo denso del mismo tamano. No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron RLHF o DPO; esos datos corresponden a la model card del checkpoint base de Qwen, no incluida aqui.

La innovacion destacable de este paquete no esta en el modelo sino en el motor de inferencia. fbxk ejecuta un unico engine en modo tensor parallel sobre dos chips RNGD y usa un pool KV de 131.072 tokens con asignacion dinamica: cada peticion reserva al admitirse un rango contiguo de `prompt + max_tokens` y lo libera al terminar o cancelarse; si no hay rango contiguo libre, la peticion espera. Todos los prompts pasan por un unico flujo de staging de 98K con prefill troceado (chunked prefill) antes de migrarse al pool, de modo que mientras un prompt se esta prefilando no puede iniciarse el prefill de otro, aunque el decode de las filas ya admitidas continua. La version 0.2 anade el borrado de buffers de staging en dispositivo en lugar de desde el host: en una prueba A/B preregistrada (48 pares de peticiones por job, prompt de 1.024 tokens, 16 tokens de salida, una peticion a la vez) el tiempo hasta el token 16 se redujo en 321 ms y 381 ms de media segun el job, con logits identicos byte a byte en el primer token generado y 8 pasos de decode con teacher forcing. El warm-up pasa de 57 a 60 programas y la cache de compilacion enviada contiene 600 ficheros.

## Capacidades

- Generacion de texto autoregresiva en modo chat/completions con API estilo OpenAI y streaming.
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades especificas en la documentacion disponible).
- Servicio concurrente: hasta 4 peticiones simultaneas sobre un unico motor, con reparto dinamico del pool KV.
- Peticiones de contexto largo: hasta 98.304 tokens por peticion (prompt + max_tokens), limite fisico del pool.
- Soporte de tool calling / function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados en la model card).
- Modo thinking, vision o audio: no disponible en la documentacion proporcionada.
- Verificacion de integridad del paquete: `fbxk verify` comprueba el sha256 de cada miembro contra `manifest.json`.

## Casos de uso

- Servicio de chat concurrente de baja latencia: con 4 filas y un pool de 131.072 tokens, el motor atiende varias conversaciones cortas a la vez sin cambiar de modo ni de proceso, lo que simplifica el despliegue frente a mantener dos motores separados para 32K y 98K.
- Procesamiento de documentos largos en una sola pasada: una peticion de hasta 98.304 tokens permite resumir, extraer datos o responder preguntas sobre contratos, informes o expedientes completos sin trocear el contexto, dejando 32.768 tokens libres para las otras tres filas.
- Evaluacion e investigacion de inferencia en NPU: al ser un paquete experimental con A/B tests preregistrados y logits comparables, sirve como banco de pruebas para medir el efecto de cambios en el motor (borrado de staging, chunked prefill, asignacion KV) sobre un MoE de 35B en hardware RNGD.
- Prototipado de asistentes de codigo en entornos con NPU: el modelo base Qwen4-35B-A3B es adecuado para generacion y explicacion de codigo; el limite de 4 peticiones concurrentes lo hace apto para equipos pequenos o entornos internos mas que para trafico publico.
- Backend de pipelines de extraccion por lotes: la API compatible con OpenAI permite integrarlo con clientes existentes y encadenar peticiones secuenciales de hasta 98K tokens para clasificacion, normalizacion o resumen de lotes documentales.
- Banco de validacion de cuantizacion FP8 en produccion: al ejecutar el checkpoint FP8 oficial con verificacion de sha256 de los 20 ficheros originales, permite comparar la salida del motor NPU con la de GPUs sobre el mismo checkpoint.
- Pruebas de capacidad de contexto antes de migrar a un paquete certificado: util para estimar la distribucion de longitudes de prompt reales y decidir entre el paquete de 32K (4 slots) y el de 98K (1 slot).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este paquete no tiene certificacion de precision por clases de longitud de contexto, ni validacion de muestreo, ni benchmark formal de rendimiento, y que las certificaciones de los paquetes de 32K y 98K no le aplican. El unico dato de rendimiento publicado es el del A/B test de la version 0.2: reduccion media de 321 ms y 381 ms (segun el job) en el tiempo hasta el token 16 con prompt de 1.024 tokens y 16 tokens de salida, con logits identicos byte a byte.

## Requisitos de hardware

- Dos chips FuriosaAI RNGD en el mismo host, en tensor parallel; un solo chip no esta soportado.
- SDK de FuriosaAI y paquetes Python en las versiones exactas del manifiesto: `furiosa-torch 2026.6.0b0`, `furiosa-kernels 2026.6.0b0`, `furiosa-tcl 2026.6.0b0`, `torch 2.14.1+cpu`, `transformers 5.26.0`. Cualquier desajuste de version es un error de instalacion, ya que la cache de compilacion pertenece a ese SDK.
- El SDK no se incluye en el paquete y esta bajo licencia propietaria de FuriosaAI.
- Descarga: 45,3 GB del fichero `.fbxk` mas 22,8 GB de ficheros originales del checkpoint (20 ficheros) que el servidor descarga y verifica.
- Disco: unos 45 GB del paquete extraido mas 22,8 GB de ficheros originales, con margen; anadir espacio para el `.fbxk` si se conserva en el mismo disco.
- VRAM: no aplica en el sentido habitual; el modelo se ejecuta en memoria de los dos NPU RNGD. No se documenta el reparto de memoria del pool KV entre chips.
- GPU consumer: no soportado; el paquete depende del SDK y de los kernels de FuriosaAI.
- Opciones de despliegue: unicamente el servidor `fbxk` incluido en el paquete (API estilo OpenAI con streaming); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles salvo el dato del A/B test citado; no se publica throughput agregado ni latencia por token.
- Entorno probado: un servidor, construido y probado el 2026-12-22 UTC (comprobaciones del motor tambien el 2026-12-21); versiones de driver, firmware y sistema operativo no registradas en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este paquete (Qwen4-35B-A3B-FP8 en fbxk, 2x RNGD) | 35B totales / 3B activos | Pool 131.072 tokens; 98.304 por peticion | Sin benchmark formal; experimental, no certificado | Apache-2.0 en codigo; SDK y kernels derivados con licencia FuriosaAI | Hugging Face, 0 descargas, 0 likes |
| Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k | 35B totales / 3B activos | 32K, 4 slots | Certificado por el autor | Apache-2.0 en codigo; SDK propietario | Hugging Face, 54.812.512.338 bytes |
| Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot | 35B totales / 3B activos | 98K, 1 slot | Certificado por el autor | Apache-2.0 en codigo; SDK propietario | Hugging Face, 56.097.438.898 bytes |
| Qwen/Qwen4-35B-A3B-FP8 (checkpoint base) | 35B totales / 3B activos | no disponible en la documentacion | Benchmark del modelo base no disponible aqui | no disponible en la documentacion proporcionada | Hugging Face, revision `4d35041fcd017a5608bd83bb65388757919d029c` |

La diferencia practica frente a los dos paquetes certificados es de un solo motor y 45,3 GB frente a 110,91 GB combinados, a cambio de perder la certificacion y de un limite de concurrencia de 4 filas compartiendo pool.

## Limitaciones y advertencias

- Paquete experimental y no certificado: no hay validacion de precision por clases de contexto, ni de muestreo, ni benchmark de rendimiento; no debe usarse en produccion sin asumir ese riesgo.
- El limite de 98.304 tokens por peticion es una cota fisica del pool KV, no una longitud certificada; el comportamiento de calidad en contextos largos no esta verificado.
- Solo funciona con dos chips RNGD en el mismo host y con las versiones exactas del SDK de FuriosaAI; un desajuste de version invalida la cache de compilacion.
- Licencia mixta: Apache-2.0 cubre solo el codigo fbxk y del motor; la cache de programas compilados y cuatro ficheros de kernel derivados del SDK son salida del SDK de FuriosaAI y no estan bajo Apache-2.0. El SDK es propietario. Revisar antes de cualquier uso comercial o redistribucion.
- Mientras un prompt se prefilando, otra peticion no puede iniciar su prefill y espera en cola; el decode de las filas admitidas continua. Esto puede producir latencias de cola altas en cargas con prompts largos concurrentes.
- Una peticion de 98.304 tokens deja solo 32.768 tokens para las otras tres filas; con peticiones largas simultaneas el pool se fragmenta y las peticiones esperan a que exista un rango contiguo libre.
- Idiomas soportados no declarados en la model card; no se puede asumir cobertura multilingue concreta.
- No se documentan sesgos, tasas de alucinacion ni datos de entrenamiento en la informacion disponible; deben evaluarse contra el checkpoint base de Qwen.
- Versiones de driver, firmware y sistema operativo no registradas, lo que dificulta reproducir el entorno probado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- No hay soporte documentado para tool calling, agentes ni modo thinking en esta documentacion; no asumir esas capacidades sin verificar contra la model card del modelo base.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-dyn-experimental
- Paquete certificado 4 slots, 32K: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-32k
- Paquete certificado 1 slot, 98K: https://huggingface.co/puggykk/Qwen4-35B-A3B-FP8-fbxk-RNGD-2chip-98k-1slot
- Codigo fuente (espejo de solo lectura): https://github.com/alexxony/fbxk-qwen4-rngd
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revision `4d35041fcd017a5608bd83bb65388757919d029c`)
