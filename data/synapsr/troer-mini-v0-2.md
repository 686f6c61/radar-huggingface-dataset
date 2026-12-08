# Synapsr/troer-mini-v0.2

## Resumen

Troer Mini v0.2 es un modelo de traducción automática neuronal especializado en bretón (incluyendo las variantes gwenedeg/vannetais y el estándar peurunvan) y gallo, con el francés como lengua pivote. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas celtas y minorizadas. El modelo parte de `facebook/m2m100_418M` y del ajuste fino `lgrobol/m2m100_418M_br_fr`, sobre el que se aplica un ajuste adicional con un corpus propio y preferencias (CPO) para mejorar la fidelidad gramatical y terminológica.

Con 483.906.560 parámetros reales (ficheros safetensors), un paquete de unos 976 MB y licencia MIT, está pensado para despliegue ligero en CPU y GPU de consumo, con latencias del orden de centésimas de segundo por frase. Su relevancia radica en cubrir un par de lenguas con muy poca cobertura en los sistemas comerciales: DeepL y NLLB-200 no soportan bretón, y Google Translate no cubre gallo. Troer Mini ofrece una alternativa local, reproducible y de pesos abiertos.

La versión v0.2.3 se presenta como la release de producción recomendada de la familia Troer, con evaluación sobre un conjunto auditado sin fuga de datos (BrezhBench v1) y sobre el benchmark internacional BOUQuET de Meta/Mozilla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder seq2seq (M2M-100) |
| Parametros totales | 483.906.560 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | br (bretón, incluye gwenedeg/vannetais y peurunvan), gallo, fr (francés) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de tipo seq2seq heredado de M2M-100 418M, una arquitectura multilingüe con atención completa y vocabulario compartido. Sobre la base `facebook/m2m100_418M` se parte del ajuste fino bretón-francés `lgrobol/m2m100_418M_br_fr` y se aplica un entrenamiento adicional de todos los parámetros con un corpus propio (referido en la model card como Mega-Corpus v6, de 590.449 filas) y una etapa de optimización de preferencias (CPO) orientada a fidelidad gramatical y terminológica.

La model card destaca un control de fuga de datos mediante una herramienta denominada LeakageFirewall, que audita que ninguna de las 200 frases del conjunto de evaluación BOUQuET ni las 48 de BrezhBench v1 aparezcan en el corpus de entrenamiento. No se detalla el número exacto de tokens de entrenamiento ni la composición completa del dataset más allá de esa cifra de filas.

## Capacidades

- Traducción bidireccional bretón-francés y gallo-francés.
- Cobertura de variantes del bretón: estándar peurunvan, gwenedeg/vannetais y registros orales (KLT, radio).
- Manejo de mutaciones consonánticas y sintaxis bretona, con una métrica específica de fidelidad gramatical simbólica del 95,95 %.
- Traducción de terminología y topónimos.
- Ejecución en CPU y GPU de consumo con latencia muy baja (del orden de 0,04 s según la model card).
- No se documentan capacidades de tool calling, agentes, visión ni audio: es un modelo exclusivamente de traducción texto a texto.

## Casos de uso

- Traducción de contenidos institucionales bretón-francés: digitalización de documentación administrativa y señalética bilingüe, aprovechando la cobertura del estándar peurunvan (chrF++ 66,07 en esa pista).
- Subtitulado y transcripción de radio en bretón oral (KLT): el modelo obtiene chrF++ 51,99 en la pista de radio oral, lo que lo hace útil para preprocesar audio transcrito antes de su publicación.
- Atención al ciudadano en bretón: integración en formularios o chatbots de oficinas públicas que necesiten responder en bretón y francés con un modelo local sin dependencia de la nube.
- Traducción de prensa y blogs locales: pipelines de publicación que conviertan artículos del francés al bretón o al gallo, con revisión humana posterior dado el menor rendimiento en gallo (chrF++ 26,52).
- Preservación y estudio lingüístico: generación de pares de traducción para corpus paralelos, análisis de mutaciones y comparación de variantes dialectales gracias a las pistas específicas de evaluación.
- Despliegue en dispositivos sin GPU: al caber en CPU y ocupar menos de 1 GB, puede ejecutarse en servidores modestos, portátiles o entornos de borde para traducción en tiempo real.
- Localización de software y aplicaciones móviles al bretón: al ser MIT y ligero, se puede integrar en aplicaciones de escritorio o móviles sin coste de licencia.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, según el campo `verified: false` del model-index).

BrezhBench v1 (48 ítems, 6 pistas, sin fuga):

| Metrica | Valor |
|---|---:|
| chrF++ global (48 ítems) | 48,44 |
| BLEU global | 30,28 |
| Fidelidad gramatical simbólica | 95,95 |
| chrF++ bretón (40 ítems) | 52,46 |
| chrF++ peurunvan (estándar) | 66,07 |
| chrF++ mutaciones y sintaxis | 47,95 |
| chrF++ radio oral / KLT | 51,99 |
| chrF++ gwenedeg/vannetais | 33,04 |
| chrF++ terminología y topónimos | 58,24 |
| chrF++ gallo | 26,52 |

BOUQuET (bre_Latn ↔ fra_Latn, test-200, 8 dominios, 0 % solapamiento):

| Metrica | Valor |
|---|---:|
| chrF++ global (200) | 34,80 |
| BLEU global (200) | 13,49 |
| chrF++ br → fr | 42,17 |
| chrF++ fr → br | 26,79 |

Comparativa en BrezhBench v1 (chrF++ global sobre 48 ítems) según la model card:

| Solución | Global 48 | Bretón 40 | Gallo |
|---|---:|---:|---:|
| Troer Max v0.4 (12B) | 63,73 | 68,74 | 36,4 |
| Portail OPAB (éd. 2026) | 54,29 | 62,11 | N/A |
| Google Translate | 50,09 | 57,30 | N/A |
| Troer Pro v0.2 (3B) | 50,02 | 52,60 | 35,8 |
| Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | N/A |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | N/A |
| Apertium | 12,63 | 14,71 | N/A |

## Requisitos de hardware

- VRAM estimada: alrededor de 1 GB en fp16 (484 M de parámetros) y en torno a 2 GB en fp32; el paquete del repositorio ocupa 976 MB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; funciona en RTX 4090, A100 o H100, aunque el modelo es lo bastante pequeño para no necesitarlas.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja (GTX 1650, RTX 3050) e incluso en CPU.
- Opciones de despliegue: transformers con `M2M100ForConditionalGeneration`, pipeline de traducción; también es compatible con endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte de GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: la model card indica 0,04 s por inferencia en el entorno de referencia; no se especifican más detalles de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ BrezhBench (global) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Troer Mini v0.2 | 484 M | no disponible | 48,44 | MIT | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418 M | no disponible | 30,08 | no disponible | Hugging Face |
| Google MADLAD-400 3B | 3 B | no disponible | 26,73 | no disponible | Pesos abiertos |
| TranslateGemma-12B (base) | 12 B | no disponible | 30,02 | no disponible | Pesos abiertos |

Troer Mini supera claramente a su base directa y a modelos mucho mayores en zero-shot sobre el conjunto auditado, aunque queda por debajo de sistemas institucionales como el Portail OPAB y de Google Translate en la métrica global. Su ventaja principal es el tamaño, la licencia MIT y la cobertura del gallo, que los sistemas comerciales no ofrecen.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; conviene tratarlos con cautela.
- El rendimiento en gallo es notablemente inferior (chrF++ 26,52) y también cae en gwenedeg/vannetais (33,04) frente al estándar peurunvan (66,07).
- La dirección fr → br (chrF++ 26,79 en BOUQuET) es bastante más débil que br → fr (42,17), por lo que la generación hacia bretón requiere revisión humana.
- No se documenta la longitud máxima de contexto soportada; el modelo hereda las limitaciones de M2M-100 y puede degradarse con frases muy largas.
- Riesgo de alucinación y de traducciones literales en terminología especializada; la fidelidad gramatical alta no garantiza precisión semántica.
- Sesgos potenciales derivados del corpus de entrenamiento (mayoritariamente institucional y de dominio público), con posible infrarepresentación de registros coloquiales o de variedades dialectales minoritarias.
- Licencia MIT: permite uso comercial sin restricciones, pero no hay garantía del autor sobre la calidad en producción.
- No soporta tool calling, agentes ni multimodalidad; es exclusivamente traducción de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v0.2
- Repositorio de la versión v0.2.3: https://huggingface.co/Synapsr/troer-mini-v0.2/tree/v0.2.3
- Perfil del autor: https://huggingface.co/Synapsr
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Ajuste fino previo: https://huggingface.co/lgrobol/m2m100_418M_br_fr
- Dataset BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Portail Numérique OPAB: https://niverel.brezhoneg.bzh
