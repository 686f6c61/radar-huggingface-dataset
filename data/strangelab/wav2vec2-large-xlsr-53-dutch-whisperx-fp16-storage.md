# strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage

## Resumen

`wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage` es un checkpoint de alineamiento forzado de palabras en neerlandés que deriva de `jonatasgrosman/wav2vec2-large-xlsr-53-dutch`, el modelo de alineamiento por defecto de WhisperX para ese idioma. Lo publica el usuario `strangelab` y su única diferencia funcional respecto al original es el almacenamiento de los pesos en FP16, lo que reduce el repositorio de 1,26 GB a 631,01 MB (0,6 GB en el Hub) sin modificar el vocabulario ni los 24 bloques del encoder.

El modelo resuelve un problema concreto de producción: alinear transcripciones ya generadas con marcas temporales por palabra de precisión suficiente para subtítulos, sin duplicar el tamaño de la descarga de pesos del pipeline. Sus 315.478.695 parámetros se ejecutan en WhisperX 3.8.6 cargándolos como FP32 en CPU, por lo que el ahorro es de almacenamiento y transferencia, no necesariamente de memoria en tiempo de ejecución.

Es relevante ahora porque el autor documenta mediante benchmarks abiertos que el checkpoint compacto produce exactamente las mismas marcas de inicio y fin que el modelo original en las 792 palabras evaluadas, y que el error mediano de frontera frente a etiquetas humanas es de 35 ms con un percentil 90 de 96 ms, usando tan solo 631 MB de descarga. No publica resultados para grabaciones largas ni para otros idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | wav2vec2 (encoder de 24 bloques, CTC, alineamiento forzado) |
| Parámetros totales | 315.478.695 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | almacenamiento FP16 de los pesos; el modelo base deriva de una versión cuantizada |
| Idiomas soportados | neerlandés (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es una variante de almacenamiento del modelo de alineamiento de WhisperX para neerlandés: mantiene el vocabulario y los 24 bloques del encoder de `wav2vec2-large-xlsr-53` afinado al neerlandés por `jonatasgrosman`. La salida es CTC y se usa dentro de `whisperx.align` para asignar marcas de inicio y fin a cada palabra de una transcripción dada, no para transcribir desde cero. El autor indica explícitamente que el modelo base tiene relación `quantized`, pero no documenta el proceso de entrenamiento ni el dataset de neerlandés empleado en el afinado original; esos datos pertenecen al modelo base y no están en la información disponible.

La única transformación documentada es el almacenamiento de los pesos en FP16, que reduce los ficheros de 1,26 GB a 631,01 MB. Según la model card, WhisperX 3.8.6 cargó los pesos como FP32 en la CPU usada en las pruebas, de modo que la ganancia es de tamaño de descarga y almacenamiento. En el benchmark de alineamiento con 64 grabaciones IFA, el checkpoint compacto y el original devolvieron las mismas marcas de inicio y fin en las 792 palabras evaluadas, con un error mediano de frontera de 35 ms y un percentil 90 de 96 ms frente a etiquetas humanas.

## Capacidades

- Alineamiento forzado de palabras en neerlandés dentro del pipeline de WhisperX (versión probada: 3.8.6).
- Generación de marcas temporales de inicio y fin por palabra a partir de una transcripción existente y de los límites de segmento.
- Integración directa en WhisperX por ID del Hub, tanto mediante CLI (`whisperx recording.wav --language nl --align_model ...`) como en Python (`whisperx.load_align_model`).
- Funcionamiento en CPU; el autor documenta ejecución probada en un Apple M4 con dos hilos.
- No es un modelo de transcripción: no reescribe el texto ni corrige errores de reconocimiento, solo ajusta los tiempos.
- Solo soporta el idioma `nl`; no hay resultados documentados para otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni razonamiento multi-paso.

## Casos de uso

- **Subtitulado en neerlandés:** generar archivos SRT/VTT con marcas por palabra para plataformas que exigen vídeo con subtítulos accesibles. El error mediano documentado de 35 ms y el percentil 90 de 96 ms están dentro de los umbrales típicos de subtitulado profesional (80-200 ms).
- **Pipelines WhisperX existentes:** sustituir el modelo de alineamiento por defecto sin reentrenar ni cambiar código, pasando el ID del Hub como `--align_model`. La compatibilidad con WhisperX 3.8.6 está verificada.
- **Distribución en entornos con ancho de banda limitado:** el ahorro de 1,26 GB a 631 MB es relevante en contenedores, edge o despliegues on-premise donde descargar el original duplica el coste de transferencia.
- **Transcripción + alineamiento de bajo coste:** según la tabla del autor, combinar Fluid Speech Pro Q5_K (557 MB) con este alineador (631 MB) suma 1.188 MB y consigue 766 de 1.311 palabras con ambos extremos dentro de 80 ms del referencia, frente a 2.180 MB y 770/1.311 del pipeline con Q8_0 y alineador original. Es decir, prácticamente el mismo resultado con un 45 % menos de tamaño.
- **Generación de corpus anotados temporalmente:** para investigación en ASR en neerlandés donde se necesita referencia temporal a nivel de palabra; las pruebas del autor usaron las 96 grabaciones cortas de ocho hablantes del corpus IFA Dutch.
- **Evaluación de calidad de ASR:** comparar los tiempos producidos con etiquetas humanas para medir la deriva del alineamiento en un modelo propio, siguiendo el protocolo documentado (transcribir con audio.cpp 0.9.8 y alinear con WhisperX 3.8.6 con `language_code="nl"`).
- **Procesos por lotes en CPU:** la model card reporta un tiempo mediano de alineamiento de unos 282 ms en un Apple M4 con dos hilos, lo que permite ejecutar el alineamiento en lotes sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible más allá de los declarados por el autor en el model-index de la model card. Tal como se indica allí, se comparan el alineador compacto y el original sobre dos conjuntos de prueba.

**Alineamiento con WhisperX sobre 64 grabaciones IFA con transcripciones y límites de frase proporcionados:**

| Métrica | Alineador original | Compacto (este checkpoint) |
|---|---:|---:|
| Tamaño de los ficheros del modelo | 1,26 GB | 631,01 MB |
| Error mediano de frontera frente a etiquetas humanas | 35 ms | 35 ms |
| Error de frontera en el percentil 90 | 96 ms | 96 ms |
| Palabras con inicio y fin idénticos al original | 792 / 792 | 792 / 792 |

**Pipeline completo de transcripción y alineamiento sobre 96 clips cortos IFA (8 hablantes, 1.311 palabras de referencia incluyendo errores de reconocimiento):**

| Flujo de trabajo | Ficheros de modelo | Palabras con ambos extremos dentro de 80 ms |
|---|---:|---:|
| Fluid Speech Pro Q5_K solo | 557 MB | 372 / 1.311 |
| Fluid Q5_K + alineador neerlandés compacto | 1.188 MB | 766 / 1.311 |
| Fluid Q8_0 + alineador neerlandés original | 2.180 MB | 770 / 1.311 |

El autor añade que, en el umbral de 80 ms, el realineamiento llevó 434 palabras dentro del límite y movió 40 fuera; en el umbral de 200 ms, el conteo con Q5_K subió de 812 a 905 palabras. Estos umbrales miden tiempos y no tiempo de edición.

## Requisitos de hardware

- **VRAM estimada:** no disponible en la información proporcionada. El modelo tiene 315.478.695 parámetros y los pesos se almacenan en FP16 (631,01 MB de ficheros); WhisperX 3.8.6 los carga como FP32 en el entorno probado por el autor.
- **GPU recomendadas:** no disponible; el autor solo documenta ejecución en CPU (Apple M4).
- **¿Cabe en GPU de consumo?** Por tamaño de ficheros (631 MB en FP16) es de esperar que sí, pero el autor no publica medidas de memoria en GPU ni resultados de funcionamiento en CUDA.
- **Opciones de despliegue:** WhisperX 3.8.6 (instalación con `python -m pip install 'whisperx==3.8.6'`, CLI o API Python `whisperx.load_align_model`); también es cargable mediante la librería `transformers`, ya que el repo declara `library_name: transformers` y etiqueta `endpoints_compatible`. No se documentan exportaciones a GGUF, llama.cpp, vLLM, Ollama ni TGI para este checkpoint.
- **Latencia y throughput estimados:** el autor reporta un tiempo mediano de alineamiento en caliente de unos 282 ms por clip en un Apple M4 con CPU (dos hilos), y que el alineamiento añadió 0,27 s de mediana por clip tras la carga y decodificación. No hay datos de throughput en GPU ni de clips largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`strangelab/...-fp16-storage`) | 315.478.695 | no disponible | 35 ms mediana / 96 ms p90; 766/1.311 palabras a 80 ms en pipeline conjunto | Apache 2.0 | Hugging Face, 631,01 MB |
| `jonatasgrosman/wav2vec2-large-xlsr-53-dutch` (original) | no disponible en la información | no disponible | 35 ms mediana / 96 ms p90; 792/792 marcas idénticas al compacto | no disponible en la información | Hugging Face, 1,26 GB |
| Fluid Speech Pro Q5_K (transcripción, `audio.cpp` GGUF) | no disponible | no disponible | 372/1.311 palabras con ambos extremos dentro de 80 ms sin realineamiento; 812 a 200 ms | no disponible | Hugging Face, 557 MB |
| Fluid Q8_0 | no disponible | no disponible | 770/1.311 palabras a 80 ms con el alineador original | no disponible | Hugging Face, incluido en 2.180 MB combinados |

Comparativa resumida por ejes:

- **Frente al original de groswan:** mismos pesos funcionales, mismos resultados de alineamiento, mitad de tamaño. La elección entre ambos depende solo del requisito de espacio y ancho de banda.
- **Frente a modelos de transcripción como Fluid Speech Pro:** no son intercambiables; el alineador no transcribe, solo reanota tiempos sobre un texto ya existente. El pipeline del autor combina ambos porque son complementarios.
- **Modelos comparables de otras familias (por ejemplo, modelos de alineamiento wav2vec2 de otros idiomas):** no disponible en la información proporcionada.

## Limitaciones y advertencias

- **No corrige transcripciones:** el propio autor indica que el alineamiento "cambia los tiempos y deja los errores de transcripción tal cual". No debe tratarse como un modelo de ASR.
- **Solo neerlandés:** el modelo declara `language: nl` y no hay resultados documentados para otros idiomas.
- **Sin datos de grabaciones largas:** el autor indica explícitamente que no tiene resultados de tiempos para grabaciones largas; todos los benchmarks son sobre clips cortos (96 clips IFA de 8 hablantes, 64 grabaciones IFA para la prueba de timing).
- **Métricas no verificadas:** todas las métricas del model-index aparecen con `verified: false`; son resultados declarados por el autor y no han sido validados por terceros.
- **Licencia:** Apache 2.0 declarada en la model card, lo que permite uso comercial con atribución y sin necesidad de compartir derivados. Debe revisarse también el modelo base y sus condiciones, no disponibles en la información.
- **FP16 solo en almacenamiento:** el autor indica que WhisperX 3.8.6 cargó los pesos como FP32, por lo que el modelo no tendrá el ahorro de memoria de la cuantización en ejecución salvo que el runtime lo convierta.
- **Caveat de umbral:** las cifras de "dentro de 80 ms" miden tiempos y no tiempo de edición, según el propio autor, y el realineamiento movió 40 palabras fuera del límite de 80 ms.
- **Idioma y sesgos del modelo base:** el alineamiento hereda las características del wav2vec2-large-xlsr-53-dutch original; no hay información sobre sesgos, cobertura dialectal o acento en la información.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage
- Model card (README, revisión 378b62983e2ccf6f726b179e83cb894965b13710): https://huggingface.co/strangelab/wav2vec2-large-xlsr-53-dutch-whisperx-fp16-storage/blob/378b62983e2ccf6f726b179e83cb894965b13710/README.md
- Modelo base: https://huggingface.co/jonatasgrosman/wav2vec2-large-xlsr-53-dutch
- Fluid Speech Pro Q5_K (GGUF, `audio.cpp`): https://huggingface.co/strangelab/Fluid-Speech-Pro-audio.cpp-GGUF-Q5_K
- Corpus IFA Dutch: https://www.fon.hum.uva.nl/IFA-SpokenLanguageCorpora/IFAcorpus/
- No se proporcionan enlaces a papers, blogs ni demos adicionales.
