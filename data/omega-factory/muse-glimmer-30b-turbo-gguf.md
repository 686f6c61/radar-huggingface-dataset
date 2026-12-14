# Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF

## Resumen

Muse-Glimmer-30B-Turbo-GGUF es una compilación cuantizada y estructuralmente podada del modelo denso multimodal Muse-Glimmer-30B (meta-models), publicada por Omega-Factory. El modelo original es un transformer denso de 52 capas que procesa texto e imagen (pipeline image-text-to-text), con una ventana de contexto declarada de 131.072 tokens. Esta versión Turbo reduce el peso en disco de 55,73 GB (BF16) a 17,66 GB en su cuantización recomendada Q4_K_M, es decir, un 68,3 % menos, manteniendo según el autor una precisión prácticamente idéntica en ARC-MC y MATH-500 y una caída de 2 puntos porcentuales en GSM8K.

La relevancia de esta ficha radica en que combina tres operaciones que conviene distinguir: poda estructural de las capas feed-forward (el ancho FFN pasa de 19.968 a 17.152), cuantización GGUF en tres variantes (Q8_0, Q4_K_M y Q3_K_M) y empaquetado para llama.cpp/Ollama con un proyector multimodal separado en BF16. El resultado es un modelo de ~25.000 millones de parámetros que cabe en GPUs de consumo alto y en GPUs de datacenter con amplio margen, algo poco habitual en modelos multimodales de este tamaño.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y el autor publica hashes SHA-256 por archivo junto con evaluaciones pareadas McNemar frente al BF16 de referencia, un nivel de trazabilidad poco frecuente en repositorios GGUF de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), 52 capas, FFN 19.968 → 17.152 tras poda |
| Parametros totales | 24.930.840.064 (~24,9 B) según metadatos del Hub; la model card cita 26.852.672.512 para el base |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q3_K_M; proyector multimodal en BF16 |
| Idiomas soportados | Inglés (`en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector `mmproj` en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con atención estándar y FFN de anchura 19.968, que esta compilación reduce a 17.152 mediante poda estructural de las capas feed-forward. No es un modelo MoE: todos los parámetros participan en cada token generado, lo que simplifica el despliegue pero encarece la inferencia frente a alternativas dispersas del mismo tamaño nominal. La componente multimodal se resuelve con un proyector separado (`Muse-Glimmer-30B-Turbo-mmproj-BF16.gguf`) que se carga junto al modelo principal en `llama-mtmd-cli`, de modo que el texto y la imagen comparten el mismo decodificador.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o ajuste por preferencias; la model card del repositorio cuantizado no los detalla y no se ha localizado la ficha del modelo base en la información proporcionada. La innovación técnica documentada es la propia cadena de compresión: poda de FFN seguida de cuantización, con verificación mediante hashes SHA-256 por archivo y evaluación pareada ítem a ítem (McNemar) contra el BF16 de referencia, reportando tanto los aciertos que se rompen como los que se arreglan. El autor advierte explícitamente que las pequeñas ganancias en muestras de 200 preguntas son varianza de evaluación y no una mejora real sobre BF16.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Comprensión de imágenes (image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre el contenido de una imagen, mediante el proyector `mmproj` en BF16.
- Razonamiento matemático y aritmético de varios pasos (GSM8K, MATH-500 evaluados).
- Razonamiento de sentido común y conocimiento general (ARC-Challenge evaluado).
- Contexto largo de hasta 131.072 tokens, adecuado para documentos extensos o conversaciones prolongadas.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, modo thinking explícito, audio ni agentes multi-paso en la información disponible.

## Casos de uso

- Descripción y etiquetado de imágenes a escala: el modelo puede procesar lotes de imágenes con el proyector multimodal y generar descripciones o metadatos estructurados, aprovechando que el Q4_K_M ocupa 17,66 GB en disco y cabe en una sola GPU de 24 GB.
- Asistencia documental con contexto largo: con 131.072 tokens de ventana se pueden ingerir contratos, informes o expedientes completos y formular preguntas sobre ellos sin trocear el documento.
- Tutoría y resolución de problemas matemáticos: los resultados en GSM8K (90,5 % en Q4_K_M) y MATH-500 (48,5 %) lo hacen utilizable para explicar pasos intermedios en problemas de nivel escolar y preuniversitario, con verificación humana en los de mayor dificultad.
- Chat de atención al cliente en inglés: conversaciones multi-turno con historial largo y adjuntos de imagen (capturas de pantalla, fotos de producto) gracias a la entrada multimodal y a la ventana de contexto.
- Despliegue en estaciones de trabajo con una sola GPU: al caber en 24 GB en Q4_K_M, sirve para prototipado local y demos internas con `llama-server` u Ollama, sin depender de infraestructura de datacenter.
- Extracción de información de documentos escaneados combinando OCR externo y razonamiento visual: el modelo interpreta el layout y responde preguntas sobre formularios o recibos.
- Evaluación comparativa de cuantizaciones en pipelines de CI: los hashes SHA-256 y las tablas McNemar permiten reproducir la comparación Q8_0/Q4_K_M/Q3_K_M frente a BF16 como control de regresión.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, sobre muestras pareadas de 200 ítems por benchmark:

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 |
|---|---:|---:|---:|---:|---:|
| Base BF16 | 55,73 GB | 1,00x | 97,00 % | 92,50 % | 48,50 % |
| Q8_0 | 26,51 GB | 2,10x | 97,50 % (+0,50 pp) | 91,00 % (-1,50 pp) | 48,50 % (+0,00 pp) |
| Q4_K_M | 17,66 GB | 3,16x | 97,00 % (+0,00 pp) | 90,50 % (-2,00 pp) | 48,50 % (+0,00 pp) |
| Q3_K_M | 13,16 GB | 4,23x | 96,50 % (-0,50 pp) | 91,50 % (-1,00 pp) | 48,50 % (+0,00 pp) |

Intervalos de confianza al 95 % reportados para Q4_K_M: GSM8K -2,00 pp [-3,95, -0,05]; ARC-MC +0,00 pp [-2,41, 2,41]; MATH-500 +0,00 pp [-4,81, 4,81]. En el desglose McNemar de Q4_K_M, GSM8K rompe 4 ítems y arregla 0; MATH-500 rompe 12 y arregla 12; ARC-Challenge rompe 3 y arregla 3. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño en disco no equivale a VRAM; como referencia, Q4_K_M son 17,66 GB de pesos, a los que hay que sumar la caché KV, que con 131.072 tokens de contexto y 52 capas puede ser muy elevada. El autor recomienda hacer perfilado de memoria pico antes de desplegar.
- GPU validadas por el autor: NVIDIA H200 (entorno de evaluación declarado).
- GPU recomendadas: H100/H200 para contexto completo; A100 80 GB para contextos largos; RTX 4090 (24 GB) para Q4_K_M con contexto moderado y Flash Attention activada.
- Cabe en GPU de consumo: sí, Q4_K_M (17,66 GB) y Q3_K_M (13,16 GB) caben en RTX 4090, RTX 3090 y tarjetas de 16-24 GB; Q8_0 (26,51 GB) requiere 32 GB o más o descarga parcial a CPU.
- Opciones de despliegue: `llama-cli`, `llama-server`, `llama-mtmd-cli` (multimodal), Ollama (`ollama run hf.co/...`), y cualquier backend compatible con GGUF. El autor no documenta vLLM ni TGI para este artefacto.
- Parámetros de muestreo recomendados: temperatura 0,0 y semilla 42 para evaluación determinista; temperatura 0,6-0,7 con `min_p = 0,01` para chat interactivo; `-ngl 99 -fa on` para descargar todas las capas en GPU con Flash Attention.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada, por lo que la comparación se limita a características estructurales verificables.

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Turbo Q4_K_M (este) | ~24,9 B (denso, podado) | 131.072 | Sí (texto + imagen) | Apache 2.0 | GGUF |
| Muse-Glimmer-30B base BF16 | ~26,9 B (denso) | 131.072 | Sí | Apache 2.0 | safetensors/BF16 |
| Alternativas densas ~30 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de la misma categoría (densos multimodales de 25-35 B) no puede completarse con los datos disponibles; se indica "no disponible" para evitar cifras no verificadas.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- El modelo ha sufrido poda estructural de las capas FFN además de cuantización: no es una simple conversión a GGUF, y el autor reconoce que el campo `base_model_relation` del Hub no tiene un valor adecuado para "pruned".
- Caída medible en GSM8K de 2,00 pp en Q4_K_M, con 4 ítems rotos y 0 arreglados en la muestra de 200; en tareas aritméticas de producción conviene validar con el propio conjunto de datos.
- Las evaluaciones se basan en 200 ítems por benchmark, con intervalos de confianza que cruzan cero en ARC-MC y MATH-500: no demuestran equivalencia exacta con BF16, solo que no se detectan diferencias a ese tamaño de muestra.
- Riesgo de alucinación inherente a modelos generativos; no se documentan mitigaciones específicas ni datos de calibración.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o toxicidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el proyector multimodal deben verificarse por separado en sus respectivas fichas.
- El tamaño en disco no es la VRAM necesaria: la caché KV con 131.072 tokens puede exceder la memoria de GPUs de consumo y provocar errores de OOM si no se ajusta el contexto.
- El repositorio no registra likes y tiene 1.793 descargas; es un artefacto de terceros, no una publicación oficial de meta-models, por lo que la reproducibilidad depende de los hashes publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Omega-Factory/Muse-Glimmer-30B-Turbo-GGUF
- Página de release y benchmarks del autor: https://omega-factory.ai/models/muse-glimmer-30b-turbo-gguf-v1
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
