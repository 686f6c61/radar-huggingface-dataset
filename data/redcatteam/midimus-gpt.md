# RedCatTeam/MidiMus-GPT

## Resumen

MidiMus-GPT es un modelo transformer decoder-only de tipo GPT, desarrollado por RedCatTeam, que convierte descripciones textuales de musica en archivos MIDI simbolicos. Con solo 11,05 millones de parametros, genera frases cortas de melodia y bajo a partir de un caption al estilo MidiMus que especifica genero, tonalidad, BPM, compas, progresion de acordes e instrumento. Su interes radica en que demuestra que un modelo extremadamente pequeno puede respetar la tonalidad y la escala solicitadas casi a la perfeccion, ejecutandose en CPU en unos 0,25 segundos por pieza.

El modelo se entrena sobre el dataset MidiMus-25K (19.982 pares del split de entrenamiento) y se evalua con el benchmark MidiEval-V1. Frente a Text2midi (250M parametros, AAAI 2025), obtiene una puntuacion n_accuracy ligeramente inferior (22,84 frente a 24,49) pero una tasa de notas en tonalidad muy superior (99,5 % frente a 55,1 %) y una velocidad mucho mayor. Es, por tanto, una alternativa ligera para tareas de generacion musical simbolica con requisitos estrictos de tonalidad.

La arquitectura es un transformer decoder-only de 6 capas, dimension 384, 6 cabezas de atencion, pre-LayerNorm, MLP con GELU, embeddings atados y cache KV. El contexto es de 640 tokens con el formato `[BOS] palabras del caption [SEP] eventos musicales [EOS]`. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT): 6 capas, d = 384, 6 cabezas, pre-LayerNorm, GELU MLP, embeddings atados, cache KV |
| Parametros totales | 11.046.144 (11,05 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens (`[BOS]` caption `[SEP]` eventos musicales `[EOS]`) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF u otras) |
| Idiomas soportados | Ingles (vocabulario de texto a nivel de palabra derivado de los captions de MidiMus-25K) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MidiMus-GPT es un transformer decoder-only autoregresivo con 6 capas, dimension oculta de 384, 6 cabezas de atencion, pre-LayerNorm, MLP con activacion GELU, embeddings atados entre entrada y salida, y cache KV para inferencia. El texto se tokeniza a nivel de palabra con un vocabulario derivado de los captions de MidiMus-25K (los numeros se separan en digitos). La musica se representa como eventos por nota: `SHIFT_k` (separacion de onset en unidades de k/12 de beat), `TRK_t` (0 melodia, 1 bajo), `P_p` (altura) y `D_d` (duracion en unidades de d/12 de beat).

El entrenamiento se realiza sobre el split de train de MidiMus-25K (19.982 pares), con la perdida calculada unicamente sobre los tokens musicales, optimizador AdamW con learning rate 6e-4 y scheduler coseno, batch de 64, precision bf16 y 30 epocas. El entrenamiento completo tarda unos 3,5 minutos en una RTX 5070 Ti y alcanza la mejor perdida de validacion (0,253) en la epoca 16. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de MIDI simbolico a partir de captions de texto con genero, tonalidad y escala, BPM, compas, progresion de acordes e instrumento.
- Generacion de una melodia y una linea de bajo simultaneas (dos pistas: melodia y bajo).
- Respeto estricto de la tonalidad y escala solicitadas (99,5 % de notas en tonalidad segun MidiEval-V1).
- Tempo derivado del BPM indicado en el prompt.
- Ejecucion en CPU con baja latencia (0,25 s por pieza) y soporte opcional de GPU.
- Generacion determinista mediante semilla (`--seed`), con control de temperatura.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni otras modalidades distintas de texto y MIDI.
- Capacidad multilingue limitada al ingles y a vocabulario especifico de MidiMus.

## Casos de uso

- Prototipado rapido de ideas musicales: un compositor puede introducir un caption con tonalidad, BPM y progresion de acordes para obtener en menos de un segundo una frase de melodia y bajo que sirva como punto de partida, gracias a la baja latencia en CPU.
- Generacion de acompanamientos armonicos basicos: el modelo produce una linea de bajo que refuerza las fundamentales de cada acorde, util para esbozar arreglos en produccion musical.
- Educacion musical: permite generar ejemplos en una tonalidad y escala concretas (por ejemplo, re dorico o la menor armonica) para ilustrar conceptos de armonia y melodia con archivos MIDI editables.
- Pruebas automatizadas de pipelines MIDI: al ser un modelo pequeno y rapido, se puede integrar en tests de software de edicion musical que necesiten archivos MIDI de entrada generados de forma programatica.
- Generacion de contenido en lote para demos o datasets sinteticos: la velocidad en CPU y el determinismo por semilla permiten generar miles de frases MIDI cortas de forma reproducible.
- Investigacion sobre representaciones simbolicas de musica: sirve como linea base ligera para experimentos de text-to-MIDI con restricciones estrictas de tonalidad.
- Aplicaciones interactivas de bajo coste: al caber en CPU y ocupar un repositorio minimo, puede desplegarse en entornos sin GPU para demos web o herramientas de escritorio.

## Benchmarks y rendimiento

Resultados publicados en MidiEval-V1 (500 piezas multitrack complejas, 8-16 compases, unas 110 notas de skyline; `n_accuracy` es la F1 de n-gramas de clases de altura, n = 1-4, del skyline melodico frente a la referencia). Evaluacion preliminar con las mismas 300 de 500 muestras para cada fila (MidiMus-GPT sobre las 500: 22,87).

| Modelo | Parametros | n_accuracy | En tonalidad (%) | Notas de skyline | Tiempo por pieza |
|---|---|---|---|---|---|
| Text2midi (AAAI 2025) | 250M | 24,49 | 55,1 | 96,7 | 13,5 s (RTX 5070 Ti) |
| MidiMus-GPT | 11M | 22,84 | 99,5 | 11,4 | 0,25 s (CPU) |
| Clases de altura aleatorias | - | 29,24 | 53,7 | 106,9 | - |

Text2midi supera a MidiMus-GPT en 1,65 puntos (IC del 95 % [0,44, 2,88]). MidiMus-GPT respeta casi perfectamente la tonalidad y escala solicitadas, pero genera musica mucho mas corta que la que exige el benchmark, lo que le resta la mayor parte de la puntuacion.

## Requisitos de hardware

- VRAM estimada para inferencia: minima; con 11 M de parametros en bf16 los pesos ocupan aproximadamente 22 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU por defecto. En GPU puede ejecutarse en cualquier modelo moderno (RTX 4090, A100, H100, RTX 5070 Ti); el entrenamiento se realizo en una RTX 5070 Ti en 3,5 minutos.
- Cabe en cualquier GPU consumer y en CPU sin problemas.
- Opciones de despliegue: script `generate.py` incluido en el repositorio (PyTorch + mido + safetensors); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,25 s por pieza en CPU; 13,5 s por pieza para Text2midi en RTX 5070 Ti como referencia comparativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | n_accuracy (MidiEval-V1) | En tonalidad (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MidiMus-GPT | 11M | 640 tokens | 22,84 | 99,5 | Apache-2.0 | Hugging Face |
| Text2midi (AAAI 2025) | 250M | no disponible | 24,49 | 55,1 | no disponible | no disponible |
| Clases de altura aleatorias (baseline) | - | - | 29,24 | 53,7 | - | - |

MidiMus-GPT ofrece un equilibrio distinto al de Text2midi: menor fidelidad global en n-gramas, pero mucho mayor adherencia a la tonalidad y una velocidad en CPU muy superior. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Salida corta: los MIDI de MidiMus-25K contienen solo 4-7 notas de melodia mas una linea de bajo (aunque los captions indican 8-16 notas), por lo que el modelo escribe una frase breve, no una pieza completa.
- El tempo se toma del BPM del prompt, pero el instrumento y el compas indicados no se escriben en el MIDI (los archivos de entrenamiento no llevan informacion de programa ni de metrica).
- Vocabulario de texto especifico de MidiMus: las palabras desconocidas se mapean a `<unk>`, por lo que los prompts libres funcionan peor que los captions al estilo MidiMus.
- Riesgo de alucinacion en el sentido de generar eventos musicales poco coherentes con prompts fuera de distribucion.
- Limitacion idiomatica: solo ingles y vocabulario derivado de los captions de entrenamiento.
- No se documentan sesgos especificos mas alla de los derivados de la distribucion del dataset MidiMus-25K.
- Licencia Apache-2.0, permisiva para uso comercial; el dataset de entrenamiento tambien es Apache-2.0.
- Para produccion: la salida es una frase corta y no incluye metadatos de instrumento ni compas, por lo que requiere postprocesado si se necesita una pieza completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedCatTeam/MidiMus-GPT
- Space de demostracion: https://huggingface.co/spaces/RedCatTeam/MidiMus-GPT
- Dataset MidiMus-25K: https://huggingface.co/datasets/RedCatTeam/MidiMus-25K
- Benchmark MidiEval-V1: https://huggingface.co/datasets/RedCatTeam/MidiEval-V1
- Coleccion MidiMus: https://huggingface.co/collections/RedCatTeam/midimus-6b1513bf8661322c1844fefb
