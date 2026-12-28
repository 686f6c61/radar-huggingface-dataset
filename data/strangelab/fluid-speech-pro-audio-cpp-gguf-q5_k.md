# strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K

## Resumen

Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K es una cuantización en formato GGUF (Q5_K, 5 bits) del modelo de reconocimiento automático de voz Fluid Speech Pro de FluidVoice Labs, adaptada para su ejecución con la librería audio.cpp en Apple Silicon. El modelo base emplea una arquitectura de tipo Parakeet (encoder-decoder para transcripción verbatim) y este repositorio distribuye un único archivo de 557 MB, un 39,3 % más pequeño que la cuantización estándar Q8_0 (918 MB).

Resuelve la transcripción offline y local de audio en 26 idiomas europeos (inglés, alemán, francés, español, neerlandés, maltés, checo, rumano, ucraniano y otros), sin necesidad de conexión a servicios en la nube. Es relevante para desarrolladores que quieren dictado o ASR de larga duración en portátiles Apple silicon con consumo de memoria reducido y sin sacrificar precisión frente a Q8_0: en la evaluación del autor, Q5_K obtiene un WER de 8,15 % frente al 8,23 % de Q8_0 sobre 80 clips, y el mismo WER de 27,87 % sobre otros 30 clips.

Publicado el 14 de diciembre de 2026 y actualizado el 27 de diciembre de 2026, acumula 591 descargas y 0 likes. Está pensado explícitamente para transcripción offline verbatim multicanal de voz en Mac con GPU Metal (M4), con modelo base FluidVoice-Labs/fluid-speech-pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet (encoder-decoder de reconocimiento de voz), según etiquetas del autor; detalles internos no disponibles |
| Parametros totales | no disponible (solo se indica el tamaño del archivo: 556.868.128 bytes ≈ 557 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo ASR basado en audio, no en texto) |
| Tipos de cuantizacion | Q5_K (este repo); el autor compara con Q8_0 y Q4_K experimentales |
| Idiomas soportados | 26 idiomas: en, bg, hr, cs, da, nl, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, sk, sl, es, sv, ru, uk |
| Licencia | cc-by-4.0 |
| Formato de pesos | GGUF, para audio.cpp; incluye configuración y tokenizer en el mismo archivo |

## Arquitectura y entrenamiento

El modelo base FluidVoice-Labs/fluid-speech-pro se etiqueta como «parakeet», lo que indica una arquitectura de reconocimiento automático de voz de tipo encoder-decoder (familia Parakeet de NVIDIA), aunque la model card no detalla capas, dimensión de embeddings, número de parámetros ni número de tokens de entrenamiento. La variante aquí publicada es exclusivamente una cuantización Q5_K de esos pesos: no se ha reentrenado ni afinado el modelo base, solo se han reducido los pesos a 5 bits con cuantización K-quants para ejecutarse en audio.cpp.

No se dispone de información sobre la composición del dataset de entrenamiento, si hubo RLHF/DPO (poco habitual en ASR), ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. La model card sí describe que el modelo trabaja en modo verbatim (transcripción literal, sin normalización de estilo), que soporta detección automática de idioma (usada en la evaluación de maltés) y que incluye tokenizer y configuración empaquetados en el archivo GGUF. La precisión medida se acerca a la de Q8_0: en 80 clips de VoxPopuli, Q5_K iguala el transcript normalizado de Q8_0 en 78 y no empeora en ninguno, con un único output vacío.

## Capacidades

- Reconocimiento automático de voz (ASR) offline y verbatim en 26 idiomas europeos, con detección automática de idioma.
- Transcripción de clips cortos y grabaciones de dictado en Apple silicon (probado en M4 con Metal).
- Compatible con la librería audio.cpp y con alineación opcional mediante WhisperX (usado en la evaluación del autor).
- Salida de texto con marcas de tiempo por palabra cuando se combina con un alineador (en la prueba neerlandesa, el par Q5_K + alineador compacto alcanzó 766/1.311 palabras dentro de ±80 ms, frente a 770/1.311 del par Q8_0 + alineador original).
- No es un modelo de lenguaje: no genera texto, no hace razonamiento, ni tool calling, ni agentes, ni visión/audio-generativo.
- No se documentan modos de pensamiento ni capacidades multimodales más allá del audio de entrada.

## Casos de uso

- Dictado local en macOS: sustituir servicios de dictado en la nube por inferencia en un único archivo de 557 MB sobre Apple silicon; Q5_K ofrece prácticamente el mismo WER que Q8_0 (8,15 % frente a 8,23 %) con un 39,3 % menos de descarga y de memoria.
- Transcripción de reuniones y grabaciones largas en 26 idiomas europeos: el modelo está entrenado para verbatim y detección automática de idioma, por lo que puede procesar material multilingüe sin configurar el idioma a mano.
- Subtitulado con marcas de tiempo a nivel de palabra: combinado con un alineador (WhisperX o el alineador compacto mencionado en la model card), el Q5_K permite generar subtítulos con precisión de ±80 ms en neerlandés con solo 1,19 GB de archivos totales frente a 2,18 GB del stack Q8_0.
- Procesado de audio parlamentario o de archivo público: el autor lo evalúa sobre VoxPopuli (subconjuntos alemán, inglés, español, francés), un corpus de discurso parlamentario; es adecuado para transcribir registros de dominio público con licencia CC-BY-4.0.
- Aplicaciones de accesibilidad y transcripción de voz en escritorio: al ser offline y no requerir GPU dedicada potente, puede integrarse en herramientas de escritorio para personas con dificultades de escritura o audición.
- Pipelines de ASR para idiomas de menor recursos dentro de la UE (maltés, estonio, letón, lituano, esloveno): el autor reporta WER de 18,41 % en maltés (FLEURS validation, 404 clips), mejor que Parakeet TDT 0,6B v3 Q8_0 (20,86 %) y que su propio Q8_0 (18,56 %).
- Procesado por lotes en servidores modestos: el archivo de 0,6 GB del repo cabe en cualquier equipo con Metal o CPU, sin necesidad de GPUs de datacenter.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente). Todos los valores provienen del `model-index` de la model card.

### VoxPopuli (test subsets), M4 Metal, audio.cpp

| Conjunto | Métrica | Q5_K | Q8_0 | Q4_K (experimental) |
|---|---|---:|---:|---:|
| 80 clips DE/EN/ES/FR | WER | 8,15 % (96/1.178) | 8,23 % (97/1.178) | 8,23 % (97/1.178) |
| 30 clips adicionales ET/LT/SL | WER | 27,87 % (204/732) | 27,87 % (204/732) | 29,23 % (214/732) |
| — | Transcripciones normalizadas iguales a Q8_0 (80 clips) | 78 | — | — |
| — | Transcripciones normalizadas iguales a Q8_0 (30 clips) | 15 | — | — |
| — | Clips con más errores que Q8_0 (80 / 30) | 0 / 5 | — | — |
| — | Salidas vacías (80 / 30) | 1 / 0 | — | — |
| — | Tamaño del archivo | 556.868.128 B | 918.042.928 B | 490 MB aprox. |
| — | Reducción frente a Q8_0 | 39,342 % | — | — |

### Prueba neerlandesa IFA (96 clips, 8 hablantes, audio.cpp 0.9.8)

| Métrica | Valor |
|---|---:|
| Palabras de referencia (incluyendo omisiones) | 1.311 |
| Q5_K solo dentro de ±80 ms en ambos extremos | 372 |
| Q5_K + alineador neerlandés compacto dentro de ±80 ms | 766 |
| Q8_0 + alineador original dentro de ±80 ms | 770 |
| Palabras movidas fuera de ±80 ms por la alineación | 40 |
| Tamaño combinado Q5_K + alineador compacto | 1.187,88 MB |
| Tamaño combinado Q8_0 + alineador original | 2.180,14 MB |

### FLEURS maltés (validación, 404 clips, 150 frases, 9.185 palabras), M4 Metal, audio.cpp 0.9.8

| Modelo | WER (%) | CER sin espacios (%) | Errores de palabra |
|---|---:|---:|---:|
| Fluid Speech Pro Q5_K | 18,41 | 5,52 | 1.691 |
| Fluid Speech Pro Q8_0 | 18,56 | 5,61 | 1.705 |
| Parakeet TDT 0.6B v3 Q8_0 | 20,86 | 7,19 | 1.916 |

## Requisitos de hardware

- VRAM/memoria: el archivo pesa 556.868.128 bytes (≈ 557 MB), más el archivo audio.cpp de 46 MB que el autor excluye de la comparación. La inferencia cabe holgadamente en la memoria unificada de cualquier Mac con Apple silicon.
- GPU recomendadas: Apple M4 (Metal) es el entorno en el que el autor ha medido todos los benchmarks; no se han publicado mediciones para GPU NVIDIA, AMD u otras plataformas.
- ¿Cabe en GPU de consumo? No hay datos fuera de Apple silicon; en Mac con chip M1 en adelante el tamaño de 0,6 GB es trivial.
- Opciones de despliegue: librería audio.cpp (versión 0.9.8 usada en las pruebas); también se menciona WhisperX 3.8.6 para alineación opcional. No se documenta soporte en vLLM, Ollama, llama.cpp o TGI (son herramientas de modelos de lenguaje, no de ASR).
- Latencia y throughput: no disponibles en la información proporcionada; solo se indica que las pruebas se ejecutaron en M4 con backend Metal, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | WER maltés (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Fluid Speech Pro Q5_K (este repo) | GGUF Q5_K para audio.cpp | 557 MB | 26 | 18,41 % | CC-BY-4.0 | Hugging Face (strangelab) |
| Fluid Speech Pro Q8_0 | GGUF Q8_0 para audio.cpp | 918 MB | 26 | 18,56 % | según autor: repositorio Etherll/Fluid-Speech-Pro-GGUF | Hugging Face (Etherll) |
| Fluid Speech Pro Q4_K experimental | GGUF Q4_K para audio.cpp | ~490 MB | 26 | no disponible | CC-BY-4.0 | Hugging Face (referido en la model card) |
| Parakeet TDT 0.6B v3 Q8_0 | ASR Parakeet | ~0,6 B parámetros | no disponible | 20,86 % | no disponible en la información | Hugging Face (referido en la model card) |

Nota: la model card no menciona Whisper ni otros modelos comparables; la única comparativa directa disponible es con la cuantización Q8_0 del mismo modelo y con Parakeet TDT 0,6B v3 Q8_0 en maltés.

## Limitaciones y advertencias

- Benchmarks muy pequeños y no verificados: el autor marca `verified: false` en las métricas; los paneles son de 80+30 clips de VoxPopuli y 404 clips de FLEURS maltés, insuficientes para conclusiones generales.
- WER alto en estonio, letón y lituano: 27,87 % en el conjunto adicional. En la prueba de confirmación, Q5_K tiene 5 clips de 30 peor que Q8_0, por lo que la paridad con Q8_0 no es uniforme.
- Salida vacía ocasional: 1 clip sin transcripción en 80 en el panel alemán/inglés/español/francés; los pipelines deben gestionar salidas vacías.
- Riesgo de alucinación en ASR: no se documenta; los modelos de transcripción verbatim pueden reproducir erróneamente palabras o insertar texto recurrente en segmentos de ruido, pero no hay datos específicos en la model card.
- Sesgos: no se informa de estudios de sesgo; los datos de evaluación proceden de discurso parlamentario (VoxPopuli) y de lecturas (FLEURS), dominios formales, por lo que el rendimiento en voz coloquial, ruido de fondo o acentos no está documentado.
- Idiomas: 26 idiomas europeos, sin cobertura de español latinoamericano, lenguas asiáticas ni árabes; no se informa de calidad por idioma individual salvo el maltés.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero debe respetarse la cita del autor y del modelo base; verificar siempre la licencia del modelo base FluidVoice-Labs/fluid-speech-pro, que no se detalla en el contenido disponible.
- Plataforma: solo se ha probado en Apple silicon con Metal; el comportamiento en CPU x86 o GPU no Apple no está documentado.
- No es un modelo de lenguaje: no puede usarse para resúmenes, traducción, Q&A ni razonamiento; solo produce transcripciones.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K
- Modelo base: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro
- Cuantización estándar Q8_0 del autor: https://huggingface.co/Etherll/Fluid-Speech-Pro-GGUF
- Dataset de evaluación VoxPopuli: https://huggingface.co/datasets/facebook/voxpopuli
- Dataset de evaluación FLEURS: https://huggingface.co/datasets/google/fleurs
