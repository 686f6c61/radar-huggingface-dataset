# ridloabelian/kajian-id-ar-whisper-lora

## Resumen

`kajian-id-ar-whisper-lora` es un adaptador LoRA de PEFT (7,34 MB, r=16, alpha=32, 3.833.856 parámetros distribuidos en 120 módulos Linear del decodificador) entrenado sobre `openai/whisper-small` para reconocimiento automático de voz (ASR) en escenarios de code-switching indonesio-arábigo, típicos de las charlas islámicas (*kajian*) donde un ustaz alterna bahasa indonesia con citas coránicas o hadices en árabe. Lo desarrolla el usuario ridloabelian como componente del proyecto DarsNote y tabligh-os.

El problema que aborda es concreto: Whisper estándar fija un único token de idioma por ventana de decodificación de 30 segundos, de modo que ante una frase mixta o fonetiza el fragmento árabe en texto latino corrupto o directamente lo omite, rompiendo cualquier verificación posterior de dalil (citas coránicas). Este adaptador entrena las proyecciones de atención y MLP del decodificador con prompting `<|id|>` directamente hacia objetivos nativos en indonesio y en escritura árabe, sin degradar el ASR indonesio limpio.

La relevancia actual reside en que demuestra que un adaptador de menos de 8 MB puede resolver un caso de code-switching que el modelo base falla de forma sistemática (tasa de emisión de escritura árabe de 0,0000 a 1,0000), con una mejora del 46,5 % en WER sobre el conjunto de evaluación code-switched, y todo el entrenamiento se realizó en una Apple Silicon M4 con backend MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) con adaptador LoRA en el decodificador; 12 bloques, 120 modulos Linear adaptados |
| Parametros totales | 3.833.856 parametros del adaptador (modelo base whisper-small: 244 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (heredado de Whisper) |
| Tipos de cuantizacion | FP16 y BF16 documentados; el adaptador se distribuye en FP16 (adapter_model.safetensors) |
| Idiomas soportados | indonesio (id) y arabe (ar), incluido arabe coranico/MSA |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere fusion con openai/whisper-small |
| Rangos LoRA | r=16, lora_alpha=32 |
| Tamano del adaptador | 7,34 MB (240 tensores) |
| Modelo base | openai/whisper-small (MIT) |
| Libreria | peft |
| Hardware de entrenamiento | Apple Silicon M4 (MPS) |
| Dataset | google/fleurs (id_id, ar_eg), EveryAyah/QUL (arabe coranico, 16 recitadores) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `openai/whisper-small`, un transformer encoder-decoder con 244 M de parámetros y ventanas de audio de 30 segundos a 16 kHz. Los módulos LoRA se insertan exclusivamente en el decodificador: 120 capas Linear (proyecciones de atención y MLP) en los 12 bloques, con rango 16 y alpha 32, sumando 3.833.856 parámetros entrenables. El encoder queda congelado.

El entrenamiento combina tres fuentes de audio real, sin TTS sintético: indonesio de `google/fleurs` (`id_id`, 2563 train / 350 val / 683 test, CC-BY-4.0), árabe MSA de `google/fleurs` (`ar_eg`, 2101 train / 294 val / 428 test, CC-BY-4.0) y árabe coránico de grabaciones reales de 16 recitadores de EveryAyah/QUL. La innovación técnica clave es el prompting con `<|id|>` hacia objetivos que mezclan escritura latina indonesia y escritura árabe nativa en la misma secuencia de salida, lo que permite al decodificador emitir ambos alfabetos dentro de una única ventana sin cambiar de token de idioma. El autor documenta una auditoría de cero fuga de datos (zero-leakage) con separación estricta de hablantes, recitadores y enunciados entre train y test.

## Capacidades

- Reconocimiento de voz con code-switching indonesio-arábigo dentro de una misma frase, emitiendo escritura latina para el indonesio y escritura árabe nativa para el fragmento árabe.
- Transcripción de árabe coránico (clásico) con recitadores no vistos en entrenamiento.
- ASR de indonesio estándar sin degradación respecto al modelo base (mejora ligera de WER en FLEURS id_id).
- ASR de árabe MSA/egipcio (fleurs ar_eg) con rendimiento prácticamente igual al base.
- Emisión garantizada de escritura árabe en segmentos árabes (tasa 1,0000 frente a 0,0000 del modelo base), requisito para verificación posterior de dalil.
- Decodificación greedy determinista (num_beams=1) documentada en la evaluación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No tiene visión, audio generativo ni modo thinking.

## Casos de uso

- Transcripción de charlas islámicas (*kajian*) en directo o en diferido: el adaptador mantiene el indonesio en latín y transcribe las citas coránicas en árabe dentro de la misma frase, lo que permite alimentar un pipeline de verificación de dalil (DarsNote, dalil-guard) sin post-procesado manual.
- Generación de subtítulos para vídeos de predicación con code-switching: al emitir ambos alfabetos en una sola pasada, se evita el paso de detección de idioma por segmento y se reducen los errores de alineación temporal.
- Indexación y búsqueda de contenido religioso: las transcripciones con árabe nativo permiten búsquedas exactas sobre versículos citados, algo imposible con la fonetización latina del modelo base.
- ASR de indonesio general en producción: con un WER de 0,1478 en FLEURS id_id, es adecuado para dictado, actas de reuniones y subtitulado en indonesio, con la ventaja de que el adaptador pesa solo 7,34 MB y se fusiona con whisper-small.
- Transcripción de recitación coránica para aplicaciones de aprendizaje: con WER de 0,2751 y CER de 0,0717 en recitadores no vistos, sirve para comparar la recitación del usuario con el texto de referencia y señalar desviaciones.
- Prototipado en hardware de consumo: al entrenarse y ejecutarse en Apple Silicon M4 (3,23 utt/s en decodificación greedy fusionada), permite iterar y desplegar en portátiles sin GPU dedicada.
- Archivado multilingüe de material religioso (indonesio + árabe) en bibliotecas digitales, con separación automática de ambos alfabetos en la salida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`), decodificación greedy `num_beams=1`, conjuntos held-out sin solapamiento de hablante, recitador ni enunciado:

| Benchmark (held-out) | Muestras | Metrica | whisper-small base | kajian-id-ar-whisper-lora | Cambio |
|---|---|---|---|---|---|
| Code-switch ID+AR (prompt `id`) | 120 | WER global | 0,3950 | 0,2114 | -46,5 % |
| Code-switch ID+AR (prompt `id`) | 120 | CER global | 0,2638 | 0,0716 | -72,9 % |
| Code-switch ID+AR (segmento arabe) | 120 | CER span arabe | 1,0000 | 0,1788 | -82,1 % |
| Code-switch ID+AR (emision arabe) | 120 | Tasa escritura arabe | 0,0000 | 1,0000 | +1,0000 |
| Code-switch ID+AR (segmento indonesio) | 120 | WER span indonesio | 0,3236 | 0,1653 | -48,9 % |
| Arabe coranico (3 qaris no vistos) | 120 | WER | 0,4755 | 0,2751 | -42,2 % |
| Arabe coranico (3 qaris no vistos) | 120 | CER | 0,1617 | 0,0717 | -55,7 % |
| Indonesio FLEURS id_id test | 120 | WER | 0,1667 | 0,1478 | -11,3 % |
| Arabe FLEURS ar_eg test | 100 | WER | 0,2635 | 0,2568 | -2,6 % |

Desglose por recitador no visto (prompt `<|ar|>`):

| Recitador (EveryAyah) | Ayas | WER base | WER LoRA | CER base | CER LoRA |
|---|---|---|---|---|---|
| Abdurrahmaan_As-Sudais_192kbps | 40 | 0,5036 | 0,3237 | 0,1597 | 0,0985 |
| Husary_128kbps | 40 | 0,4155 | 0,2746 | 0,1090 | 0,0654 |
| Yasser_Ad-Dussary_128kbps | 40 | 0,5068 | 0,2297 | 0,2150 | 0,0523 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base whisper-small ocupa aproximadamente 1 GB en FP16; el adaptador añade 7,34 MB. Con cuantización a 8 bits o 4 bits (no documentada por el autor) cabría en GPUs con 2-4 GB.
- GPUs recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 sobran para este tamaño. El autor documenta ejecución en Apple Silicon M4 vía MPS.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers + peft (carga del adaptador y fusión), vLLM no aplica (no es un modelo de texto generativo), llama.cpp no soporta Whisper con LoRA PEFT directamente; alternativas: faster-whisper tras fusión y conversión, o el pipeline de transformers con `WhisperForConditionalGeneration`.
- Throughput documentado: 3,23 utt/s en Apple M4 MPS con decodificación greedy fusionada en FP16/BF16.
- Paridad de fusión: diferencia máxima de logits de 4,48e-05 y similitud coseno mínima de 0,99999994 al recargar el adaptador en un whisper-small limpio, lo que garantiza que la fusión no altera el comportamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| kajian-id-ar-whisper-lora | 3,83 M (adaptador) + 244 M base | 30 s | id, ar | MIT | Code-switching ID-AR + arabe coranico |
| openai/whisper-small | 244 M | 30 s | 99 idiomas | MIT | ASR multilingue general, un token de idioma por ventana |
| openai/whisper-medium | 769 M | 30 s | 99 idiomas | MIT | ASR multilingue de mayor capacidad, sin especializacion en code-switching |
| Modelos ASR especificos de arabe coranico (p. ej. ajustes sobre whisper) | variable | 30 s | ar | variable | Solo arabe, sin indonesio |

La comparativa directa con whisper-small es la más relevante: el adaptador mejora el WER code-switched de 0,3950 a 0,2114 y garantiza la emisión en escritura árabe, manteniendo el rendimiento en indonesio y árabe limpios. Frente a whisper-medium, este adaptador ofrece un coste de memoria mucho menor (244 M frente a 769 M) a cambio de una especialización estrecha en dos idiomas.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y están marcados como `verified: false`; no han sido reproducidos de forma independiente.
- El adaptador solo cubre indonesio y árabe; fuera de ese par de idiomas el comportamiento es el del modelo base whisper-small y puede degradarse.
- El WER en árabe coránico con recitadores no vistos sigue siendo alto (0,2751), insuficiente para verificación automática estricta de versículos sin revisión humana.
- El prompting con `<|id|>` es necesario para el code-switching; usar otro token de idioma puede alterar la emisión de escritura árabe (el autor reporta CER de span árabe de 0,1788 bajo prompt `id`).
- Riesgo de alucinación propio de Whisper: en pasajes con ruido, silencios o audio musical puede generar texto no presente en el audio.
- Sesgos: el entrenamiento se apoya en FLEURS (dominio de lectura) y EveryAyah (recitación profesional); el rendimiento en habla espontánea, dialectos árabes distintos del MSA/egipcio o acentos indonesios regionales no está evaluado.
- Licencia MIT permite uso comercial, pero las licencias de los datasets subyacentes (FLEURS CC-BY-4.0, EveryAyah/QUL con sus propios términos) deben respetarse al redistribuir derivados.
- El adaptador requiere fusionarse con `openai/whisper-small`; no es un modelo autónomo y no puede cargarse sin el base.
- Entrenado en Apple Silicon M4 con MPS: no se documenta entrenamiento en GPU NVIDIA ni recetas de reproducibilidad completas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/kajian-id-ar-whisper-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio del autor (DarsNote): https://github.com/ridloabelian
- Muestra de audio citada en la model card: samples/kajian_id_ar_sample.wav (dentro del repositorio del modelo)
- Paper de Whisper (Radford et al.): no disponible en la informacion proporcionada
- Documentacion de PEFT: no disponible en la informacion proporcionada
