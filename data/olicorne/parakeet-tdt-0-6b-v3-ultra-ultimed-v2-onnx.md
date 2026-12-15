# Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx

## Resumen

UltiMed v2.1 es un ajuste fino en dominio médico en francés del modelo de reconocimiento automático del habla (ASR) Parakeet Ultra de Moondream, a su vez un post-entrenamiento en precisión completa de `nvidia/parakeet-tdt-0.6b-v3`. Lo publica el autor independiente Olicorne bajo licencia CC-BY-4.0, y está exportado a ONNX para inferencia en navegador y CPU, con varias precisiones de encoder en el mismo repositorio.

El modelo resuelve un problema concreto: la transcripción de dictado médico en francés, donde los modelos ASR generalistas fallan sistemáticamente en nombres de fármacos y terminología clínica. Se entrenó sobre el dataset `Olicorne/UltiMed-ASR-FR-v2` (más de 3.300 horas de dictado médico francés) y se acompaña de reglas regex de corrección post-decodificación. La versión 2.1 es un reentrenamiento que corrige la regresión de v2 en voz real: v2 sobreajustaba a las plantillas de frase del corpus y transcribía mal audio real; v2.1 vuelve a la receta de v1 (learning rate 5 veces menor y repetición con Common Voice en 6 idiomas).

Con 0,6B parámetros y arquitectura NeMo Conformer-TDT, es un modelo compacto pensado para despliegue local y privacidad: la app Parakeet Web transcribe íntegramente en cliente, sin enviar audio a servidores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NeMo Conformer-TDT (transducer con Token-and-Duration Transducer) |
| Parámetros totales | 0,6B (según nomenclatura del modelo base `parakeet-tdt-0.6b-v3`) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Varias precisiones de encoder en el mismo repo (fp32 dividido en dos shards, int8, entre otras; detalle exacto por carpeta no disponible) |
| Idiomas soportados | Francés (etiqueta `fr`); el entrenamiento incluyó repetición con Common Voice en 6 idiomas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (compatible con `onnx-asr` y Parakeet Web) |
| Tamaño del repositorio | 21,4 GB |
| Modelo base | `moondream/parakeet-ultra` (post-train de `nvidia/parakeet-tdt-0.6b-v3`) |
| Pipeline | automatic-speech-recognition |
| Dataset de entrenamiento | `Olicorne/UltiMed-ASR-FR-v2` (3.300+ horas de dictado médico francés) |

## Arquitectura y entrenamiento

El modelo es un NeMo Conformer-TDT: un encoder Conformer acoplado a un decoder transducer con predicción conjunta de token y duración (TDT), lo que permite decodificación no autorregresiva eficiente en CPU. Los pesos de partida son la reconstrucción NeMo publicada en `Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx`, derivada del post-entrenamiento en precisión completa de Moondream sobre `nvidia/parakeet-tdt-0.6b-v3`.

El ajuste fino se hizo sobre el dataset UltiMed-ASR-FR-v2 (más de 3.300 horas de dictado médico en francés). La versión 2.1 reentrena con la receta de v1: learning rate 5 veces menor que v2 y repetición con Common Voice en 6 idiomas para evitar que el modelo se apoye en las plantillas de frase del corpus médico en lugar del audio. El resultado se exporta a ONNX con varias precisiones de encoder en carpetas separadas, manteniendo el mismo `vocab.txt`, `config.json` y estructura de ficheros que v1 y v2, de modo que el cambio entre versiones es solo cambiar el model id.

## Capacidades

- Reconocimiento automático del habla en francés, orientado a dictado médico y terminología clínica.
- Transcripción de audio largo en una sola pasada (se documenta una prueba de 10 minutos con VoxPopuli en francés).
- Decodificación greedy y beam search (beam 5 con MAES).
- Phrase boosting (sesgo léxico hacia términos médicos y nombres de fármacos).
- Compatibilidad con reglas regex de corrección post-decodificación (`UltiMed-ASR-FR-v2-regex-fixes`) que corrigen nombres de fármacos y términos médicos.
- Inferencia en navegador y CPU mediante ONNX, sin envío de audio a servidores.
- Retención multilingüe parcial (evaluada en FLEURS; el modelo está etiquetado solo como `fr`).

## Casos de uso

- Dictado clínico en consulta: transcribir notas médicas dictadas en francés con terminología de fármacos, usando phrase boosting y las reglas regex para corregir nombres de medicamentos antes de guardar la nota en el historial del paciente.
- Aplicación web de transcripción privada: integrar los ficheros ONNX en una app de navegador (como Parakeet Web) para que el audio se procese en el cliente y no salga del dispositivo, útil en entornos sanitarios con requisitos de privacidad.
- Evaluación y entrenamiento de ASR médico: usar el dataset UltiMed-ASR-FR-v2 y este modelo como referencia para medir WER/CER de otros sistemas en dominio médico francés.
- Transcripción de audio largo: procesar grabaciones de consultas o sesiones de formación de hasta 10 minutos en una sola pasada, reduciendo la fragmentación y los errores de concatenación.
- Despliegue en CPU sin GPU: servir la transcripción en servidores modestos o portátiles con ONNX Runtime, aprovechando las precisiones int8 para reducir huella de memoria.
- Pipeline de corrección post-ASR: combinar la salida del modelo con las reglas regex de UltiMed para producir transcripciones limpias de nombres de fármacos en sistemas de historia clínica electrónica.
- Investigación en ASR de dominio específico: comparar recetas de ajuste fino (v1 frente a v2 frente a v2.1) sobre el mismo dataset y arquitectura para estudiar sobreajuste a plantillas de frase.

## Benchmarks y rendimiento

Datos publicados en la model card (conjunto de prueba de voz real retenido: un hablante, 352 grabaciones):

| Modelo | WER global | WER francés | WER inglés | Nombres de fármacos |
|---|---|---|---|---|
| UltiMed v1 | 14,0 % | no disponible | no disponible | no disponible |
| UltiMed v2 | no disponible | 8,8 % | 13,5 % | no mejor que v1 ni v2.1 |
| UltiMed v2.1 | 9,5 % | 9,8 % | 8,4 % | no mejor que v1 ni v2.1 |
| v2.1 + reglas + phrase boosting | 7,6 % | no disponible | no disponible | no disponible |

Prueba de estrés de voz real (10 dictados médicos densos, 15 grabaciones, CER normalizado, beam 5; medido sobre v2, no re-ejecutado para v2.1):

| Configuración | CER normalizado |
|---|---|
| Modelo base | 4,9 % |
| v2 int8 | 2,5 % |
| v2 int8 + phrase boosting + reglas | 2,4 % |

Otras evaluaciones mencionadas en la model card sin cifras detalladas en la información proporcionada: decodificación greedy, beam 5 (MAES), retención multilingüe en FLEURS y audio largo de 10 minutos en VoxPopuli francés.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,6B parámetros el modelo es muy ligero, y las precisiones int8 reducen aún más la huella (el repo completo ocupa 21,4 GB por incluir varias precisiones).
- GPU recomendadas: no se especifican; el autor entrena con una única GPU de consumo y solicita una RTX 5090 para acelerar el desarrollo.
- Cabe en GPU de consumo: sí, por tamaño (0,6B parámetros); no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime, `onnx-asr`, Parakeet Web (navegador), Plumed; inferencia en CPU documentada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| UltiMed v2.1 (este) | 0,6B | fr | CC-BY-4.0 | ONNX | Ajuste médico francés; WER 9,5 % en voz real |
| UltiMed v1 | 0,6B | fr | CC-BY-4.0 | ONNX | Versión anterior; WER 14,0 % en voz real; opción por defecto en Parakeet Web y Plumed |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6B | multilingüe | no disponible | NeMo | Modelo base de NVIDIA |
| `moondream/parakeet-ultra` | 0,6B | no disponible | no disponible | no disponible | Post-entrenamiento en precisión completa del anterior |

## Limitaciones y advertencias

- Sesgo de dominio: entrenado específicamente para dictado médico francés; el rendimiento fuera de ese dominio no está garantizado.
- Riesgo de sobreajuste a plantillas de frase: documentado en v2, donde el modelo transcribía según plantillas del corpus en lugar del audio; v2.1 lo mitiga pero no elimina el riesgo.
- Nombres de fármacos: v2.1 no mejora a v1 ni a v2 en esta categoría; se recomienda combinar con las reglas regex y phrase boosting para alcanzar el 7,6 % de WER.
- Idiomas: etiquetado solo como francés; la retención multilingüe se evaluó en FLEURS pero no se garantiza su calidad.
- Licencia CC-BY-4.0: permite uso comercial con atribución; verificar obligaciones de atribución en producción.
- Tamaño del repo: 21,4 GB por incluir múltiples precisiones; seleccionar solo la carpeta de precisión necesaria para el despliegue.
- Cambios de versión: los ids antiguos redirigen a v1; actualizar enlaces y referencias.
- Proyecto autofinanciado: el mantenimiento depende de un único autor con una GPU de consumo; no hay garantías de soporte continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2.1-onnx
- Versión anterior (v1): https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v1-onnx
- Dataset UltiMed-ASR-FR-v2: https://huggingface.co/datasets/Olicorne/UltiMed-ASR-FR-v2
- Modelo base Moondream: https://huggingface.co/moondream/parakeet-ultra
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Reconstrucción NeMo ONNX: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Reglas regex de corrección: https://github.com/UltiMed-Org/UltiMed-ASR-FR-v2-regex-fixes
- Organización UltiMed: https://github.com/UltiMed-Org
- App Parakeet Web: https://parakeetweb.olicorne.org/
- Código de Parakeet Web: https://github.com/thiswillbeyourgithub/parakeet_web
- Plumed: https://github.com/PlumedOrg/Plumed
- Librería onnx-asr: https://github.com/istupakov/onnx-asr
- Sitio del autor: https://olicorne.org
