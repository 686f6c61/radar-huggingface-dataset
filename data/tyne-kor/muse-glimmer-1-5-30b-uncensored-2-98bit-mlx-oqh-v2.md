# Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2

## Resumen

Muse Glimmer 1.5 30B Uncensored (2.98-bit MLX, oQh v2) es una conversión cuantizada en precisión mixta, publicada por Tyne-kor, del checkpoint BF16 de OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored. El objetivo es doble: reducir el peso en disco a 14,73 GB para que el modelo quepa con holgura en memoria unificada de Apple Silicon, y conservar intactas las capacidades multimodales (texto, imagen y vídeo) manteniendo el codificador de visión y las normalizaciones en BF16.

El modelo original es un decoder denso de 52 capas (MuseGlimmerForConditionalGeneration) con 202.048 tokens de vocabulario y una ventana configurada de 1.048.576 tokens. La versión "Uncensored" incorpora una edición de reducción de rechazos (abliterated) sobre las proyecciones de salida, y esta conversión respeta esa edición copiando los pesos, escalas y sesgos correspondientes del checkpoint MLX 4-bit.

Su relevancia práctica es que ofrece un formato de 2,98 bits por peso —el dato se refiere a las 416 matrices lineales de los bloques transformer, no al modelo completo— con un ahorro de 4,78 GB (24,5%) frente al MLX 4-bit equivalente, a cambio de una fidelidad algo menor respecto a BF16. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MuseGlimmerForConditionalGeneration, 52 capas decoder densas con codificador de vision BF16 (no MoE) |
| Parametros totales | No disponible (el aviso del repositorio advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens configurados; el rendimiento a longitud completa no ha sido probado |
| Tipos de cuantizacion | Mixta: T2 trellis en gate/up del MLP (104 matrices), afina 3-bit con grupo 128 en Q, K, V y gate (208 matrices), afina 4-bit con grupo 64 en salida de atencion y down del MLP (104 matrices), afina 4-bit grupo 64 en embedding y LM head; vision y normalizaciones en BF16 |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | Apache 2.0 (con license_link al repositorio meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | Safetensors para MLX (53 shards, 2.376 entradas de tensor, 14.732.760.960 bytes) |
| Vocabulario | 202.048 tokens |
| Bits por peso efectivos | 2,979864 (calculado sobre 25.163.726.848 pesos logicos en 9.373.059.072 bytes con sobrecarga de empaquetado) |
| Carga completa de tensores | 14.732.468.224 bytes |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de la familia MuseGlimmer, con 52 capas y una torre de visión que permanece en BF16 en esta conversión. El pipeline declarado es image-text-to-text, con etiquetas que indican soporte de vídeo y de entradas texto-imagen. El modelo no emplea mezcla de expertos, por lo que no hay parámetros activos distintos del total.

No se realizó ningún entrenamiento adicional para esta conversión: sólo se modificó el almacenamiento de pesos. La receta de cuantización combinó tres esquemas de precisión sobre las 416 matrices lineales del cuerpo transformer: codificación trellis T2 para gate y up del MLP (con 512 muestras de calibración de 512 tokens, cubriendo código, tool calling, razonamiento, conversación y texto multilingüe, y 512 rotaciones de entrada y 128 de salida con 1.024 candidatos), cuantización afín de 3 bits con grupo 128 para las proyecciones Q, K, V y gate de atención (estadísticas de entrada del modelo BF16), y afín de 4 bits con grupo 64 para salida de atención, down del MLP, embedding y LM head. Las 104 matrices de salida editadas conservan los pesos, escalas y sesgos del checkpoint MLX 4-bit, de modo que la edición de reducción de rechazos del modelo original sobrevive a la conversión.

La edición que elimina rechazos proviene del checkpoint BF16 upstream de OpenUncensored; el autor de esta release indica expresamente que no ha hecho fine-tuning sobre ella. El repositorio incluye índice, processor, tokenizer, plantilla de chat y ajustes de generación; el draft opcional DFlash-2 y los motores de inferencia personalizados se distribuyen aparte o fuera del repositorio.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat incluida.
- Comprensión de imágenes (image-text-to-text) y de vídeo con salida textual, sujeto al soporte del runtime.
- Razonamiento de varios pasos y modo de razonamiento de esfuerzo ajustable (el autor menciona "low reasoning effort" en sus pruebas).
- Generación de código, tool calling y conversación multilingüe en el conjunto de calibración, lo que indica que el pipeline soporta esas tareas.
- Reducción de rechazos (abliterated/uncensored) heredada del modelo base, con menor tasa de negativas a responder.
- Bilingüe en inglés y coreano.
- Modo de decodificación especulativa mediante un draft externo (DFlash-2), no incluido en el repositorio.

## Casos de uso

- Asistente local multimodal en Mac: el modelo cabe en 14,73 GB de pesos y puede ejecutarse en Apple Silicon con memoria unificada de 32 GB o más, permitiendo conversaciones con imagen y vídeo sin salida a la nube.
- Análisis de vídeo y fotogramas para descripción o extracción de información: el pipeline image-text-to-text sumado a la etiqueta de vídeo permiten resumir material audiovisual en local, siempre que el runtime cargue las entradas de vídeo.
- Atención al cliente en inglés y coreano: la ventana configurada de 1.048.576 tokens permite conversaciones muy largas, aunque el rendimiento a longitud completa no está validado.
- Asistente de código y tool calling en un runtime MLX servido de forma local: el autor midió decodificación especulativa con un draft DFlash-2, lo que resulta util para bucles de agente con muchas llamadas cortas.
- Generación de texto creativo sin filtros en coreano: el autor evaluó con prompts de escritura coreana; la combinación de modelo abliterated y buen согласование en coreano lo hace adecuado para redacción libre.
- Herramienta de anotación de datos multilingüe: con dos idiomas y licencia Apache 2.0, puede desplegarse para etiquetar corpus de imagen-texto o generar descripciones de entrenamiento.
- Motor de chat embebido en aplicaciones de escritorio macOS: el formato MLX y la reducción de 4,78 GB frente al 4-bit facilitan distribuirlo en un repositorio de 14,8 GB.
- Prototipado de investigación sobre cuantización agresiva: los datos de acuerdo top-1, cobertura top-5 y KL frente a BF16 permiten reproducir y comparar esquemas T2 trellis en un modelo dense de 52 capas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor sí publica métricas de fidelidad de la cuantización frente a BF16 sobre 6.272 posiciones de next-token y métricas de velocidad en un Mac mini M4 Pro.

Comparación de fidelidad frente a BF16 (56 extractos de siete categorías FITQ y 16 muestras de coreano, máximo 768 tokens por extracto):

| Conjunto | Build | Top-1 agreement | Top-5 coverage | KL media (BF16 → variante) |
|---|---|---:|---:|---:|
| Todas las 6.272 posiciones | MLX 4-bit | 93,0% | 99,6% | 0,0560 |
| Todas las 6.272 posiciones | Esta build | 90,1% | 99,3% | 0,1274 |
| Coreano, 896 posiciones | MLX 4-bit | 91,5% | 99,6% | 0,0779 |
| Coreano, 896 posiciones | Esta build | 87,2% | 99,4% | 0,1639 |

Mediciones en Mac mini M4 Pro (GPU de 20 núcleos, 64 GB de memoria unificada, macOS 26.6.2), con cuatro prompts de escritura en coreano de 190 a 201 tokens de entrada, servidores en caliente y razonamiento de esfuerzo bajo:

| Configuracion | Mediana primer texto visible | Mediana de finalizacion | Texto visible tras el primer chunk | Texto visible incluyendo espera |
|---|---:|---:|---:|---:|
| Splash R6 personalizado + Meta DFlash-2 INT4 + KV INT8 | 15,80 s | 18,22 s | 67,55 tok/s | 8,53 tok/s |
| oMLX 0.8.7 parcheado + draft QAT INT4 + KV BF16 | 45,39 s | 50,71 s | 25,03 tok/s | 2,82 tok/s |

## Requisitos de hardware

- Pesos en disco e inferencia: 14,73 GB en safetensors MLX; el modelo completo ocupa 14.732.760.960 bytes en ficheros.
- Memoria unificada: debe sumarse al peso del KV cache. En las pruebas con KV INT8 se obtuvieron 67,55 tok/s en un Mac mini con 64 GB; el uso con contexto muy largo exigiría más memoria.
- Plataforma objetivo: Apple Silicon con la librería MLX. El autor probó en Mac mini M4 Pro con GPU de 20 núcleos.
- Carga obligatoria de un loader compatible: hace falta soporte de Muse Glimmer con oQh v2 T2 trellis y pesos afines de 3 y 4 bits en el mismo checkpoint. oMLX 0.8.7 de serie rechaza esta arquitectura para oQh v2, según el aviso del README.
- Descodificación especulativa: se puede usar un draft DFlash-2 INT4 (distribuido aparte), lo que multiplica la tasa de tokens visibles por segundo.
- Opciones de despliegue: MLX (librería declarada), oMLX 0.8.7 parcheado y el motor propio Splash R6 mencionado por el autor. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- VRAM: no disponible (el repositorio advierte de que no debe inferirse el tamaño de pesos ni la VRAM del recuento de parámetros; el dato fiable es el tamaño de los ficheros).

## Comparativa con modelos similares

| Modelo | Formato / bits | Tamaño de pesos | Contexto | Licencia | Fidelidad a BF16 (top-1) | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (Tyne-kor, 2.98-bit MLX oQh v2) | MLX, 2,98 bits medios | 14,73 GB | 1.048.576 configurados | Apache 2.0 | 90,1% | Repositorio publicado, 0 descargas y 0 likes en el momento del registro |
| Muse-Glimmer-1.5-30B-Uncensored MLX 4-bit | MLX, 4 bits | 19,51 GB equivalentes (14,73 + 4,78 GB de ahorro) | 1.048.576 configurados | Apache 2.0 | 93,0% | Disponible en mlx-community |
| Muse-Glimmer-1.5-30B-Uncensored BF16 (OpenUncensored) | BF16 | No disponible | 1.048.576 configurados | Apache 2.0 | Referencia | Disponible en OpenUncensored |

No se dispone de datos de otros modelos de 30B comparables en la información proporcionada.

## Limitaciones y advertencias

- Fidelidad reducida: el acuerdo top-1 baja del 93,0% (4 bits) al 90,1% y la KL media más que se duplica (0,0560 a 0,1274); en coreano cae al 87,2%. Las métricas miden distribuciones en muestras cortas, no precisión de tareas.
- La cifra "2,98 bits" no incluye embedding, LM head, normalizaciones ni visión, que se almacenan en 4 bits o BF16; no debe interpretarse como cuantización uniforme.
- Compatibilidad de runtime: el modelo combina T2 trellis con pesos afines de distinto ancho, y el propio oMLX 0.8.7 de serie lo rechaza. Cualquier intento de importarlo en un loader estándar fallará hasta verificar LOADING.md.
- Sesgos: al ser una edición abliterated/uncensored, la tasa de rechazo es baja por diseño; también es esperable que aparezca contenido sensible o grosero sin filtro, y que la edición haya degradado ligeramente capacidades de razonamiento o seguridad. No hay evaluación publicada de tasa de rechazo ni de sesgos.
- Alucinación: sin benchmark de tarea ni evaluación de fiabilidad, no hay datos sobre alucinación; en un modelo sin refuerzo específico de veracidad y de 30B, el riesgo en producción es real.
- Contexto: aunque se configuran 1.048.576 tokens, el autor advierte explícitamente de que el rendimiento a longitud completa no ha sido probado. Hay que asumir fallos de recuperación con ventanas enormes.
- Idiomas: la model card declara sólo inglés y coreano; el castellano no está soportado formalmente y la calidad no está verificada.
- Licencia: Apache 2.0 permite uso comercial, pero el license_link apunta a un fichero de meta-models/Muse-Glimmer-1.5-30B; conviene comprobar los términos y la política de uso admitida antes de desplegar comercialmente.
- Procedencia y verificación: el modelo tiene 0 descargas y 0 likes, el recuento de parámetros no está verificado y el aviso del repositorio recuerda que los números "según pesos" son el único dato fiable; conviene revisar SHA256SUMS antes de usar los ficheros.
- Repositorio de 14,8 GB: la descarga y el almacenamiento son un coste relevante, y el conjunto de draft DFlash-2 y los motores personalizados no están incluidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2
- Modelo base (BF16): https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored/tree/c3dfca9ffb812d77a89ea5976565de8da79242dc
- Checkpoint MLX 4-bit de origen: https://huggingface.co/mlx-community/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit/tree/b9b46f683a2a5831612adc0a0f6312454e68ad12
- Licencia (enlace de la model card): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/LICENSE
- Notas de carga: https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/LOADING.md
- Sumas de comprobación SHA256: https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/SHA256SUMS
- Detalles de cuantización: https://huggingface.co/Tyne-kor/Muse-Glimmer-1.5-30B-Uncensored-2.98bit-MLX-oQh-v2/blob/main/QUANTIZATION.json
- Corpus de evaluación FITQ: https://github.com/Morrowmake/fitq/tree/231bc88e20e3c3f49fb6e76bb116a91d6ab42cad/fitq/text
