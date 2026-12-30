# UmidjonSubxonqulov/uzbek-asr-output-units

## Resumen

`uzbek-asr-output-units` es un conjunto de 20 puntos de control (checkpoints) para reconocimiento automático del habla en uzbeko, desarrollado por Umidjon Subxonqulov (Universidad Estatal de Bujara). Se trata de un estudio comparativo sobre vocabularios de salida: parte del codificador preentrenado XLS-R 300M de Meta (`facebook/wav2vec2-xls-r-300m`) y le añade una capa lineal CTC, ajustándolo sobre voz leída en uzbeko durante 40.000 actualizaciones.

El eje del trabajo es la elección de la unidad de salida: caracteres (29 unidades), sílabas ortográficas por reglas (3.911) o BPE con SentencePiece (256). Los resultados muestran que el vocabulario de caracteres es el más robusto en el conjunto de comparación principal, con un WER de test de 17,08 % sin modelo de lenguaje y 14,19 % con un 4-grama de palabras, frente al 18,26 % / 14,81 % de las sílabas y el 20,18 % / 16,30 % de BPE-256 (media de tres semillas y tres conjuntos de test: USC, Common Voice y FLEURS).

Es relevante ahora porque documenta de forma reproducible una decisión de diseño poco estudiada en lenguas de bajos recursos: la unidad de salida afecta al WER en más de tres puntos absolutos con el mismo presupuesto de entrenamiento y los mismos datos. El repositorio incluye los 20 checkpoints (25,4 GB en total), código de transcripción con verificación de hashes, configuración, plan de pruebas y tablas de resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Wav2Vec2ForCTC: codificador XLS-R 300M con capa lineal CTC |
| Parámetros totales | ~300M (arquitectura base XLS-R 300M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de ASR sobre audio; ventana de entrada no especificada en la model card) |
| Tipos de cuantización | No disponible (checkpoints en float32) |
| Idiomas soportados | Uzbeko (`uz`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Dictámenes de estado PyTorch (424 tensores, float32); no son carpetas `from_pretrained` |

Datos adicionales relevantes: tamaño del repositorio 25,6 GB; 20 checkpoints de ~1,26–1,28 GB cada uno; base declarada `facebook/wav2vec2-xls-r-300m`.

## Arquitectura y entrenamiento

Cada checkpoint es el codificador preentrenado XLS-R 300M al que se ha añadido una única capa lineal de salida CTC y se ha ajustado para reconocimiento de voz leída en uzbeko durante 40.000 actualizaciones. El vocabulario de salida varía entre configuraciones: CHAR (29 unidades), SYL (3.911 sílabas ortográficas generadas por un algoritmo de silabificación por reglas incluido en el repositorio), BPE-256 (SentencePiece con 256 entradas), SYL-FB (sílabas con las vistas menos de tres veces en entrenamiento deletreadas como caracteres) y BPE-MATCH (BPE del mismo tamaño que el vocabulario de sílabas, 3.911 entradas).

Los nueve modelos principales (tres vocabularios, tres semillas) se entrenaron sobre las mismas 146.000 locuciones (147,6 horas) procedentes del Uzbek Speech Corpus y de Mozilla Common Voice, con el mismo orden de lotes. Los nueve modelos de curva de aprendizaje usaron subconjuntos anidados de 10, 25 y 50 horas con el vocabulario del conjunto completo. El checkpoint seleccionado de cada ejecución es el que minimiza el WER en desarrollo. No se indica en la información disponible el uso de RLHF, DPO ni un modelo de lenguaje durante el ajuste; el 4-grama de palabras se emplea solo en decodificación.

## Capacidades

- Transcripción de voz a texto en uzbeko con salida CTC.
- Tres esquemas de salida alternativos: caracteres, sílabas ortográficas y tokens BPE.
- Decodificación con y sin modelo de lenguaje de 4-grama de palabras (los modelos de lenguaje no se distribuyen).
- Verificación de integridad de los checkpoints mediante hashes en la herramienta de transcripción del repositorio.
- No soporta tool calling, function calling, razonamiento multi-paso, visión, audio de salida ni modo de pensamiento.
- Multilingüismo: únicamente uzbeko; no hay capacidades multilingües declaradas.

## Casos de uso

- Transcripción de voz leída en uzbeko: uso directo con `Wav2Vec2ForCTC` y el decodificador CTC, adecuado para locuciones de corpus y lectura de textos, que es el dominio de entrenamiento (voz leída de USC y Common Voice).
- Investigación sobre vocabularios de salida en ASR de bajos recursos: el repositorio permite reproducir las 20 ejecuciones con el mismo orden de lotes, útil para comparar CHAR frente a SYL y BPE con presupuestos de entrenamiento fijos.
- Línea base para lenguas túrquicas de bajos recursos: el ajuste sobre 147,6 horas y los resultados de curva de aprendizaje (10, 25 y 50 horas) sirven de referencia para estimar cuánto dato adicional hace falta.
- Evaluación comparativa sobre FLEURS: uno de los tres conjuntos de test empleados, útil para medir la degradación fuera del dominio de voz leída del corpus.
- Extracción de transcripciones para conjuntos de datos de voz: el modelo produce texto máquina-generado que puede usarse como etiquetado preliminar, siempre con la divulgación exigida por las condiciones de Common Voice.
- Análisis de errores por unidad de salida: comparar CHECKPOINT CHAR, SYL y BPE sobre el mismo audio permite estudiar si los errores son ortográficos, silábicos o de subpalabras.

## Benchmarks y rendimiento

WER en %. Dev: media de los conjuntos de desarrollo de USC y Common Voice en el paso seleccionado. Test: media de los tres conjuntos de test (USC, Common Voice, FLEURS), sin modelo de lenguaje y con 4-grama de palabras.

| Ejecución | Rol | Vocabulario | V | Voz de entrenamiento | Paso | Dev WER | Test WER sin LM | Test WER con LM |
|---|---|---|---:|---:|---:|---:|---:|---:|
| `core_char_s1` | comparación principal | CHAR | 29 | 147,6 h | 39.000 | 15,68 | 17,08 | 14,19 |
| `core_syl_s1` | comparación principal | SYL | 3.911 | 147,6 h | 38.000 | 16,18 | 18,26 | 14,81 |
| `core_bpe256_s1` | comparación principal | BPE-256 | 257 | 147,6 h | 38.000 | 18,74 | 20,18 | 16,30 |
| `core_char_s2` | comparación principal | CHAR | 29 | 147,6 h | 40.000 | 15,79 | 17,13 | 14,03 |
| `core_syl_s2` | comparación principal | SYL | 3.911 | 147,6 h | 38.000 | 15,71 | 17,46 | 14,54 |
| `core_bpe256_s2` | comparación principal | BPE-256 | 257 | 147,6 h | 40.000 | 19,73 | 21,23 | 16,55 |
| `core_char_s3` | comparación principal | CHAR | 29 | 147,6 h | 38.000 | 15,72 | 17,13 | 14,24 |
| `core_syl_s3` | comparación principal | SYL | 3.911 | 147,6 h | 39.000 | 16,77 | 18,39 | 14,97 |
| `core_bpe256_s3` | comparación principal | BPE-256 | 257 | 147,6 h | 40.000 | 19,64 | 20,83 | 16,40 |
| `lc10h_char_s1` | curva de aprendizaje | CHAR | 29 | 10,0 h | 40.000 | 26,55 | 28,42 | 25,47 |
| `lc10h_syl_s1` | curva de aprendizaje | SYL | 3.911 | 10,0 h | 40.000 | 29,54 | 32,41 | 28,55 |
| `lc10h_bpe256_s1` | curva de aprendizaje | BPE-256 | 257 | 10,0 h | 40.000 | 32,20 | 35,07 | 30,42 |
| `lc25h_char_s1` | curva de aprendizaje | CHAR | 29 | 25,0 h | 40.000 | 20,73 | 22,47 | 19,60 |
| `lc25h_syl_s1` | curva de aprendizaje | SYL | 3.911 | 25,0 h | 40.000 | 21,58 | 24,07 | 20,57 |
| `lc25h_bpe256_s1` | curva de aprendizaje | BPE-256 | 257 | 25,0 h | 39.000 | 25,26 | 27,49 | 23,25 |
| `lc50h_char_s1` | curva de aprendizaje | CHAR | 29 | 50,0 h | 40.000 | 18,72 | 20,65 | 17,33 |
| `lc50h_syl_s1` | curva de aprendizaje | SYL | 3.911 | 50,0 h | 40.000 | 18,35 | 20,41 | 17,02 |
| `lc50h_bpe256_s1` | curva de aprendizaje | BPE-256 | 257 | 50,0 h | 38.000 | 22,63 | 24,78 | 20,04 |
| `core_syl_fb_s1` | ablación | SYL-FB | 2.841 | 147,6 h | 40.000 | 16,25 | 17,67 | 14,87 |
| `core_bpe_match_s1` | ablación | BPE-MATCH | 3.911 | 147,6 h | 40.000 | 18,88 | 21,30 | 18,02 |

Se reportan métricas WER y CER como etiquetas de la model card, aunque los valores de CER no aparecen en la información disponible. Las ejecuciones de curva de aprendizaje y ablaciones son de una sola semilla.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa ~1,26–1,28 GB en float32; en inferencia cabe holgadamente en 2–4 GB, aunque no se han publicado mediciones de VRAM en la información disponible.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU con ≥4 GB de VRAM es suficiente (RTX 3060, RTX 4090, A100, H100); la carga del codificador de 300M parámetros domina el consumo.
- Cabe en GPU de consumo: sí, en tarjetas con ~2–4 GB o más por el tamaño de 1,3 GB del checkpoint.
- Opciones de despliegue: el autor proporciona un script de decodificación propio (`src.decode` del repositorio) sobre entorno Python 3.12 gestionado con `uv`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y los checkpoints no son carpetas `from_pretrained`, por lo que su carga requiere adaptación o el uso del código del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | WER en uzbeko | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `uzbek-asr-output-units` (CHAR, s1) | XLS-R 300M + CTC | ~300M | no disponible | 17,08 (test, sin LM) | CC-BY-4.0 | Checkpoints PyTorch en HF; código en GitHub |
| `facebook/wav2vec2-xls-r-300m` | Wav2Vec2/XLS-R | ~300M | no disponible | no disponible (codificador preentrenado, sin ajuste uzbeko) | Apache-2.0 (base declarada) | HF |
| Otros ASR ajustados desde XLS-R 300M | Wav2Vec2 + CTC | ~300M | no disponible | no disponible | no disponible | no disponible |

No se han localizado en la información proporcionada otros conjuntos comparables con métricas de WER en uzbeko. La comparación relevante dentro del propio repositorio es CHAR (17,08–17,13 % sin LM) frente a SYL (17,46–18,39 %) y BPE-256 (20,18–21,23 %), con medias de tres semillas.

## Limitaciones y advertencias

- Todas las transcripciones son generadas por máquina. El autor exige mantener el aviso de contenido máquina-generado porque parte del entrenamiento proviene de Mozilla Common Voice, cuyas condiciones de uso así lo requieren.
- Los modelos de lenguaje no se distribuyen, por lo que la columna "Test WER con LM" no es reproducible con este repositorio.
- Los checkpoints son dictámenes de estado PyTorch, no carpetas `from_pretrained`; no funcionan con `AutoModel.from_pretrained` sin adaptación. El uso previsto es la herramienta de transcripción del repositorio, que verifica hashes.
- Dominio limitado a voz leída en uzbeko; el WER empeora fuera de USC y Common Voice (FLEURS se incluye en la media de test, pero no se reportan resultados desglosados en la información disponible).
- No hay datos de CER publicados en la model card, pese a figurar como etiqueta.
- Entrenamiento con 147,6 horas únicamente; la curva de aprendizaje muestra WER de test de 20,65 % con 50 horas y 17,33 % con 147,6 h en CHAR (valores con LM), lo que indica margen de mejora con más datos.
- Riesgo de alucinación en ASR: con salida CTC y vocabulario abierto por caracteres, no hay mecanismo de rechazo si el audio es ruidoso; no se documentan tasas de inserción ni de alucinación.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero condicionada a las restricciones heredadas de Common Voice.
- Tamaño del repositorio de 25,6 GB (20 checkpoints); no es manejable para descarga parcial sin filtrar por carpeta.
- Los tres entrenamientos `large_*` están excluidos por el artículo y no se publican.

## Enlaces

- Hugging Face: https://huggingface.co/UmidjonSubxonqulov/uzbek-asr-output-units
- Repositorio de código, configuración, plan de pruebas y resultados: https://github.com/UmidjonSubxonqulov/uzbek-asr-output-units
- Codificador base: https://huggingface.co/facebook/wav2vec2-xls-r-300m
- Manuscrito citado: Umidjon Subxonqulov (Universidad Estatal de Bujara), "Characters, syllables or byte-pair encoding? Output vocabularies for fine-tuning a speech encoder on Uzbek", manuscrito enviado para publicación, 2026 (sin enlace disponible).
