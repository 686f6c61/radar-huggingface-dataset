# RedCatTeam/MidiMus-GPT

## Resumen

MidiMus-GPT es un modelo transformer decoder-only de tipo GPT, con 11,05 millones de parámetros, desarrollado por RedCatTeam para la generación de frases musicales simbólicas en formato MIDI a partir de descripciones textuales. El modelo recibe una caption de estilo MidiMus (que especifica género, tonalidad y escala, BPM, compás, progresión de acordes e instrumento) y produce una frase corta de melodía más línea de bajo codificada como eventos MIDI. Su reducido tamaño le permite inferir en CPU en aproximadamente 0,25 segundos por pieza.

El modelo se entrenó sobre el dataset MidiMus-25K (19.982 pares de caption y MIDI en el split de entrenamiento), también publicado por RedCatTeam bajo licencia Apache-2.0. La relevancia de este modelo radica en su carácter demostrativo: explora hasta qué punto un transformer minúsculo puede respetar restricciones musicales explícitas (tonalidad y escala) en lugar de priorizar la fidelidad estadística a un corpus de referencia. En la evaluación MidiEval-V1 alcanza un 99,6 % de notas en la tonalidad solicitada, frente al 55,4 % de Text2midi (250M).

No obstante, su ámbito de aplicación es muy acotado: genera frases de 4 a 7 notas melódicas más bajo, no piezas completas, y su vocabulario textual está limitado a las captions del dataset de entrenamiento. Es adecuado para prototipado, demostraciones educativas y experimentación con representaciones simbólicas de música, no para producción musical de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT): 6 capas, d=384, 6 cabezas, pre-LayerNorm, MLP con GELU, embeddings atados, KV cache |
| Parametros totales | 11.046.144 (11,05 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 640 tokens (`[BOS]` palabras de caption `[SEP]` eventos musicales `[EOS]`) |
| Tipos de cuantizacion | No disponible (pesos safetensors en bf16 según entrenamiento; no se documentan recetas de cuantización) |
| Idiomas soportados | Inglés (vocabulario textual a nivel de palabra derivado de las captions de MidiMus-25K) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de tipo GPT con 6 capas, dimensión de modelo 384, 6 cabezas de atención, pre-LayerNorm, MLP con activación GELU y embeddings atados entre entrada y salida. Emplea KV cache para acelerar la decodificación autorregresiva. La secuencia de entrada sigue el formato `[BOS] caption words [SEP] music events [EOS]`, con un vocabulario textual a nivel de palabra (los números se dividen en dígitos) y un vocabulario musical basado en cuatro tipos de token por nota: `SHIFT_k` (separación entre onsets en k/12 de beat), `TRK_t` (0 melodía, 1 bajo), `P_p` (altura) y `D_d` (duración en d/12 de beat).

El entrenamiento se realizó sobre el split de entrenamiento de MidiMus-25K (19.982 pares), calculando la pérdida únicamente sobre los tokens musicales (no sobre la caption). Se usó AdamW con learning rate 6e-4 y schedule coseno, batch de 64, precisión bf16 y 30 épocas, completando el entrenamiento en aproximadamente 3,5 minutos sobre una RTX 5070 Ti. La mejor pérdida de validación fue 0,253 en la época 16. No se documenta uso de RLHF, DPO ni técnicas de alineación adicionales.

## Capacidades

- Generación de frases MIDI simbólicas (melodía más línea de bajo) a partir de captions textuales de estilo MidiMus.
- Control explícito de tonalidad y escala: respeta la tonalidad solicitada en el 99,6 % de las notas generadas según MidiEval-V1.
- Control de tempo: el BPM indicado en el prompt se traslada al MIDI generado.
- Codificación de progresiones de acordes en la caption (por ejemplo, ii–V–I–vi) que guían la armonía implícita de la línea de bajo.
- Inferencia en CPU en aproximadamente 0,25 segundos por pieza, sin necesidad de GPU.
- Decodificación con control de temperatura y semilla para reproducibilidad.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agente.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; palabras fuera del vocabulario se mapean a `<unk>`.

## Casos de uso

- Prototipado rápido de ideas musicales: un compositor puede introducir una caption con tonalidad, BPM y progresión para obtener una frase MIDI de referencia en menos de un segundo en CPU, útil como punto de partida para desarrollar la idea en un DAW.
- Demostración educativa de representación simbólica de música: el modelo sirve para ilustrar cómo se tokeniza música (onsets, duraciones, alturas) y cómo un transformer autorregresivo aprende correlaciones entre texto y eventos musicales.
- Generación de material para tests de pipelines MIDI: al producir archivos MIDI válidos de forma determinista (con semilla fija), puede usarse para generar fixtures en pruebas automatizadas de software de edición musical.
- Experimentación en investigación sobre control condicionado: permite estudiar cómo un modelo pequeño respeta restricciones duras (tonalidad, escala, BPM) frente a la fidelidad estadística a un corpus, con un coste computacional mínimo.
- Generación de líneas de bajo sencillas a partir de una progresión de acordes especificada en la caption, aprovechable como borrador armónico en arreglos.
- Benchmarking de modelos text-to-MIDI: sirve como baseline ligero (11M parámetros, 0,25 s en CPU) contra el que comparar modelos mayores como Text2midi (250M) en métricas de tonalidad, densidad de notas y latencia.
- Aplicaciones interactivas de bajo consumo: al caber en CPU y pesar unos pocos megabytes, puede integrarse en demos web o herramientas locales sin infraestructura GPU.

## Benchmarks y rendimiento

Evaluación sobre MidiEval-V1 (500 piezas multitrack complejas de 8–16 compases, ~110 notas de skyline). La métrica `n_accuracy` es la F1 de n-gramas de clases de altura (n = 1–4) del skyline melódico frente a la referencia.

| Modelo | Parámetros | n_accuracy | En tonalidad (%) | Notas de skyline | Tiempo por pieza |
|---|---|---|---|---|---|
| Text2midi (AAAI 2025) | 250M | 24,73 | 55,4 | 94,0 | 13,6 s (RTX 5070 Ti) |
| MidiMus-GPT | 11M | 22,87 | 99,6 | 11,3 | 0,25 s (CPU) |
| Clases de altura aleatorias | – | 29,32 | 53,6 | 110,5 | – |

Text2midi supera a MidiMus-GPT en 1,86 puntos de n_accuracy (IC 95 % [0,86, 2,85]). MidiMus-GPT respeta casi perfectamente la tonalidad solicitada, pero genera frases mucho más cortas que las que exige el benchmark, lo que penaliza su puntuación global. Nótese que el baseline aleatorio obtiene una n_accuracy superior a ambos modelos, lo que indica que la métrica premia la densidad de notas más que la coherencia musical.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bf16 (11M parámetros); el modelo cabe holgadamente en cualquier GPU consumer e incluso en memoria unificada de dispositivos de gama baja.
- GPU recomendadas: no requiere GPU; funciona en CPU por defecto. Puede ejecutarse en cualquier GPU (RTX 4090, A100, H100) sin aprovechar su capacidad, dado el reducido tamaño.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4060, RTX 5070 Ti, etc.) y en CPU sin problemas.
- Opciones de despliegue: el repositorio incluye scripts propios (`generate.py`) basados en PyTorch, `mido` y `safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje convencional.
- Latencia y throughput: aproximadamente 0,25 segundos por pieza en CPU (dato del autor); en GPU la latencia sería inferior pero el cuello de botella pasa a ser el postprocesado MIDI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MidiMus-GPT (RedCatTeam) | 11M | 640 tokens | Texto a MIDI (melodía + bajo) | Apache-2.0 | Hugging Face |
| Text2midi (AAAI 2025) | 250M | No disponible | Texto a MIDI (multitrack) | No disponible | Paper y código público |
| Clases de altura aleatorias (baseline) | – | – | Generación aleatoria | – | – |

MidiMus-GPT es aproximadamente 23 veces más pequeño que Text2midi y dos órdenes de magnitud más rápido en inferencia (0,25 s en CPU frente a 13,6 s en GPU). A cambio, genera frases mucho más cortas (11,3 notas de skyline frente a 94,0) y obtiene una n_accuracy ligeramente inferior. Su ventaja diferencial es el respeto a la tonalidad solicitada (99,6 % frente a 55,4 %). No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Salida muy corta: los MIDI de MidiMus-25K contienen solo 4–7 notas melódicas más una línea de bajo (aunque las captions indican 8–16 notas), por lo que el modelo genera una frase breve, no una pieza completa.
- El tempo se toma del BPM del prompt, pero el instrumento y el compás indicados no se escriben en el MIDI generado, ya que los archivos de entrenamiento no contienen información de programa ni de métrica.
- Vocabulario textual específico del dataset: las palabras desconocidas se mapean a `<unk>`, de modo que los prompts libres funcionan peor que las captions de estilo MidiMus.
- Riesgo de alucinación musical: al ser un modelo pequeño entrenado con pérdida solo sobre tokens musicales, puede producir frases incoherentes si la caption se aleja de la distribución de entrenamiento.
- Sesgos: el modelo hereda los sesgos de género, instrumentación y estilo presentes en MidiMus-25K; no se documenta análisis de sesgos.
- Limitación idiomática: solo inglés; las captions en otros idiomas degradarán la calidad por el mapeo a `<unk>`.
- Licencia Apache-2.0 permite uso comercial, pero la escasa calidad y duración de la salida hacen desaconsejable su uso en producción musical sin revisión humana.
- No apto para tareas de lenguaje general: no es un modelo conversacional ni soporta tool calling; su pipeline es text-to-audio (simbólico).
- El baseline aleatorio supera en n_accuracy a ambos modelos en MidiEval-V1, lo que sugiere que la métrica no captura bien la calidad musical; conviene interpretar los benchmarks con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedCatTeam/MidiMus-GPT
- Dataset MidiMus-25K: https://huggingface.co/datasets/RedCatTeam/MidiMus-25K
- Benchmark MidiEval-V1: https://huggingface.co/datasets/RedCatTeam/MidiEval-V1
- Space de demostración: https://huggingface.co/spaces/RedCatTeam/MidiMus-GPT
- Colección MidiMus: https://huggingface.co/collections/RedCatTeam/midimus-6b1513bf8661322c1844fefb
