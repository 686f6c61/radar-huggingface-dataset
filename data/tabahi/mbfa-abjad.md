# Tabahi/mbfa-abjad

## Resumen

mbfa-abjad es un codificador de fonemas y alineador forzado (*forced aligner*) basado en una CNN sin contexto, desarrollado por Tabahi (proyecto ZerZabar / p4mbfa, sucesor de CUPE / p3cupe) para el grupo de lenguas *abjad*: arabe, persa, pastun, sindi y urdu. El modelo clasifica cada trama de 5 ms a partir de un maximo de 120 ms de audio (campo receptivo de 38,9 ms), de modo que no puede aprender la fonotactica de ninguna lengua y los limites de telefono se obtienen con un decodificador de Viterbi segmental sobre la secuencia de telefonos conocida.

Cuenta con 14.757.314 parametros, tres cabezas de salida (`ph` con 93 etiquetas locales, `phg` con 15 grupos de fonemas *gold* compartidos y `tone` con 22 valores presente pero no entrenado) y se publica en safetensors con licencia AGPL-3.0. Resulta relevante para desarrolladores que necesitan segmentacion y alineacion fonetica de precision sub-trama en lenguas de escritura arabe con recursos limitados, reutilizable como base para afinar nuevos grupos linguisticos sobre su tronco y su cabeza `phg` compartida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (encoder de fonemas y alineador forzado p4mbfa) |
| Parametros totales | 14.757.314 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: 120 ms de audio maximo por trama de 5 ms, campo receptivo de 38,9 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ar, fa, ps, sd, ur (el modelo card tambien lista ckb, pero el entrenamiento excluye kurdo central) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (checkpoint de entrenamiento tambien en .ckpt PyTorch Lightning) |

| Cabeza | Etiquetas | Tamano |
|---|---|---|
| `ph` | tokens locales de `abjad` (incluye `<blank>`, SIL, noise y `<unk>`) | 93 |
| `phg` | grupos de fonemas *gold*, compartidos entre todos los grupos linguisticos | 15 |
| `tone` | valores de tono, compartidos; presente pero sin entrenar | 22 |

## Arquitectura y entrenamiento

El modelo es una CNN *context-free* que clasifica cada trama de 5 ms a partir de como mucho 120 ms de audio y un campo receptivo de 38,9 ms. Los limites de telefono no salen de la red directamente, sino de un decodificador de Viterbi segmental sobre la secuencia de telefonos conocida, refinado a precision sub-trama en el cruce de las posteriores vecinas. El tronco y la cabeza `phg` proceden del modelo previo `ma02a` (lenguas latinas, FLEURS, ultima epoca), mientras que `ph_head` y `tone_head` se entrenaron desde cero.

Los datos de entrenamiento son el split *train* de FLEURS para arabe, persa, pastun, sindi y urdu, sin kurdo central, con un total de 36,8 h y `noise_level` de entrenamiento 0,02. El checkpoint corresponde al experimento `mp02a`, epoca 4, seleccionado por la metrica WildPhonemes de inicios de palabra dentro de 25 ms sobre la mitad `tune` (ar, ur), mejor de 20 epocas. El ajuste (seleccion de checkpoint) uso WildPhonemes (grabaciones de Common Voice con bordes de palabra corregidos por personas), mitad `tune` de hablantes, y la evaluacion se hizo sobre la mitad `holdout` de hablantes. Las etiquetas son pronunciaciones de diccionario de ZerZabar 0.1.7 (inventario *gold* `9438371ed6dd`), no transcripciones foneticas de lo realmente pronunciado. Requiere ZerZabar 0.1.7 o superior (versiones anteriores tienen una lista *abjad* de 90 tokens).

## Capacidades

- Clasificacion de fonemas a nivel de trama de 5 ms con tres cabezas de salida (`ph`, `phg`, `tone`).
- Alineacion forzada de una secuencia de telefonos conocida sobre audio, con fronteras refinadas a precision sub-trama.
- Segmentacion de telefonos mediante decodificador de Viterbi segmental.
- Codificacion de audio en posteriores logaritmicas por trama mediante `aligner.encode(wav)`.
- Cobertura multilingue para el grupo abjad: arabe, persa, pastun, sindi y urdu.
- Diseno independiente de fonotactica: el campo receptivo de 38,9 ms impide aprender patrones de lengua.
- Reutilizable como tronco preentrenado para afinar nuevos grupos linguisticos sobre la cabeza `phg` compartida.
- Sin capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Segmentacion fonetica de corpus de voz en arabe, persa, pastun, sindi y urdu: el modelo alinea la secuencia de telefonos de ZerZabar con el audio y devuelve fronteras de segmento en milisegundos, util para preparar conjuntos anotados de investigacion.
- Validacion de pronunciacion en sistemas de sintesis de voz: permite comprobar si la duracion y posicion de cada fonema de una grabacion coincide con la pronunciacion de diccionario esperada.
- Control de calidad de grabaciones para *datasets* de ASR: detectar desplazamientos de bordes de palabra o silencios mal etiquetados antes de entrenar un reconocedor.
- Investigacion fonetica comparada: las cabezas `phg` y `ph` compartidas permiten comparar inventarios entre lenguas del grupo abjad con la misma segmentacion base.
- Alineacion de subtitulos o transcripciones a nivel de fonema: con una transcripcion y su fonemizacion previa, el modelo coloca marcas temporales sub-trama que sirven para resaltar texto o analizar ritmo de habla.
- Punto de partida para nuevos grupos linguisticos: entrenar un nuevo grupo sobre el tronco y la cabeza `phg` compartida evita empezar de cero, con 14,7 M de parametros y un repositorio de 0,2 GB faciles de mover en entornos modestos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 59,71 |
| `wild_acc_25ms_holdout` | 59,21 |
| `wild_acc_25ms_holdout_ar` | 52,17 |
| `wild_acc_25ms_holdout_ur` | 66,26 |

Las metricas `wild_*` corresponden a WildPhonemes (Common Voice, nunca usado en entrenamiento) y miden el porcentaje de inicios de palabra colocados dentro de la tolerancia de 25 ms respecto a la referencia revisada por humanos. `holdout` es la mitad de hablantes no usada para elegir checkpoint. No se publicaron resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, al no ser un modelo de lenguaje. El urdu esta presente en entrenamiento y ajuste, por lo que su puntuacion no mide una lengua no vista.

## Requisitos de hardware

- VRAM estimada: no disponible explicitamente; con 14,7 M de parametros y peso en safetensors de un repositorio de 0,2 GB, la inferencia cabe con holgura en cualquier GPU consumer, e incluso en CPU.
- GPU recomendadas: no se especifican; el modelo no requiere GPU dedicada.
- Cabe en GPU consumer: si, dado su tamano.
- Opciones de despliegue: el codigo esta en `p4mbfa/` del repositorio `tabahi/bfa_models`, que se debe clonar y ejecutar desde su raiz; `MbfaAligner.from_pretrained("Tabahi/mbfa-abjad")` descarga solo `config.json` y `model.safetensors`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbfa-abjad | 14,76 M | 120 ms de audio por trama (campo receptivo 38,9 ms) | Alineacion forzada y reconocimiento de fonemas, grupo abjad | AGPL-3.0 | Hugging Face (`Tabahi/mbfa-abjad`) y GitHub (`tabahi/bfa_models`) |
| mbfa-fallback (mencionado en el model card) | no disponible | no disponible | Alineacion para lenguas no vistas | no disponible | referenciado por el autor |
| CUPE / p3cupe (predecesores) | no disponible | no disponible | Codificador fonetico y alineacion | no disponible | referenciados por el autor |
| mp01a epoca 5 (version anterior) | no disponible | no disponible | Alineacion forzada, 90 tokens, incluia kurdo central | no disponible | sustituida por mbfa-abjad |

No se dispone de comparativas cuantitativas publicadas frente a otros alineadores forzados del mercado.

## Limitaciones y advertencias

- Las etiquetas salen de pronunciaciones de diccionario de ZerZabar 0.1.7, no de transcripciones foneticas de la grabacion; discrepancias de pronunciacion real reducen la precision.
- El urdu participa en entrenamiento y ajuste, por lo que su `wild_acc_25ms_holdout` de 66,26 no representa generalizacion a lenguas no vistas.
- La lista de lenguas de los metadatos incluye kurdo central (ckb), pero el entrenamiento excluye explicitamente esa lengua y `mp01a` (que si la incluia) fue sustituido.
- Requiere ZerZabar 0.1.7 o superior: versiones anteriores usan una lista *abjad* de 90 tokens incompatible con las 93 etiquetas del modelo.
- El modelo no puede aprender fonotactica por diseno (campo receptivo de 38,9 ms); no sustituye a modelos acusticos de ASR generales.
- La licencia AGPL-3.0 impone obligaciones de copyleft en servicios en red; para uso comercial propietario conviene revisarla con atencion.
- El checkpoint `.ckpt` del repositorio es un pickle: solo debe cargarse si se confia en el origen.
- La cabeza `tone` esta presente pero no entrenada, porque ninguna lengua del grupo tiene capa tonal; sus salidas no son fiables.
- Riesgo de alucinacion: no aplica a generacion de texto, pero la alineacion puede forzar una secuencia de telefonos incorrecta con puntuaciones erroneas sin aviso explicito.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tabahi/mbfa-abjad
- Repositorio de codigo `bfa_models` (p4mbfa): https://github.com/tabahi/bfa_models
- Proyecto ZerZabar: https://github.com/tabahi/zerzabar
- Dataset de entrenamiento: https://huggingface.co/datasets/google/fleurs
- Checkpoint de entrenamiento en el repo: `ckpt/abjad_fleurs37h_mp02a_e4_wild_acc_25ms=59.71.ckpt`
