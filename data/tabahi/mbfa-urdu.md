# Tabahi/mbfa-urdu

## Resumen

`mbfa-urdu` es un modelo de alineamiento forzado y reconocimiento de fonemas desarrollado por Tabahi dentro del proyecto zerzabar. Se trata de un codificador CNN de fonemas sin contexto (arquitectura p4mbfa, sucesora de CUPE/p3cupe) especializado en el grupo de lenguas abjad, con soporte para urdu. Cada trama de 5 ms se clasifica a partir de un maximo de 120 ms de audio, con un campo receptivo de 38,9 ms, lo que impide al modelo aprender fonotacticas de ningun idioma.

El modelo resuelve el problema de la segmentacion fonetica precisa: dado un audio y una secuencia de fonemas conocida, devuelve las fronteras entre telefonos mediante un decodificador Viterbi segmental refinado a precision sub-trama en el cruce de posteriores vecinas. Es relevante porque permite alinear transcripciones con audio a precision de milisegundos sin depender de modelos dependientes del idioma.

Con 14.757.314 parametros y un repositorio de 0,1 GB, es un modelo ligero orientado a inferencia en CPU o GPU de gama baja. Se entrenó sobre FLEURS Urdu (6,3 horas de audio) partiendo del modelo base `mbfa-abjad` y se evaluó sobre WildPhonemes (grabaciones de Common Voice con fronteras de palabra corregidas manualmente).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN sin contexto (p4mbfa, sucesora de CUPE/p3cupe), tres cabezas de clasificacion (ph, phg, tone) |
| Parametros totales | 14.757.314 |
| Parametros activos | no disponible |
| Longitud de contexto | 120 ms de audio por trama (campo receptivo de 38,9 ms), tramas de 5 ms |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ur (urdu) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (checkpoint adicional en formato PyTorch Lightning, pickled) |

## Arquitectura y entrenamiento

El modelo es un codificador CNN de fonemas sin contexto que clasifica cada trama de 5 ms a partir de como maximo 120 ms de audio, con un campo receptivo de 38,9 ms. Dispone de tres cabezas: `ph` (93 etiquetas de tokens locales del grupo abjad, incluyendo `<blank>`, `SIL`, `noise` y `<unk>`), `phg` (15 etiquetas de grupos foneticos, compartidas entre todos los grupos de lengua) y `tone` (22 valores de tono, presentes pero no entrenados porque ningun idioma del grupo tiene capa de tono). Las fronteras entre telefonos se obtienen mediante un decodificador Viterbi segmental sobre la secuencia de fonemas conocida, refinado a precision sub-trama en el cruce de posteriores vecinas.

El entrenamiento utilizo el split de entrenamiento de FLEURS en urdu (6,3 horas de audio) con un `noise_level` de 0,02, partiendo del modelo `mbfa-abjad` (entrenado sobre FLEURS en arabe, persa, pashto, sindhi y urdu), conservando todas las cabezas. El checkpoint seleccionado fue el de la epoca 2 (experimento `mu01a`), elegido sobre la mitad de tune de WildPhonemes en urdu (precision de inicio de palabra a 25 ms), mejor de 5 epocas. WildPhonemes (grabaciones de Common Voice con bordes de palabra corregidos manualmente) se uso para ajuste y evaluacion; TIMIT no se uso en ningun caso. Las etiquetas son pronunciaciones del diccionario de zerzabar 0.1.7 (inventario gold `9438371ed6dd`), no transcripciones foneticas de lo pronunciado.

## Capacidades

- Alineamiento forzado de audio con secuencia de fonemas conocida, con precision sub-trama.
- Reconocimiento e inferencia de fonemas por trama (5 ms) mediante la cabeza `ph`.
- Clasificacion de grupos foneticos compartidos entre lenguas mediante la cabeza `phg`.
- Segmentacion de telefonos mediante decodificador Viterbi segmental.
- Codificacion de audio: `aligner.encode(wav)` devuelve posteriores logaritmicas por trama de las tres cabezas.
- Soporte de audio mono a 16000 Hz.
- Integracion con ZerZabar (version 0.1.7 o superior) para conversion de texto a tokens (`G2P().phonemize` y `lang_group_inventory.to_local`).
- Capacidad de fine-tuning: el checkpoint de entrenamiento permite continuar el entrenamiento o entrenar nuevos grupos de lengua sobre el tronco y la cabeza `phg` compartida.

## Casos de uso

- Alineamiento de transcripciones con audio: dado un fichero WAV y la secuencia de fonemas generada por ZerZabar, el modelo devuelve los instantes de inicio y fin de cada telefon con precision sub-trama, util para subtitulado forzado o sincronizacion de locuciones.
- Creacion de datasets de reconocimiento de voz con etiquetas a nivel de fonema: se pueden generar alineamientos de miles de horas de audio en urdu para entrenar modelos ASR o TTS con supervision fonetica fina.
- Entrenamiento de modelos TTS con duraciones: los tiempos de inicio y fin por fonema producidos por el alineador sirven como objetivos de duracion para modelos de sintesis del habla.
- Investigacion linguistica sobre fonetica del urdu: las fronteras obtenidas permiten medir duraciones de vocales y consonantes en corpus, util para estudios de prosodia y variacion dialectal.
- Evaluacion y control de calidad de corpus de voz: detectar desalineamientos o errores de transcripcion comparando las fronteras predichas con las anotaciones manuales (por ejemplo, sobre el split holdout de WildPhonemes).
- Extraccion de caracteristicas foneticas para modelos posteriores: `encode()` produce posteriores por trama reutilizables como entrada de clasificadores o segmentadores aguas abajo.
- Transferencia a otras lenguas del grupo abjad: el tronco y la cabeza `phg` compartida permiten entrenar nuevos grupos de lengua con pocas horas de audio, segun la documentacion del repositorio.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| `wild_acc_25ms_tune` | 67,31 |
| `wild_acc_25ms_holdout` | 67,33 |

`wild_*` corresponde a WildPhonemes (Common Voice, nunca usados en entrenamiento): porcentaje de inicios de palabra situados dentro de la tolerancia de 25 ms respecto a la referencia corregida por humanos. La mitad de los hablantes se uso para seleccionar el checkpoint y la otra mitad es `holdout`. Ademas, en los mismos clips de holdout en urdu, el modelo base `mbfa-abjad` obtiene 67,18, por lo que ambos modelos son equivalentes en esta prueba.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 14,7 millones de parametros (unos 59 MB en float32, 29,5 MB en float16), la inferencia cabe holgadamente en cualquier GPU consumer y en CPU. No se dispone de cifras oficiales de VRAM.
- GPU recomendadas: no disponible en la documentacion; por tamano, cualquier GPU con al menos 1 GB de VRAM es suficiente y la CPU es una opcion viable.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer por el tamano del modelo.
- Opciones de despliegue: libreria PyTorch propia del proyecto (`p4mbfa.inference.MbfaAligner`), con codigo en https://github.com/tabahi/bfa_models. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de texto.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto (audio) | Metrica | Licencia |
|---|---|---|---|---|
| mbfa-urdu | 14.757.314 | 120 ms por trama | 67,33 (holdout WildPhonemes, urdu) | AGPL-3.0 |
| mbfa-abjad | no disponible | no disponible | 67,18 (holdout WildPhonemes, urdu) | no disponible |
| CUPE / p3cupe | no disponible | no disponible | no disponible | no disponible |
| MFA (Montreal Forced Aligner) | no disponible | no disponible | no disponible | no disponible |

No se disponen de resultados de benchmarks publicados de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se entreno y evaluo en urdu; el comportamiento en otras lenguas del grupo abjad (arabe, persa, pashto, sindhi) es posible segun la model card, pero no ha sido probado.
- Las etiquetas son pronunciaciones del diccionario de zerzabar, no transcripciones foneticas de lo realmente pronunciado: la calidad del alineamiento depende de la correccion de la transcripcion de entrada.
- La cabeza `tone` existe pero no esta entrenada; no debe usarse para predicciones de tono.
- Urdu esta presente en los datos de entrenamiento y ajuste, por lo que su puntuacion no mide generalizacion a lenguas no vistas; para ese escenario la model card remite a `mbfa-fallback`.
- Licencia AGPL-3.0: es una licencia copyleft fuerte que impone obligaciones sobre el codigo derivado y el uso en red, relevante para integraciones en productos comerciales y servicios.
- El checkpoint de entrenamiento incluido en el repositorio es un pickle de PyTorch Lightning; la model card advierte explicitamente de cargarlo solo si se confia en el repositorio.
- Requiere ZerZabar 0.1.7 o superior para manejar los 93 tokens del grupo.
- Riesgo de alineamientos incorrectos en audio con ruido, solapamientos de voz o transcripciones incompletas; las metricas existentes son de inicio de palabra dentro de 25 ms, no de error a nivel de fonema.

## Enlaces

- Hugging Face: https://huggingface.co/Tabahi/mbfa-urdu
- Repositorio de codigo: https://github.com/tabahi/bfa_models
- Proyecto ZerZabar: https://github.com/tabahi/zerzabar
- Dataset de entrenamiento: google/fleurs (https://huggingface.co/datasets/google/fleurs)
- WildPhonemes: referencia mencionada en la model card sin enlace directo disponible.
