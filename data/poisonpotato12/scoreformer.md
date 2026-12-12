# poisonpotato12/scoreformer

## Resumen

Scoreformer es un modelo de transcripción simbólica de piano desarrollado por el usuario poisonpotato12 en el contexto del proyecto dl-proj-2026. Su función es convertir una interpretación de piano (capturada como MIDI, por ejemplo mediante la transcripción de audio de Transkun V2) en una partitura escrita en formato MusicXML. El repositorio alberga en realidad tres modelos complementarios: un etiquetador de notas (v2_labeller, 25,6 M de parámetros), un modelo de compás y métrica (v2_meter, 4,8 M de parámetros) y el modelo seq2seq que da nombre al proyecto (Scoreformer, 44,9 M de parámetros).

El modelo Scoreformer propiamente dicho es un encoder-decoder de 44,9 M de parámetros que genera tokens de partitura ventana a ventana, tomando los pulsos (beats) como entrada. Se complementa con el pipeline v2, en el que Beat This! detecta los pulsos, v2_meter decodifica una rejilla métrica consistente para toda la pieza mediante búsqueda de Viterbi y v2_labeller coloca cada nota interpretada en esa rejilla.

Es relevante porque aborda una tarea poco cubierta —la transcripción de interpretaciones a partitura legible— con un enfoque modular y una evaluación rigurosa frente al trabajo de Beyer & Dai (ISMIR 2024), usando las métricas MUSTER y similitud de partitura sobre piezas completas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Scoreformer seq2seq); transformer encoder con cabezas por nota (v2_labeller); transformer sobre pulsos con decodificacion Viterbi (v2_meter) |
| Parametros totales | 44,9 M (seq2seq/Scoreformer); 25,6 M (v2_labeller); 4,8 M (v2_meter) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de notas y ventanas de tokens de partitura) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada y salida simbólicas: MIDI y MusicXML) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (pesos y configuración del modelo, sin estado del optimizador) |

## Arquitectura y entrenamiento

Scoreformer es un encoder-decoder que escribe tokens de partitura ventana a ventana tomando los pulsos como entrada. El pipeline v2 combina tres componentes en cascada: Beat This! para el seguimiento de pulsos, v2_meter (transformer de 4,8 M de parámetros sobre los pulsos detectados que predice inicios de compás, duraciones de pulso y compases, decodificados globalmente con Viterbi y un prior sobre el tempo escrito) y v2_labeller (transformer de 25,6 M de parámetros sobre una ventana de notas interpretadas, con cabezas por nota para mantener o eliminar, corrección de compás, posición en el compás, duración escrita, pentagrama y marcas de grace, arpegio y ornamentos).

Los datos de entrenamiento incluyen ASAP (fork corregido de Beyer & Dai) con anotaciones de pulso y ruido de transcripción sintético ajustado a los errores reales de Transkun V2; transcripciones reales de Transkun V2 de las interpretaciones de ASAP cuyo audio no se usó en su entrenamiento (audio de test y validación de MAESTRO); el subconjunto PERiScoPe de PianoCoRe, con transcripciones alineadas nota a nota; y Gangqinpu (CC BY-NC-SA 4.0) para el modelo de métrica, con grabaciones web de pop, folk, jazz y clásica. El split de test es el de Beyer & Dai: 14 piezas y 59 interpretaciones, 24 de ellas con grabación real. El modelo de métrica por defecto se entrenó con Gangqinpu como mitad de cada lote (run meter_v4_gq, paso 56.000); el etiquetador, con la mitad de sus ventanas de Gangqinpu (run nl_gq, paso 40.000). No se documenta uso de RLHF ni DPO.

## Capacidades

- Conversión de interpretaciones de piano en MIDI a partitura en MusicXML.
- Etiquetado por nota: decisión de mantener o eliminar, corrección de compás, posición dentro del compás, duración escrita, asignación de pentagrama y marcas de grace, arpegio y ornamentos.
- Predicción de métrica global: inicios de compás, duraciones de pulso y compases, con decodificación Viterbi consistente para toda la pieza.
- Manejo de repertorio no clásico (pop, folk, jazz) gracias al modelo de métrica entrenado con Gangqinpu.
- Pipeline completo de audio a partitura mediante el script `scripts/audio_to_score.py` (con flag `--v2`) y demo web en `demo/app.py`.
- Gestión de versiones de vocabulario por carpeta (`vocab.json`) y verificación de integridad de ficheros mediante `manifest.json` con sha256.
- No se documentan capacidades de tool calling, agentes, visión, audio nativo ni modo de razonamiento.

## Casos de uso

- Transcripción de grabaciones de piano a partitura: a partir de un WAV, el pipeline ejecuta Transkun V2, Beat This!, v2_meter y v2_labeller para producir MusicXML editable, adecuado para estudiantes que quieran analizar una interpretación.
- Digitalización de repertorio pop y folk: el modelo de métrica meter_v4_gq acierta el compás el 79 % de las veces en grabaciones reales de Gangqinpu, frente al 54 % del modelo solo clásico, lo que lo hace útil para transcripciones de música no clásica.
- Generación de partituras para arreglos: el etiquetador asigna pentagrama y marcas de ornamentos, lo que facilita la revisión manual posterior en un editor de partituras.
- Investigación en transcripción simbólica: el repositorio incluye `docs/experiments.md` con todas las rondas y permite comparar seq2seq frente al pipeline v2 con las métricas de Beyer & Dai.
- Creación de datasets alineados: la alineación nota a nota con PERiScoPe y ASAP permite generar pares interpretación-partitura para entrenar otros modelos.
- Herramienta de práctica musical: el demo web local (Gradio en el puerto 7860) permite subir una grabación y obtener una partitura sin infraestructura adicional.
- Evaluación comparativa de seguidores de pulso: el modelo de métrica puede usarse de forma aislada para medir la calidad de la rejilla métrica sobre piezas completas.

## Benchmarks y rendimiento

Evaluación sobre piezas completas con las métricas de Beyer & Dai (MUSTER y similitud de partitura). Tasas de error en %, menor es mejor. MUSTER medio en audio real (24 interpretaciones transcritas por Transkun) / MIDI limpio (59):

| Sistema | MUSTER medio real / limpio |
|---|---|
| Beyer & Dai (ISMIR 2024, su checkpoint) | 11,14 / 11,05 |
| seq2seq (`seq2seq/`, decodificación de métrica) | 10,65 / 11,74 |
| v2 (`v2_meter` = `meter_v4_gq` + `v2_labeller`, con estos ajustes) | 12,70 / 15,18 |
| v2 con modelo de métrica solo clásico (`meter_v3`, release v2-round4) | 12,31 / 14,53 |

Fuera del piano clásico (58 piezas de test de Gangqinpu, mayoritariamente pop, transcritas desde sus grabaciones; MUSTER medio): v2 con `nl_gq` + `meter_v4_gq` 4,00; seq2seq 7,69; Beyer & Dai 8,07; v2 con modelos solo clásicos 6,18. Sobre ASAP, v2 con estos modelos: 12,71 / 14,86.

Comparación de los dos sistemas en audio real (v2 con `meter_v3`): v2 es mejor en altura (2,26 frente a 3,06), notas extra (11,80 frente a 13,48) y escritura (6,58 frente a 10,92); el seq2seq es mejor en inicios (9,90 frente a 13,82), finales y notas faltantes. A nivel de ventana (PERiScoPe), v2 obtiene F1 de inicios de 0,488; con la rejilla métrica verdadera sería 0,857, lo que indica que la mayor parte del error de v2 proviene de la rejilla del modelo de métrica.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; por el tamaño de los modelos (44,9 M, 25,6 M y 4,8 M de parámetros) la inferencia es viable en GPU de consumo, pero no se publican cifras.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: previsiblemente sí por el reducido número de parámetros, aunque no se confirma en la documentación.
- Opciones de despliegue: código del proyecto con entorno conda (`environment.yml`), demo web Gradio (`demo/app.py`) y herramienta de línea de comandos (`scripts/audio_to_score.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MUSTER real / limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scoreformer (seq2seq) | 44,9 M | no disponible | 10,65 / 11,74 | no disponible | Hugging Face (poisonpotato12/scoreformer) |
| v2 (pipeline completo) | 25,6 M + 4,8 M | no disponible | 12,70 / 15,18 | no disponible | Hugging Face (poisonpotato12/scoreformer) |
| Beyer & Dai (ISMIR 2024) | no disponible | no disponible | 11,14 / 11,05 | no disponible | checkpoint del trabajo original |

## Limitaciones y advertencias

- Valores de nota en el nivel métrico equivocado: el modelo de métrica escribe con frecuencia la pieza completa a la mitad o el doble de valores (3/8 en lugar de 3/4, 2/4 en lugar de 4/4).
- El pipeline v2 depende de la calidad de la rejilla métrica: a nivel de ventana, el F1 de inicios cae de 0,857 con la rejilla verdadera a 0,488 con la rejilla predicha.
- El seq2seq puede cambiar de compás de forma errática en repertorio no clásico (6 cambios de compás y 37 compases extra en un arreglo de anime en 4/4, frente a v2 que mantuvo 4/4).
- En piezas clásicas completas, el modelo de métrica por defecto (Gangqinpu) es ligeramente peor que el solo clásico: +0,39 en audio real (dentro del azar) y +0,65 en MIDI limpio (fuera del azar).
- La licencia no está declarada, lo que impide confirmar condiciones de uso comercial; además, parte de los datos de entrenamiento (Gangqinpu) es CC BY-NC-SA 4.0, lo que puede condicionar la redistribución.
- El vocabulario está ligado a la build de datos: un `vocab.json` de otra build produce otros ids de token y el código lo rechaza.
- El repositorio no declara idiomas soportados y no se documentan sesgos, tasas de alucinación ni pruebas fuera del dominio del piano.
- El repositorio tiene 0 descargas y 0 likes, y el proyecto está en desarrollo activo: las carpetas de modelos cambian según avanza el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/poisonpotato12/scoreformer
- Trabajo de referencia: Beyer & Dai, ISMIR 2024 (métricas MUSTER y similitud de partitura)
- Dataset ASAP (fork corregido de Beyer & Dai): no disponible el enlace directo en la información proporcionada
- Dataset PERiScoPe (subconjunto de PianoCoRe): no disponible el enlace directo en la información proporcionada
- Dataset Gangqinpu (Wayne42/gangqinpu, CC BY-NC-SA 4.0): no disponible el enlace directo en la información proporcionada
- Transkun V2 (transcripción de audio a MIDI): no disponible el enlace directo en la información proporcionada
- Beat This! (seguimiento de pulsos): no disponible el enlace directo en la información proporcionada
- Documentación de experimentos del proyecto (`docs/experiments.md`): no disponible el enlace directo en la información proporcionada
