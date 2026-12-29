# nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Lite es una cuantizacion GGUF de precision mixta del modelo Mistral NemoChonk Nano 95B-A7B Preview, publicada por el usuario nivhypyr (Nived Rajendran) el 20 de diciembre de 2026. El objetivo es reducir un modelo MoE de unos 95.000 millones de parametros (con aproximadamente 7.000 millones activos) a un fichero de 29,40 GB que quepa en un proceso de menos de 30 GB de memoria, manteniendo activa la cabeza de prediccion multi-token (MTP) de 1,13 GB.

La relevancia practica es que permite ejecutar un MoE de esa escala en hardware de consumo de gama alta: el autor lo ha probado en un Mac con 64 GB (M5 Max) a 76,2 tokens por segundo en pruebas de 4K de contexto, y hay reportes no verificados de la comunidad en Windows con RTX 5060 de 8 GB, RTX 3090 de 24 GB y Radeon RX 9070 XT de 16 GB. Ademas incorpora soporte opcional de vision mediante un proyector de 3,38 GB.

El modelo sigue siendo de generacion de texto conversacional, con arquitectura hibrida de atencion lineal y atencion completa por capas, y un limite arquitectonico de contexto de 1.048.576 posiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con 28 capas de expertos, 32 capas de atencion lineal, 8 capas de atencion completa y 4 capas densas; cabeza MTP incluida |
| Parametros totales | 95B (aproximado, segun nombre del modelo y tag; recuento no verificado) |
| Parametros activos | 7B (aproximado, segun nombre A7B; no verificado) |
| Longitud de contexto | 1.048.576 posiciones (limite arquitectonico); pruebas de recuperacion amplia hasta 32K y una prueba sintetica con 1.044.464 tokens de entrada |
| Tipos de cuantizacion | Mezcla de IQ1_S, IQ2_XXS, IQ2_XS, Q2_K, IQ3_XXS, Q4_K, IQ4_XS, Q5_K, Q6_K, Q8_0 y F32 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es mistralai/NemoChonk-Nano-95B-A7B-Preview, una variante de Mistral 5 con arquitectura MoE. Segun la descomposicion del fichero GGUF, el modelo tiene 28 capas con expertos y 32 capas de atencion lineal combinadas con 8 capas de atencion completa, lo que apunta a un esquema hibrido donde solo una fraccion de las capas usa atencion cuadratica. Las capas densas son cuatro y el modelo incluye una cabeza de prediccion multi-token (MTP) de 1,13 GB con expertos propios.

Los expertos se cuantizan de forma agresiva: el 80,4 % de ellos en 2 bits (IQ2_XXS, IQ2_XS, Q2_K), un 12,5 % en 3 bits (IQ3_XXS) y un 7,1 % en 1 bit (IQ1_S) en la parte descendente de los expertos de cuatro capas. En contraste, los elementos sensibles se mantienen en mayor precision: embeddings en Q4_K, proyecciones de entrada y salida de expertos y claves/valores de las capas de atencion completa en Q8_0, atencion de consulta y valores de las capas lineales en Q5_K, y normas y router en F32. El reparto se detalla en la tabla de precisiones de la model card y suma 29,38 GB.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni el proceso de alineacion (RLHF, DPO u otros). Tampoco se describen innovaciones de entrenamiento del modelo base mas alla de la cabeza MTP y de la atencion lineal mencionada.

## Capacidades

- Generacion de texto conversacional y razonamiento en un solo turno o multi-turno.
- Programacion: el autor reporta 154 de 164 tareas en el conjunto completo de HumanEval+ y generacion funcional de una pequena aplicacion de juego en un agente de codigo (OpenCode) con hasta 260.221 tokens de contexto.
- Contexto extremadamente largo: una prueba sintetica con 1.044.464 tokens de entrada, con 3 de 3 hechos y 3 de 3 calculos correctos, aunque la lectura tardo 50,5 minutos.
- Razonamiento matematico y de conocimiento general: resultados parciales (subconjuntos) en GSM8K, GPQA Diamond e IFEval.
- Generacion de herramientas pequenas a partir de un prompt: una de las seis pruebas produjo un planificador de rutas funcional que redujo una ruta de 24 paradas de 1.400 a 430.
- Vision opcional: descargando por separado el proyector de 3,38 GB y arrancando llama.cpp con el; el autor solo ha probado 3 de 3 preguntas de imagen con contexto de 32K.
- Decodificacion con cabeza MTP, activable o desactivable en llama.cpp.
- Soporte de hardware amplio: Apple Silicon (Mac), Windows con NVIDIA y AMD, y endpoints compatibles.
- Multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local: el modelo puede generar codigo y mantener conversaciones largas de refactorizacion con un proceso inferior a 30 GB, adecuado para portatiles Apple Silicon de 64 GB o estaciones con GPU de 24 GB mediante offloading parcial.
- Agentes de codigo offline: la ejecucion de un agente tipo OpenCode durante 53 minutos y hasta 260K tokens de contexto demuestra su encaje en flujos de desarrollo autonomos sin API externa ni conexion a la nube.
- Analisis de documentos extensos: el limite arquitectonico de 1.048.576 posiciones permite cargar libros, expedientes o bases de codigo completas; conviene asumir penalizacion fuerte de latencia (mas de 50 minutos para una entrada de un millon de tokens).
- Atencion al cliente multi-turno: la ventana de contexto grande y el formato conversacional permiten conservar historial extenso sin resumir; la ejecucion en RTX 3090 o Mac de 64 GB reduce costes frente a inferencia en la nube.
- Generacion de herramientas y scripts pequenos: a partir de una especificacion en lenguaje natural, el modelo produce utilidades autocontenidas como el planificador de rutas reportado, util para prototipado rapido de automatizaciones internas.
- Preguntas sobre imagenes con contexto largo: con el proyector de vision, se puede combinar una imagen con un documento tecnico largo (probado hasta 32K) para extraccion de datos o respuestas sobre figuras.
- Evaluacion e investigacion de cuantizacion: el reparto bit a bit documentado en la model card y el paper convertido en DOI lo hacen un caso de estudio reproducible para investigar el impacto de la precision mixta en MoE.

## Benchmarks y rendimiento

| Prueba | Resultado | Notas |
|---|---|---|
| HumanEval+ | 154 de 164 | Conjunto completo de tareas de codigo |
| Contexto sintetico | 1.044.464 tokens de entrada, 3/3 hechos y 3/3 calculos correctos | Lectura del prompt: 50,5 minutos |
| Recuperacion de informacion | Contexto hasta 32K | Pruebas amplias de recuperacion |
| GSM8K | Parcial (subconjunto); cifra no disponible | No se publica el resultado numerico |
| GPQA Diamond | Parcial (subconjunto); cifra no disponible | No se publica el resultado numerico |
| IFEval | Parcial (subconjunto); cifra no disponible | No se publica el resultado numerico |
| Velocidad de generacion | 76,2 tokens/s (media de tres pruebas de 4K, MTP desactivado) y 76,37 tokens/s en la primera ejecucion | Mac de 64 GB, M5 Max |

No hay comparativas con otros modelos publicadas en la informacion proporcionada. Los datos de la comunidad (RTX 5060 de 8 GB, RTX 3090 de 24 GB, Radeon RX 9070 XT de 16 GB) son autodeclarados por terceros y no verificados.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el autor indica que el proceso completo se mantiene por debajo de 30 GB en un Mac de 64 GB; el fichero GGUF pesa 29,40 GB, por lo que un despliegue en placa exige al menos 32 GB de memoria disponible.
- GPU recomendadas: Mac con 64 GB (M5 Max, probado), RTX 3090 de 24 GB con offloading parcial (reporte de terceros), Radeon RX 9070 XT de 16 GB (reporte de terceros), RTX 5060 de 8 GB (reporte de terceros; requerira offloading significativo).
- GPU de consumo: no cabe integramente en ninguna GPU de 24 GB o menos; las ejecuciones en 24 GB, 16 GB y 8 GB dependen de reparto parcial entre GPU y RAM del sistema.
- Despliegue: llama.cpp (principalmente para GGUF y vision opcional), Ollama y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints.
- Latencia y throughput: 76,2 tokens por segundo en 4K de contexto en M5 Max de 64 GB; la ingestion de 1.044.464 tokens de prompt tardo 50,5 minutos. El resto de configuraciones no tienen cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Contour C2 Lite (esta ficha) | 95B totales, 7B activos (no verificado) | 1.048.576 posiciones | mistral-5-ecosystem-open-weight-license | GGUF, 29,40 GB | 154/164 HumanEval+, 76,2 tok/s en M5 Max |
| Contour C2 Regular | 95B totales, 7B activos (no verificado) | no disponible | misma licencia | GGUF, 38,80 GB | no disponible |
| Contour C1 | 95B totales, 7B activos (no verificado) | no disponible | misma licencia | GGUF | no disponible |
| Mistral NemoChonk Nano 95B-A7B Preview (modelo base) | 95B totales, 7B activos (no verificado) | no disponible en la informacion facilitada | no disponible | pesos del repositorio original | no disponible |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables para mas alla de sus nombres, tamanos y ficheros. No se ofrecen otras alternativas de la misma categoria porque su informacion no esta disponible.

## Limitaciones y advertencias

- Cuantizacion extrema: el 80,4 % de los expertos esta en 2 bits y un 7,1 % en 1 bit, lo que puede degradar capacidades de razonamiento y conocimiento frente a pesos en FP16; los resultados de GSM8K, GPQA e IFEval son parciales y sin cifras publicadas.
- Verificacion limitada: el autor solo ha probado el modelo en su propio Mac; las ejecuciones en Windows, NVIDIA y AMD son reportes de terceros sin validar. Solo se probaron 3 de 3 preguntas de imagen para la modalidad de vision.
- Riesgo de alucinacion: no se reportan pruebas de coherencia larga ni tasa de alucinacion publicada; el uso en produccion deberia incluir validacion de salidas.
- Latencia en contexto gigantesco: una entrada de 1.044.464 tokens tardo 50,5 minutos en procesarse, por lo que el contexto maximo no es util en escenarios interactivos.
- Idiomas: la model card no documenta los idiomas soportados, por lo que el rendimiento fuera de ingles es desconocido.
- Licencia restrictiva: la mistral-5-ecosystem-open-weight-license (etiquetada como "other") debe revisarse antes de uso comercial; no se detallan sus terminos en la informacion facilitada.
- Discrepancia de los pesos: el fichero suma 29,38 GB segun la tabla de la model card y el repo declara 29,6 GB; la diferencia puede afectar estimaciones de memoria al cargar.
- El recuento de parametros no esta verificado y no debe usarse para inferir VRAM ni tamanos de peso.
- Algunos datos proceden de pruebas parciales y de un cliente de evaluacion que anadio un marcador de fin que se elimino antes de puntuar.

## Enlaces

- [Repositorio Hugging Face](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF)
- [Modelo base (Mistral NemoChonk Nano 95B-A7B Preview)](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Descarga directa del GGUF](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/resolve/main/Contour-C2-Lite-95B-A7B-MTP.gguf?download=true)
- [Paper tecnico en PDF](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/papers/Contour-C2-Lite.pdf)
- [DOI del paper](https://doi.org/10.5281/zenodo.25513501)
- [Especificaciones LITE_SPECS_MODEL_CARD.md](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/LITE_SPECS_MODEL_CARD.md)
- [Carpeta de resultados](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/tree/main/results)
- [Contour C2 Regular](https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF)
- [Contour C1](https://huggingface.co/nivhypyr/Contour-C1-NemoChonk-Nano-95B-A7B-GGUF)
- [Videos de demostracion](https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF/blob/main/demos/VIDEOS.md)
