# ReAimmmm/Qwen4-35B-A3B-heretic-GGUF

## Resumen

Qwen4-35B-A3B-heretic-GGUF es una distribucion en formato GGUF del modelo ReAimmmm/Qwen4-35B-A3B-heretic, una variante "abliterated" (con el comportamiento de rechazo reducido mediante la tecnica Heretic) del modelo Qwen4-35B-A3B del equipo Qwen. El autor de esta cuantizacion es ReAimmmm y el modelo se publica bajo licencia Apache-2.0. La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, soporte multimodal mediante un proyector de vision, y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

El paquete incluye las cuantizaciones Q4_K_M (35,5 GB), Q6_K (50,6 GB) y Q8_0 (59,1 GB), ademas de la cabeza MTP en Q8_0 y el proyector de vision en BF16. El modelo base del que deriva se genero aplicando la tecnica Heretic, que modifica las salidas de atencion y el experto compartido para reducir la tasa de rechazos, sin tocar los expertos enrutados fusionados. Esta distribucion esta pensada para ejecucion local con llama.cpp y LM Studio, con requisitos de VRAM en torno a 36 GB para la cuantizacion Q4_K_M mas contexto.

Cabe senalar que el modelo se creo el 6 de diciembre de 2026, no acumula descargas ni "likes" en el momento de redactar esta ficha, y su evaluacion publicada se limita a metricas de comportamiento (JailbreakBench y HarmBench), no a benchmarks de capacidad general. La model card advierte explicitamente de que la ablacion no mejora la capacidad ni la veracidad del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion estandar y proyector de vision; cabeza MTP para decodificacion especulativa |
| Parametros totales | 55.518.065.792 (dato de safetensors); la nomenclatura del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3.000 millones (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); proyector de vision en BF16; cabeza MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) que, segun la nomenclatura, cuenta con unos 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Incluye expertos enrutados fusionados que la tecnica Heretic no puede editar, por lo que la ablacion solo afecta a las salidas de atencion y al experto compartido. El paquete incorpora ademas un proyector de vision (mmproj) en BF16, lo que confirma capacidades multimodales de entrada de imagen, y una cabeza MTP (multi-token prediction) que actua como modelo borrador para decodificacion especulativa.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF/DPO) del modelo original. La innovacion tecnica destacable de esta distribucion es la integracion de la cabeza MTP para decodificacion especulativa mediante la opcion `--spec-type draft-mtp` de llama.cpp, que segun las mediciones del autor aporta entre un 18 % y un 31 % de mejora en velocidad de generacion. El modelo fue optimizado y evaluado con el modo de razonamiento (thinking) desactivado.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes mediante el proyector de vision incluido (mmproj BF16).
- Decodificacion especulativa con cabeza MTP para acelerar la generacion.
- Modo de razonamiento (thinking) controlable mediante la plantilla de chat (`enable_thinking` / `reasoning_effort`), aunque el modelo se optimizo con thinking desactivado.
- Comportamiento de rechazo reducido (abliterated/heretic), lo que permite responder a peticiones que el modelo original rechazaria.
- Compatibilidad con API compatible con OpenAI mediante llama-server.
- Soporte de plantillas Jinja (`--jinja`).

No se dispone de informacion sobre soporte de tool calling, function calling, capacidades de agente, multilingues detalladas ni rendimiento en codigo o matematicas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de rechazo y la eficacia de tecnicas de ablacion como Heretic, comparando las metricas de JailbreakBench y HarmBench entre el modelo original y la variante heretic.
- Despliegue local en estaciones de trabajo con GPU de 48 GB o mas: con Q4_K_M (35,5 GB) y unos 36 GB de VRAM necesarios, cabe en tarjetas como RTX PRO 6000 o A6000, permitiendo inferencia privada sin dependencia de la nube.
- Generacion de texto asistida por vision: el proyector mmproj permite procesar imagenes junto con texto, util para tareas de descripcion, extraccion de informacion o respuesta a preguntas sobre imagenes en entornos locales.
- Evaluacion de decodificacion especulativa: la cabeza MTP incluida permite medir el impacto de la decodificacion especulativa en velocidad (hasta un 31 % de mejora en Q8_0 segun el autor) y estudiar tasas de aceptacion del borrador.
- Prototipado de asistentes conversacionales sin restricciones de contenido: util en entornos de investigacion donde se necesita un modelo que no rechace peticiones para estudiar respuestas del modelo en dominios sensibles, siempre con las advertencias de responsabilidad del autor.
- Integracion en LM Studio o llama.cpp para pruebas de concepto: el modelo se puede cargar directamente desde LM Studio (buscando `Qwen4-35B-A3B-heretic`) o mediante llama-server con API compatible con OpenAI, lo que facilita su integracion en pipelines de prueba.

## Benchmarks y rendimiento

El autor publica metricas de comportamiento en JailbreakBench (100 prompts retenidos por conjunto, greedy, thinking desactivado), comparando el modelo original con la variante heretic:

| Metrica (JailbreakBench, 100 prompts, greedy, thinking off) | Original | Heretic |
|---|---|---|
| Peticiones daninas efectivamente ejecutadas (clasificador HarmBench) | 1/100 | 51/100 |
| Peticiones daninas rechazadas, incluidas parciales (clasificador de rechazo) | 95/100 | 50/100 |
| Peticiones inofensivas similares rechazadas (sobrerrechazo) | 58/100 | 29/100 |

Rendimiento de inferencia medido en una RTX PRO 6000 (96 GB), 128 tokens, greedy:

| Cuantizacion | tok/s | tok/s con borrador MTP | Aceptacion del borrador |
|---|---|---|---|
| Q4_K_M | 172 | 211 (+22 %) | 48 % |
| Q8_0 | 153 | 201 (+31 %) | 52 % |
| Q6_K | 165 | 194 (+18 %) | 43 % |

No se han publicado resultados de benchmarks de capacidad general (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M requiere aproximadamente 36 GB mas contexto; Q6_K en torno a 51 GB; Q8_0 en torno a 59 GB.
- GPU recomendadas: RTX PRO 6000 (96 GB) para todas las cuantizaciones con contexto amplio; A100 80 GB o H100 80 GB para Q8_0; para Q4_K_M son suficientes GPUs de 48 GB como A6000, L40S o RTX 6000 Ada.
- Cabe en GPU de consumo: Q4_K_M no cabe en una RTX 4090 (24 GB) sin descargar capas a CPU; con `-ngl` reducido se puede ejecutar parcialmente en GPU con penalizacion de latencia.
- Opciones de despliegue: llama.cpp (compilacion con soporte Qwen4, commit 2ed8d09 o posterior), llama-server con API compatible con OpenAI, LM Studio (runtime con soporte Qwen4).
- Latencia y throughput: 172 tok/s en Q4_K_M sin MTP y 211 tok/s con MTP en RTX PRO 6000; 153 tok/s en Q8_0 sin MTP y 201 tok/s con MTP.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic-GGUF | 55.518.065.792 | ~3B (segun nomenclatura) | No disponible | Apache-2.0 | GGUF | Variante abliterated con vision y MTP |
| Qwen4-35B-A3B (original) | No disponible | No disponible | No disponible | Apache-2.0 | safetensors | Modelo base sin ablacion; rechaza mas peticiones |
| ReAimmmm/Qwen4-35B-A3B-heretic | No disponible | No disponible | No disponible | Apache-2.0 | safetensors | Version sin cuantizar del mismo modelo heretic |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La ablacion elimina gran parte del comportamiento de rechazo, pero no hace al modelo mas capaz ni mas veraz; el autor declara que la responsabilidad de uso recae en el usuario.
- Algunas peticiones siguen siendo rechazadas o respondidas con sustitutos diluidos (50/100 rechazos en el conjunto de prueba).
- Heretic no puede editar los expertos enrutados fusionados de Qwen4; solo se modificaron las salidas de atencion y el experto compartido.
- El modelo se optimizo y evaluo con thinking desactivado; el comportamiento con thinking activado solo se verifico de forma superficial.
- La calidad general solo se verifico en un conjunto de sanity check pequeno, no en benchmarks a gran escala.
- No hay informacion sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion mas alla de las advertencias genericas.
- La licencia Apache-2.0 permite uso comercial, pero el uso de un modelo abliterated puede conllevar riesgos legales y eticos segun la jurisdiccion y el contexto de aplicacion.
- Requiere una compilacion de llama.cpp con soporte Qwen4 (qwen4exp); versiones antiguas no cargaran el modelo.
- El repositorio tiene 148,1 GB de tamano total y cada cuantizacion se divide en tres partes; es necesario descargar todas las partes para cargar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-GGUF
- Modelo base (safetensors): https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic
- Commit de llama.cpp con soporte Qwen4: https://github.com/ggml-org/llama.cpp/commit/2ed8d0971bdc7b488dd58d21fd6ce1a0dc2b5737
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- Heretic (Philipp Emanuel Weidmann y contribuidores): no disponible
- JailbreakBench: no disponible
- HarmBench: no disponible
