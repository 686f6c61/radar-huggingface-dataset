# RedCatTeam/MidiMus-GPT

## Resumen

MidiMus-GPT es un Transformer decoder-only (arquitectura GPT) de 11,05 millones de parámetros desarrollado por RedCatTeam que traduce descripciones textuales de música a archivos MIDI simbólicos. Genera una frase corta con melodía y línea de bajo a partir de un caption al estilo MidiMus que especifica género, tonalidad y escala, BPM, compás, progresión de acordes e instrumento. Se entrenó sobre el dataset MidiMus-25K (19.982 pares texto-MIDI) y emplea una tokenización propia: palabras para el texto y eventos musicales discretos (desplazamiento, pista, altura y duración) para la música.

Su relevancia radica en la eficiencia: con 11 millones de parámetros cabe en CPU y genera una pieza en unos 0,25 segundos, frente a los 13,6 segundos en GPU de Text2midi (250 millones de parámetros). En el benchmark MidiEval-V1 obtiene un `n_accuracy` de 22,87 (frente a 24,73 de Text2midi) y una tasa de notas dentro de la tonalidad del 99,6 %, muy superior al 55,4 % del modelo mayor. La limitación principal es que produce frases muy cortas (unas 11 notas de skyline frente a las 110 del benchmark), por lo que puntúa peor que el azar en esa métrica.

Existe una versión posterior, MidiMus-GPT v2, con melodías más largas, descripciones libres y una puntuación de 32,4 en MidiEval-V1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT): 6 capas, d = 384, 6 cabezas, pre-LayerNorm, MLP con GELU, embeddings atados, KV cache |
| Parametros totales | 11,05 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 640 tokens (`[BOS]` palabras del caption `[SEP]` eventos musicales `[EOS]`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MidiMus-GPT es un Transformer decoder-only de tipo GPT con 6 capas, dimensión de modelo 384 y 6 cabezas de atención, con pre-LayerNorm, activación GELU, embeddings atados entre entrada y salida y soporte de KV cache durante la generación. El vocabulario de texto es a nivel de palabra y se construyó a partir de los captions de MidiMus-25K, con los números divididos en dígitos. La música se representa con eventos discretos por nota: `SHIFT_k` (separación entre onsets en fracciones de 1/12 de tiempo), `TRK_t` (0 para melodía, 1 para bajo), `P_p` (altura) y `D_d` (duración en fracciones de 1/12 de tiempo).

El entrenamiento usó el split de entrenamiento de MidiMus-25K (19.982 pares texto-MIDI), con pérdida calculada únicamente sobre los tokens de música, optimizador AdamW con learning rate 6e-4 y decaimiento coseno, batch de 64, precisión bf16 y 30 épocas (3,5 minutos en una RTX 5070 Ti). La mejor pérdida de validación fue 0,253 en la época 16. No se mencionan fases de RLHF o DPO.

## Capacidades

- Generación de MIDI simbólico a partir de texto (pipeline `text-to-audio`), concretamente una frase corta de melodía más línea de bajo.
- Control de género, tonalidad y escala, BPM, compás, progresión de acordes e instrumento mediante el caption.
- Respeto casi perfecto de la tonalidad y la escala solicitadas (99,6 % de notas dentro de la clave en MidiEval-V1).
- El tempo se deriva del BPM indicado en el prompt.
- Generación reproducible mediante semilla (`seed`) y control de muestreo mediante `temperature`.
- Inferencia en CPU y en GPU.
- Sin soporte de tool calling, agentes, visión, audio ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés: el vocabulario de texto es específico de MidiMus y las palabras desconocidas se mapean a `<unk>`.

## Casos de uso

- Generación de ideas musicales rápidas: el modelo escribe una frase de melodía y bajo en 0,25 s en CPU a partir de un caption con género, tonalidad y BPM, lo que permite iterar cientos de variantes en segundos para explorar ideas antes de trabajarlas en un DAW.
- Prototipado de bandas sonoras en pipelines de datos: al recibir un MIDI válido modificable y ser determinista con `seed`, se puede integrar en scripts que generan lotes de frases para datasets de música o para pruebas de herramientas de edición MIDI.
- Filtrado y aumento de datos de entrenamiento: combinado con MidiEval-V1 o evaluadores propios, sirve para generar pares texto-MIDI sintéticos adicionales a partir de captions ya existentes.
- Herramientas educativas de teoría musical: el control de tonalidad, escala y progresión de acordes (por ejemplo, ii–V–I–vi) permite demostrar en clase cómo un caption se traduce en notas concretas con una tasa de notas dentro de la clave del 99,6 %.
- Componente de demostraciones interactivas: su tamaño de 11 MB y su infieren en CPU lo hacen apto para Spaces o aplicaciones web sin GPU, como el Space oficial de RedCatTeam.
- Generación de línea de bajo a partir de una progresión de acordes: el token `TRK_t` separa melodía y bajo, de modo que se puede reutilizar o filtrar la pista de bajo como acompañamiento para un patrón rítmico existente.
- Benchmarking de modelos simbólicos: por su licencia Apache-2.0 y su evaluación pública en MidiEval-V1, sirve como línea base ligera para comparar modelos text-to-MIDI.

## Benchmarks y rendimiento

Evaluación en MidiEval-V1 (500 piezas multitrack complejas, 8–16 compases, unas 110 notas de skyline). `n_accuracy` es la F1 de n-gramas de clases de altura (n = 1–4) del skyline melódico frente a la referencia.

| Modelo | Parametros | n_accuracy | In-key % | Notas de skyline | Tiempo / pieza |
|---|---|---|---|---|---|
| Text2midi (AAAI 2025) | 250M | 24,73 | 55,4 | 94,0 | 13,6 s (RTX 5070 Ti) |
| MidiMus-GPT | 11M | 22,87 | 99,6 | 11,3 | 0,25 s (CPU) |
| Clases de altura aleatorias | – | 29,32 | 53,6 | 110,5 | – |

Text2midi supera a MidiMus-GPT en 1,86 puntos (intervalo de confianza del 95 % [0,86; 2,85]). MidiMus-GPT respeta casi perfectamente la tonalidad y la escala solicitadas, pero escribe música mucho más corta que la que exige el benchmark, lo que lastra su puntuación. MidiMus-GPT v2 alcanza 32,4 en el mismo benchmark según la model card.

## Requisitos de hardware

- VRAM: no se publican cifras exactas; con 11,05 millones de parámetros en safetensors (unos 22 MB en bf16) el modelo cabe holgadamente en cualquier GPU y también en CPU.
- GPU recomendadas: la model card cita RTX 5070 Ti para el entrenamiento (3,5 minutos, 30 épocas) y habilita `device="cuda"` para inferencia; cualquier GPU consumer reciente es suficiente por el tamaño del modelo.
- Cabe en GPU consumer: sí, en cualquier GPU con unos pocos cientos de MB libres; también funciona íntegramente en CPU.
- Opciones de despliegue: el repositorio proporciona `generate.py` con `load()` y `text_to_midi()`, dependencias `torch`, `mido` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,25 s por pieza en CPU según la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Disponibilidad | Rendimiento en MidiEval-V1 | Coste de inferencia |
|---|---|---|---|---|---|
| MidiMus-GPT | 11M | Apache-2.0 | Hugging Face (RedCatTeam) | 22,87 `n_accuracy`; 99,6 % in-key; 11,3 notas de skyline | 0,25 s en CPU |
| Text2midi (AAAI 2025) | 250M | no disponible | no disponible | 24,73 `n_accuracy`; 55,4 % in-key; 94,0 notas de skyline | 13,6 s en RTX 5070 Ti |
| MidiMus-GPT v2 | no disponible | no disponible | Hugging Face (RedCatTeam) | 32,4 `n_accuracy` según la model card | no disponible |

## Limitaciones y advertencias

- Salida corta: los MIDI de MidiMus-25K contienen solo 4–7 notas de melodía más una línea de bajo (los captions dicen 8–16 notas), así que el modelo escribe una frase corta y no una pieza completa; en MidiEval-V1 produce 11,3 notas de skyline frente a las 110 de referencia.
- El tempo se toma del BPM del prompt, pero el instrumento y el compás indicados en el prompt no se escriben en el MIDI, porque los archivos de entrenamiento no llevan información de programa ni de métrica.
- El vocabulario de texto es específico de MidiMus: las palabras desconocidas se mapean a `<unk>`, por lo que los prompts libres funcionan peor que los captions con el formato de MidiMus.
- Solo inglés: no hay soporte para captions en castellano ni en otros idiomas.
- Riesgo de alucinación y sesgo: no hay datos publicados sobre sesgos musicales ni sobre tasas de alucinación; el modelo reproduce la distribución de estilos de MidiMus-25K.
- Licencia Apache-2.0 (compatible con uso comercial); el dataset MidiMus-25K también es Apache-2.0, pero no se detalla la procedencia original de los MIDI de entrenamiento.
- Para producción conviene evaluar la versión v2, que según su model card corrige la brevedad y admite descripciones libres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedCatTeam/MidiMus-GPT
- Dataset MidiMus-25K: https://huggingface.co/datasets/RedCatTeam/MidiMus-25K
- Benchmark MidiEval-V1: https://huggingface.co/datasets/RedCatTeam/MidiEval-V1
- Space de demostración: https://huggingface.co/spaces/RedCatTeam/MidiMus-GPT
- Colección MidiMus: https://huggingface.co/collections/RedCatTeam/midimus-6b1513bf8661322c1844fefb
- MidiMus-GPT v2: https://huggingface.co/RedCatTeam/MidiMus-GPT-v2
