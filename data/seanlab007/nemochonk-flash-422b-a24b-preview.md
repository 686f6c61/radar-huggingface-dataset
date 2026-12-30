# seanlab007/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) publicado por el usuario seanlab007 en Hugging Face, que se presenta como "Mistral 5 Flash Preview", parte de la familia NemoChonk. El modelo acepta texto e imagen como entrada y genera texto como salida, con una ventana de contexto de 1M tokens. Segun la model card, fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition.

La arquitectura MoE combina 422,1B de parametros totales con 24,1B de parametros activos, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. El modelo incorpora tres niveles de esfuerzo de razonamiento (low, high y max), con el nivel high como valor por defecto, y esta orientado a cargas de trabajo agenticas y de codigo: uso de herramientas multi-paso, tareas de horizonte largo y sesiones extendidas de agente.

Es relevante ahora porque compite directamente con otros modelos frontera de pesos abiertos (DeepSeek V4.1 Flash, GLM-5.3, Amazon Ergo) en indices de inteligencia, codigo agentico y ciberseguridad defensiva, con un recuento de parametros totales inferior al de sus competidores directos. El repositorio ocupa 258,3 GB y la licencia es la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer multimodal; detalles de capas y atencion no disponibles |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | No disponible en detalle; la model card menciona que el fork de vLLM recomendado incluye implementaciones y cuantizacion (texto truncado) |
| Idiomas soportados | 41 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible (repositorio de 258,3 GB; formato concreto de safetensors/GGUF no especificado) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Pipeline | image-text-to-text |
| Hardware minimo declarado | 8xH100, 4xH200, 2xB200 o 2xB300 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura mixture-of-experts con 422,1B de parametros totales y 24,1B activos por token. La model card no detalla el numero de capas, el numero de expertos por capa ni el mecanismo de enrutamiento ni el tipo de atencion empleado. El tokenizador es n4-v6, con un vocabulario de aproximadamente 262k tokens, y el modelo procesa entrada multimodal (texto e imagen) con salida exclusivamente textual.

Respecto al entrenamiento, la model card indica que el modelo fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Si se documenta un mecanismo de control del esfuerzo de razonamiento con tres niveles (low, high y max) configurable por peticion, y la model card menciona etiquetas think como parte del comportamiento de razonamiento del modelo, sin detallar su implementacion.

## Capacidades

- Generacion de texto, razonamiento de multiples pasos y resolucion de tareas complejas con niveles de esfuerzo configurables (low, high, max).
- Codigo: generacion, analisis y correccion, con especial enfasis declarado en cargas de trabajo de programacion.
- Uso de herramientas y function calling multi-paso, orientado a flujos agenticos y tareas de horizonte largo.
- Entrada de imagenes junto a texto, con salida de texto (comprension de documentos e imagenes).
- Ventana de contexto de 1M tokens para documentos extensos y sesiones agenticas prolongadas.
- Multilingue: 41 idiomas, incluidos espanol, ingles, aleman, frances, portugues, italiano, chino, japones, coreano, arabe, hindi y tailandes, entre otros.
- Razonamiento configurable por peticion, lo que permite intercambiar latencia por precision.
- Tareas de ciberseguridad defensiva: identificacion y parcheo de vulnerabilidades, triaje de hallazgos de escaneres y reproduccion de fallos de seguridad de memoria (segun los benchmarks de la model card).

## Casos de uso

- Asistente de programacion en produccion: integrado en un copiloto de IDE o en un pipeline de CI/CD, el modelo puede revisar codigo, proponer parches y ejecutar flujos de tool calling para consultar repositorios o lanzar pruebas, apoyandose en sus 24,1B de parametros activos para mantener latencia contenida.
- Agentes autonomos de larga duracion: con 1M tokens de contexto y soporte de uso de herramientas multi-paso, puede mantener sesiones agenticas extensas con historial de acciones, planes y resultados intermedios sin truncar el estado.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentos adjuntos, y el nivel de esfuerzo low reduce la latencia en consultas simples.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen, sirve para extraer y resumir informacion de informes, facturas escaneadas o documentacion tecnica de cientos de paginas en una sola pasada.
- Automatizacion de triaje de seguridad: los resultados del Cyber Index (65,0) indican capacidad para analizar codigo fuente, priorizar hallazgos de escaneres y proponer parches en flujos defensivos, siempre con revision humana.
- Razonamiento cientifico y matematico: con esfuerzo max, los resultados en CritPt v2 Hard (53,5) y HLE-Diamond (32,7) lo hacen adecuado para tareas de resolucion de problemas tecnicos complejos con verificacion posterior.
- Traduccion y procesamiento multilingue: con 41 idiomas soportados, puede usarse en pipelines de localizacion o atencion multilingue sin modelos auxiliares.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Flash Preview (Max) (422,1B totales, 24,1B activos) | DeepSeek V4.1 Flash 1214 (Max) (552B totales, 8B prefill / 16B decode) | GLM-5.3 (744B totales, 40B activos) | Amazon Ergo (1,1T totales, 55B activos) |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

### Artificial Analysis Coding Agent Index v2.1

Media equiponderada de tres evaluaciones de codigo agentico, cada una ejecutada en un harness de agente de codigo: Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0.

| Benchmark | Mistral 5 Flash Preview (Max) (harness Mistral Vibe) | DeepSeek V4.1 Flash 1214 (Max) (harness DeepSeek) | GLM-5.3 (Max) (OpenCode) |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

Amazon Ergo no tiene puntuacion en el Coding Agent Index.

### Artificial Analysis Cyber Index v1 (preliminar)

Media equiponderada de tres evaluaciones de seguridad defensiva partiendo de codigo fuente: CWE-Bench-AA, DeepsecBench-AA (F2) y CyberGym-E2E-AA.

| Benchmark | Mistral 5 Flash Preview (422,1B totales, 24,1B activos) | DeepSeek V4.1 Flash 1017 (Max) (552B totales, 8B prefill / 16B decode) | GLM-5.3 (Max) (744B totales, 40B activos) |
|---|---|---|---|
| Cyber Index total | 65,0 | 56,8 | 36,4 |
| CWE-Bench-AA | 67,5 | 69,2 | 55,8 |
| DeepsecBench-AA (F2) | 45,2 | 24,9 | 24,3 |
| CyberGym-E2E-AA | 82,4 | 76,3 | 29,0 |

DeepSeek V4.1 Flash 1214 y Amazon Ergo no tienen puntuacion en el Cyber Index, por lo que la tabla emplea el checkpoint DeepSeek 1017 y omite a Amazon Ergo.

## Requisitos de hardware

- Hardware minimo declarado en la model card: 8xH100, 4xH200, 2xB200 o 2xB300. Este requisito corresponde a pesos sin cuantizar o a cuantizaciones de baja compresion (el repositorio ocupa 258,3 GB).
- VRAM estimada para inferencia: no disponible como cifra explicita; los 258,3 GB del repositorio dan una referencia del orden de magnitud en formato de precision completa o alta.
- No cabe en GPU de consumo: con 422,1B de parametros totales y un minimo declarado de 2xB200 o 8xH100, es incompatible con tarjetas como RTX 4090 o similares consumer.
- Opciones de despliegue: la ruta recomendada es el fork de vLLM mantenido por Mistral (github.com/mistral/Mistral5-NemoChonk-Preview), que incluye las implementaciones del modelo y soporte de cuantizacion. El tag "vLLM" aparece en los metadatos del repositorio. No se documentan rutas de despliegue con llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. Los tres niveles de esfuerzo de razonamiento (low, high, max) permiten ajustar la latencia por peticion, y la arquitectura MoE con 24,1B de parametros activos reduce el coste por token frente a un modelo denso del mismo tamano total.
- Parametros de muestreo recomendados: temperature=1.0, top_p=1.0 y min_p=0.005.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Intelligence Index (Max) | Coding Agent Index | Cyber Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk) | 422,1B / 24,1B | 1M tokens | 40,4 | 43,1 | 65,0 | Mistral 5 Ecosystem Open-Weight License | Repo de Hugging Face, 258,3 GB |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | No disponible | 40,6 | 49,0 | No disponible (checkpoint 1017: 56,8) | No disponible | No disponible en la informacion |
| GLM-5.3 | 744B / 40B | No disponible | 31,3 | 40,1 | 36,4 | No disponible | No disponible en la informacion |
| Amazon Ergo | 1,1T / 55B | No disponible | 38,0 | Sin puntuacion | Sin puntuacion | No disponible | No disponible en la informacion |

Posicionamiento relativo: el modelo obtiene la mejor puntuacion en QA-Briefcase (58,7), GDP.pdf (27), CritPt v2 Hard (53,5), AA-Omniscience Non-hallucination frente a DeepSeek (54,9 vs 35,8, aunque por debajo de Amazon Ergo con 77,4) y en el Cyber Index (65,0). Queda por detras de DeepSeek V4.1 Flash en Terminal-Bench 4.1 (44,4 vs 53,0), Terminal-Bench-Science (22,9 vs 30,5), FrontierCode 2.0 (24,9 vs 28,4) y en el Coding Agent Index global (43,1 vs 49,0).

## Limitaciones y advertencias

- La model card declara explicitamente que el modelo no esta disenado para diagnostico medico, asesoramiento legal ni otras decisiones de alto riesgo sin revision humana.
- Riesgo de alucinacion: en AA-Omniscience v1.1 Non-hallucination obtiene 54,9, por debajo de GLM-5.3 (61,1) y Amazon Ergo (77,4); conviene validar las salidas factuales en produccion.
- En tareas de codigo agentico y de terminal queda por detras de DeepSeek V4.1 Flash en todos los benchmarks publicados del Coding Agent Index; las cifras de los competidores se tomaron ejecutando cada modelo en su harness por defecto (Mistral Vibe, DeepSeek Harness, OpenCode), por lo que la comparacion incluye diferencias de harness ademas de las del modelo.
- El Cyber Index es preliminar segun la propia model card, y las puntuaciones de seguridad no garantizan ausencia de vulnerabilidades en codigo generado.
- Licencia: Mistral 5 Ecosystem Open-Weight License (etiquetada como "other" en Hugging Face). No se han documentado en la informacion disponible las restricciones concretas de uso comercial, por lo que cualquier despliegue en produccion exige revisar el archivo LICENSE.md antes de adoptarlo.
- Requisitos de hardware muy elevados (minimo declarado 2xB200, 2xB300, 4xH200 u 8xH100), lo que limita la inferencia local a infraestructura de centro de datos.
- No hay datos publicados sobre el numero de tokens de entrenamiento, composicion del dataset, sesgos conocidos ni evaluaciones por idioma mas alla de la lista de 41 idiomas soportados; no se puede verificar el rendimiento real en idiomas distintos del ingles.
- La fecha de creacion del repositorio y de ultima actualizacion es la misma (2026-12-30), con 0 descargas y 0 likes, lo que indica un artefacto reciente sin validacion comunitaria.
- El repositorio se aloja bajo la cuenta de usuario seanlab007, no en la organizacion oficial de Mistral, por lo que conviene verificar la procedencia de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/seanlab007/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM recomendado por la model card: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Organizacion de Mistral en Hugging Face (mencionada en la model card): https://huggingface.co/mistralai
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
