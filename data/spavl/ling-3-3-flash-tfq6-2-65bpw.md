# spavl/Ling-3.3-flash-TFQ6-2.65bpw

## Resumen

Ling-3.3-flash-TFQ6-2.65bpw es una cuantización experimental del modelo inclusionAI/Ling-3.3-flash (560.000 millones de parámetros totales, 25.000 millones activos), publicada por spavl (Serhii Pavlenko) en formato TFQ6 para el motor TensorFold. El pack completo ocupa aproximadamente 187 GB en disco y está dimensionado para ejecutarse en un único Mac con 256 GB de memoria unificada, lo que permite inferir un MoE de 560B en hardware Apple Silicon.

Se trata de una conversión realizada con la herramienta TFQ desde los pesos FP8 originales: los expertos enrutados usan 2,5 bits por parámetro y las 630 matrices restantes 6 bits, con una media de unos 2,67 bits por parámetro. Es un modelo de solo texto: los pesos de visión del modelo base no están incluidos.

Su relevancia ahora es doble. Por un lado, demuestra que un MoE de 560B puede caber en un equipo de sobremesa de Apple. Por otro, su estado es claramente experimental: la rama `main` de TensorFold ya carga el pack (desde el 27 de diciembre de 2026) y una rama de pruebas (`ling33-tfq6`) lee prompts unas cuatro veces más rápido, pero el pack solo funciona en TensorFold y ningún otro motor puede cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención dispersa (configuración `bailing_moe_v3_vl`); expertos enrutados en capas 4 a 71, 512 expertos por capa |
| Parametros totales | 560.000 millones (metadatos del Hub: 1.599.244.864 pesos); 1599 millones en el modelo base indicado |
| Parametros activos | 25.000 millones |
| Longitud de contexto | 32.768 tokens sugeridos en el comando de lanzamiento (límite máximo del modelo no detallado) |
| Tipos de cuantizacion | TFQ6: 2,5 bits en expertos enrutados, 6 bits en el resto de matrices, BF16 para router, indexador de atención dispersa, normas y embeddings (~2,67 bpw de media) |
| Idiomas soportados | Inglés y chino (en, zh) |
| Licencia | MIT |
| Formato de pesos | `.tffp6` con `tfq6_manifest.json`; `config.json` original en FP8; repo en safetensors; cargable solo en TensorFold |
| Tamano del pack | ~187 GB (repo del Hub: 359,0 GB) |
| Requisitos de hardware | Un Mac con 256 GB de memoria unificada (probado en Mac Studio con M5 Ultra, 64 núcleos GPU) |
| Modelo base | inclusionAI/Ling-3.3-flash (relación: quantized) |
| Drafter compatible | inclusionAI/Ling-3.3-flash-dspark (revisión `75169994` o posterior) |
| Modo de vision | No incluido (solo texto) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 560B con 25B activos y atención dispersa, identificado en el Hub como `bailing_moe_v3_vl`. El pack cuantizado conserva la estructura original: los expertos enrutados están en las capas 4 a 71 (512 expertos por capa), mientras que el router, el indexador de atención dispersa, las normas y los embeddings se mantienen en BF16 tal y como vienen en el original. Esta separación es la que permite bajar a 2,5 bits solo donde hay más parámetros y preservar precisión en los componentes sensibles.

La conversión se hizo con TFQ (`b937a2f`, modo rápido) directamente desde los pesos FP8 originales. Las matrices de 6 bits no usan texto de muestra (relación señal-ruido de 33,74 dB). Los expertos sí fueron ajustados con unos 744.000 tokens de texto de muestra (chat, código, matemáticas y llamadas a herramientas recogidos de datasets públicos y de algunos ficheros locales): el proceso identifica qué entradas recibe realmente cada experto y prioriza la precisión en esas entradas. El resultado es una versión "tuned" del 29 de diciembre de 2026 que solo sustituye los 68 ficheros `moe_*.tffp6`; el resto del pack es idéntico. La versión original sigue disponible en la revisión `4da75a71`. No hay información sobre los datos de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO en su desarrollo.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y matemáticas (evaluado con GSM8K y MMLU en el pack cuantizado).
- Generación de código (evaluado con HumanEval en modo "thinking").
- Seguimiento de instrucciones y manejo de contexto largo (incluidos en la batería de 228 pruebas).
- Llamadas a herramientas y salida estructurada: el modo chat funciona sin dependencias adicionales; los esquemas JSON y las llamadas obligatorias a herramientas necesitan `libtfgrammar`, documentado en `docs/claude-code.md`.
- Decodificación especulativa mediante el drafter `Ling-3.3-flash-dspark`, que multiplica la velocidad de generación (de ~24 a ~65 tokens/s en escritura de código).
- Modo "thinking" con límite de tokens (usado en las pruebas de HumanEval con límite de 6.000 tokens).
- Sin capacidades de visión: los pesos de visión no se incluyen en el pack.
- Experimental: otros motores distintos de TensorFold no pueden cargar este formato.

## Casos de uso

- Inferencia local de un MoE de gran escala en un único Mac: el pack está dimensionado para un Mac con 256 GB de memoria unificada (probado en M5 Ultra), lo que permite trabajo con un modelo de 560B sin clúster ni GPU de datacenter; es el caso de uso principal del autor.
- Escritura de código asistida en local con el drafter activado: los ~65 tokens/s en temperatura 0 y ~55-58 tokens/s con muestreo recomendado en HumanEval son suficientes para flujos de autocompletado y revisión de código, aunque el modo experimental del motor implica validar antes en producción.
- Chat y asistencia conversacional offline: el repositorio está pensado para chat interactivo (menciona `docs/claude-code.md`), y los ~45-47 tokens/s con muestreo recomendado permiten conversaciones fluidas en una sola petición simultánea.
- Procesamiento de documentos de hasta 32.000 tokens: el comando de lanzamiento fija `--context 32768` y la lectura de prompts de 8.192 y 32.000 tokens está medida (188-205 tokens/s), por lo que es adecuado para resumir, extraer información o responder preguntas sobre documentos largos.
- Investigación sobre cuantización extrema: el pack es material reproducible para estudiar la pérdida de calidad de un MoE al bajar a 2,67 bits/parámetro (métricas KL, coincidencia de token más probable y error de salida de expertos, con y sin ajuste de expertos).
- Evaluación de cadenas de herramientas (tool calling) en local: si se instala `libtfgrammar`, el modelo puede hacer llamadas a herramientas con esquemas JSON, útil para prototipar agentes que nunca salen del equipo.
- Ingeniería de síntomas de hardware: sirve como referencia para dimensionar memoria (187 GB de pack frente a 256 GB de RAM) y estimar cuánto deja el sistema para KV-cache y caché de prompts (`--prompt-cache-gib 8` en el ejemplo).

## Benchmarks y rendimiento

El autor no publica números de benchmarks comparativos con modelos de terceros; sí publica resultados de dos versiones del pack (original y "tuned") medidos en un Mac Studio M5 Ultra.

| Comparación con el original (9.727 tokens, 14 documentos no usados en el ajuste) | Primera versión | Ajustada |
|---|---:|---:|
| Distancia al original (KL, menor es mejor) | 0,250 | 0,205 |
| Misma siguiente token más probable que el original | 85,1 % | 87,2 % |
| Error en la salida de los expertos (media de 68 capas) | 8,77 % | 5,34 % |

| Batería cuantizada (temperatura 0, con drafter) | Primera versión | Ajustada |
|---|---:|---:|
| GSM8K, MMLU, seguimiento de instrucciones y contexto largo | 210 / 228 | 209 / 228 |
| HumanEval, thinking activado, límite 6.000 tokens | 158 / 164 | 157 / 164 |

El propio autor advierte que diferencias de 1 prueba no indican superioridad de una versión.

| Velocidad (tokens/s), temperatura 0 salvo indicación | `main` | PR #12217 |
|---|---:|---:|
| Escritura de código, con drafter | 55,7 | 65,6 |
| Escritura de código, con drafter, muestreo recomendado | 47-49 | 55-58 |
| Chat, con drafter | 38,4 | 45,4 |
| Chat, con drafter, muestreo recomendado | 39 | 46-47 |
| Escritura sin drafter | 22,4-22,6 | 24,1-24,4 |
| Lectura de prompt de 8.192 tokens | 188 | 205 |
| Lectura de prompt de 32.000 tokens | 184 | 201 |

No se han publicado resultados de benchmarks en la información disponible para comparar con modelos externos de la misma categoría.

## Requisitos de hardware

- VRAM / memoria: unos 187 GB de pack; el autor indica que cabe en un Mac con 256 GB de memoria unificada. `--prompt-cache-gib 8` reserva 8 GB para caché de prompts.
- GPU: probado en Mac Studio con M5 Ultra (64 núcleos GPU) y 256 GB.
- GPU de consumo: el pack no cabe en ninguna GPU de consumo (incluida una RTX 4090 con 24 GB); está orientado a Apple Silicon.
- Despliegue: solo TensorFold. El comando del autor usa `tensorfold-native serve` y requiere compilar desde la rama `ling33-tfq6` con Zig 0.17.0, o usar `main` de TensorFold. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Drafter: usar el drafter para la decodificación especulativa; sin él, la escritura cae a ~24 tokens/s.
- Latencia y rendimiento: ~65,6 tokens/s en escritura de código con drafter y temperatura 0; ~45,4 tokens/s en chat; ~201-205 tokens/s de lectura de prompt en el PR #12217. Allí donde se comparó, #12217 y `main` dieron las mismas respuestas.
- Dependencias: `libtfgrammar` para esquemas JSON y llamadas obligatorias a herramientas.
- Limitación de memoria: el original no cabe en memoria, por lo que la comparación de calidad se hizo capa por capa con código propio no validado contra el de inclusionAI.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato | Compatibilidad de motor |
|---|---|---|---|---|---|
| Ling-3.3-flash-TFQ6-2.65bpw (este) | 560B / 25B | 32.768 tokens en el comando de uso (máximo no disponible) | MIT | `.tffp6` + `tfq6_manifest.json` | Solo TensorFold |
| inclusionAI/Ling-3.3-flash | 560B / 25B | no disponible | no disponible | pesos originales FP8 | capa por capa en la comparación; no cabe en memoria del Mac |
| Ling-3.3-flash-dspark | drafter del modelo base, no un modelo general | no disponible | no disponible | no disponible | TensorFold, revisión `75169994` o posterior |

No se han identificado en la información un segundo o tercer modelo comparable para esta tabla; no disponible.

## Limitaciones y advertencias

- Estado experimental: ningún release de TensorFold carga todavía este pack; hace falta `main` o la rama de pruebas `ling33-tfq6`, que cambia con frecuencia y modifica código TFQ6 compartido con otros modelos no probados con ellos.
- Solo TensorFold: `config.json` sigue indicando FP8; el pack se reconoce por los `.tffp6` y `tfq6_manifest.json` y no puede cargarse en ningún otro motor (vLLM, llama.cpp, Ollama, TGI, etc.).
- Solo texto: los pesos de visión del modelo base no están incluidos.
- Solo inglés y chino: no hay soporte declarado para castellano ni otros idiomas.
- Cobertura parcial de calidad: la comparación con el original se limitó a los primeros 704 tokens de 14 documentos y a 9.727 tokens, así que los prompts largos no están cubiertos.
- Comparación no validada: el modelo original se ejecutó capa por capa con código separado no comprobado contra el de inclusionAI.
- Cambios recientes en el formato: el 29 de diciembre de 2026 se sustituyeron los 68 ficheros `moe_*.tffp6` por la versión ajustada; quien descargó la primera debe reemplazarlos (la primera versión sigue en la revisión `4da75a71`).
- Versiones corruptas del drafter: las subidas el 25 de diciembre (hasta `209b980d`) estaban corruptas; usar la revisión `75169994` o posterior.
- Concurrencia y velocidad: las mediciones son con una sola petición a la vez (`--parallel 1`) y sin drafter la velocidad cae a ~24 tokens/s. Con drafter y temperaturas 0 las pruebas arrojaron las mismas respuestas que sin él, pero no hay datos de latencia bajo carga.
- Riesgo de alucinación: al ser el mismo modelo base que el original con pérdida de calidad (87,2 % de coincidencia de token más probable), persiste el riesgo del modelo original, agravado por la cuantización a 2,67 bits/parámetro.
- Sesgos: no hay información sobre sesgos en la documentación disponible; en un modelo de 560B entrenado solo en inglés y chino, cabe esperar sesgos propios de esos corpus.
- Uso comercial: la licencia del pack es MIT, pero la del modelo base aparece como "no disponible" en la información proporcionada; conviene verificar la de inclusionAI/Ling-3.3-flash antes de un despliegue comercial.
- La rama de pruebas `ling33-tfq6` solo debe usarse para Ling: también toca código TFQ6 compartido con otros modelos, no probado con ellos.
- El modo de evaluación del pack cuantizado no supera al original en precisión según sus propias cifras: la ganancia es de memoria y, sobre todo, de velocidad.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/spavl/Ling-3.3-flash-TFQ6-2.65bpw
- Perfil del autor: https://huggingface.co/spavl
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Drafter: https://huggingface.co/inclusionAI/Ling-3.3-flash-dspark
- TensorFold: https://github.com/ashhart/TensorFold
- PR #12153 (soporte del pack en `main`): https://github.com/ashhart/TensorFold/pull/12153
- PR #12217 (velocidad de escritura): https://github.com/ashhart/TensorFold/pull/12217
- PR #12474 (velocidad en respuestas con muestreo): https://github.com/ashhart/TensorFold/pull/12474
- Rama de pruebas `ling33-tfq6`: https://github.com/spavlenko/TensorFold/tree/ling33-tfq6
- Herramienta TFQ: https://github.com/ashhart/TFQ
- Documentación de chat y `libtfgrammar`: `docs/claude-code.md` en el repositorio de TensorFold (enlace directo no disponible)
