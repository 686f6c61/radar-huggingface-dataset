# sappho192/ironworks-translator-1b-v0.3

## Resumen

Ironworks Translator 1B v0.3 es un ajuste fino especializado de traducción construido sobre `xiaomi-research/MiLMMT-46-1B-v1.0`, un modelo de 999.885.952 parámetros con arquitectura Gemma 3. Lo desarrolla sappho192 como componente del proyecto IronworksTranslator, una herramienta de traducción en tiempo real del chat y los diálogos de PNJ de Final Fantasy XIV, optimizada para GPUs de baja VRAM como la GTX 1060.

El modelo resuelve un problema muy concreto: traducir diálogo de videojuego con terminología propia (glosario de FFXIV) y control de registro del habla coreana (ocho estilos de habla de PNJ), en seis direcciones de traducción (JA/EN/DE/FR a KO y KO a JA/EN). Para ello se reasignaron las 26 capas del decodificador congelando la tabla de embeddings atados de 262k entradas, de modo que no queda capacidad dedicada a idiomas no usados.

La versión v0.3 incorpora destilación en línea Top-64 desde un modelo hermano de 4B, una sopa uniforme de pesos y un ajuste CPO-SimPO on-policy, y se distribuye únicamente en formato GGUF (Q8_0 e imatrix Q5_K_M) para llama.cpp. Es relevante porque demuestra que un modelo de 1B puede alcanzar un control de estilo del 90,0% en decodificación greedy sobre casos contrafactuales, con cero fallos de estabilidad en 182 pruebas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), 26 capas, embeddings atados de 262k entradas |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (1.069.305.120 bytes) e imatrix Q5_K_M (851.344.672 bytes) |
| Idiomas soportados | ko, ja, en, de, fr |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de MiLMMT-46-1B-v1.0, de arquitectura Gemma 3 con 26 capas de decodificador y una tabla de embeddings atados de 262k entradas. El ajuste se organiza en tres etapas: primero, un ajuste fino completo del Transformer de 698M parámetros que congela la tabla de embeddings y reasigna toda la capacidad a las seis direcciones de traducción, al diálogo y glosario de FFXIV, a ocho registros de habla coreana y a prosa larga en inglés, con 48.444 filas destiladas y verificadas. Después se aplica una sopa uniforme de pesos (a80) combinada con un ajuste CPO-SimPO on-policy (a58) que elimina fugas de distractores y resuelve la repetición en frases largas.

La innovación técnica principal es la destilación en línea desde `sappho192/ironworks-translator-4b-v0.3` hacia la variante de 1B, mediante JSD generalizada sobre 65 bins (Top-64 más cola) y destilación GKD on-policy. Esto eleva el control de los ocho registros del 53,8% (v0.2) al 90,0% (72/80) en Q8_0, con todos los registros por encima de 8/10. La variante imatrix Q5_K_M se obtiene sin pérdida apreciable respecto a BF16.

## Capacidades

- Traducción en seis direcciones: JA, EN, DE y FR hacia KO, y KO hacia JA y EN.
- Traducción de diálogo de Final Fantasy XIV con terminología específica del juego.
- Aplicación de glosarios personalizados mediante el campo `Glossary:` del prompt.
- Control de registro del habla coreana en ocho estilos (해요, 애교, 하오, 반말, 하게, 하십시오, 해라, 고어).
- Traducción de prosa larga en inglés con fidelidad de cláusulas.
- Modo de completado en bruto (plantilla vacía, sin tokens especiales, sin `<bos>`).
- Resistencia a distractores: no inserta términos del glosario que no aparecen en el texto fuente.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Traducción de chat en tiempo real en Final Fantasy XIV: el modelo traduce mensajes de jugadores entre los seis pares de idiomas con latencia baja gracias a su tamaño de 1B y su cuantización Q8_0 de ~1,5 GB.
- Traducción de diálogos de PNJ con registro adecuado: el campo `Style:` permite seleccionar el estilo de habla coreano (formal, informal, arcaico) según el personaje, algo crítico para mantener la caracterización.
- Localización con glosario de términos del juego: el campo `Glossary:` permite forzar traducciones canónicas de topónimos y objetos (por ejemplo, Waking Sands a 모래의 집) sin que el modelo los confunda con distractores.
- Herramientas de accesibilidad para jugadores: integración en overlays o lectores que traduzcan la interfaz y el chat de FFXIV en GPUs de gama baja como la GTX 1060.
- Investigación en destilación de modelos de traducción: el modelo sirve como caso de estudio de destilación Top-64 en línea desde un 4B a un 1B con control de estilo medible.
- Despliegue en entornos con recursos limitados: con Q5_K_M (~1,3 GB) puede ejecutarse en CPU mediante llama.cpp en equipos sin GPU dedicada.
- Evaluación de calidad de traducción con glosario: los conjuntos de prueba contrafactuales del autor permiten validar sistemas de traducción con terminología controlada.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el GGUF cuantizado, decodificación greedy (step 0):

| Metrica | Q8_0 (por defecto) | imatrix Q5_K_M |
|---|---|---|
| Fallos de estabilidad (bucles, deriva, vacío, truncamiento, fugas de etiquetas; 182 casos) | 0 / 182 | 0 / 182 |
| Hold-out `eval.jsonl` (con glosario) | 9 / 9 | 9 / 9 |
| Inserciones falsas de distractores | 0 / 25 | 0 / 25 |
| Intercambios contrafactuales de glosario | 16 / 16 (8/8) | 16 / 16 (8/8) |
| Cumplimiento conjunto de `Style:` y `Glossary:` | 24 / 24 | 24 / 24 |
| Control contrafactual de 8 estilos | 72 / 80 (90,0%) | 69 / 80 (86,3%) |
| Fuga de contexto de distractores (Gate 6) | 0 / 15 | 0 / 15 |
| Fuga de estilo no solicitada (general 24) | 0 / 24 | 0 / 24 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~1,5 GB para Q8_0 y ~1,3 GB para imatrix Q5_K_M.
- GPU recomendadas: GTX 1060 (objetivo declarado por el autor) y cualquier GPU consumer con al menos 2 GB de VRAM; también cabe en CPU.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y en equipos sin GPU dedicada mediante llama.cpp.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); endpoints compatibles según los tags del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.
- Decodificación recomendada: `temperature=0.0`, `top_k=1`, `repeat_penalty=1.0`, `frequency_penalty=0.30`, `repeat_last_n=16`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Ironworks Translator 1B v0.3 | 999.885.952 | no disponible | Traducción FFXIV, 6 direcciones, 8 registros | gemma | GGUF |
| Ironworks Translator 4B v0.3 (`sappho192/ironworks-translator-4b-v0.3`) | no disponible | no disponible | Misma tarea, mayor matiz y desambiguación multi-turno (13/16) | gemma | no disponible |
| MiLMMT-46-1B-v1.0 (`xiaomi-research/MiLMMT-46-1B-v1.0`) | ~1B | no disponible | Modelo base multilingüe de traducción | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo altamente especializado: las 26 capas se reasignaron exclusivamente a las seis direcciones y al dominio FFXIV; el rendimiento fuera de ese ámbito no está garantizado.
- El prompt requiere modo de completado en bruto (plantilla vacía, sin `<bos>`); un formato incorrecto degrada la calidad.
- Los resultados de estilo (90,0%) se midieron en decodificación greedy con 80 casos contrafactuales; no hay benchmarks estándar publicados.
- Riesgo de alucinación en terminología del juego si el glosario no cubre el término; el autor reporta cero fugas de distractores en sus pruebas, pero el conjunto es limitado (25 casos).
- Licencia Gemma Terms of Use: revisar las restricciones de uso comercial antes de desplegar en producción.
- Idiomas limitados a ko, ja, en, de y fr; no se soportan otras lenguas.
- Longitud de contexto no documentada; el uso previsto es de frases y turnos cortos de chat.
- Solo se distribuyen dos cuantizaciones GGUF; no hay pesos safetensors en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sappho192/ironworks-translator-1b-v0.3
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- Modelo hermano 4B v0.3: https://huggingface.co/sappho192/ironworks-translator-4b-v0.3
- Repositorio IronworksTranslator: https://github.com/sappho192/IronworksTranslator
