# ngocchau-ai/Qwen4-35b-NC-z3

## Resumen

Qwen4-35b-NC-z3 es una build cuantizada y comprimida de Qwen4-35B-A3B (modelo MoE de la familia Qwen, desarrollado por Alibaba) publicada por el usuario ngocchau-ai. El trabajo no modifica la arquitectura del modelo base: aplica un proceso de "compresión asimétrica" propietario que reduce la tabla de consulta (tabla de embeddings `per_layer_token_embd`, con 20.500 millones de valores) de 40,96 GB a 6,40 GB, es decir, 6,4 veces menos, manteniendo el núcleo (core) en cuantización Q4.

El resultado son tres builds GGUF: la preferida (6.4x, 26,95 GB totales), una variante 6.1x (27,27 GB) con la misma core y una tabla ligeramente mayor, y la primera release 5.3x (17,43 GB), que reutiliza la cuantización UD-IQ1_S de Unsloth. El interés actual está en que permite ejecutar un MoE de 35.000 millones de parámetros intermedios en un equipo CPU con 32 GB de RAM y sin GPU, mediante un programa propio ("Tam", también llamado Kén Tằm) que lee las tablas de embeddings comprimidas y expone una API compatible con OpenAI.

Advertencia importante: el autor indica explícitamente que sus propios benchmarks están incompletos y que las cifras de velocidad son estimadas a partir de las 4 primeras capas, por lo que deben verificarse antes de usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen/Qwen4-35B-A3B; arquitectura MoE de la familia transformer (detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 35B segun la nomenclatura del modelo base (el repo declara 35B-A3B); alcance del recuento de parametros no verificado por Hugging Face |
| Parametros activos | A3B (aproximadamente 3.000 millones, segun la nomenclatura del modelo base) |
| Longitud de contexto | 32.768 tokens mediante el parametro `-c 32768` (con memoria de contexto almacenada en 8 bits); contexto nativo no disponible |
| Tipos de cuantizacion | Core en Q4 (`Qwen4-35B-A3B-NC-Q4-core.gguf`, 20,55 GB); build 5.3x usa UD-IQ1_S de Unsloth; tabla de embeddings comprimida en formato propietario `.z3` (6.4x, 6.1x, 5.3x) |
| Idiomas soportados | No disponibles (la model card esta en ingles y vietnamita, pero no declara idiomas soportados) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivos separados para llama.cpp oficial) y archivo unico `Qwen4-35B-A3B-6.4x.gguf` (26,95 GB) solo compatible con el programa Tam |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original en BF16 (que ocupa 111,04 GB por el lado del modelo de texto, más 40,96 GB de tabla de consulta). La innovacion de ngocchau-ai es un proceso de compresión asimétrica: mantiene el núcleo del modelo MoE en Q4 y comprime de forma separada la tabla `per_layer_token_embd` (20,5 mil millones de valores), que pasa a ocupar 6,40 GB. Esta tabla se lee en tiempo de inferencia mediante el lector open source "Tam" (Kén Tằm), escrito en el repositorio github.com/ngocchau-ai/tam.

No se describe en la informacion disponible un nuevo entrenamiento, ajuste fino ni etapa de RLHF/DPO: el autor indica que la build 6.4x se obtiene a partir de los pesos BF16 originales de Qwen. Tampoco se detalla composicion del dataset ni numero de tokens, porque el modelo base hereda esos datos. Una optimizacion practica mencionada es que el archivo unico evita la duplicacion de expertos en memoria (18 GB) que llama.cpp genera por defecto. La version 2 del programa (2026-12-28) corrige el crecimiento de memoria en conversaciones largas (hasta 2 GB) y la deja estable.

## Capacidades

- Generacion de texto conversacional multipartida con historial de conversacion largo (hasta 32.768 tokens con `-c 32768`).
- Capacidades de razonamiento y resolucion de problemas propias del modelo base Qwen4-35B-A3B, si bien no documentadas con benchmarks para esta build.
- Servicio compatible con la API de OpenAI en `/v1/chat/completions`, integrable con cualquier cliente que soporte ese esquema.
- Ejecucion 100 % local sin GPU, sin instalacion y sin conexion a internet durante la inferencia.
- Uso desde navegador con interfaz web integrada en el programa (por defecto `http://localhost:9931`).
- Compatibilidad con llama.cpp oficial (version b13683 probada) usando los archivos separados de core y tabla.
- Capacidades agenticas, multilingues y de vision/audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local sin GPU: el programa Tam permite chatear con un MoE de 35B en una CPU de 64 bits con AVX2 y 32 GB de RAM, sin instalar dependencias ni conectar a internet, lo que encaja en entornos con datos sensibles o conectividad restringida.
- Procesamiento de documentos largos: con `-c 32768` y memoria KV en 8 bits, se pueden analizar informes, contratos o manuales extensos sin salir de la maquina local.
- Prototipado de aplicaciones con cliente OpenAI: el endpoint `/v1/chat/completions` permite cambiar de un backend en la nube a esta build local sin reescribir el codigo cliente.
- Inferencia en equipos modestos con disco lento: el autor reporta ejecucion con solo 15 GB de RAM leyendo desde el disco a 6-7 tokens/s, un escenario habitual en portatiles o servidores pequenos.
- Entornos air-gapped o de auditoria: al no requerir internet ni GPU y distribuirse como un unico ejecutable y un unico archivo GGUF, simplifica el empaquetado y la replicacion en entornos cerrados.
- Validacion e investigacion sobre compresion de embeddings: la release incluye tres builds con distintas tablas (6.4x, 6.1x, 5.3x) y un archivo de comparacion adicional, adecuados para estudiar el compromiso entre tamano y calidad de la tabla `per_layer_token_embd`.
- Inferencia con llama.cpp oficial en servidores: los archivos separados (core Q4 de 20,55 GB + tabla de 6,40 GB) permiten integrarse en pipelines existentes basados en llama.cpp b13683.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte de que los benchmarks estan incompletos y pide a la comunidad que reporte resultados.

Los unicos datos de rendimiento son estimaciones del autor sobre una maquina cloud con 4 nucleos Xeon, una sola conversacion, extrapoladas de las 4 primeras capas:

| Metrica | Original BF16 | Build 6.4x | Ratio |
|---|---|---|---|
| Tamano del modelo de texto | 111,04 GB | 26,95 GB | 4,1x menor |
| Tamano de la tabla de consulta | 40,96 GB | 6,40 GB | 6,4x menor |
| Velocidad de escritura | 3,0 tokens/s (estimado) | 4,8 tokens/s (estimado) | 1,6x mas rapido |

Adicionalmente, el archivo experimental Qwen4-35b-BEN-12x-archive (9,28 GB) presenta un incremento de perplejidad del +40 % respecto al core Q4 con la tabla original, segun el autor.

## Requisitos de hardware

- RAM: el autor recomienda preferiblemente 32 GB; reporta funcionamiento con 15 GB leyendo desde disco a 6-7 tokens/s.
- CPU: procesador de 64 bits Intel o AMD con AVX2 (mayoria de los fabricados desde 2013).
- GPU: no requerida; el programa Tam funciona en CPU y el soporte GPU/ARM/macOS esta solicitado como contribucion abierta en el repositorio.
- Tamano en disco: 26,95 GB para el archivo unico 6.4x, 27,27 GB para 6.1x y 17,43 GB para 5.3x sin comprimir; el repositorio completo ocupa 78,1 GB.
- Flexibilidad de memoria: la version 2 del programa evita el crecimiento progresivo de RAM en conversaciones largas; con `-c 32768` almacena la memoria de contexto en 8 bits.
- Opciones de despliegue: programa Tam (Windows y Linux, 7 MB, interfaz web y API OpenAI) o llama.cpp oficial b13683 con los archivos core y tabla separados. Otros programas (Ollama, LM Studio, llama.cpp oficial) no pueden abrir el archivo unico.
- Latencia y throughput: entre 4,8 y 6-7 tokens/s estimados en CPU segun el escenario descrito; valores en GPU no disponibles.
- Estado de pruebas: el ejecutable de Windows se ha probado bajo Wine en Linux, no en un equipo Windows nativo, y Windows puede avisar de que no esta firmado.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| Qwen4-35b-NC-z3 (6.4x) | 35B totales, A3B activos | GGUF / tabla `.z3`; 26,95 GB | 32.768 tokens con `-c 32768` | Solo velocidad estimada (4,8 tok/s en 4 nucleos Xeon); benchmarks de calidad no disponibles | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales, A3B activos | BF16; 111,04 GB + 40,96 GB de tabla | No disponible | No disponibles; referencia del autor: 3,0 tok/s estimados | Apache 2.0 |
| Qwen4-35b-BEN-12x-archive | 35B totales, A3B activos | GGUF; 9,28 GB | No disponible | Perplejidad +40 % respecto al core Q4 con tabla original (autor) | Apache 2.0 |
| Build 5.3x de este repo (UD-IQ1_S de Unsloth) | 35B totales, A3B activos | GGUF; 17,43 GB | No disponible | No disponible | Apache 2.0 |

No hay en la informacion disponible datos de modelos comparables fuera de la familia Qwen4-35B-A3B ni resultados de benchmarks que permitan comparaciones cuantitativas de calidad.

## Limitaciones y advertencias

- Los benchmarks de calidad estan incompletos segun el propio autor; las cifras de velocidad son estimaciones extrapoladas de 4 capas, no medidas de extremo a extremo.
- El archivo unico `Qwen4-35B-A3B-6.4x.gguf` solo lo abre el programa Tam: no es compatible con Ollama, LM Studio ni llama.cpp oficial.
- El ejecutable de Windows no esta firmado y no se ha probado en Windows nativo (solo bajo Wine en Linux).
- Soporte de GPU, macOS y ARM no implementado; el autor solicita ayuda para añadirlo.
- Licencia Apache 2.0 heredada del modelo base: conviene revisar los terminos de uso de Qwen4-35B-A3B y de la compresion propietaria de las tablas `.z3` antes de uso comercial.
- Idiomas soportados no documentados; no hay datos sobre sesgos, riesgo de alucinacion ni calidad multilingue de esta build.
- Riesgo de perdida de calidad por cuantizacion: la variante experimental 12x pierde un 12 % de calidad (perplejidad +40 %); la build 6.4x pierde menos que la 6.1x y la 5.3x, pero las cifras exactas no estan publicadas.
- La cuantizacion IQ1_S de la build 5.3x, procedente de Unsloth, no ha sido revalidada con la tabla comprimida mas alla de la falta de benchmarks.
- El repositorio pesa 78,1 GB por incluir las tres builds; descargar solo la deseada, como indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del lector Tam (Kén Tằm): https://github.com/ngocchau-ai/tam
- Variante experimental archive: https://huggingface.co/ngocchau-ai/Qwen4-35b-BEN-12x-archive
- Core GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Versiones oficiales de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Discusiones y reportes de la comunidad: https://huggingface.co/ngocchau-ai/Qwen4-35b-NC-z3/discussions
