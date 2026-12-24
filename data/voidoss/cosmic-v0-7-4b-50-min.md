# VoidOSS/Cosmic-v0.7-4B-50-min

## Resumen

Cosmic v0.7 (checkpoint 50-min) es un modelo de lenguaje de tipo Sparse MoE de 4,13B de parámetros totales (499,41M activos por token) desarrollado por VoidOSS (© 2026 Talmeez Ahmad) y publicado en Hugging Face con licencia Apache-2.0. El modelo se presenta como un experimento de entrenamiento completamente desde cero ("from-scratch") implementado en Rust y CUDA, sin PyTorch ni mecanismos de atención clásica `Q × K^T`.

La propuesta técnica es poco habitual: sustituye la self-attention estándar por `ScopedAttention v2`, un mecanismo de decaimiento con semividas logarítmicas (de 2 a 1.024 tokens) y una compuerta de tasa de olvido, complementado por `knowledge.rs v2`, un bus de recuperación O(1) con frescura inversamente lineal. El entrenamiento se realizó íntegramente en una GPU de consumo (una única RTX 4060 Ti de 8 GB) durante 50 minutos de reloj, con 371 pasos y aproximadamente 3,04M de tokens sintéticos.

Es relevante ahora como estudio de caso de entrenamiento eficiente y de diseño MoE disperso en hardware de consumo, y por su footprint reducido (5,23 GB activos / 5,78 GB pico). No obstante, el propio autor lo etiqueta como early preview y legacy: con solo 3,04M de tokens, la alineación pregunta-respuesta todavía no está consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse MoE con ScopedAttention v2 (sin `Q × K^T`) y knowledge.rs v2; 20 capas, D=1536, F_exp=1792, 24 expertos / Top-2 |
| Parametros totales | 4.132.721.664 (4,13B) |
| Parametros activos | 499,41M por token |
| Longitud de contexto | Retención efectiva de canal lento de 455 a 2.048 tokens (según el autor); longitud máxima nominal no disponible |
| Tipos de cuantizacion | Block-64 INT8 con redondeo estocástico IEEE (expertos); checkpoint 4-bit lossless `.ccosmic-cb`; tronco compartido en BF16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ccosmic-cb` (4-bit lossless, 3,85 GB) y `.ccosmic` (checkpoint completo CSM7, 8,21 GB); tokenizador BPE-6144 `.cbpe` |

## Arquitectura y entrenamiento

El modelo combina un tronco compartido de unos 169M de parámetros en BF16 (embeddings, lm_head, router, RMSNorm, ScopedAttention v2 y knowledge.rs v2) con 24 expertos especializados que suman unos 3,96B de parámetros almacenados en INT8 de bloque 64 con redondeo estocástico no sesgado (INT8-SR, 1,03 B/param). Con Top-2 de 24 expertos, solo 499,41M de parámetros están activos por token, lo que explica el footprint de 5,23 GB activos y 5,78 GB de pico en una RTX 4060 Ti de 8 GB.

El entrenamiento partió de cero, sin datos de FineWeb-Edu, sin datos de DeepSeek ni destilación externa. El corpus `cosmic_omni_v4` (synthetic-first) contenía 55,71 MB de entrenamiento (95.205 ejemplos verificados, 29,11M tokens con BPE-6144) y 2,24 MB de validación no vista (3.866 ejemplos, 1,20M tokens) con contenido de Three.js, Python y JavaScript compilados, matemáticas y lógica evaluadas exactamente, Q&A general y replay limpio. La curva de entrenamiento pasó de 6,4203 a 1,8667 val_BPC en la etapa 1 (185 pasos) y terminó en 0,6431 val_BPC tras 371 pasos acumulados y ~3,04M de tokens procesados. El autor reporta una prueba de causalidad estricta con `past_diff = 0.00e0` (sin fuga de tokens futuros) y `future_diff = 6,7371`.

La compresión 4-bit reportada (`cosmic_v07_4b_omni_50m_cb4.ccosmic-cb`) reduce de 7,70 GB BF16 a 3,85 GB (2,00×) con RMSE de 0,00127 y una caída de val_BPC de +0,0045 (0,6476 tras compresión).

## Capacidades

- Generación de texto en inglés con bloques de razonamiento delimitados por etiquetas think, según la model card.
- Generación de código Three.js con sintaxis verificada (THREE.InstancedMesh, THREE.Object3D, THREE.Group, exportaciones de módulo ES).
- Comprensión y generación de Python y JavaScript, con evidencia en el corpus de ejemplos compilados.
- Matemáticas y lógica con evaluación exacta en los datos de entrenamiento.
- Trazado de código (code-tracing) y respuesta a preguntas generales (Q&A).
- Recuperación de memoria de largo alcance mediante knowledge.rs v2 y ScopedAttention v2 (retención de 455 a 2.048 tokens).
- Parada limpia de turno con token `<|eot|>`.
- Soporte de tool calling, function calling, agentes y multimodalidad: no disponible (no se menciona en la model card).

## Casos de uso

- Prototipado de escenas Three.js: el modelo genera código con las clases habituales de la API de Three.js y exportaciones ES module, útil para probar generación de escenas 3D en herramientas de desarrollo web.
- Evaluación de arquitecturas sin atención clásica: investigadores que quieran comparar mecanismos de decaimiento (ScopedAttention) frente a atención cuadrática en tareas de recuperación de contexto corto.
- Investigación sobre MoE disperso en hardware de consumo: sirve como referencia reproducible de un modelo de 4,13B entrenado e inferido en una GPU de 8 GB con solo 5,78 GB de VRAM pico.
- Generación asistida de ejercicios de lógica y matemáticas: el corpus incluye problemas evaluados exactamente, aunque la alineación todavía es inestable.
- Experimentos de trazado de código y explicación de fragmentos de Python o JavaScript, dentro de rangos de contexto de hasta ~2.000 tokens.
- Base para fine-tuning o continuación de entrenamiento: al incluir el checkpoint completo resumible CSM7 con estado del optimizador, es reutilizable como punto de partida para etapas posteriores (Stage 3 y siguientes).
- Demostraciones educativas de tokenización BPE-6144 y de un pipeline completo Rust + CUDA sin PyTorch.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Los únicos datos cuantitativos disponibles son métricas propias de entrenamiento:

| Metrica | Valor |
|---|---|
| val_BPC final (50-min) | 0,6431 |
| val_BPC tras compresion 4-bit | 0,6476 (delta +0,0045) |
| Pasos totales | 371 |
| Tokens vistos en entrenamiento | ~3,04M |
| QA de causalidad (past_diff) | 0,00e0 |
| RMSE de compresion 4-bit | 0,00127 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM para el checkpoint 4-bit (`.ccosmic-cb`, 3,85 GB): 5,23 GB activos y 5,78 GB pico medidos en una RTX 4060 Ti de 8 GB, según el autor.
- GPU recomendadas para ejecución: RTX 4060 Ti de 8 GB (referencia medida); tarjetas con 8 GB o más de VRAM son suficientes para el checkpoint 4-bit.
- ¿Cabe en GPU de consumo? Sí, con 8 GB de VRAM según la medición del autor (91-100 % de utilización, 57-66 °C, sin spillover WDDM).
- El checkpoint de entrenamiento resumible (`.ccosmic`, 8,21 GB) más el optimizador en RAM fijada (4,09 GB vía `cudaMallocHost`) requiere al menos 8 GB de VRAM adicionales y memoria de sistema.
- Opciones de despliegue: el proyecto incluye código fuente Rust + CUDA (`cuda/cosmic_gpu.cu`, `build.rs`, `build_cosmic_gpu.bat`). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Cosmic v0.7 4B 50-min | 4,13B (499,41M) | Retención 455-2.048 tokens | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables de la misma categoría | No disponible | No disponible | No disponible | No disponible |

No se dispone de modelos comparables documentados en la información proporcionada: el diseño sin `Q × K^T` y el checkpoint early-preview impiden una comparación directa con MoE convencionales sin inventar datos.

## Limitaciones y advertencias

- Checkpoint etiquetado como early preview y legacy: con 3,04M de tokens y 50 minutos de entrenamiento, la alineación pregunta-respuesta no está consolidada y el autor admite que se mezclan temas entre prompts.
- No se han publicado benchmarks estándar; el rendimiento en tareas reales fuera del corpus sintético es desconocido.
- Riesgo alto de alucinación y de respuestas inconsistentes en dominios no cubiertos por `cosmic_omni_v4`.
- Soporte solo en inglés.
- Contexto efectivo limitado a una retención de 455-2.048 tokens según el mecanismo de decaimiento; conversaciones o documentos largos no funcionan de forma fiable.
- Las métricas de entrenamiento (val_BPC de 0,6431) se refieren a un corpus sintético propio y no son comparables con benchmarks generales.
- La licencia Apache-2.0 permite uso comercial, pero el estado experimental del modelo desaconseja su uso en producción sin validación adicional.
- Dependencia de un runtime propio Rust + CUDA: no hay soporte declarado para servidores estándar (vLLM, TGI, llama.cpp, Ollama).
- Repositorio con 0 descargas y 0 likes, sin evidencia de comunidad ni mantenimiento continuado más allá de 2026-12-14.

## Enlaces

- Hugging Face: https://huggingface.co/VoidOSS/Cosmic-v0.7-4B-50-min
- Código fuente: https://github.com/TerminalDev-1/Cosmic
- Paper, blog y demos: no disponible.
