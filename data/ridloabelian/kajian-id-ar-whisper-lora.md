# ridloabelian/kajian-id-ar-whisper-lora

## Resumen

`kajian-id-ar-whisper-lora` es un adaptador LoRA de PEFT sobre `openai/whisper-small` desarrollado por el usuario `ridloabelian`. Resuelve un problema muy concreto: el Whisper original obliga a fijar un unico token de idioma por ventana de 30 segundos, lo que rompe cuando un ponente indonesio alterna bahasa indonesia y citas coranicas o hadices en arabe dentro de la misma frase. El adaptador entrena el decodificador para emitir directamente texto latino indonesio y escritura arabe nativa bajo el prompt `<|id|>`.

Tecnicamente es un adaptador pequeno (7,34 MB, rango 16, alfa 32, 3.833.856 parametros sobre 120 capas lineales del decodificador) que se fusiona con los pesos base de Whisper small (244 M de parametros). La relevancia practica esta en el nicho: transcripcion de *kajian* (charlas islamicas) y recitacion coranica con multiples qaris no vistos durante el entrenamiento, sin degradar el ASR de indonesio limpio.

El modelo esta pensado para integrarse en pipelines de verificacion de citas religiosas (proyectos DarsNote y tabligh-os del mismo autor), donde una transliteracion fonetica erronea del arabe invalida cualquier comprobacion posterior de dalil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer encoder-decoder Whisper small |
| Parametros totales | 244 M (modelo base) + 3.833.856 (adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de 30 s de audio (estandar Whisper) |
| Tipos de cuantizacion | FP16 (adaptador publicado); el base admite las de Whisper small (INT8, FP16, BF16) |
| Idiomas soportados | indonesio (id), arabe (ar), incluyendo cambio de codigo id-ar |
| Licencia | MIT |
| Formato de pesos | safetensors (`adapter_model.safetensors`, FP16, 240 tensores) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16 y alfa 32 sobre las proyecciones de atencion y MLP de los 12 bloques del decodificador de Whisper small (120 modulos lineales en total). El entrenamiento se realizo en Apple Silicon M4 con backend MPS, lo que condiciona el throughput reportado (3,23 utt/s en decodificacion greedy fusionada en FP16/BF16).

Los datos son 100 % habla humana real, sin TTS sintetico: `google/fleurs` id_id (2.563 train / 350 val / 683 test) e `ar_eg` (2.101 / 294 / 428), mas audio coranico de multiples qaris procedente de EveryAyah y QUL. La innovacion clave es el prompting directo con `<|id|>` hacia objetivos que mezclan texto latino indonesio y escritura arabe nativa, en lugar de forzar un unico idioma por ventana. El autor reporta paridad de fusion y recarga con diferencia maxima de logits de 4,48e-05 y similitud coseno minima de 0,99999994.

## Capacidades

- Reconocimiento de voz con cambio de codigo indonesio-arabe dentro de la misma emision.
- Emision de escritura arabe nativa (tasa de emision de script arabe de 1,0 en el conjunto de evaluacion, frente a 0,0 del modelo base).
- Transcripcion de recitacion coranica con qaris no vistos en entrenamiento.
- ASR de indonesio limpio sin degradacion (mejora ligera de WER frente al base).
- ASR de arabe estandar moderno (MSA) con mejora marginal.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo puramente de transcripcion.
- Capacidades multilingues limitadas a los dos idiomas entrenados; otros idiomas no estan garantizados.

## Casos de uso

- Transcripcion de charlas islamicas (*kajian*): el adaptador mantiene el indonesio en latino y las citas coranicas o hadices en arabe nativo, lo que permite separar automaticamente ambas partes para su verificacion posterior.
- Verificacion de dalil en pipelines de fact-checking religioso: al emitir script arabe correcto, herramientas como dalil-guard pueden buscar la cita en bases de datos coranicas sin pasos intermedios de transliteracion.
- Generacion de subtitulos bilingues para videos de ponentes indonesios que citan el Coran: la salida ya viene segmentada por idioma a nivel de caracter, lo que simplifica el formateo de subtitulos SRT con fuentes distintas.
- Archivado y busqueda de sermones: transcribir un corpus de kajian permite indexar texto arabe e indonesio por separado y hacer busqueda semantica sobre citas.
- Aplicaciones de estudio coranico: transcripcion de recitaciones de qaris no vistos (WER 0,2751, CER 0,0717) para alinear audio con texto coranico.
- Asistentes de transcripcion en directo para mezquitas o comunidades: con 3,23 utt/s en M4, es viable para procesamiento por lotes o casi en tiempo real en hardware de consumo.
- Investigacion en code-switching: sirve como linea base reproducible para experimentos de ASR con cambio de idioma en pares de bajos recursos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), decodificacion greedy `num_beams=1`:

| Benchmark (test held-out) | Muestras | Metrica | Whisper small base | Adaptador LoRA |
|---|---|---|---|---|
| Code-switch ID+AR (prompt `id`) | 120 | WER global | 0,3950 | 0,2114 |
| Code-switch ID+AR (prompt `id`) | 120 | CER global | 0,2638 | 0,0716 |
| Code-switch ID+AR (segmento arabe) | 120 | CER tramo arabe | 1,0000 | 0,1788 |
| Code-switch ID+AR (emision arabe) | 120 | Tasa script arabe | 0,0000 | 1,0000 |
| Code-switch ID+AR (segmento indonesio) | 120 | WER tramo indonesio | 0,3236 | 0,1653 |
| Coranico, 3 qaris no vistos | 120 | WER | 0,4755 | 0,2751 |
| Coranico, 3 qaris no vistos | 120 | CER | 0,1617 | 0,0717 |
| FLEURS id_id test | 120 | WER | 0,1667 | 0,1478 |
| FLEURS ar_eg test | 100 | WER | 0,2635 | 0,2568 |

Desglose por qari no visto (prompt `<|ar|>`):

| Qari | Ayas | WER base | WER LoRA | CER base | CER LoRA |
|---|---|---|---|---|---|
| Abdurrahmaan As-Sudais | 40 | 0,5036 | 0,3237 | 0,1597 | 0,0985 |
| Husary | 40 | 0,4155 | 0,2746 | 0,1090 | 0,0654 |
| Yasser Ad-Dussary | 40 | 0,5068 | 0,2297 | 0,2150 | 0,0523 |

## Requisitos de hardware

- VRAM estimada: menos de 2 GB en FP16 para el modelo fusionado (244 M de parametros); el adaptador solo anade 7,34 MB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100/H100 no son necesarias.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y portatiles con 4 GB o mas.
- Despliegue: `transformers` + `peft` (fusion del adaptador), `whisper.cpp` o `faster-whisper` tras convertir a GGUF/CT2, TGI con soporte de adaptadores, vLLM no aplica de forma nativa a Whisper.
- Latencia y throughput: 3,23 utt/s en Apple M4 MPS con decodificacion greedy fusionada; no se han publicado cifras para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| kajian-id-ar-whisper-lora | 244 M + 3,8 M adaptador | 30 s | id, ar (code-switch) | MIT | Code-switch id-ar y coranico |
| openai/whisper-small | 244 M | 30 s | 99 idiomas | MIT | ASR generalista |
| openai/whisper-medium | 769 M | 30 s | 99 idiomas | MIT | ASR generalista, mayor precision |
| whisper-large-v3 | 1.550 M | 30 s | 99 idiomas | MIT | ASR multilingue de alta calidad |

Frente a whisper-small base, el adaptador mejora de forma clara el code-switch y el coranico, pero no se han publicado comparaciones directas con whisper-large-v3 en este dominio; no disponible.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo solo cubre indonesio y arabe; no debe usarse como ASR generalista.
- El entrenamiento se hizo en Apple M4 MPS, lo que puede introducir diferencias de rendimiento frente a inferencia en CUDA.
- Riesgo de alucinacion en pasajes coranicos: un CER de 0,0717 implica errores de caracteres que pueden alterar el significado de una cita; se recomienda verificacion posterior contra texto canonico.
- La licencia MIT se hereda del modelo base, pero el corpus de entrenamiento incluye FLEURS (CC-BY-4.0) y audio coranico de EveryAyah/QUL, cuyos terminos conviene revisar antes de uso comercial.
- No soporta tool calling ni agentes; es exclusivamente ASR.
- El adaptador esta publicado en FP16; cuantizaciones adicionales no estan validadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/kajian-id-ar-whisper-lora
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Repositorio del autor (DarsNote): https://github.com/ridloabelian
- Muestra de audio: https://huggingface.co/ridloabelian/kajian-id-ar-whisper-lora/blob/main/samples/kajian_id_ar_sample.wav
