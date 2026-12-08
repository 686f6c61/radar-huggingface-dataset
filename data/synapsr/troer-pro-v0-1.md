# Synapsr/troer-pro-v0.1

## Resumen

Troer Pro v0.1 es un adaptador LoRA de traducción automática para bretón (en sus variantes peurunvan y gwenedeg/vannetais) y galó, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto centrado en tecnologías lingüísticas para lenguas celtas, y se construye sobre el modelo base google/madlad400-3b-mt, un transformer encoder-decoder de tipo T5 con 3.000 millones de parámetros. El adaptador en sí ocupa unos 0,4 GB en formato safetensors y se distribuye como un repositorio PEFT, de modo que requiere cargar el modelo base para funcionar.

El problema que aborda es la escasez de herramientas de traducción de calidad para lenguas minoritarias de Bretaña, especialmente para el galó y las variantes dialectales del bretón, que los traductores comerciales (Google Translate, DeepL) no cubren o cubren de forma deficitaria. La model card sitúa esta versión como «legacy/archived» y recomienda las versiones posteriores (Troer Max v0.5, Troer Pro v0.2, Troer Mini v0.2) para producción.

La relevancia de esta ficha es doble: documenta una aproximación práctica al ajuste fino de un modelo multilingüe grande (MADLAD-400) mediante LoRA para un dominio lingüístico muy específico, y sirve de referencia para evaluar la evolución del proyecto Synapsr. La licencia es Apache 2.0 tanto para el adaptador como, presumiblemente, para el modelo base.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), adaptador LoRA sobre google/madlad400-3b-mt |
| Parametros totales | 3.000 millones (modelo base MADLAD-400 3B); el adaptador LoRA añade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | br (bretón: peurunvan, gwenedeg/vannetais), gallo (gwenedeg/gallo), fr (francés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) aplicado sobre google/madlad400-3b-mt, un transformer encoder-decoder de la familia T5 con 3.000 millones de parámetros. MADLAD-400 es un modelo multilingüe entrenado sobre datos web masivos y diseñado para traducción automática en más de 400 lenguas, lo que proporciona una base sólida para el ajuste fino en lenguas de bajos recursos como el bretón y el galó. El adaptador se entrena para especializar el modelo base en el par br/fr y gallo/fr, incluyendo variantes dialectales (peurunvan estándar, gwenedeg/vannetais) y la variante galó de Alta Bretaña.

La información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; el pipeline es de traducción supervisada. La model card menciona un «Mega-Corpus v6» con 590.449 filas y un sistema de auditoría de fuga («LeakageFirewall») para garantizar que los conjuntos de evaluación no se solapen con el entrenamiento, lo que indica un cuidado metodológico en la evaluación más que detalles del entrenamiento. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Traducción automática bretón-francés y francés-bretón, con cobertura de la norma peurunvan y de la variante gwenedeg/vannetais.
- Traducción galó-francés y francés-galó (variante de Alta Bretaña).
- Manejo de mutaciones y sintaxis del bretón (la model card reporta una puntuación específica de fidelidad gramatical simbólica del 99,19 %).
- Traducción de terminología y topónimos (puntuación chrF++ de 60,45 en esa pista).
- Traducción de registros orales/radio (pista «Oral Radio / KLT», chrF++ 32,97).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión, audio); es un modelo especializado exclusivamente en traducción.
- Capacidades multilingües limitadas a los pares br/fr y gallo/fr.

## Casos de uso

- Traducción de documentación administrativa y pública al bretón: el adaptador puede integrarse en flujos de traducción de textos institucionales (formularios, avisos, webs municipales) donde se requiere la norma peurunvan, gracias a su chrF++ de 63,6 en esa variante.
- Localización de contenidos web y blogs en bretón y galó: útil para medios digitales bretones que publican en varias lenguas y necesitan traducciones rápidas con revisión humana posterior.
- Subtitulado y transcripción de radio en bretón: la pista «Oral Radio / KLT» (chrF++ 32,97) sugiere que puede asistir en la traducción de registros orales, aunque con calidad inferior a la del texto estándar, por lo que se recomienda revisión humana.
- Preservación y enseñanza del galó: al ser una de las pocas herramientas open source que cubre el galó (chrF++ 36,17), puede emplearse en materiales didácticos y proyectos de documentación lingüística.
- Investigación en traducción automática de bajos recursos: sirve como línea base reproducible (licencia Apache 2.0, adaptador pequeño de 0,4 GB) para experimentos de ajuste fino con LoRA sobre MADLAD-400 en lenguas celtas.
- Traducción de correspondencia y atención al ciudadano en bretón: integrable en sistemas de gestión documental que necesiten convertir comunicaciones fr→br o br→fr con contexto limitado, dado que el modelo base T5 maneja secuencias de longitud moderada.
- Evaluación comparativa de traductores: su conjunto de benchmarks auditado (BrezhBench v1, BOUQuET) permite usarlo como referencia en estudios comparativos frente a Google Translate, OPAB, Apertium o DeepL.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index). Conjunto BrezhBench v1 Audited Multi-Dialect Suite (48 ítems, 6 pistas, sin fuga de datos):

| Metrica | Valor |
|---|---|
| chrF++ (global, 6 pistas, 48 ítems) | 49,3 |
| BLEU (global, 6 pistas, 48 ítems) | 26,81 |
| Fidelidad gramatical simbólica | 99,19 |
| chrF++ (solo bretón, 40 ítems) | 51,69 |
| chrF++ (peurunvan estándar) | 63,6 |
| chrF++ (mutaciones y sintaxis) | 75,01 |
| chrF++ (oral radio / KLT) | 32,97 |
| chrF++ (vannetais/gwenedeg) | 29,39 |
| chrF++ (terminología y topónimos) | 60,45 |
| chrF++ (galó, Alta Bretaña) | 36,17 |

La model card incluye además una comparativa frente a herramientas comerciales y open source en el mismo conjunto de 48 ítems (datos del autor): Portail OPAB éd. 2026 (54,29 chrF++ global), Google Translate (50,09), Troer Pro v0.2 (50,02), Troer Mini v0.2 (48,44), lgrobol M2M-100 418M (30,08), TranslateGemma-12B base (30,02), Google MADLAD-400 3B (26,73) y Apertium (12,63). En el benchmark internacional BOUQuET-200, la model card solo muestra parcialmente la tabla (Portail OPAB: 48,6 chrF++ global); no se dispone del valor completo de Troer Pro v0.1 en ese conjunto.

## Requisitos de hardware

- El adaptador LoRA ocupa ~0,4 GB, pero requiere cargar el modelo base MADLAD-400 3B (unos 6 GB en fp16, ~12 GB en fp32) para la inferencia.
- VRAM estimada: ~6-7 GB en fp16 para el modelo base más el adaptador; ~3-4 GB con cuantización de 8 bits; ~2 GB con cuantización de 4 bits (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para throughput alto en producción; RTX 4090, RTX 3090 o RTX 4080 para uso en estación de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM en fp16 (RTX 3060 Ti/3070 en adelante), y en 4-6 GB con cuantización.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre el modelo base), vLLM (si soporta T5/MADLAD-400), TGI, y conversión a GGUF para llama.cpp/Ollama (no documentada por el autor; requeriría conversión manual).
- Latencia y throughput: no disponibles en la información proporcionada. La model card de Troer Mini v0.2 menciona 0,04 s/frase en GPU y tiempo real en CPU para el modelo de 484M, pero no se aportan cifras para Troer Pro v0.1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | chrF++ global (BrezhBench 48) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Troer Pro v0.1 | 3B (base) + LoRA | no disponible | 49,3 | Apache 2.0 | Hugging Face (PEFT) |
| Google MADLAD-400 3B (base) | 3B | no disponible | 26,73 | Apache 2.0 | Hugging Face |
| lgrobol/m2m100_418M_br_fr | 418M | no disponible | 30,08 (solo BR→FR) | no disponible | Hugging Face |
| Troer Mini v0.2 | 484M | no disponible | 48,44 | MIT | Hugging Face |
| Portail OPAB éd. 2026 | propietario | no disponible | 54,29 | propietario | niverel.brezhoneg.bzh |
| Google Translate | propietario | no disponible | 50,09 | propietario | cloud |

Los datos de la comparativa proceden de la model card del autor y no han sido verificados de forma independiente. Troer Pro v0.1 supera claramente a su modelo base (MADLAD-400 3B) y a M2M-100 418M, pero queda por debajo de la herramienta institucional OPAB y de Google Translate en el conjunto global, y por debajo de las versiones posteriores del propio proyecto (Troer Pro v0.2: 50,02; Troer Max v0.5: 59,42).

## Limitaciones y advertencias

- Versión legacy: la model card indica explícitamente que v0.1.2 está archivada y recomienda Troer Max v0.5, Troer Pro v0.2 o Troer Mini v0.2 para producción.
- Calidad desigual por variante: el rendimiento cae notablemente en vannetais/gwenedeg (chrF++ 29,39) y en oral radio/KLT (32,97), frente al peurunvan estándar (63,6). No es adecuado para traducción de alta calidad en esas variantes sin revisión humana.
- Cobertura limitada del galó: chrF++ de 36,17, la pista más baja del conjunto; el galó sigue siendo una lengua de muy bajos recursos.
- Riesgo de alucinación y errores gramaticales en textos largos o dominios no vistos; la puntuación de fidelidad gramatical simbólica (99,19) se refiere a un test específico y no garantiza corrección general.
- Sesgos: no documentados por el autor; al entrenarse sobre corpus web y institucionales, puede heredar sesgos de esas fuentes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base (MADLAD-400 3B, Apache 2.0 según la información disponible) y de los datos de entrenamiento.
- Requiere cargar el modelo base de 3B, por lo que no es un artefacto autónomo; el adaptador solo no funciona.
- No dispone de soporte de tool calling, agentes ni multimodalidad; su uso está restringido a traducción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-pro-v0.1
- Modelo base: https://huggingface.co/google/madlad400-3b-mt
- Versión recomendada Troer Max v0.5: https://huggingface.co/Synapsr/troer-max-v0.5
- Versión recomendada Troer Pro v0.2: https://huggingface.co/Synapsr/troer-pro-v0.2
- Versión recomendada Troer Mini v0.2: https://huggingface.co/Synapsr/troer-mini-v0.2
- Perfil del autor: https://huggingface.co/Synapsr
- Dataset BOUQuET (Meta/Mozilla): https://huggingface.co/datasets/facebook/bouquet
- Portal Numérique OPAB: https://niverel.brezhoneg.bzh
- Modelo comparable lgrobol/m2m100_418M_br_fr: https://huggingface.co/lgrobol/m2m100_418M_br_fr
- Repositorio de evaluación del autor (referenciado en la model card): eval/benchmark_competitors_48.json y eval/benchmark_bouquet_200.json (rutas relativas dentro del repositorio del modelo)
