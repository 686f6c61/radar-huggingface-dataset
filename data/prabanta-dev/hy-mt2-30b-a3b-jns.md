# prabanta-dev/Hy-MT2-30B-A3B-JNS

## Resumen

Hy-MT2-30B-A3B-JNS es una conversión al formato JNS de los pesos cuantizados de tencent/Hy-MT2-30B-A3B, un modelo MoE de traducción de gran escala publicado por Tencent. La conversión la mantiene el autor prabanta-dev y está pensada exclusivamente para Janas-LLM, el motor de inferencia en C del proyecto Janas, orientado a ordenadores de consumo con o sin GPU.

El modelo mantiene la arquitectura del original: 128 expertos por capa con 8 activos por token y una primera capa densa, lo que permite ejecutar un modelo de ~30B totales con un coste de cómputo mucho menor. El fichero entregado es una cuantización Q4_K_M de aproximadamente 18,24 GB, sin reentrenamiento ni poda.

Su relevancia radica en dos frentes: por un lado, pone a disposición una alternativa de traducción local para hardware modesto (incluye validación en CPU, GPU Arc y NPU Intel); por otro, sirve como caso de prueba para verificar la equivalencia numérica de Janas-LLM frente a llama.cpp, con una coincidencia del 293/300 en el token más probable a nivel individual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (denominación interna `hy_v3`); primera capa densa y 128 expertos por capa con 8 activos por token |
| Parametros totales | ~30B (según el nombre del modelo; no se detalla cifra exacta en la información disponible) |
| Parametros activos | ~3B (A3B en el nombre; no se detalla cifra exacta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (fichero `hy-mt2-30b-a3b-q4km.jns`, 18,24 GB); no se listan otras cuantizaciones en esta conversión |
| Idiomas soportados | no disponible (el modelo se valida traduciendo entre italiano, francés y alemán, pero no se listan idiomas oficiales) |
| Licencia | Apache 2.0 |
| Formato de pesos | JNS (formato propietario de Janas-LLM); convertido desde GGUF Q4_K_M de Tencent |

## Arquitectura y entrenamiento

La información disponible no describe el entrenamiento del modelo original (número de tokens, composición del dataset, si hubo RLHF o DPO), por lo que esos datos deben consultarse en la model card de tencent/Hy-MT2-30B-A3B.

La conversión a JNS no modifica los pesos: se trata del GGUF Q4_K_M publicado por Tencent (`Hy-MT2-30B-A3B-Q4_K_M.gguf`, revisión `97f607ae`) reescrito por la herramienta `gguf2jns` de Janas-LLM en el orden que el motor lee, con los metadatos preservados. El motor mantiene los expertos en disco y lee únicamente los que necesita cada texto, lo que reduce el consumo de memoria en inferencia local.

La model card incluye una validación numérica frente a llama.cpp (commit `4ce0974e`) sobre el mismo fichero GGUF, con estas cifras de coincidencia del token más probable: 293/300 en CPU token a token, 251/256 en bloques de 64 en CPU, 252/256 en GPU/NPU en bloques de 64 y 296/300 en GPU con memoria propia token a token. En seis de las siete discrepancias en CPU se trata de empates dentro de medio logit. También se verificó el tokenizador con 781 de 781 tokens coincidentes en varios tipos de texto y la renderización del chat template en 36 de 36 conversaciones.

## Capacidades

- Traducción de texto: es la capacidad principal y por la que el modelo está etiquetado en Hugging Face (`pipeline_tag: translation`).
- El modelo está diseñado exclusivamente para traducción: la model card indica que no razona ni hace llamadas a herramientas.
- Soporte de tool calling: no soportado, según la propia model card (el primer token ante una petición de tool call es el cierre de turno).
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingües: no disponible; la documentación solo menciona italiano, francés y alemán como idiomas de prueba en la validación numérica.
- Capacidades especiales adicionales: no disponibles en la información proporcionada.

## Casos de uso

- Traducción local en portátiles con CPU: con un Q4_K_M de 18,24 GB y lectura selectiva de expertos desde disco, es viable traducir documentos en equipos sin GPU dedicada, como el Intel Core Ultra 9 185H usado en la validación.
- Traducción en equipos con NPU Intel AI Boost: la model card valida las 48 capas en FP16 en la NPU con 252/256 tokens coincidentes en bloques de 64, por lo que es adecuado para portátiles con NPU.
- Procesamiento de documentos confidenciales sin salida a la nube: al ejecutarse 100% en local con Janas-LLM, es apropiado para traducción de material sujeto a confidencialidad.
- Evaluación y desarrollo de motores de inferencia: el fichero sirve como caso de prueba reproducible frente a llama.cpp para comprobar la paridad numérica de Janas-LLM.
- Integración en pipelines de traducción por lotes en servidores modestos: la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.
- Validación de cuantizaciones y kernels en proyectos de inferencia en C: el autor detalla las diferencias numéricas por dispositivo, lo que resulta útil para reproducir y depurar implementaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación reportada es la paridad numérica frente a llama.cpp, resumida en la tabla siguiente:

| Dispositivo (Intel Core Ultra 9 185H, Arc GPU, AI Boost NPU) | Token más probable coincidente con llama.cpp |
|---|---:|
| CPU, token a token | 293/300 |
| CPU, bloques de 64 | 251/256 |
| GPU, bloques de 64 (productos) | 252/256 |
| GPU, pasada completa, bloques de 64 | 254/256 |
| GPU, pasada completa, token a token | 293/300 |
| GPU con memoria propia, token a token | 296/300 |
| NPU, 48/48 capas en FP16, bloques de 64 | 252/256 |
| GPU + NPU, bloques de 64 | 251/256 |

No se midieron cifras de velocidad ni latencia ("no speed figures were measured for this model yet").

## Requisitos de hardware

- VRAM estimada: el fichero JNS ocupa 18,24 GB; Janas-LLM mantiene los expertos en disco y lee solo los necesarios, por lo que la memoria residente puede ser menor que el tamaño del fichero.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no se especifica; el autor valida en Intel Arc integrada (Core Ultra 9 185H) y NPU AI Boost, lo que indica viabilidad en hardware de consumo reciente.
- Opciones de despliegue: únicamente Janas-LLM, motor de inferencia en C del proyecto Janas (`prabanta-dev/janas`). El formato JNS no es compatible con llama.cpp, vLLM, Ollama ni TGI.
- Compatibilidad de versiones: requiere la rama `develop` de `prabanta-dev/janas`; no es compatible con la versión actual (2026-12-28) ni anteriores hasta que se publique la siguiente release con soporte de `hy_v3`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

no disponible

## Limitaciones y advertencias

- El modelo está pensado exclusivamente para traducción; el autor advierte explícitamente de que no razona ni hace llamadas a herramientas.
- Formato propietario JNS: solo es legible por Janas-LLM, por lo que no es utilizable en herramientas estándar de inferencia como llama.cpp, vLLM, Ollama o TGI.
- Incompatibilidad con versiones ignoradas de Janas y Brebus: hasta la siguiente release, hay que compilar la rama `develop`.
- La model card no lista idiomas oficiales ni contexto máximo, por lo que los límites multilingües son desconocidos.
- La validación reportada es de paridad numérica, no de calidad de traducción; no se publican evaluaciones como BLEU, COMET ni similares.
- El modelo original no tiene cifras de entrenamiento publicadas en esta ficha; cualquier garantía sobre robustez, sesgos o alucinaciones debe consultarse en la model card de tencent/Hy-MT2-30B-A3B.
- Licencia Apache 2.0: uso comercial permitido, conservando `LICENSE.txt` original. El motor Janas-LLM es GPL-3.0-or-later, pero su licencia no se aplica a los ficheros de pesos.
- Las diferencias numéricas frente a llama.cpp son pequeñas pero existen; en entornos sensibles a reproducibilidad conviene fijar dispositivo, tamaño de bloque y versión del motor.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/prabanta-dev/Hy-MT2-30B-A3B-JNS
- Modelo base: https://huggingface.co/tencent/Hy-MT2-30B-A3B
- GGUF original: https://huggingface.co/tencent/Hy-MT2-30B-A3B-GGUF
- Repositorio Janas: https://github.com/prabanta-dev/janas
- Rama develop con soporte de `hy_v3`: https://github.com/prabanta-dev/janas/tree/develop
