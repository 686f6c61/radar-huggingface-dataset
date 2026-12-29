# Trecto/Qwen4-35B-A3B-BCQ-M

## Resumen

Qwen4-35B-A3B-BCQ-M es una cuantizacion de precision media (BCQ-M) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario Trecto. No es un GGUF al uso: emplea el formato propietario BCQ-M, pensado para ejecutarse en la GPU de 16 GB AMD BC-250 mediante el runtime PreonStar (`p36`) con backend Vulkan.

El objetivo es reducir el peso del modelo hasta 12,43 GiB residentes en GPU manteniendo una fidelidad alta frente al modelo BF16: KL assisstant de 0,0539 y top-1 del 93,55% en la evaluacion interna eval6 sobre 47.398 tokens, con una ligera mejora respecto a la version BCQ v3.0 (KL 0,0655). El modelo conserva la arquitectura MoE del original (unos 20,48 mil millones de parametros en pesos) y una ventana de contexto efectiva cifrada por el autor en torno a 131K-214K segun la configuracion de cache.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer derivada de Qwen/Qwen4-35B-A3B (incluye atencion, GDN y hyper-connection segun el manifiesto) |
| Parametros totales | 20.480.458.752 (metadatos del Hub) |
| Parametros activos | no disponible (el nombre del modelo indica A3B) |
| Longitud de contexto | ~160K con SealKV K4V2; ~214K con K2V2; ~131K con Q4/Q4 (MTP desactivado) en BC-250 de 16 GB |
| Tipos de cuantizacion | BCQ-M nativo (expertos a 2,836 bpy); tronco q8r/q6r; head con 72.700 filas q8r y 175.620 filas nf4b; PLE en q4 o Q8_0; proyector de vision q6r o q8r |
| Idiomas soportados | en, zh, pt, es, ja, ko, ru, ar, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | BCQ-M (safetensors por experto + binarios propios; no GGUF), con opcion GGUF para el mmproj de vision y Q8_0 para el PLE |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura MoE del Qwen4-35B-A3B base. La cuantizacion BCQ-M distribuye los expertos por capa en `experts/experts_00..39.safetensors` usando codigos XCOAL, escalas de grupo en u8 y superescalas de fila en f16; el tronco (atencion, GDN, hyper-connection y router) se codifica en q8r/q6r, y el `lm_head` se almacena con particionado en caliente/frio (72.700 filas q8r y 175.620 nf4b). El PLE se mantiene como tabla n-gram mapeada en memoria del host (10,13 GiB en q4, 20,27 GiB en Q8_0), identica a la de la release v3.0.

El proceso de construccion reutiliza el pipeline y la calibracion de BCQ v3.0 (corpus cal4a, pesos de enrutado `--lam 0.60 --alpha 0.70`, escalera `pv2,pv25,pv3,nf4b`, escalas de experto u8 y GPTQ con `--bs 2`) elevando el presupuesto de expertos a `--bpw 2.836164`, el mayor que mantiene el paquete por debajo de 12,5 GiB. Se probo y descarto anadir 36 filas de un segundo conjunto de calibracion (KL 0,0537 frente a 0,0531). No se informa de datos sobre fases de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagenes dentro del pipeline `image-text-to-text` (requiere el proyector de vision BCQ opcional o un mmproj GGUF).
- Razonamiento de codigo y escenarios agenticos con uso de herramientas (dominios `tools` y `agentic_code` presentes en eval6).
- Matematicas: existe una carga especifica del dominio `math` en la evaluacion.
- Soporte multilingue en ingles, chino, portugues, espanol, japones, coreano, ruso y arabe.
- MTP (Multi-Token Prediction) opcional como cabeza draft para decodificacion especulativa, con parametros `--mtp-draft` y `--mtp-margin`.
- Perfil de fidelidad frente al BF16 documentado por dominio (KL, top-1 y top-5).

## Casos de uso

- Despliegue local en estaciones con GPU AMD BC-250 de 16 GB: el paquete cabe con 12,43 GiB residentes y ofrece 100,1 t/s en decodificacion (MTP off, mediana a 2K), lo que lo hace adecuado para entornos de desarrollo con ese hardware.
- Asistentes conversacionales multilingues: al cubrir ocho idiomas y mantener 131K de contexto como minimo en la configuracion Q4/Q4, permite mantener hilos largos sin recortes agresivos.
- Razonamiento agentico y automatizacion con herramientas: los datos de eval6 del dominio `agentic_code` (KL 0,0474, top-1 93,01%) indican que el modelo puede integrarse en flujos de agente que encadenan llamadas a funciones.
- Analisis de documentos con imagenes: gracias al proyector de vision q6r (338 MiB) o q8r (444 MiB) se pueden procesar capturas, diagramas o paginas escaneadas junto con texto.
- Generacion y revision de codigo asistida: usando el MTP para acelerar la decodificacion en p36 y ventanas de hasta 214K con K2V2 para repositorios grandes.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo publica manifiesto, tablas de fidelidad por dominio y `bcq-quant` como herramienta reproducible para reproducir el preset `bcq-m`.

## Benchmarks y rendimiento

Resultados publicados por el autor en `p36` con maestro BF16 y top-4096 sobre eval6 (tokens de turno de asistente):

| Dominio | Tokens | PPL BF16 | PPL BCQ-M | KL | Top-1 | Top-5 | KL BCQ-S |
|---|---:|---:|---:|---:|---:|---:|---:|
| tools | 5.389 | 1,432 | 1,453 | 0,0252 | 97,12 % | 99,98 % | 0,0291 |
| agentic_code | 10.013 | 2,382 | 2,431 | 0,0474 | 93,01 % | 99,68 % | 0,0525 |
| math | 14.916 | 1,846 | 1,837 | 0,0607 | 95,20 % | 99,85 % | 0,0663 |
| chat | 17.080 | 3,048 | 3,054 | 0,0608 | 91,29 % | 99,78 % | 0,0773 |
| Todos los tokens de asistente | 47.398 | 2,268 | 2,279 | 0,0539 | 93,55 % | 99,80 % | 0,0631 |

Metricas de velocidad indicadas en la model card: 100,1 t/s en decodificacion (MTP off, mediana a 2K) sobre BC-250. No se han publicado resultados contra benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: 12,43 GiB residentes en GPU para el paquete BCQ-M. Opcionalmente se anade la tabla PLE mapeada en host (10,13 GiB en q4 o 20,27 GiB en Q8_0), el proyector de vision (338 o 444 MiB) y la cabeza MTP (259,6 MiB).
- GPU objetivo: AMD BC-250 de 16 GB con backend Vulkan. No se documentan pruebas en NVIDIA.
- Encaje en GPU de consumo: la model card solo garantiza el BC-250; el estado en RTX 3090/4090 u otras consumer no esta disponible.
- Backend de ejecucion: PreonStar (`p36`) commit `4882b3d` o posterior para head bucketizado y `9c7d94e` o posterior para PLE Q8_0. No es compatible con llama.cpp, Ollama, vLLM ni TGI, al no usar GGUF.
- Configuracion de servidor recomendada en la model card: `./p36-server --vulkan -m <DIR> -c 65536 --mtp-draft 5 --mtp-margin 1.0`.
- Rendimiento y latencia: 100,1 t/s en decodificacion en BC-250; no se publican metricas de prompt processing ni latencias p95/p99.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato / ejecucion |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-BCQ-M (este) | 20,48 mil millones (pesos) | ~131K-214K segun cache | KL 0,0539; top-1 93,55 % en eval6 | apache-2.0 | BCQ-M via PreonStar (Vulkan) |
| Qwen4-35B-A3B-BCQ (v3.0) | 20,48 mil millones (pesos) | no disponible | KL 0,0655 en eval6 | apache-2.0 | BCQ via PreonStar |
| Qwen/Qwen4-35B-A3B (BF16 base) | no disponible (nombre indica 35B-A3B) | no disponible | maestro de referencia en eval6 | apache-2.0 | safetensors BF16 |

No se dispone de comparaciones con otras cuantizaciones GGUF del mismo modelo base en la informacion proporcionada.

## Limitaciones y advertencias

- Formato propietario: BCQ-M solo se ejecuta en PreonStar (`p36`), lo que bloquea el uso con herramientas estandar como llama.cpp, Ollama, vLLM o TGI.
- Compatibilidad de runtime fragil: requiere commits minimos concretos del runtime (`4882b3d` y `9c7d94e`) y el layout de ficheros debe respetarse tal cual (trunk/head/mtp en raiz).
- La tabla PLE Q8_0 pesa 20,27 GiB en memoria del host; con q4 baja a 10,13 GiB pero cuesta +0,0008 de KL asistente segun datos de v3.0.
- Calidad no medida: no se ha evaluado en este build la comprobacion multilingue de 7 idiomas (los bytes del head son identicos a v3.0) ni la calidad en idiomas distintos del ingles de los nuevos expertos.
- Riesgo de alucinacion: no se documentan estudios especificos; las metricas son de fidelidad frente al BF16, que a su vez puede alucinar.
- Sesgos: no se publican evaluaciones de sesgo ni de seguridad.
- Hardware objetivo acotado: los numeros de rendimiento solo cubren BC-250 con Vulkan; el comportamiento en otras GPU no esta disponible.
- Licencia apache-2.0 sin clausulas adicionales explicitas, pero se recomienda verificar las condiciones de la licencia del modelo base Qwen4-35B-A3B antes de uso comercial.
- Vision opcional: si no se descarga el proyector `vision/`, las capacidades de imagen no estan disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version BCQ v3.0: https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ
- Runtime PreonStar (`p36`): https://github.com/Trecto34/PreonStar
- Herramienta de cuantizacion bcq-quant: https://github.com/Trecto34/bcq-quant
