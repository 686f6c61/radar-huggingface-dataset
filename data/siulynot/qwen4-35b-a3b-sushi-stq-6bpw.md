# siulynot/Qwen4-35B-A3B-Sushi-STQ-6bpw

## Resumen

Qwen4-35B-A3B-Sushi-STQ-6bpw es una cuantizacion no oficial de Qwen/Qwen4-35B-A3B, un modelo MoE multimodal (image-text-to-text) desarrollado por el equipo Qwen. Esta version la publica el usuario siulynot y esta empaquetada especificamente para Sushi, el motor de inferencia para Apple Silicon. El modelo base tiene 36.267.895.443 parametros totales (segun los safetensors del repo) y la cuantizacion reduce el peso en disco a aproximadamente 69,9 GB de repositorio, de los cuales unos 38 GB corresponden a la tabla n-gram PLE que se lee desde SSD y no se mantiene en RAM.

El pack aplica STQ (Sushi Trellis Quant) a 6 bits por peso sobre los expertos enrutados (256 expertos por capa en 40 capas mas la cabeza MTP), mientras que el resto de componentes (lineales del tronco, embeddings y lm_head) se cuantizan a 8 bits afines con grupo 64 y re-redondeo GPTQ. La torre de vision y la cabeza MTP se mantienen en BF16. El objetivo es hacer viable la inferencia del modelo original en Macs con memoria unificada, donde el checkpoint BF16 servido con expertos en streaming decodificaba a unos 20 tok/s y esta version alcanza 111-125 tok/s en un M4 Max de 128 GB.

La relevancia actual es doble: por un lado demuestra que es posible servir un MoE multimodal de ~36B en hardware consumer de Apple con latencias utilizables; por otro, expone las limitaciones de un ecosistema de cuantizacion muy joven (Sushi 1.9.1-dev1, soporte `qwen4_moe` anadido apenas un dia antes de la publicacion del pack), lo que implica requisitos estrictos de version y riesgo de re-codificacion futura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (image-text-to-text), con expertos enrutados, lineales GDN, expertos compartidos y proyecciones PLE; incluye torre de vision y cabeza MTP |
| Parametros totales | 36.267.895.443 |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible (se han medido prompts de hasta ~165k tokens en uso real, pero no se declara la ventana maxima) |
| Tipos de cuantizacion | Expertos enrutados: STQ SPEC1 a 6 bpw (ventana 15, tabla `spec1-w15`, LDLQ sobre base rotada); lineales del tronco, embeddings y lm_head: 8-bit affine grupo 64 con GPTQ; tabla n-gram PLE, torre de vision y cabeza MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato de pack Sushi) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Qwen con 40 capas y 256 expertos enrutados por capa, ademas de expertos compartidos, lineales GDN (probablemente atención lineal de tipo gated delta), proyecciones PLE y una tabla n-gram PLE de 160M filas por 128 dimensiones. Incorpora torre de vision para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que actua como decodificacion especulativa nativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original.

Esta cuantizacion concreta no reentrena el modelo: aplica un esquema de compresion por bloques. Los expertos enrutados pasan a STQ SPEC1 con K = 6 bpw y ventana 15, usando LDLQ sobre una base rotada; el tronco (atencion, GDN, expertos compartidos y proyecciones PLE) se cuantiza a 8 bits afines con grupo 64 y re-redondeo GPTQ. La calibracion usa una mezcla integrada en Sushi de 65.536 tokens de prosa y codigo (hash `calib_sha256 7f2a5b14…`), con el encoder `sushi convert exl3` (sushi-encoder-1) sobre Sushi 1.9.1-dev1 en el commit `ec39752f`. La receta completa queda registrada en `config.json` bajo la clave `expert_quant`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline declarado: image-text-to-text, con etiqueta `conversational`).
- Procesamiento de imagenes junto con texto (torre de vision mantenida en BF16 y servida por Sushi).
- Razonamiento y matematicas: los prompts de evaluacion incluyen matematicas y razonamiento, y el autor reporta divergencia KL baja en codigo y matematicas frente al profesor BF16.
- Generacion de codigo: los prompts de codigo son los que menor KLD presentan (0,003-0,007), lo que indica fidelidad alta en esta tarea.
- Extraccion de JSON estructurado: incluido en el conjunto de prompts de evaluacion del autor.
- Tool calling / function calling: ejercitado en uso ligero, segun los caveats del autor.
- Contexto largo: se han realizado pruebas con prompts de hasta ~165k tokens (mayoritariamente cacheados) manteniendo 106-122 tok/s de decodificacion en M4 Max.
- Decodificacion especulativa mediante la cabeza MTP (MTP on en las mediciones).
- Capacidades multilingues: no disponible (los prompts de prueba incluyen prosa en espanol, pero no se declara cobertura de idiomas).

## Casos de uso

- Asistente de codigo en local sobre Mac: el pack mantiene la fidelidad mas alta en prompts de codigo (KLD 0,003-0,007 frente al BF16) y decodifica a 111-125 tok/s en M4 Max, lo que permite autocompletado, refactorizacion y explicacion de codigo sin salir del portatil.
- Extraccion de datos estructurados (JSON): el autor incluye extraccion de JSON entre los prompts de evaluacion; con contexto de hasta 64k tokens y prefill de ~1.500 tok/s en M4 Max, es viable procesar documentos largos y devolver esquemas JSON en una sola pasada.
- Procesamiento de documentos con imagenes: al conservar la torre de vision en BF16, el modelo puede recibir capturas, facturas escaneadas o diagramas junto con instrucciones de texto para tareas de extraccion y resumen.
- Razonamiento matematico asistido: los prompts de matematicas muestran divergencia baja respecto al profesor; util para tutoria o verificacion de calculos en entornos sin conexion.
- Agente local con contexto largo: en uso agentico real con ~165k tokens de contexto mayoritariamente cacheado, la decodificacion se mantiene en 106-122 tok/s en M4 Max, suficiente para bucles de multi-step reasoning con tool calling.
- Servicio de inferencia en estacion de trabajo Apple: con ~30 GiB residentes (pesos mas overhead) y la tabla n-gram en SSD, un Mac Studio M4 Max de 128 GB puede servir el modelo por HTTP (`sushi serve --port 8080`) para un equipo pequeno.
- Prototipado en Mac mini M4 Pro de 48 GB: el pack cabe y decodifica a 64-79 tok/s, adecuado para desarrollo y pruebas de integracion antes de desplegar en hardware mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta unicamente divergencia KL frente al checkpoint BF16 original y metricas de velocidad en Apple Silicon.

Calidad (KLD del pack contra el BF16 como profesor, 256 tokens greedy por prompt, estudiante en kv8):

| Conjunto de prompts | KLD media hasta primer EOS | Acuerdo top-1 | Posiciones |
|---|---|---|---|
| 16 prompts propios (contabilidad espanola, matematicas, codigo, extraccion JSON, razonamiento) | 0,0164 | 97,0% | 3.718 |
| Sushi `standard4` (2 de codigo, 2 de prosa) | 0,0328 | 95,0% | 1.024 |

Prefill (tok/s), servidor caliente, peticion unica, kv8, MTP on, temperatura 0:

| Contexto | Mac Studio M4 Max 128 GB | Mac mini M4 Pro 48 GB |
|---|---|---|
| ~4k tokens | 1.662-1.664 | 708-709 |
| ~16k tokens | 1.595-1.596 | 670-677 |
| ~32k tokens | 1.538-1.558 | 651-657 |
| ~64k tokens | 1.510-1.513 | 636-637 |

Decode (tok/s):

| Prueba | Mac Studio M4 Max 128 GB | Mac mini M4 Pro 48 GB |
|---|---|---|
| Prompt corto, 600 tokens generados | 111-125 | 65-67 |
| Tras prompt de 4k-64k, 128 tokens generados | 115-156 | 64-79 |

Referencia: el checkpoint BF16 original servido por el mismo build de Sushi con expertos en streaming decodificaba a ~20 tok/s en el Mac Studio.

## Requisitos de hardware

- Memoria: el pack carga completamente residente en unos 30 GiB (27 GB de pesos mas overhead de serving) con vision y cabeza MTP activas; la tabla n-gram PLE (38 GB) permanece en SSD.
- Disco: 65 GiB libres necesarios para el pack completo.
- Hardware medido: Mac Studio M4 Max con 128 GB y Mac mini M4 Pro con 48 GB. El pack cabe en ambos.
- GPU consumer: no aplica en el sentido habitual; esta disenado exclusivamente para Apple Silicon (Metal). No hay soporte declarado para CUDA ni ROCm en esta informacion.
- Software: Sushi compilado desde `main` en el commit `7dd82983` (2026-12-04) o posterior. Sushi 1.9.0 no reconoce `qwen4_moe` y la pre-release 1.9.1-dev1 es anterior al fix del encoder usado, por lo que es necesario compilar desde fuente hasta que se publique una release con soporte.
- Despliegue: `sushi serve --model /ruta/al/pack --serve --port 8080`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como alternativas compatibles con este formato.
- Latencia: un prompt de 64k tokens se lee en ~42 s en el Studio y ~101 s en el mini; la decodificacion varia segun la tasa de aceptacion de los drafts MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sushi-STQ-6bpw (este pack) | 36.267.895.443 | no disponible | 111-125 tok/s decode en M4 Max 128 GB; KLD 0,0164-0,0328 frente a BF16 | Apache 2.0 | Hugging Face (repo de comunidad) |
| Qwen/Qwen4-35B-A3B (BF16 original) | no disponible | no disponible | ~20 tok/s decode en M4 Max con expertos en streaming | Apache 2.0 | Hugging Face (oficial) |
| Otras cuantizaciones de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre cuantizaciones alternativas del mismo modelo base (GGUF, GPTQ, AWQ) ni sobre modelos comparables de otros autores con los que contrastar parametros, contexto y rendimiento.

## Limitaciones y advertencias

- Cuantizacion no oficial: no esta revisada ni respaldada por el equipo Qwen ni por el autor de Sushi; el propio autor lo declara explicitamente.
- Dependencia estricta de version: requiere Sushi compilado desde `main` en o posterior a `7dd82983`; versiones anteriores no cargan el modelo o usan un encoder incompatible.
- Fragilidad del formato: el soporte de `qwen4_moe` en Sushi se anadio el 2026-12-03, un dia antes del pack; si el formato cambia en versiones futuras, el pack puede necesitar re-codificacion.
- Perdida de fidelidad medible: KLD media de 0,0164-0,0328 y acuerdo top-1 de 95-97% frente al BF16. La prosa libre en espanol es lo que mas diverge (KLD 0,03-0,04), por lo que la generacion creativa en castellano es el punto mas debil.
- Validacion limitada: tool calling, contexto largo y vision solo se ejercitaron en uso ligero, segun los caveats del autor; no hay pruebas exhaustivas de estas capacidades.
- Muestras pequenas: las metricas de calidad provienen de 16 prompts propios y del conjunto `standard4`, no de un benchmark completo; no deben interpretarse como evaluacion general.
- Idiomas: no se declara cobertura linguistica; el comportamiento fuera de ingles y espanol no esta verificado.
- Hardware restringido: solo Apple Silicon con Metal; no hay soporte declarado para CUDA, ROCm ni CPU generica.
- Alucinacion y sesgos: no hay informacion especifica sobre sesgos o tasas de alucinacion de este pack ni del modelo base en la documentacion proporcionada.
- Uso comercial: la licencia Apache 2.0 del modelo original se mantiene, pero al ser una cuantizacion de comunidad conviene verificar la procedencia y los terminos del modelo base antes de un despliegue en produccion.

## Enlaces

- Repositorio Hugging Face del pack: https://huggingface.co/siulynot/Qwen4-35B-A3B-Sushi-STQ-6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia Sushi: https://github.com/beamivalice/sushi
- Perfil del autor de la cuantizacion: https://huggingface.co/siulynot
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
