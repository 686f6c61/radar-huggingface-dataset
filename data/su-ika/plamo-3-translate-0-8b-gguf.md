# SU-IKA/plamo-3-translate-0.8b-GGUF

## Resumen

PLaMo 3 Translate 0.8B GGUF es una cuantización no oficial del modelo de traducción PLaMo 3 Translate 0.8B desarrollado por Preferred Networks (PFN). Esta versión, publicada por el usuario SU-IKA bajo el identificador SU-IKA/plamo-3-translate-0.8b-GGUF, ofrece dos variantes GGUF optimizadas para su uso con llama.cpp, pensadas para ejecución en CPU y dispositivos de recursos limitados.

El modelo resuelve el problema de la traducción automática multilingüe con un tamaño muy reducido: 890 millones de parámetros totales, lo que permite desplegarlo en hardware modesto, incluidos teléfonos móviles. Soporta 54 idiomas y está especializado en traducción bidireccional, con especial énfasis en el japonés como idioma central del ecosistema PLaMo.

La relevancia actual de esta ficha radica en que demuestra que es posible obtener calidad de traducción cercana a la del modelo original cuantizado en Q4_K_M con archivos de apenas 503-528 MB, manteniendo métricas de calidad (COMET-22, chrF++) prácticamente idénticas y con una divergencia KL mínima respecto a la cuantización Q8_0 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (16 capas), segun los tipos de tensor del GGUF |
| Parametros totales | 890.344.960 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 16384`) |
| Tipos de cuantizacion | Q4_K_S con salida Q5_K; GSQ-Q4_0-MLP (attention Q4_K, MLP Q4_0 con GSQ, embedding y salida Q4_K) |
| Idiomas soportados | 54 idiomas: ar, az, be, bg, bn, ca, ceb, de, en, es, et, eu, fa, fr, gu, he, hi, hr, hu, hy, id, it, ja, jv, ka, kk, km, ko, lt, lv, ml, mr, ms, my, ne, nl, pa, pl, ru, si, sk, sl, sr, sw, ta, te, th, tl, ur, uz, vi, zh |
| Licencia | plamo-community-license (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas con 890 millones de parámetros, especializado en traducción. La información disponible sobre el entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no está detallada en la documentación proporcionada; lo que sí se documenta es el proceso de cuantización.

La innovación técnica destacable de esta derivada es el uso de GSQ (una técnica que reentrena los pesos cuantizados sobre un pequeño dataset para que la salida de cada capa se mantenga cercana a la del modelo original) aplicada a las matrices MLP en la variante GSQ-Q4_0-MLP. Además, la variante Q4_K_S-small-output reduce la matriz de salida de Q6_K a Q5_K, ahorrando unos 22 MB respecto al Q4_K_S estándar (550,5 MB). Ambas variantes se evaluaron con decodificación greedy sobre CPU con llama.cpp.

## Capacidades

- Traducción automática multilingüe entre 54 idiomas, con especial cobertura del japonés (entrada y salida).
- Traducción bidireccional documentada: en→ja, zh→ja, ko→ja, fr→ja y ja→en.
- Soporte de opciones de traducción avanzadas: glosarios, texto circundante y estilo llano o cortés (según la documentación del modelo base de pfnet).
- Formato de prompt PFML3 (formato nativo de PLaMo) y plantilla de chat embebida compatible con llama.cpp.
- Compatible con endpoints OpenAI a través de `llama-server` (`/v1/chat/completions`).
- No se documentan capacidades de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Traducción de documentación técnica del japonés al inglés y viceversa: el modelo cubre ja→en y en→ja con calidad medida en WMT23 y WMT24++, adecuado para localizar manuales y guías de producto.
- Traducción en dispositivos móviles sin conexión: la variante GSQ-Q4_0-MLP (503,8 MB) fue la más rápida en un Xperia 1 V con Snapdragon 8 Gen 2, lo que la hace apta para apps de traducción offline en Android.
- Localización de contenido multilingüe en pipelines de CI/CD: al ejecutarse con llama.cpp en CPU y exponer una API compatible con OpenAI, puede integrarse en flujos automatizados de traducción de recursos de software.
- Traducción de correspondencia y textos cortos con estilo controlado: el soporte de estilo llano o cortés y de glosarios permite adaptar el registro en comunicaciones comerciales japonesas.
- Preprocesamiento y traducción de corpus para investigación: su bajo consumo de recursos permite procesar grandes volúmenes de texto en servidores sin GPU.
- Traducción de subtítulos y contenido audiovisual entre idiomas asiáticos y europeos: la cobertura de zh, ko, ja, fr, en y es facilita la adaptación de material audiovisual.
- Asistencia a la traducción en entornos con hardware restringido: cabe en CPU y en GPUs de gama baja, lo que permite desplegarlo en portátiles o mini-PC.

## Benchmarks y rendimiento

Evaluación sobre 739 casos (WMT24++, WMT23 y 19 casos escritos a mano), con traducción greedy en CPU:

| Modelo | KLD vs Q8_0 | Top-1 match | Judge score | COMET-22 | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | — | — | — | 0.8538 | 37.37 |
| pfnet Q4_K_M | 0.0231 | 95.4% | 77.34 | 0.8528 | 37.07 |
| Q4_K_S-small-output | 0.0270 | 95.7% | 77.20 | 0.8538 | 37.08 |
| GSQ-Q4_0-MLP | 0.0290 | 95.6% | 77.07 | 0.8545 | 37.18 |

Diferencia de judge score respecto a pfnet Q4_K_M con IC del 95% por bootstrap: Q4_K_S-small-output −0,14 [−0,81, +0,52]; GSQ-Q4_0-MLP −0,27 [−0,99, +0,43]. En los 12 casos escritos a mano restantes tras eliminar 7 con salidas idénticas: Q4_K_S-small-output +1,31 [−0,94, +3,62]; GSQ-Q4_0-MLP −4,46 [−10,79, +0,56].

Velocidad medida en Xperia 1 V (Snapdragon 8 Gen 2, 5 hilos, 30 traducciones, 3 ejecuciones): la tabla de velocidad está incompleta en la información proporcionada; solo se indica que GSQ-Q4_0-MLP fue el más rápido de los tres modelos medidos, incluido pfnet Q4_K_M.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; los archivos pesan 503,8 MB (GSQ-Q4_0-MLP) y 528,5 MB (Q4_K_S-small-output), por lo que la inferencia en CPU usa aproximadamente esa cantidad de RAM más overhead.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU. Cualquier GPU consumer con más de 2 GB de VRAM puede alojarlo, pero no se documentan pruebas en GPU.
- Cabe en cualquier GPU consumer moderna e incluso en dispositivos móviles (probado en Xperia 1 V con Snapdragon 8 Gen 2).
- Opciones de despliegue: llama.cpp (`llama-server`), con API compatible con OpenAI. No se documenta soporte para vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: en el Xperia 1 V se midieron pp512 (procesamiento de prompt de 512 tokens) y tg64 (generación de 64 tokens); los valores concretos no están completos en la información proporcionada. La variante GSQ-Q4_0-MLP resultó la más rápida de las tres.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (COMET-22) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SU-IKA Q4_K_S-small-output | 890 M | No disponible | 0.8538 | plamo-community-license | GGUF en HF |
| SU-IKA GSQ-Q4_0-MLP | 890 M | No disponible | 0.8545 | plamo-community-license | GGUF en HF |
| pfnet Q4_K_M | 890 M | No disponible | 0.8528 | plamo-community-license | GGUF en HF |
| Q8_0 (referencia) | 890 M | No disponible | 0.8538 | plamo-community-license | GGUF en HF |

No se dispone de datos de otros modelos de traducción comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una derivada independiente, no una versión oficial de Preferred Networks; el autor no garantiza soporte ni actualizaciones.
- La licencia plamo-community-license impone restricciones que deben revisarse antes de uso comercial; no es una licencia de código abierto estándar.
- La variante GSQ-Q4_0-MLP obtuvo un judge score 4,46 puntos por debajo de pfnet Q4_K_M en los 12 casos escritos a mano (IC del 95% incluye 0, muestra pequeña); conviene validarla con textos propios antes de confiar en ella.
- Los datos de la importance matrix y del entrenamiento GSQ excluyen las frases de test pero provienen de los mismos documentos, por lo que las puntuaciones pueden ser superiores a las obtenidas en documentos no relacionados.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; como modelo de traducción, puede generar traducciones plausibles pero incorrectas en dominios especializados.
- El contexto máximo no está especificado; el ejemplo de uso emplea 16384 tokens, pero no se confirma como límite oficial.
- La tabla de velocidad está incompleta en la documentación; no se pueden comparar latencias absolutas entre variantes.
- Solo se ha validado en llama.cpp; otros runtimes pueden no respetar la plantilla de chat o el formato PFML3.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SU-IKA/plamo-3-translate-0.8b-GGUF
- Modelo base: https://huggingface.co/pfnet/plamo-3-translate-0.8b
- GGUF oficial de pfnet: https://huggingface.co/pfnet/plamo-3-translate-0.8b-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia PLaMo Community: https://plamo.preferredai.jp/info/plamo-community-license-en
- README en japones: README_ja.md (dentro del repositorio)
