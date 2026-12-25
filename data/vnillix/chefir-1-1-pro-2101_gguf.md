# vnillix/Chefir-1.1-Pro-2101_gguf

## Resumen

Chefir-1.1-Pro 2101 es un modelo de lenguaje causal de tipo conversacional desarrollado por el usuario vnillix, construido como un fine-tune con LoRA (fusionado) sobre el backbone `Qwen/Qwen3.5-2B` y entrenado con supervisión sobre el corpus multilingüe `vnillix/ChefirDatasetV2`, compuesto por aproximadamente 1.000 pares pregunta-respuesta. La versión publicada en este repositorio es una conversión a formato GGUF (con cuantizaciones F16, Q8_0 y Q4_K_M) más un proyector multimodal F16 (`mmproj`) que habilita entrada de imágenes en llama.cpp y LM Studio.

El modelo pertenece a un proyecto de humor y parodia: su especialidad es generar razonamiento gramaticalmente fluido pero deliberadamente absurdo, con conocimiento profundo de la "lore" ficticia del universo Chefir (productos inventados, leyes de producción y personajes como Kunigor, Lisik o Lysichka) y soporte del lenguaje de programación ficticio iChefir#qwe. No es un modelo de propósito general: los benchmarks que publica el autor son mediciones internas específicas de dominio, no capacidades generales.

Su relevancia radica en dos aspectos: por un lado, demuestra el flujo completo de publicación de un fine-tune LoRA sobre una arquitectura Qwen3.5 de última generación con cuantización GGUF y soporte de visión; por otro, sirve como caso de estudio de modelos de nicho con personalidad controlada y datasets pequeños (~1.000 diálogos) sobre backbones de 2B parámetros con ventana nativa de 262.144 tokens y soporte de 201 idiomas según el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido (atención lineal + atención completa cada 4 capas), con codificador de visión |
| Parametros totales | 2,27B (incluye codificador de visión); 2B de texto |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | GGUF F16, Q8_0, Q4_K_M; proyector mmproj en F16 |
| Idiomas soportados | 201 según el autor; etiquetados: en, ru, zh, ko, ja, ar, fr, de, es, bg, cs, da, el, et, fi, ga, hr, hu, is, it, lt, lv, nl, no, pl, pt, ro, sk, sl, sv, uk, hi, bn |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repositorio de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo se apoya en el backbone `Qwen/Qwen3.5-2B`, con 24 capas y una combinación híbrida de atención lineal y atención completa (esta última cada cuatro capas). Usa atención con consultas agrupadas (GQA) con 8 cabezas de consulta y 2 de clave-valor, y una ventana de contexto nativa de 262.144 tokens. El fine-tune se realizó mediante LoRA fusionado sobre el modelo base, seguido de una etapa de ajuste supervisado (SFT) sobre `vnillix/ChefirDatasetV2`, un corpus de alrededor de 1.000 pares pregunta-respuesta multilingüe centrados en diálogo y en la lore ficticia del proyecto. No se documenta en la información disponible el uso de RLHF, DPO u otras etapas de alineación.

Una particularidad técnica relevante es que el modelo es multimodal de forma unificada: el repositorio incluye un proyector `Chefir-1-Pro-2B.F16-mmproj.gguf` que permite alimentar imágenes en llama.cpp y LM Studio. El ajuste con LoRA sobre el backbone base implica que el conocimiento adquirido está fuertemente sesgado hacia el dominio de conversación de BredDialogs ("SlovesniyPonos"), con una frase de cierre característica ("Drink Chefir and be healthy!" / "Пей чефир и будь здоров!").

## Capacidades

- Generación de texto conversacional multilingüe (en, ru, zh, ko, ja, ar, fr, de, es y decenas más).
- Persona de "absurdidad confiada": gramática fluida con lógica deliberadamente dislocada.
- Conocimiento de la lore del universo Chefir: productos ficticios (Chefir X Nano/Micro/Mini/Long/Ultra/Ultimate, iChefir Xe/X/Pro/Ultra), leyes de producción, licencia de la cooperación Chefirnya y personajes (Kunigor, Lisik, Lysichka, Oslik ЫАЫК, Alberto, Golana, John Aternos).
- Soporte del lenguaje de programación ficticio iChefir#qwe: declaración de variables (`chefir.bytilka`), salida (`chefir.visrat(@var)`), bucles (`chefirneo.govnokrat`) y reglas de importación/descarga de módulos.
- Entrada de imágenes mediante el proyector multimodal F16 en llama.cpp y LM Studio.
- Conversación multi-turno con ventana de contexto de 262.144 tokens.
- Compatibilidad con endpoints TGI (`text-generation-inference`, `endpoints_compatible`).
- No se documenta soporte de tool calling, agentes, modo de razonamiento explícito ni audio.

## Casos de uso

- Generación de personaje en aplicaciones de entretenimiento: el modelo puede interpretar un personaje coherente dentro de la lore Chefir en chats de larga duración gracias a su ventana de 262.144 tokens y a su entrenamiento específico en BredDialogs.
- Datos sintéticos para bromas y contenido satírico: útil para generar guiones, respuestas absurdas coherentes o publicaciones de ficción en varios idiomas a partir de un mismo prompt.
- Investigación sobre modelos de nicho: caso de estudio de cómo un fine-tune LoRA de ~1.000 ejemplos sobre un backbone de 2B adquiere una personalidad controlable sin perder fluidez gramatical.
- Pruebas de robustez ante alucinación controlada: el modelo alucina de forma predecible y deseable en su dominio, por lo que puede usarse para evaluar técnicas de detección de alucinaciones en condiciones controladas.
- Demo de multimodalidad en llama.cpp/LM Studio: con el mmproj F16 se puede probar entrada de imagen combinada con el personaje, útil para talleres o demo de despliegue local.
- Aplicaciones educativas de idiomas: su multilingüismo (en, ru, es, fr, de, etc.) permite generar diálogos de práctica con un tono lúdico; el modelo está etiquetado para 201 idiomas según el autor.
- Pipeline de generación de código ficticio: experimentos con el lenguaje iChefir#qwe para pruebas de parseo, editores y renderizado de sintaxis inventada.

## Benchmarks y rendimiento

Se han publicado mediciones internas, específicas de dominio, sobre tareas del universo Chefir. No son comparables con benchmarks generales (MMLU, HumanEval, GSM8K) y el autor no los presenta como tales.

| Tarea (medición interna) | Mejora de Chefir-1.1-Pro 2101 sobre Chefir-1-Pro |
|---|---|
| Generación de código | +189% |
| Escritura de texto | +34% |
| Test de alucinación | +8% |

La model card también menciona mejoras frente a Chefir-1-Lite: +1957% en generación de código, +407% en escritura de texto y +43% en el test de alucinación. Como el modelo Lite se basa en un núcleo Qwen3 de 0,6B, la diferencia se explica en gran medida por la escala del backbone. No se han publicado resultados de benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 1,3 GB, lo que refleja las cuantizaciones GGUF acompañadas del proyector F16, pero no se documenta VRAM medida ni throughput.
- GPU recomendadas: no documentadas por el autor. Por tamaño del backbone (2B parámetros), el modelo cabe con holgura en GPUs de consumo.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090 y similares; el tamaño exacto del peso en Q4_K_M no está confirmado en la información disponible.
- Opciones de despliegue: llama.cpp, LM Studio (con el mmproj para visión) y cualquier runtime compatible con GGUF; la model card etiqueta `text-generation-inference` y `endpoints_compatible`, por lo que también es compatible con TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Chefir-1.1-Pro 2101 | 2B (2,27B con visión) | 262.144 | Apache 2.0 | GGUF en HF | Fine-tune de Qwen3.5-2B; dominio de humor y lore ficticia |
| Chefir-1-Pro | 2B | No disponible | Apache 2.0 | Repositorio `vnillix/chefir-1-pro` | Predecesor directo; el 1.1-Pro mejora +189% en código, +34% en texto y +8% en alucinación |
| Chefir-1-Lite | 0,6B (Qwen3) | No disponible | No disponible | No disponible en la información | Escala menor; el 1.1-Pro mejora +1957% en código y +407% en texto |
| Qwen/Qwen3.5-2B | 2B | 262.144 | Apache 2.0 | HF | Modelo base generalista; el Chefir está especializado en un dominio de parodia |

No se dispone de comparativas frente a otros modelos de nicho de personalidad o humor en la información proporcionada.

## Limitaciones y advertencias

- Proyecto de humor y parodia: todos los "productos", "recetas" y "leyes de producción" descritos por el modelo son ficticios. El autor advierte explícitamente de que no se intente preparar ni consumir nada de lo que el modelo describa.
- Alucinación intencionada: el modelo está entrenado para "absurdidad confiada", por lo que fuera de su dominio puede producir respuestas inventadas con tono seguro. El test de alucinación es una métrica de dominio, no una garantía de fiabilidad general.
- Sesgo de dominio: el conocimiento adquirido se centra en BredDialogs y la lore Chefir; las capacidades generales dependen del backbone Qwen3.5-2B.
- Los benchmarks publicados (+189%, +34%, +8%) son mediciones internas sobre tareas específicas del dominio Chefir y no deben interpretarse como mejoras de capacidad general.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento, lo que limita su uso en pipelines de producción con integración de herramientas.
- Es un fine-tune LoRA fusionado sobre un backbone de 2B; para producción fuera de este nicho conviene evaluar directamente el modelo base Qwen3.5-2B.
- La afirmación de 201 idiomas procede del autor; el conjunto de datos de entrenamiento es de ~1.000 diálogos, por lo que la cobertura real por idioma no está verificada.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado pertenece al dominio de la parodia; conviene revisar su idoneidad para productos comerciales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vnillix/Chefir-1.1-Pro-2101_gguf
- Modelo base Chefir-1-Pro: https://huggingface.co/vnillix/chefir-1-pro
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset ChefirDatasetV2: https://huggingface.co/datasets/vnillix/ChefirDatasetV2
- Dataset BredDialogs: https://huggingface.co/datasets/vnillix/BredDialogs
