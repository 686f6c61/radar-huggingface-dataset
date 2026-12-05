# sappho192/anyder-1b-v0.1

## Resumen

Anyder 1B v0.1 es un modelo de traducción multilingüe de 999.885.952 parámetros (aproximadamente 1B) desarrollado por sappho192, distribuido exclusivamente en formato GGUF cuantizado Q8_0 (1,00 GiB). Está construido sobre el modelo base xiaomi-research/MiLMMT-46-1B-v1.0, que emplea la arquitectura de Gemma 3 1B, y se especializa en traducción en 20 direcciones entre cinco idiomas: japonés, coreano, inglés, alemán y francés.

El modelo forma parte de la familia Anyder v0.1, compuesta por tres niveles (Light, Balanced y Quality), y esta variante Light está pensada para traducción local en tiempo real dentro de la aplicación IronworksTranslator, así como para despliegue de baja latencia en CPU o GPU de gama baja. Su enfoque no es la traducción genérica, sino el dominio de chat coloquial de videojuegos MMO (concretamente Final Fantasy XIV), incluyendo jerga de chat, control de registro del habla coreana y glosarios de terminología específica.

La relevancia actual del modelo radica en su combinación de tamaño reducido, licencia Gemma y capacidades de control en tiempo de ejecución (glosario, estilo, contexto conversacional) que normalmente requieren modelos mucho mayores. Los datos de evaluación publicados por el autor se midieron sobre el propio artefacto GGUF de distribución con decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 3 1B, embed_tokens congelados) |
| Parametros totales | 999.885.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explícita; el ejemplo de despliegue usa `-c 2048` |
| Tipos de cuantizacion | Q8_0 (unico artefacto publicado) |
| Idiomas soportados | ja, ko, en, de, fr (20 direcciones de traducción) |
| Licencia | Gemma |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de MiLMMT-46-1B-v1.0 de Xiaomi Research, basado en la arquitectura Gemma 3 1B, con los embeddings de tokens (`embed_tokens`) estrictamente congelados durante todo el proceso. La receta de entrenamiento descrita por el autor combina un ajuste fino completo del decoder en BF16 puro con destilación dispersa Top-16 (con una alineación exacta de tokens del 97,95 %), seguida de una fase de repetición de entropía cruzada en 20 direcciones bajo decaimiento WSD (`wsd_sqrt`). Posteriormente se aplica una sopa de decaimiento interpolada en dos etapas (`s90`) y un ajuste final de preferencias On-Policy CPO-SimPO en BF16 puro (`a38`), con los datos minados directamente desde el propio GGUF cuantizado.

El resultado es un modelo de traducción pura que no emplea plantilla de chat, sino un formato de completación plano con marcadores explícitos (`Style:`, `Glossary:`, `Context:` y `Translate this from X to Y:`). Esta elección de diseño permite inyectar control en tiempo de inferencia sin reentrenamiento y mantiene la compatibilidad con llama.cpp y cualquier endpoint compatible con la API de OpenAI.

## Capacidades

- Traducción en 20 direcciones entre japonés, coreano, inglés, alemán y francés, con resultados publicados de 30,78 spBLEU y 87,24 COMET-22 sobre FLORES+ (4.000 frases).
- Control de glosario en tiempo de ejecución mediante `Glossary:`, que fuerza terminología exacta de dominio (24/24 en pruebas conjuntas de estilo y glosario, 8/8 en intercambios contrafactuales) y rechaza términos distractores (0/25 inserciones falsas).
- Control de registro del habla coreana en 8 variantes mediante `Style:`: 하십시오체, 해요체, 애교 존댓말, 반말, 해라체,하게체, 하오체 y 고어체, con una precisión automática de 72/80.
- Desambiguación contextual mediante `Context:` y `Previous:`, que permite resolver pronombres y sujetos omitidos a partir del turno anterior.
- Comprensión de jerga coloquial y de chat MMO en japonés, inglés y coreano (草, ノ, どんまい, no salt, 장판), con protección contra falsos disparadores en contextos literales (0/18).
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio según la información disponible.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traducción en tiempo real de chat de Final Fantasy XIV: el modelo se integra en IronworksTranslator para traducir mensajes de chat entre jugadores de distintas regiones, aprovechando su conocimiento de jerga MMO y su bajo requisito de memoria (1,5 GB estimados).
- Localización de diálogos de NPC con registro controlado: mediante `Style:` se puede forzar el registro coreano adecuado (formal, informal, arcaico) para cada personaje, lo que resulta adecuado para equipos de localización de videojuegos.
- Traducción con terminología de dominio fija: con `Glossary:` se garantiza que nombres propios, ubicaciones y términos de juego se traduzcan siempre de forma idéntica, evitando inconsistencias en documentación y guiones.
- Despliegue en CPU o portátiles sin GPU dedicada: al ocupar aproximadamente 1,5 GB de RAM en Q8_0, puede ejecutarse con llama.cpp en equipos de gama baja, lo que lo hace viable para herramientas de escritorio.
- Traducción de conversaciones multi-turno con resolución de elipsis: el uso de `Context:` y `Previous:` permite traducir respuestas cortas ("Yes, go ahead!") manteniendo la coherencia referencial del diálogo.
- Servicio local de traducción vía API compatible con OpenAI: el tag `endpoints_compatible` permite exponerlo con `llama-server` y consumirlo desde aplicaciones existentes sin cambios de integración.
- Pretraducción automática de documentación de producto en cinco idiomas con revisión humana posterior, dado su rendimiento COMET-22 de 87,24.

## Benchmarks y rendimiento

Los datos publicados por el autor se midieron sobre el GGUF de distribución con decodificación greedy (temperatura 0,0; top_k 1; repeat_penalty 1,0; frequency_penalty 0,30; repeat_last_n 16).

| Benchmark | Anyder 1B v0.1 (Q8_0) | Anyder E2B v0.1 (Q5_K_M) | Anyder E4B v0.1 (Q6_K) |
|---|---:|---:|---:|
| Tamano | 1,00 GiB | 2,80 GiB | 5,07 GiB |
| FLORES+ spBLEU (20 dir. / no-EN-12) | 30,78 (25,71) | 31,42 (26,86) | 33,22 (28,72) |
| FLORES+ COMET-22 / Kiwi-XL | 87,24 / 75,97 | 87,60 / 76,90 | 88,21 / 77,96 |
| Gate 7 spBLEU / COMET-22 | 23,26 / 79,85 | 30,13 / 83,62 | 32,25 / 83,69 |
| Estilo 8 vias / S+G / Contexto | 72/80 / 24/24 / 10/16 | 76/80 / 24/24 / 13/16 | 74/80 / 24/24 / 13/16 |

| Prueba de estabilidad | Fallos / Total |
|---|---:|
| Suite conductual y coloquial de 7 puertas | 3 / 310 |
| Puerta 7, proteccion contra falsos disparadores | 0 / 18 |
| Puerta 7, trampas literales de jerga | 2 / 94 |
| FLORES+ 20 direcciones (4.000 frases) | 4 / 4.000 (0,100 %) |

No se han publicado resultados de benchmarks comparativos con modelos externos a la familia Anyder en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1,5 GB con la cuantización Q8_0 publicada.
- Cabe en cualquier GPU de consumo con al menos 2 GB de VRAM libre; también funciona en CPU sin GPU dedicada.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, A100, H100) puede ejecutarlo con holgura; el cuello de botella no será la memoria sino la latencia de generación.
- Opciones de despliegue: llama.cpp y `llama-server` (soporte nativo GGUF), Ollama, y cualquier endpoint compatible con la API de OpenAI gracias al tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | FLORES+ spBLEU | Licencia | Formato |
|---|---|---:|---:|---|---|
| Anyder 1B v0.1 | ~1B | no disponible | 30,78 | Gemma | GGUF Q8_0 |
| Anyder E2B v0.1 | no disponible | no disponible | 31,42 | Gemma | GGUF Q5_K_M |
| Anyder E4B v0.1 | no disponible | no disponible | 33,22 | Gemma | GGUF Q6_K |
| MiLMMT-46-1B-v1.0 (base) | ~1B | no disponible | no disponible | no disponible | safetensors |

No se dispone de datos de benchmarks de modelos externos a la familia Anyder en la informacion proporcionada para establecer una comparativa adicional.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en traducción: no es adecuado para generación de texto general, código, matemáticas ni razonamiento abierto.
- La licencia Gemma impone restricciones de uso comercial que deben revisarse en los términos oficiales de Google antes de un despliegue en producción.
- El rendimiento cae notablemente en la Puerta 7 (jerga y coloquial) respecto a los niveles E2B y E4B: 23,26 spBLEU frente a 30,13 y 32,25, lo que sugiere menor robustez en contextos de chat muy informal.
- La resolución de contexto conversacional es limitada: 10/16 aciertos frente a 13/16 en los niveles superiores.
- Solo se publica una cuantización Q8_0; no hay variantes Q4 o Q5 para entornos con menos de 1,5 GB disponibles.
- Riesgo de alucinación y de copia de la fuente: se documentan 3 fallos de tipo `lid_mismatch` por copia del texto origen en 4.000 frases.
- El prompt requiere un formato estricto de completación sin plantilla de chat y sin espacio final tras `{Target}:`; un uso incorrecto degrada la calidad.
- No se documentan sesgos específicos ni evaluación de sesgo en la información proporcionada.
- El modelo está optimizado para el dominio de Final Fantasy XIV; su comportamiento fuera de ese dominio no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/sappho192/anyder-1b-v0.1
- Modelo base: https://huggingface.co/xiaomi-research/MiLMMT-46-1B-v1.0
- Nivel Balanced: https://huggingface.co/sappho192/anyder-e2b-v0.1
- Nivel Quality: https://huggingface.co/sappho192/anyder-e4b-v0.1
- Repositorio de IronworksTranslator: https://github.com/sappho192/IronworksTranslator
