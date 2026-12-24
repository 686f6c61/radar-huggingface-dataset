# pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP

## Resumen

NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP es una conversión cuantizada en formato MLX (Apple Silicon) del checkpoint base Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored, un modelo de lenguaje mixto de tipo Mixture-of-Experts (MoE) con arquitectura de la familia Mistral Large 5 (tag `mistral_large5`), 422.000 millones de parámetros totales y 24.000 millones activos por token. La build la publica el usuario pastashrimps y aplica una técnica propia de poda por canales exactamente nulos ("ZeroPruned") junto con cuantización oQ4e de oMLX en los expertos y capa de predicción multi-token (MTP) adaptativa, además de conservar el codificador de visión Pixtral en BF16.

El modelo resuelve el problema de desplegar un MoE de más de 400.000 millones de parámetros en hardware Apple Silicon con memoria unificada, reduciendo el peso en disco de 242,88 GB (release de referencia de AbusedCookies) a 199,858 GB (~43 GB menos). Es relevante porque demuestra una poda verificable y determinista (solo se eliminan canales cuyo vector saliente es exactamente cero en MXFP4) combinada con cuantización a 4 bits emulada (oQ4e) sobre expertos, manteniendo coincidencia exacta de predicciones frente a la versión sin podar en las posiciones comprobadas.

Las cifras de rendimiento publicadas por el autor (46,7 tokens/s de mediana con prompts de Python de 4.096 tokens en un M5 Ultra) y el tamaño del repo (199,9 GB, 43 shards safetensors) lo sitúan como una build de referencia para entornos MLX de alta memoria. No se dispone de benchmarks estándar (MMLU, GSM8K, HumanEval) en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (familia Mistral Large 5), 52 capas de decodificador, 36 bancos de expertos enrutados de 512 expertos, 10 expertos por token, expertos compartidos y capas densas; cabecera de visión Pixtral (30 capas, parches 14×14) y capa borrador MTP |
| Parametros totales | 422.000 millones (según el nombre del modelo; recuento no verificado por el autor de la ficha) |
| Parametros activos | 24.000 millones (denominación A24B del nombre; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 (oQ4e, 4 bits); embeddings y cabeza de salida en 8 bits afines por grupos de 64 con escalas y sesgos BF16; visión en BF16; siete proyecciones del borrador en cuantización afín ordinaria |
| Idiomas soportados | No disponibles (el corpus de calibración es multilingüe y de código) |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (MLX), 43 shards, 199.858 GB en disco; requiere el ZeroPruned oMLX Patcher para leer los expertos empaquetados con Trust Remote Code desactivado |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Mistral Large 5 con 52 capas de decodificador, atención proyectada por capa y 36 bancos de expertos enrutados de 512 expertos cada uno, de los que se seleccionan diez por token además de expertos compartidos y capas densas. El vocabulario tiene 262.144 tokens con 5.632 dimensiones de característica. Incorpora un codificador de visión Pixtral de 30 capas con parches de 14×14 píxeles y un proyector de cuatro tensores BF16 que mapea características de imagen al espacio del modelo de lenguaje. También incluye una capa borrador de predicción multi-token (MTP) con 40 tensores y 512 expertos MXFP4 a ancho completo.

Sobre el checkpoint original, esta build aplica tres transformaciones del autor pastashrimps: (1) poda ZeroPruned, que examina para cada uno de los 7.168 canales ocultos de un experto los 1.536 pesos salientes de su columna `W2` y elimina el canal (junto con la fila correspondiente de `W1`) solo si todos son cero exacto en MXFP4; se eliminaron 22.145.703 de 132.120.576 canales (16,76 %), con reducciones por capa que van del 75,65 % en la capa 9 al 0,032 % en la capa 42; la capa borrador se mantiene a ancho completo. (2) Cuantización oQ4e de oMLX 0.8.7 con un corpus de calibración multilingüe y de código de 2.121 secuencias de 512 tokens (1.085.952 tokens) que informó 269 proyecciones. (3) Empaquetado de escalas P64 y máscaras de mapa de bits de los canales originales por experto. El ajuste "uncensored" procede de la edición upstream de Xylolabs y no garantiza ningún comportamiento concreto. No se detallan en la información disponible los datos de preentrenamiento del modelo base, el número total de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto autoregresiva en 52 capas MoE con 24.000 millones de parámetros activos estimados por token.
- Capacidad multimodal de entrada: codificador de visión Pixtral de 30 capas con parches de 14×14 y proyector BF16 hacia el modelo de lenguaje.
- Decodificación especulativa mediante capa borrador MTP (multi-token prediction) que el modelo objetivo verifica.
- Soporte de calibración y ejecución en idiomas múltiples y código (corpus de calibración multilingüe y de código de oMLX).
- Variante "uncensored" derivada de la edición de Xylolabs sobre el checkpoint base.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Inferencia local en Mac con memoria unificada alta: al estar en formato MLX con expertos empaquetados en MXFP4, se puede cargar y ejecutar directamente en Apple Silicon con oMLX y el ZeroPruned oMLX Patcher, aprovechando el peso reducido (~199,9 GB) frente a la release de referencia (~242,9 GB).
- Aplicaciones multimodales de imagen a texto: el codificador Pixtral en BF16 y el proyector permiten alimentar imágenes y obtener descripciones o respuestas sobre ellas, útil para prototipos de análisis de documentos escaneados o capturas de pantalla.
- Generación de código y asistencia de programación: el corpus de calibración incluye código y el autor midió 46,7 tokens/s con prompts de Python de 4.096 tokens, lo que lo hace utilizable en bucles interactivos de autocompletado o revisión de código en un M5 Ultra.
- Decodificación especulativa acelerada: la capa MTP permite lanzar propuestas y verificarlas con el modelo objetivo, útil para reducir latencia en generación larga cuando el coste de memoria adicional (6,09 GB en el borrador) es aceptable.
- Investigación sobre poda y cuantización de MoE: la build documenta hash por tensor, auditoría de 1.944 tensores y comparación byte a byte con la release de AbusedCookies, por lo que sirve como caso de estudio reproducible para técnicas ZeroPruned y oQ4e.
- Experimentos de alineación y seguridad: la variante "uncensored" permite estudiar el efecto de ediciones upstream sobre respuestas del modelo en un entorno controlado, teniendo en cuenta que la etiqueta no garantiza comportamiento alguno.
- Evaluación de infraestructura MLX frente a alternativas (vLLM, llama.cpp, TGI): útil para comparar throughput y uso de memoria de oMLX con otras pilas de inferencia en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sí reporta dos medidas internas:

| Metrica | Valor | Contexto |
|---|---|---|
| Velocidad de generacion | 46,7 tokens/s (mediana de tres ejecuciones) | Prompts de Python de 4.096 tokens en M5 Ultra |
| Velocidad build 8-bit previa | 38,9 tokens/s | Mismo test en M5 Ultra |
| Coincidencia de predicciones | 1.434/1.434 posiciones | Mismo oQ4e y mismas entradas, respecto a la referencia sin poda |
| Reduccion de canales | 16,76 % (22.145.703 de 132.120.576) | Poda ZeroPruned por canales exactamente nulos |
| Tamano de ficheros | 199,858 GB (199.858.329.821 bytes) | 43 shards safetensors + metadatos |
| Reduccion frente a referencia | 43,06 GB | Comparado con la release AbusedCookies de 242,88 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~199,9 GB en disco para los pesos; el selector de oMLX muestra 195,40 GB porque aplica un 5 % de margen y unidades binarias. El autor no indica pico de memoria real en la información disponible más allá de las medidas de velocidad en M5 Ultra.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada ≥256 GB (M5 Ultra del autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabida en GPU de consumo: no cabe en ninguna GPU de consumo actual por tamaño (~200 GB en disco) ni en RTX 4090 de 24 GB.
- Opciones de despliegue: oMLX (entorno de referencia del autor), MLX, y Tesla para leer los expertos empaquetados se requiere el ZeroPruned oMLX Patcher v1.0.0 con Trust Remote Code desactivado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 46,7 tokens/s con prompts de 4.096 tokens (mediana de tres) en M5 Ultra según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP | 422B totales / 24B activos (no verificado) | No disponible | 46,7 tok/s en M5 Ultra; sin benchmarks públicos | mistral-5-ecosystem-open-weight-license | MLX, 199,9 GB, requiere patcher |
| Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored | 422B totales / 24B activos (no verificado) | No disponible | No disponible | No disponible | Checkpoint base original |
| AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp | 422B totales / 24B activos (no verificado) | No disponible | No disponible | No disponible | MLX, 242,88 GB |
| Modelos Mistral Large 5 de referencia (sin cuantizar) | 422B / 24B (según familia) | No disponible | No disponible | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos del modelo base en la información disponible; la edición "uncensored" puede aumentar la probabilidad de respuestas sin filtro y supone un riesgo reputacional y legal.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; al ser un modelo sin benchmarks estándar, conviene validar sus salidas en producción.
- Limitaciones de contexto e idioma: la longitud de contexto no viene indicada y el soporte idiomático depende del modelo base sin datos explícitos.
- Licencia: `mistral-5-ecosystem-open-weight-license` (license: other) con términos adicionales en LICENSE.md; debe revisarse antes de cualquier uso comercial.
- Dependencia técnica: la carga requiere el ZeroPruned oMLX Patcher y Trust Remote Code desactivado; sin él, los expertos empaquetados no se leen correctamente.
- Exclusividad de plataforma: la cuantización oQ4e y el formato MLX solo funcionan en Apple Silicon con MLX; no es portable a CUDA sin reconversión.
- Integridad de la poda: el autor mantiene los 210 expertos no seleccionados durante la calibración, pero la poda se basa en ceros exactos; variaciones de pesos fuera de este checkpoint invalidan las garantías de coincidencia de predicciones.
- Tamaño prohibitivo: ~200 GB de disco y memoria unificada de gama M5 Ultra; no es viable en portátiles ni en servidores con GPU de 80 GB sin sharding adicional.

## Enlaces

- Hugging Face: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP
- Modelo base: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Release de referencia AbusedCookies: https://huggingface.co/AbusedCookies/NemoChonk-Flash-422B-A24B-Uncensored-MLX-oQ4e-mtp
- ZeroPruned oMLX Patcher v1.0.0: https://github.com/pastashrimps/ZeroPruned-oMLX-Patcher/releases/tag/v1.0.0
- PR de oMLX con la técnica de poda: https://github.com/jundot/omlx/pull/6626
- Checksums SHA256: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP/blob/main/SHA256SUMS
- Registro de conversión: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP/blob/00e817ceda9c5dac25713b11245f06b3b286af18/evaluation/conversion.json
- Auditoría de tensores: https://huggingface.co/pastashrimps/NemoChonk-Flash-422B-A24B-Uncensored-MLX-ZeroPruned-oQ4e-Vision-MTP/blob/00e817ceda9c5dac25713b11245f06b3b286af18/evaluation/dense-audit.json
