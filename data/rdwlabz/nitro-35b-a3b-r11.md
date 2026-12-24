# RDWLabz/Nitro-35B-A3B-R11

## Resumen

Nitro-35B-A3B-R11 es un fine-tune de tipo LoRA del modelo Egzakta/Kvark-Sparkle-2.0-35B-A3B, un MoE disperso de Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo publica RDW Labz y el repositorio actúa como model card y registro de evaluación: no aloja pesos. El modelo combina un tronco de lenguaje de 40 capas (30 Gated DeltaNet de atención lineal y 10 de atención indexada/completa) con un codificador de visión de 27 capas y una tabla de embeddings n-gram PLE de 20,5B parámetros heredada del modelo base.

La relevancia de R11 radica en que el autor lo empaqueta dentro de un stack de servicio propio (RDW Strata, motor Rust con decodificación especulativa DFlash2, caché KV en INT8 y bancos de adaptadores especialistas) y publica métricas internas que sitúan el sistema enrutado en un 74,08% frente al 67,21% del checkpoint en modo greedy sobre el arnés eval150. El autor reporta 420,9 tokens/s en un único stream sobre una RTX 5090 con contexto de 262.144 tokens, aunque ninguna de esas cifras procede de un leaderboard público.

La licencia es propietaria (RDW Commercial License 1.0) sobre porciones upstream Apache-2.0, el idioma declarado es únicamente inglés y la modalidad es image-text-to-text. Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, pensado para quien quiera desplegar el stack Stratas completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration (`qwen4_moe`), MoE disperso con 40 capas: 30 Gated DeltaNet (atención lineal) + 10 de atención indexada/completa |
| Parametros totales | 35B (más tabla PLE de 20,5B en RAM de host) |
| Parametros activos | 3B por token (256 expertos enrutados, 8 activos + 1 compartido por capa) |
| Longitud de contexto | 262.144 tokens servidos (incluye reserva de 8 tokens) |
| Tipos de cuantizacion | Backend IQ CUDA en el motor RDWQwen4; fallback GGUF con runtimes tipo llama.cpp; no se detallan niveles concretos de cuantización |
| Idiomas soportados | Inglés (`en`) únicamente |
| Licencia | RDW Commercial License 1.0 (`other`, upstream Apache-2.0) |
| Formato de pesos | No disponible: el repositorio no aloja pesos; el motor de referencia usa backend Qwen4_fast IQ sobre safetensors y hay fallback GGUF |
| Tamano oculto | 2048 (16 cabezas de atención, head_dim 256, 2 cabezas KV) |
| Vocabulario | 248.320 tokens |
| Vision | Codificador de 27 capas, patch 16; entrada de imagen y vídeo muestreado |
| Cabezas extra | Cabeza MTP; cabeza borrador DFlash2 (`Qwen4-35B-A3B-Dflash2`) |
| Modelo base | Egzakta/Kvark-Sparkle-2.0-35B-A3B (Apache-2.0), derivado de Qwen4-35B-A3B |
| Profesor de datos | DeepSeek-V4.1-Flash-1214 (MIT) |

## Arquitectura y entrenamiento

El tronco es un transformer híbrido lineal: 40 capas donde 30 son Gated DeltaNet (atención lineal con estado recurrente) y 10 mantienen atención indexada o completa. El MoE tiene 256 expertos enrutados por capa con activación top-8 más un experto compartido, lo que da 3B activos sobre 35B totales; el tamaño oculto es 2048 con 16 cabezas y 2 cabezas KV. La tabla PLE de 20,5B parámetros n-gram se inserta en la capa 2 y se mantiene en RAM de host, no en VRAM. El codificador de visión de 27 capas procesa parches de 16 píxeles y admite imagen y vídeo muestreado.

R11 es un LoRA de rango 64 y alpha 128 aplicado al tronco de lenguaje, entrenado sobre trazas de razonamiento y de uso de herramientas verificadas por otros modelos y generadas en parte con DeepSeek-V4.1-Flash-1214 como profesor. El entrenamiento consumió 160 pasos, 5.477 secuencias y 6.924.255 tokens, con 57.016.320 parámetros entrenables y una pérdida final de 0,1464. Expertos, routers, codificador de visión, cabeza MTP y tabla PLE se heredan sin cambios del modelo base. Sobre el checkpoint se publican además adaptadores especialistas (bancos LoRA) para conmutación de habilidad, selección de herramientas, enrutado de peticiones, extracción de cláusulas contractuales, consulta de directorios de empresa, código Python y matemáticas/ciencias, que solo tienen sentido dentro del motor Strata.

## Capacidades

- Generación de texto y razonamiento en cadenas verificadas por trazas de entrenamiento (modo alto esfuerzo disponible en los carriles de matemáticas y ciencias).
- Comprensión de imagen y vídeo muestreado mediante codificador de visión de 27 capas en modalidad image-text-to-text.
- Selección de herramientas a partir de un catálogo (`portable`, 97,62 sobre 84 casos internos) y enrutado de peticiones (`route`, 98,67 sobre 75 casos).
- Conmutación entre habilidades (`switch`, 100 sobre 140 casos).
- Extracción de cláusulas contractuales (`cuad`, 64,45 de token F1 en 48 casos).
- Generación de código Python verificado mediante ejecución (`python09`, 90 sobre 20 casos ejecutables).
- Matemáticas y ciencia de opción múltiple en carriles de alto esfuerzo (86,67 y 85 sobre 15 y 20 casos).
- Decodificación especulativa DFlash2 y uso de cabeza MTP en el motor de referencia.
- Contexto largo de 262.144 tokens con caché KV en INT8.
- No hay soporte declarado de audio ni de idiomas distintos del inglés.

## Casos de uso

- Atención al cliente de nivel técnico en inglés: la ventana de 262.144 tokens permite arrastrar historiales extensos y documentación, y el carril `route` (98,67 interno) delega la petición al submodelo adecuado por tipo de consulta.
- Automatización de agentes con herramientas: el carril `portable` (97,62 sobre 84 casos de selección de herramientas desde catálogo) es adecuado para enrutar peticiones a APIs concretas dentro de un pipeline agéntico, con la advertencia de que esos números son internos del autor.
- Revisión documental de contratos en inglés: el carril `cuad` extrae cláusulas con 64,45 de token F1, valor suficiente para un pre-filtrado que después revise un humano, no para decisión automática.
- Asistencia de programación en Python dentro de CI/CD: el carril `python09` puntuó 90 sobre 20 casos ejecutables; el modelo encaja como generador que se valida con ejecución real antes de fusionar cambios.
- Análisis de documentación con imágenes: el codificador de visión de 27 capas permite procesar capturas de pantalla, diagramas o fotogramas de vídeo muestreado junto a texto en la misma petición.
- Enrutado de peticiones en un gateway LLM propio: integrado en el frontend HTTP compatible con OpenAI del motor Strata, el modelo puede decidir a qué especialista o modelo externo mandar cada entrada, reportando la decisión en la cabecera `x-nitro-adapter`.
- Evaluación comparativa reproducida internamente: para equipos que quieran replicar el arnés eval150, el modelo sirve de línea base (67,21% ponderado, 99/150 sin ponderar) frente a Qwen4-35B-A3B (67,50%, 99/150).

## Benchmarks y rendimiento

Todas las cifras son mediciones internas de RDW Labz; ninguna es resultado de leaderboard público. El modelo nunca se ha comparado con MMLU, HumanEval o GSM8K en la información disponible.

| Prueba | Resultado | Contexto de medición |
|---|---|---|
| Live Hybrid replay | 87,76/100 ponderado por ejemplo (75,81 de media por carril) | Replay interno de 450 casos, 18 dic 2026 |
| Peer scorecard | 91,11/100 compuesto equiponderado, 81/90 correctos | Comparativa entre pares de tres dominios, 90 casos, 18 dic 2026 |
| eval150 | 67,21% ponderado, 99/150 sin ponderar | Arnés interno de 150 ítems, 22 dic 2026; Qwen4-35B-A3B de fábrica da 67,50%, 99/150 |
| Sistema con especialistas enrutados | 74,08% frente a 67,21% de R11 greedy | Mismo arnés eval150 |
| bench2 screen | 27/28 con enrutado por categoría semántica; 25/28 por defecto | Suite interna de cribado de 28 tareas, 24 dic 2026 |
| Velocidad de decodificación | 420,9 tokens/s en un stream | Una RTX 5090 (32 GB), motor Rust RDW Strata, contexto de 262.144 tokens |
| Carril `switch` | 100 | 140 casos |
| Carril `portable` | 97,62 | 84 casos |
| Carril `route` | 98,67 | 75 casos |
| Carril `cuad` | 64,45 token F1 | 48 casos |
| Carril `company` | 35,71 | 28 casos; el carril más débil |
| Carril `python09` | 90 | 20 casos ejecutables |
| Carriles `math` y ciencia | 86,67 y 85 | 15 y 20 casos |

## Requisitos de hardware

- El autor no publica tamaños de fichero ni cuantizaciones concretas; para un MoE de 35B totales, la estimación de VRAM depende de la cuantización elegida y no está verificada por el autor.
- La tabla PLE de 20,5B parámetros vive en RAM de host en el motor de referencia, por lo que se necesita RAM de sistema adicional a la VRAM.
- Configuración de referencia medida: una RTX 5090 de 32 GB sustenta 262.144 tokens de contexto y 420,9 tokens/s en un único stream.
- No se reportan números para A100, H100 ni otras GPU; no disponible.
- No se indica si cabe en GPU de consumo con pesos completos en precisión nativa; sí cabe en RTX 5090 según la medición del autor, mediada por su motor y su cuantización IQ.
- Despliegue recomendado: motor nativo Rust RDW Strata (`rdwqwen4`, stack RDW Hybrid), con backend CUDA Qwen4_fast IQ, especulación DFlash2, caché KV INT8 y frontend HTTP compatible con OpenAI en `/v1/chat/completions`.
- Los runtimes de la familia llama.cpp son solo un fallback de compatibilidad para ficheros GGUF: no implementan la especulación MTP/DFlash2, ni la PLE en RAM, ni los carriles especialistas, ni la ruta de visión validada, y ninguna cifra de la ficha se midió con ellos.
- Latencia estimada: no disponible; solo se publica throughput de decodificación de un stream.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad de pesos | Benchmarks comparables |
|---|---|---|---|---|---|---|
| RDWLabz/Nitro-35B-A3B-R11 | 35B (+20,5B PLE) | 3B | 262.144 | RDW Commercial 1.0 (upstream Apache-2.0) | No aloja pesos en este repo | Solo evaluación interna; eval150 67,21% |
| Egzakta/Kvark-Sparkle-2.0-35B-A3B | 35B | 3B | No disponible | Apache-2.0 | No disponible | No disponible; es el modelo base |
| Qwen4-35B-A3B | 35B | 3B | No disponible | Apache-2.0 | No disponible | eval150 67,50%, 99/150 (medido en el mismo arnés) |

La comparación solo es posible con el modelo base y su upstream; no hay datos públicos de terceros de la categoría (MoE de 35B con 3B activos y visión) recogidos en la información disponible.

## Limitaciones y advertencias

- Restricción de licencia: RDW Commercial License 1.0 es una licencia `other` con condiciones propias; es obligatorio leer el fichero LICENSE antes de cualquier uso comercial. Las porciones upstream son Apache-2.0.
- Fichas y pesos: el repositorio es solo model card y registro de evaluación; los pesos congelados no están alojados aquí, y el stack que los sirve (RDW-Hybrid, especialistas) está en repositorios separados del mismo autor.
- Validación mínima: cero descargas y cero likes en el momento de la consulta; no hay terceros independientes que hayan reproducido las cifras.
- Sin resultados de leaderboard público: las métricas del arnés eval150, Live Hybrid y peer scorecard son internas del autor, por lo que no son comparables con resultados estándar de MMLU, HumanEval o GSM8K.
- El 74,08% del sistema con especialistas no es una puntuación del checkpoint: depende de los bancos de adaptadores y del enrutado del runtime recomendado; con el checkpoint en modo greedy es 67,21%.
- Sólo inglés: no hay cobertura declarada de castellano ni de otros idiomas.
- Carriles débiles: `company` (35,71 sobre 28 casos) y `cuad` (64,45 token F1) requieren revisión humana; no son aptos para automatización sin supervisión.
- Fallback degradado: los runtimes tipo llama.cpp con GGUF no reproducen las capacidades aquí anunciadas (especulación, PLE en RAM, especialistas, visión validada).
- Riesgo de alucinación no cuantificado: no se publican tasas de error ni evaluaciones de fidelidad en dominio abierto; el entrenamiento se basa en trazas verificadas por modelos y puede heredar sesgos del modelo base y del profesor DeepSeek-V4.1-Flash-1214.
- Consumo de memoria híbrido: hay que contar con RAM de host para la PLE de 20,5B además de la VRAM; las cifras totales de sistema no se publican.
- Modelo muy reciente (creado el 18 de diciembre de 2026, actualizado el 24 de diciembre de 2026): el ecosistema de herramientas y la documentación están todavía en evolución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11
- Licencia RDW Commercial License 1.0: https://huggingface.co/RDWLabz/Nitro-35B-A3B-R11/blob/main/LICENSE
- Modelo base Egzakta/Kvark-Sparkle-2.0-35B-A3B: https://huggingface.co/Egzakta/Kvark-Sparkle-2.0-35B-A3B
- Motor de referencia RDW-Hybrid: https://huggingface.co/RDWLabz/RDW-Hybrid
- Catálogo de especialistas Nitro-Specialists-R11: https://huggingface.co/RDWLabz/Nitro-Specialists-R11
