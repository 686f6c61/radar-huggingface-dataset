# Synapsr/troer-mini-v2

## Resumen

Troer Mini v0.2 es un modelo de traducción automática neuronal especializado en las lenguas celtas de Bretaña: bretón (en sus variedades peurunvan, KLT y gwenedeg/vannetais) y galó, en ambas direcciones con el francés. Lo desarrolla Synapsr, un proyecto centrado en traducción automática para lenguas minoritarias, y se presenta como la versión de producción recomendada (v0.2.3) de su familia Troer. El modelo parte de `facebook/m2m100_418M`, afinado posteriormente por `lgrobol/m2m100_418M_br_fr`, y sobre esa base Synapsr aplica un ajuste fino completo con preferencias (CPO) orientado a fidelidad gramatical y dialectal.

Con 483,9 millones de parámetros y un paquete de unos 976 MB, el modelo está pensado para inferencia rápida en CPU y GPU de consumo, con licencia MIT completa. Su relevancia radica en cubrir un hueco que los traductores comerciales no atienden: Google Translate y DeepL no soportan galó, y NLLB-200 no cubre estas lenguas. Troer Mini compite directamente con el modelo base de lgrobol y con alternativas mucho más grandes, obteniendo métricas superiores en la suite auditada BrezhBench v1 y en el benchmark internacional BOUQuET.

La propuesta es, por tanto, un traductor pequeño, local y de código abierto, con soporte explícito de dialectos y de una lengua sin tradición en sistemas comerciales, adecuado para despliegues institucionales, editoriales y de investigación en Bretaña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), basada en M2M-100 |
| Parametros totales | 483.906.560 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el autor menciona ejecucion en CPU y formato safetensors |
| Idiomas soportados | bretón (peurunvan, KLT, gwenedeg/vannetais), galó, francés |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

Troer Mini v0.2 es un modelo seq2seq de tipo transformer encoder-decoder heredado de M2M-100 418M, con 483,9 millones de parámetros totales. Sobre la base `facebook/m2m100_418M` se apoya el ajuste intermedio de `lgrobol/m2m100_418M_br_fr`, y Synapsr realiza un ajuste fino completo (full-parameter) con un paso de optimización de preferencias (CPO) documentado en las etiquetas del modelo. El objetivo declarado es mejorar la fidelidad gramatical y la cobertura dialectal, no solo la fluidez superficial.

El autor reporta que el entrenamiento usa un corpus propio denominado Mega-Corpus v6 (590.449 filas auditadas) y que la evaluación se ha realizado con un cortafuegos de fuga (`LeakageFirewall`) para garantizar cero solapamiento entre entrenamiento y test. La model card menciona además técnicas de decodificación y ajuste como TEaR-v2 en la variante Max, aunque no se detalla su aplicación concreta en la versión Mini. No se especifica el número exacto de tokens de entrenamiento ni la composición detallada del dataset más allá de la mención al corpus y a las fuentes de evaluación.

## Capacidades

- Traducción bidireccional bretón-francés, incluyendo las variedades peurunvan (estándar), KLT y gwenedeg/vannetais.
- Traducción bidireccional galó-francés, una combinación raramente cubierta por sistemas comerciales.
- Generación de texto seq2seq orientada a traducción, con fidelidad a mutaciones y sintaxis del bretón (métrica específica de mutaciones y sintaxis reportada).
- Manejo de terminología y topónimos, con una métrica dedicada en la suite de evaluación.
- Inferencia en CPU y GPU, con tiempos de aproximadamente 0,04 s por segmento según el autor.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción de documentación institucional y administrativa: el modelo puede traducir textos oficiales del francés al bretón estándar (peurunvan) con alta fidelidad gramatical, adecuado para ayuntamientos, consejos regionales y organismos públicos que necesitan publicar en bretón sin depender de servicios en la nube.
- Localización de sitios web y aplicaciones: por su tamano (484M) y velocidad en CPU, puede integrarse en un servicio de traducción on-premise que traduzca dinámicamente contenidos CMS al bretón o al galó, manteniendo los datos en infraestructura propia.
- Subtitulado y transcripción de medios audiovisuales: la variante KLT/oral radio tiene una métrica específica (chrF++ 51,99), lo que lo hace util para traducir entrevistas y programas de radio en bretón oral transcrito.
- Preservación y edición de patrimonio lingüístico: traducción de textos literarios, inscripciones y materiales etnográficos, con soporte de terminología y topónimos que ayuda a mantener consistencia en nombres propios.
- Investigación en lingüística computacional: como modelo abierto y reproducible con licencia MIT, sirve de base para experimentos de traducción de lenguas de bajos recursos, análisis de mutaciones y evaluación de dialectos.
- Atención al ciudadano en bretón: integración en chatbots o formularios de contacto que permitan a los usuarios escribir en bretón o galó y recibir respuesta en francés, o viceversa, con un modelo local y de bajo coste.
- Traducción de material educativo: generación de versiones en bretón de guías didácticas y materiales escolares, aprovechando la cobertura de terminología y la fidelidad sintáctica.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| BrezhBench v1 (48 items, 6 tracks) | chrF++ global | 48,44 |
| BrezhBench v1 | BLEU global | 30,28 |
| BrezhBench v1 | Fidelidad gramatical simbolica | 95,95 |
| BrezhBench v1 (solo bretón, 40 items) | chrF++ | 52,46 |
| BrezhBench v1 (peurunvan) | chrF++ | 66,07 |
| BrezhBench v1 (mutaciones y sintaxis) | chrF++ | 47,95 |
| BrezhBench v1 (oral radio / KLT) | chrF++ | 51,99 |
| BrezhBench v1 (vannetais/gwenedeg) | chrF++ | 33,04 |
| BrezhBench v1 (terminologia y toponimos) | chrF++ | 58,24 |
| BrezhBench v1 (galo) | chrF++ | 26,52 |
| BOUQuET (200 frases, 8 dominios) | chrF++ global | 34,8 |
| BOUQuET | BLEU global | 13,49 |
| BOUQuET (BR -> FR) | chrF++ | 42,17 |
| BOUQuET (FR -> BR) | chrF++ | 26,79 |

Comparativa declarada por el autor en BrezhBench v1 (chrF++ global sobre 48 items):

| Solucion | Global 48 | Breton 40 | Galo |
|---|---:|---:|---:|
| Synapsr Troer Max v0.4 (12B) | 63,73 | 68,74 | 36,4 |
| Portail OPAB (ed. 2026) | 54,29 | 62,11 | no disponible |
| Google Translate | 50,09 | 57,30 | no disponible |
| Synapsr Troer Pro v0.2 (3B) | 50,02 | 52,60 | 35,8 |
| Synapsr Troer Mini v0.2 (484M) | 48,44 | 52,46 | 26,5 |
| lgrobol M2M-100 418M | 30,08 | 31,61 | no disponible |
| TranslateGemma-12B (base) | 30,02 | 30,31 | 28,4 |
| Google MADLAD-400 3B | 26,73 | 26,65 | no disponible |
| Apertium | 12,63 | 14,71 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en precision completa (fp32) para los 484M de parametros, y menos de 1 GB en fp16 o cuantizacion de 8 bits. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); tambien funciona en CPU sin GPU dedicada, que es el escenario destacado por el autor.
- Cabe en GPU de consumo: si, en todas las GPU modernas, e incluso en dispositivos moviles segun el autor.
- Opciones de despliegue: transformers (libreria nativa), y por compatibilidad con safetensors, tambien pipelines de traduccion estandar. No se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: el autor declara aproximadamente 0,04 s por segmento en CPU, lo que lo hace adecuado para servicios de baja latencia sin acelerador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cobertura | Rendimiento (BrezhBench chrF++ global) |
|---|---|---|---|---|---|
| Troer Mini v0.2 | 484M | no disponible | MIT | br, gwenedeg, galo, fr | 48,44 |
| lgrobol/m2m100_418M_br_fr | 418M | no disponible | no disponible | br -> fr | 30,08 |
| Synapsr Troer Pro v0.2 | 3B | no disponible | Apache-2.0 | br, galo, fr | 50,02 |
| Google MADLAD-400 3B | 3B | no disponible | no disponible | multilingue, sin galo | 26,73 |
| TranslateGemma-12B (base) | 12B | no disponible | no disponible | multilingue | 30,02 |

Troer Mini ofrece el mejor equilibrio entre tamano y rendimiento en su categoria: supera a modelos mucho mayores como MADLAD-400 3B o TranslateGemma-12B en esta tarea especifica, y solo queda por detras de sus hermanos mayores de la familia Troer (Pro y Max) y del portal institucional OPAB, que es un servicio en la nube propietario.

## Limitaciones y advertencias

- El rendimiento en galo es notablemente inferior al del bretón (chrF++ 26,52 frente a 52,46), por lo que su uso en produccion para galo debe validarse con revision humana.
- La variedad vannetais/gwenedeg obtiene chrF++ 33,04, muy por debajo del peurunvan (66,07); la calidad es desigual entre dialectos.
- La direccion frances-bretón (chrF++ 26,79 en BOUQuET) es claramente mas debil que bretón-frances (42,17), lo que puede afectar a flujos de traduccion inversa.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en la model card).
- Riesgo de alucinacion y de errores en terminologia especializada, aunque el modelo reporta una metrica especifica de terminologia y toponimos.
- No se documentan sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- La licencia MIT permite uso comercial sin restricciones, pero conviene revisar la procedencia del corpus de entrenamiento (Mega-Corpus v6) por posibles derechos de terceros.
- El modelo esta disenado exclusivamente para traduccion; no soporta tareas generativas generales, tool calling ni agentes.
- No se especifica la longitud maxima de contexto, lo que limita la planificacion de documentos largos sin fragmentacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Synapsr/troer-mini-v2
- Perfil del autor: https://huggingface.co/Synapsr
- Version v0.2 recomendada: https://huggingface.co/Synapsr/troer-mini-v0.2
- Modelo base: https://huggingface.co/facebook/m2m100_418M
- Modelo intermedio: https://huggingface.co/lgrobol/m2m100_418M_br_fr
- Dataset de evaluacion BOUQuET: https://huggingface.co/datasets/facebook/bouquet
- Portal OPAB (referencia institucional): https://niverel.brezhoneg.bzh
