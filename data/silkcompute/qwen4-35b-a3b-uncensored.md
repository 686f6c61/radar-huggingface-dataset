# silkcompute/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es una variante "abliterated" (sin mecanismos de rechazo en los pesos) del modelo Qwen/Qwen4-35B-A3B, un Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos por token. Lo publica silkcompute, un proveedor que lo sirve exclusivamente a través de su API compatible con OpenAI y Anthropic, y que no aloja pesos descargables en el repositorio de Hugging Face.

El modelo base está orientado a agentes de programación y tool calling de bajo coste, y acepta entradas de texto, imagen y vídeo. Incorpora niveles de esfuerzo de razonamiento (`low`, `high`, `max`) y una ventana de contexto de 1.048.576 tokens con hasta 131.072 tokens de salida. La versión de silkcompute elimina el comportamiento de rechazo mediante abliteration y no aplica filtros de contenido adicionales sobre la salida.

Es relevante ahora porque combina una arquitectura MoE de bajo coste por token con contexto de un millón de tokens y capacidades multimodales, un perfil pensado para pipelines de agentes de código que necesitan razonamiento multi-paso sobre repositorios extensos. La contrapartida es que no existe una versión de pesos abierta publicada por el autor en este repositorio, por lo que el acceso práctico es únicamente vía API.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer; detalles internos no disponibles |
| Parámetros totales | 35B (según el identificador del modelo) |
| Parámetros activos | 3B (según el identificador del modelo) |
| Longitud de contexto | 1.048.576 tokens |
| Salida máxima | 131.072 tokens |
| Tipos de cuantización | NVFP4 (precisión servida por silkcompute); otras no disponibles |
| Idiomas soportados | Inglés (`en`) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no aloja pesos descargables; solo API) |
| Modalidades | Texto, imagen y vídeo |
| Niveles de razonamiento | `low`, `high`, `max` |
| Compatibilidad de API | OpenAI Chat Completions, OpenAI Responses y Anthropic Messages |
| Precio (dic. 2026) | 0,10 USD / 1M entrada; 0,012 USD / 1M caché; 0,30 USD / 1M salida |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts derivado de Qwen/Qwen4-35B-A3B, con 35B parámetros totales y 3B activos por token, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamaño. La información disponible no detalla el número de expertos, la estrategia de enrutamiento ni la arquitectura exacta de atención.

La variante de silkcompute aplica abliteration sobre los pesos del modelo base para eliminar el comportamiento de rechazo, y el proveedor no añade filtrado de contenido posterior. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en inglés con modo de razonamiento configurable (`low`, `high`, `max`).
- Comprensión de imágenes y vídeo además de texto (pipeline `image-text-to-text`).
- Tool calling y function calling, con etiquetas del modelo orientadas a agentes de programación.
- Razonamiento multi-paso para flujos de agentes (coding agents).
- Ventana de contexto de 1.048.576 tokens, adecuada para repositorios y documentos extensos.
- Salidas de hasta 131.072 tokens, útil para generación de código y refactorizaciones largas.
- Comportamiento sin rechazos (abliterated) y sin filtro de contenido añadido por el proveedor.
- Integración directa con Claude Code, Codex, OpenCode, Cursor y Hermes Agent mediante el CLI `npx silkcompute`.

## Casos de uso

- Agentes de programación autónomos: el modelo puede operar dentro de Claude Code, Cursor o Codex vía API compatible con Anthropic y OpenAI, con tool calling para editar ficheros, ejecutar tests y resolver tareas multi-paso sobre un repositorio completo gracias al contexto de 1M de tokens.
- Revisión de código en pipelines de CI/CD: con 131.072 tokens de salida puede generar parches extensos y explicaciones de cambios, integrándose en flujos automatizados de revisión.
- Análisis de documentación técnica con imágenes: al aceptar imagen y vídeo, es adecuado para extraer información de diagramas de arquitectura, capturas de errores o grabaciones de demos junto con el texto del repositorio.
- Asistentes de desarrollo con razonamiento ajustable: el nivel `low` sirve para autocompletado y consultas rápidas de bajo coste, mientras que `high` o `max` se reservan para depuración compleja o diseño de algoritmos.
- Procesamiento de bases de código grandes: la ventana de 1M tokens permite cargar múltiples módulos y ficheros de configuración en una sola petición sin troceado agresivo.
- Investigación sobre modelos sin censura: útil para estudiar el efecto de la abliteration en modelos MoE y evaluar diferencias de comportamiento frente al Qwen4-35B-A3B original.
- Generación de scripts y utilidades CLI: el ejemplo de la model card (validador de JSON Schema en paralelo) refleja un caso típico de generación de código corto con coste bajo por token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Al servirse únicamente por API, no hay requisitos de hardware local documentados para esta variante.
- Como referencia del modelo base (35B totales, 3B activos, precisión NVFP4), la inferencia local requeriría GPU con soporte de FP4 y memoria suficiente para los pesos completos; no se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: API de silkcompute en `https://api.silkcompute.com` (compatible con SDK de OpenAI y Anthropic); no se ofrecen pesos para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (silkcompute) | 35B totales / 3B activos | 1.048.576 | Texto, imagen, vídeo | No disponible | Solo API |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible en la información | Texto, imagen, vídeo (según la variante) | No disponible | Pesos en Hugging Face |
| DeepSeek-V4.1-Flash-1214-Uncensored (silkcompute) | No disponible | No disponible | Texto, imagen | No disponible | Solo API |
| GLM-5.3-Flash-Uncensored (silkcompute) | No disponible | No disponible | Texto, imagen | No disponible | Solo API |

La comparativa se limita a los modelos listados por el propio proveedor en la model card; no se dispone de datos de rendimiento ni de especificaciones completas de los alternativos.

## Limitaciones y advertencias

- Solo soporta inglés según la etiqueta de idioma; el rendimiento en castellano no está documentado.
- Al estar abliterated, el modelo puede producir contenido sensible o inapropiado sin rechazo; requiere controles propios en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados que lo evalúen.
- La licencia no está disponible, lo que impide confirmar si el uso comercial está permitido.
- No se publican pesos descargables en el repositorio; el acceso depende exclusivamente de la API de silkcompute, con el riesgo de dependencia de proveedor.
- La precisión NVFP4 puede degradar la calidad frente a versiones en BF16/FP8; no hay comparativas publicadas.
- Los precios indicados corresponden a diciembre de 2026 y pueden variar.
- No hay información sobre sesgos conocidos ni sobre el proceso de abliteration aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Página del modelo en Silk Compute: https://silkcompute.com/models/qwen4-35b-a3b-uncensored
- Documentación de inicio rápido: https://silkcompute.com/docs/quickstart
- Documentación del CLI: https://silkcompute.com/docs/cli
- Blog con benchmarks y guía: https://silkcompute.com/blog/qwen-4-uncensored
- Registro para API key: https://platform.silkcompute.com/signup
- DeepSeek-V4.1-Flash-1214-Uncensored: https://huggingface.co/silkcompute/DeepSeek-V4.1-Flash-1214-Uncensored
- Kimi-K3.1-Pro-Uncensored: https://huggingface.co/silkcompute/Kimi-K3.1-Pro-Uncensored
- GLM-5.3-Uncensored: https://huggingface.co/silkcompute/GLM-5.3-Uncensored
- GLM-5.3-Flash-Uncensored: https://huggingface.co/silkcompute/GLM-5.3-Flash-Uncensored
- Hy4-Uncensored: https://huggingface.co/silkcompute/Hy4-Uncensored
- Ergo-1.0-Cyber: https://huggingface.co/silkcompute/Ergo-1.0-Cyber
