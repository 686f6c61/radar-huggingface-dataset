# nxtlvltech/Qwen4-35B-A3B-B-Line-int4

## Resumen

Qwen4-35B-A3B-B-Line-int4 es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario nxtlvltech bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de imagen-texto (pipeline image-text-to-text), lo que lo situa como un modelo multimodal con capacidad de vision integrada.

La particularidad de esta publicacion no es el modelo en si, sino el formato y el ecosistema de despliegue: los pesos estan empaquetados en un formato propietario del motor Xenithium (y su fork B-Line), calibrado especificamente para tarjetas Intel Arc Pro B70 y B65 (arquitectura Battlemage). No carga en transformers, vLLM, SGLang ni llama.cpp, lo que restringe enormemente su uso fuera del stack de Intel Arc.

Es relevante ahora porque demuestra la viabilidad de servir un MoE de 35B en 4 bits sobre hardware consumer/prosumer de Intel con decodificacion especulativa (DFlash2 de RadixArk), alcanzando 439-443 tok/s por usuario en dos tarjetas y soportando contextos de hasta 1M de tokens. La revision del 8 de diciembre de 2026 re-cuantizo los expertos enrutados con AutoRound (200 iteraciones) en lugar de round-to-nearest, mejorando la fidelidad frente al modelo BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal con vision |
| Parametros totales | 35B (aproximado, segun nombre del modelo) |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (2 tarjetas); 192K en 1 tarjeta; 131K en modo 16 GB; 65K en modo 12 GB |
| Tipos de cuantizacion | int4 (4-bit, grupo 128), expertos enrutados calibrados con AutoRound; KV cache int8/int4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato pre-empaquetado propietario de Xenithium/B-Line (safetensors por capas: experts-L00..L39.safetensors, trunk, engram table, MTP layer) |
| Tamano del repositorio | 61,8 GB |
| Pipeline | image-text-to-text |
| Hardware objetivo | Intel Arc Pro B70 / B65 (Battlemage) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 35B parametros totales y aproximadamente 3B activos por token, con capacidad multimodal (procesa imagen y texto). La model card de esta cuantizacion menciona componentes concretos del checkpoint: un trunk, una tabla engram, una capa MTP (multi-token prediction) y los expertos enrutados distribuidos en 40 capas (L00 a L39). La presencia de una capa MTP y de decodificacion especulativa con el drafter DFlash2 de RadixArk sugiere que el modelo base esta disenado para generacion acelerada mediante prediccion multi-token.

El proceso de cuantizacion es el elemento diferencial: los expertos enrutados se re-cuantizaron a int4 con grupo 128 usando AutoRound con calibracion en GPU (200 iteraciones) sobre datos exclusivamente publicos. El conjunto de calibracion consta de 296 muestras de 2.048 tokens, compuesto por cuatro conjuntos publicos (entre ellos cosmopedia-v2 de smollm-corpus, Apache 2.0) mas un conjunto propio del autor. La revision del 8 de diciembre de 2026 sustituyo el round-to-nearest inicial por esta calibracion, manteniendo identicos el trunk, la tabla engram, la capa MTP, el tokenizer y la licencia. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 1M tokens en configuracion de dos tarjetas).
- Procesamiento de imagen y texto (pipeline image-text-to-text), con vision activada en los benchmarks de velocidad del autor.
- Generacion de codigo: el autor reporta 324 tok/s en tareas de codigo en tarjeta completa.
- Razonamiento matematico: 482 tok/s en tareas de matematicas en tarjeta completa.
- Tool calling y function calling: la evaluacion de calidad incluye texto real de function calling y transcripciones de agentes (hermes-function-calling-v1, SWE-smith), con 18 de 18 ejecuciones correctas en seis tareas de agente segun la prueba rc4.
- Soporte de agentes y razonamiento multi-paso: la capa MTP y el drafter DFlash2 estan orientados a este tipo de cargas.
- Modo thinking: la model card menciona un "thinking block" donde el modelo puede emitir llamadas a herramientas que se devuelven si la peticion incluye tools.
- Decodificacion especulativa mediante el drafter DFlash2 de RadixArk, que multiplica el throughput (186 a 439-443 tok/s por usuario en dos tarjetas).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 1M tokens en dos tarjetas, lo que permite mantener historiales extensos y documentacion de producto en el mismo prompt sin truncar.
- Generacion de codigo en produccion: con 324 tok/s en tareas de codigo y soporte de tool calling, puede integrarse en pipelines de asistencia a programadores o revision de codigo donde la latencia por token es critica.
- Agentes autonomos con function calling: las pruebas del autor sobre hermes-function-calling-v1 y SWE-smith, con 18 de 18 llamadas correctas en seis tareas, lo respaldan para orquestacion de herramientas en entornos controlados.
- Analisis de documentos con imagenes: al ser un modelo image-text-to-text, sirve para extraer informacion de capturas, diagramas o formularios escaneados junto con texto, en un unico flujo multimodal.
- Razonamiento matematico asistido: los 482 tok/s en tareas de matematicas lo hacen adecuado para tutoria o verificacion de calculos en entornos interactivos.
- Despliegue en estaciones de trabajo con Intel Arc: equipos con una o dos Arc Pro B70/B65 pueden servir el modelo en local, con modos de 16 GB y 12 GB para tarjetas mas pequenas, util para prototipado sin depender de la nube.
- Procesamiento de contextos largos en investigacion: la ventana de 1M tokens permite analisis de corpus extensos, resumen de multiples documentos o razonamiento sobre bases de codigo completas.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K). Proporciona, en cambio, metricas de fidelidad de cuantizacion frente al modelo BF16 y de velocidad de inferencia.

Calidad de cuantizacion (frente a BF16, 81.880 posiciones evaluadas, chunks de 2.047 tokens):

| Dominio | KL round-to-nearest | KL esta build | Mismo top token (antes) | Mismo top token (ahora) |
|---|---:|---:|---:|---:|
| Codigo | 0,2030 | 0,1941 | 88,83 % | 89,89 % |
| Matematicas | 0,1336 | 0,1080 | 91,44 % | 92,26 % |
| Chat | 0,0886 | 0,0626 | 93,42 % | 94,91 % |
| Prosa | 0,0496 | 0,0386 | 90,43 % | 91,90 % |
| Tool use real | 0,2738 | 0,2594 | 87,91 % | 89,37 % |
| Todos | 0,1497 | 0,1325 (-11,5 %) | 90,41 % | 91,67 % |

Velocidad (Arc Pro B70, compute-runtime 26.44, 16 slots, contexto 1M, vision activada, KV int8/int4, con drafter DFlash2):

| Metrica | 2 tarjetas | 1 tarjeta |
|---|---:|---:|
| 1 usuario | 439-443 tok/s | 334 tok/s |
| 16 usuarios simultaneos (total) | 1.122 tok/s | 773 tok/s |
| Prompt mas largo probado | 1M tokens | 192K tokens |
| Sin drafter, 1 usuario | 186 tok/s | 141 tok/s |

Modos de tarjeta pequena (una Arc Pro B70 con memoria limitada, drafter activado, calidad 97,1 % en el banco de preguntas B-Line):

| 1 usuario | Tarjeta completa (32 GB) | Modo 16 GB | Modo 12 GB |
|---|---:|---:|---:|
| Chat | 245 tok/s | 152 tok/s | 101 tok/s |
| Codigo | 324 tok/s | 215 tok/s | 140 tok/s |
| Matematicas | 482 tok/s | 270 tok/s | 159 tok/s |

Prefill medido en rc4: aproximadamente 9.850 tok/s con prompt de 6K y 10.300 tok/s con prompt de 32K. El autor advierte que las tarjetas reales de 16 y 12 GB tienen menos ancho de banda y nucleos, por lo que seran mas lentas que estas cifras.

## Requisitos de hardware

- VRAM: el repositorio ocupa 61,8 GB, por lo que requiere al menos dos tarjetas de 32 GB para el modo completo. Existen modos de 16 GB y 12 GB con memoria limitada.
- GPU objetivo: Intel Arc Pro B70 (32 GB) y B65 (Battlemage). No hay soporte documentado para GPU NVIDIA o AMD.
- Modo tarjeta completa: una Arc Pro B70 de 32 GB funciona con contexto de 192K; dos tarjetas permiten 1M de tokens.
- Modo tarjeta pequena: 16 GB de VRAM con contexto de 131K; 12 GB con contexto de 65K. Requiere aproximadamente 45 GiB de RAM de host libre y B-Line rc4 o posterior (`scripts/install.sh --small-cards` o `SMALL=16 CARD=0 scripts/b70/serve-smallcard.sh`).
- Opciones de despliegue: exclusivamente B-Line (fork de Xenithium) o Xenithium v0.1.0 de Niluthon. No carga en transformers, vLLM, SGLang ni llama.cpp.
- Throughput: 439-443 tok/s por usuario en dos tarjetas con drafter; 186 tok/s sin drafter. En 16 usuarios simultaneos, 1.122 tok/s agregados en dos tarjetas.
- Nota de rendimiento: las pruebas se hicieron en un equipo con 12 tarjetas en PCIe x8 Gen4; equipos de sobremesa con slots x16 podrian obtener cifras superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-B-Line-int4 | 35B totales / 3B activos | Hasta 1M (2 tarjetas) | Apache 2.0 | Solo Xenithium/B-Line en Intel Arc | Cuantizacion int4 calibrada con AutoRound; vision integrada |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Apache 2.0 | Ecosistema estandar (transformers, vLLM, etc.) | Referencia de calidad; mayor huella de memoria |
| Xenithium v0.1.0 (upstream) | Mismo modelo base | 1M | Apache 2.0 | Intel Arc | El autor reporta que B-Line esta 3-8 % por detras en respuestas normales a 4-16 usuarios, empatando en escritura pura |

No se dispone de datos de benchmarks academicos ni de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: los pesos solo cargan en Xenithium o B-Line sobre hardware Intel Arc. No es utilizable en el ecosistema convencional de inferencia (transformers, vLLM, SGLang, llama.cpp).
- Dependencia de un fork: B-Line es un fork modificado de Xenithium mantenido por el autor; su continuidad y soporte no estan garantizados.
- Calidad de cuantizacion: la fidelidad frente a BF16 es del 91,67 % en mismo top token y KL de 0,1325 en el agregado. El dominio de tool use es el mas degradado (KL 0,2594, 89,37 % de coincidencia).
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de tasas de alucinacion.
- Sesgos: no se documentan sesgos conocidos ni la composicion completa del dataset de entrenamiento del modelo base.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad en castellano u otras lenguas.
- Modo tarjeta pequena experimental: documentado como experimental en `docs/SMALLCARD.md`; las cifras de velocidad se midieron limitando la memoria de una B70, no en tarjetas reales de 16 o 12 GB.
- Rendimiento relativo: el autor reconoce que B-Line esta entre un 3 y un 8 % por detras de Xenithium upstream en respuestas normales a 4-16 usuarios, aunque las comparaciones de modo thinking no son equivalentes.
- Licencia Apache 2.0: permite uso comercial, pero la licencia del modelo base y las condiciones de redistribucion del formato propietario deben verificarse por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Qwen4-35B-A3B-B-Line-int4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio B-Line: https://github.com/nxtlvlyt/b-line
- Documentacion de modo tarjeta pequena: docs/SMALLCARD.md en el repositorio B-Line
- Xenithium (motor upstream de Niluthon): no disponible como enlace directo en la informacion proporcionada
- Drafter DFlash2 de RadixArk: no disponible como enlace directo en la informacion proporcionada
