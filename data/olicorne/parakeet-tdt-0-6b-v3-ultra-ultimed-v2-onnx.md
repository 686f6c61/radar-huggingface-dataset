# Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx

## Resumen

UltiMed v2.1 es un ajuste fino especializado en dictado médico en francés del modelo de reconocimiento automático del habla Parakeet TDT 0.6B v3. Parte de los pesos de `moondream/parakeet-ultra` (post-entrenamiento en precisión completa de `nvidia/parakeet-tdt-0.6b-v3`) y se distribuye en formato ONNX para inferencia en navegador y CPU. Lo desarrolla Olicorne, un autor independiente que mantiene el ecosistema UltiMed (dataset, modelo y reglas de corrección regex) con financiación propia.

El modelo resuelve un problema concreto: la transcripción de dictados médicos densos en francés, donde los modelos ASR genéricos fallan sistemáticamente en nombres de fármacos y terminología clínica. La versión v2.1 es un reentrenamiento sobre el mismo dataset que v2 (`Olicorne/UltiMed-ASR-FR-v2`, más de 3.300 horas de dictado médico francés) pero con la receta de entrenamiento de v1: tasa de aprendizaje cinco veces menor y repetición (rehearsal) de Common Voice en seis idiomas. El objetivo declarado es corregir la regresión de v2 en voz real, donde el modelo se apoyaba en las plantillas de frase vistas en entrenamiento en lugar de en el audio.

Arquitectura NeMo Conformer con decodificación TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros. El repositorio incluye varias precisiones del encoder (fp32, int8, etc.) en carpetas separadas, con un tamaño total de 21,4 GB. La licencia es CC-BY-4.0 y el único idioma declarado es el francés, aunque el modelo conserva cierta capacidad multilingüe residual por el rehearsal con Common Voice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 0,6 mil millones (600M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; soporta pasada única de audio largo, p. ej. 10 minutos en VoxPopuli) |
| Tipos de cuantizacion | fp32 e int8 (carpetas separadas en el repo); otras precisiones del encoder según layout |
| Idiomas soportados | francés (declarado); retención multilingüe residual por rehearsal con Common Voice en 6 idiomas |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (exportación para onnx-asr y app de navegador) |

## Arquitectura y entrenamiento

El modelo es un Conformer de 600M parámetros con decodificador TDT, la misma arquitectura que `nvidia/parakeet-tdt-0.6b-v3`. El entrenamiento parte de la reconstrucción en NeMo de los pesos de `moondream/parakeet-ultra` (publicada en `Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx`) y se ajusta sobre el dataset `Olicorne/UltiMed-ASR-FR-v2`, con más de 3.300 horas de dictado médico francés. La receta de v2.1 replica la de v1: tasa de aprendizaje cinco veces menor que v2 y rehearsal con Common Voice en seis idiomas para mitigar el olvido catastrófico y la dependencia de plantillas de frase.

La innovación principal de esta versión es la corrección del sesgo de plantillas detectado en v2: en uso real, v2 producía salidas como "la prescription devant l'accès" en lugar de "la prescription venlafaxine", apoyándose en patrones textuales del entrenamiento en vez de en la señal acústica. v2.1 reentrena con la receta más conservadora de v1 para forzar al modelo a atender al audio. La exportación a ONNX está pensada para `onnx-asr` y para la app de navegador Parakeet Web, con el encoder fp32 dividido en dos shards (`encoder-model.onnx.data.000` y `.data.001`) que ONNX resuelve relativos al grafo. Los modelos v1, v2 y v2.1 comparten arquitectura, tokenizer (`vocab.txt`), `config.json` y layout de ficheros, por lo que el intercambio es directo cambiando solo el id del modelo.

## Capacidades

- Reconocimiento automático del habla (ASR) en francés, especializado en dictado médico denso.
- Transcripción de audio largo en una sola pasada (validado con 10 minutos de VoxPopuli en francés).
- Decodificación greedy y beam search (beam 5 con MAES).
- Phrase boosting para sesgar la decodificación hacia términos concretos (nombres de fármacos, terminología clínica).
- Inferencia en navegador y en CPU gracias a la exportación ONNX; transcripción íntegramente en cliente sin envío de audio a servidores.
- Compatibilidad con reglas de corrección regex post-decodificación (UltiMed regex fixes) para corregir nombres de fármacos.
- Retención multilingüe residual (inglés y otros idiomas de Common Voice) pese a estar especializado en francés.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Dictado médico clínico en francés: transcripción de notas de consulta, prescripciones e informes donde los nombres de fármacos son críticos; el ajuste fino y el phrase boosting reducen errores en terminología que los modelos genéricos fallan.
- Integración en aplicaciones de navegador con privacidad estricta: al ejecutarse vía ONNX en el cliente (Parakeet Web), el audio del paciente no sale de la máquina, lo que facilita el cumplimiento de requisitos de protección de datos en entornos sanitarios.
- Post-procesado de transcripciones en pipelines clínicos: combinado con las reglas regex de UltiMed, se aplica sustitución de texto tras la decodificación para corregir nombres de fármacos a coste casi nulo.
- Transcripción de audio largo sin segmentar: una pasada única de hasta 10 minutos permite procesar dictados completos o sesiones clínicas sin trocear el audio ni perder contexto entre fragmentos.
- Evaluación y benchmarking de ASR médico: el dataset UltiMed-ASR-FR-v2 y este modelo sirven para medir y comparar sistemas ASR en francés clínico con CER/WER normalizados.
- Despliegue en CPU o hardware modesto: la cuantización int8 y el formato ONNX permiten servir transcripción médica en servidores sin GPU o en estaciones de trabajo clínicas.
- Investigación en adaptación de dominio ASR: sirve como caso de estudio de ajuste fino con rehearsal multilingüe para evitar olvido catastrófico y sesgo de plantillas.

## Benchmarks y rendimiento

Datos publicados en la model card (v2.1 salvo indicación):

| Prueba | Modelo | Resultado |
|---|---|---|
| Voz real, 147 clips, un hablante (WER) | v2.1 | 9,7 % |
| Voz real, 147 clips, un hablante (WER) | v1 | 11,3 % |
| Voz real, francés (WER) | v2.1 | 10,2 % |
| Voz real, francés (WER) | v2 | 9,4 % (dentro del ruido a este tamaño) |
| Voz real, inglés (WER) | v2.1 | 5,7 % |
| Voz real, inglés (WER) | v2 | 9,1 % |
| Voz real, nombres de fármacos | v2.1 | no mejor que v1 ni v2 |
| Voz real, CER normalizado, beam 5 (medido sobre v2) | modelo base | 4,9 % |
| Voz real, CER normalizado, beam 5 (medido sobre v2, int8) | v2 | 2,5 % |
| Voz real, CER normalizado, beam 5 (medido sobre v2, phrase boosting + reglas) | v2 | 2,4 % |

Nota: las cifras de CER sobre el modelo base y v2 no se reejecutaron para v2.1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) por tratarse de un modelo ASR.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 600M parámetros, la inferencia en fp32 requiere del orden de 2,5-3 GB y en int8 alrededor de 1-1,5 GB (estimación por tamaño, no publicada por el autor).
- GPU recomendadas: cualquier GPU con suficiente memoria para el encoder en la precisión elegida; el autor entrena en una única GPU de consumo y solicita una RTX 5090 para acelerar el desarrollo.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más en int8; también en CPU.
- Opciones de despliegue: ONNX Runtime vía `onnx-asr`, app de navegador Parakeet Web; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo ASR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| UltiMed v2.1 (este) | 600M | pasada única hasta 10 min | fr (residual multilingüe) | CC-BY-4.0 | Ajuste médico francés, ONNX, WER voz real 9,7 % |
| UltiMed v1 | 600M | pasada única | fr | CC-BY-4.0 | Predeterminado médico en Parakeet Web y Plumed; WER voz real 11,3 % |
| UltiMed v2 | 600M | pasada única | fr | CC-BY-4.0 | Mejor en francés (9,4 %) pero regresión en voz real por sesgo de plantillas |
| nvidia/parakeet-tdt-0.6b-v3 (base) | 600M | pasada única | multilingüe | no disponible en la información | Modelo base sin ajuste médico; CER 4,9 % en voz real (medido sobre v2) |

## Limitaciones y advertencias

- Especializado en francés: el rendimiento en otros idiomas es residual y no está garantizado, aunque el rehearsal con Common Voice mitiga el olvido.
- Sesgo de plantillas: v2 mostraba dependencia de plantillas de frase del entrenamiento; v2.1 lo corrige parcialmente, pero el riesgo persiste en dominios poco representados.
- Nombres de fármacos: v2.1 no mejora a v1 ni a v2 en esta categoría según las mediciones del autor; se recomienda combinar con phrase boosting y las reglas regex de UltiMed.
- Riesgo de alucinación: como todo modelo ASR, puede generar texto plausible no presente en el audio, especialmente en pasajes ruidosos o con terminología fuera de dominio.
- Métricas limitadas: las cifras de voz real provienen de un único hablante y 147 clips, por lo que la significancia estadística es baja ("dentro del ruido a este tamaño").
- Licencia CC-BY-4.0: permite uso comercial con atribución; no se indican restricciones adicionales, pero conviene verificar los términos del modelo base `moondream/parakeet-ultra` y de `nvidia/parakeet-tdt-0.6b-v3`.
- Uso clínico: no se declara validación regulatoria ni clínica; no debe usarse como dispositivo médico sin evaluación independiente.
- Tamaño del repo (21,4 GB): incluye varias precisiones del encoder, lo que puede complicar el despliegue en entornos con almacenamiento limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx
- Modelo v1: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v1-onnx
- Dataset UltiMed-ASR-FR-v2: https://huggingface.co/datasets/Olicorne/UltiMed-ASR-FR-v2
- Modelo base moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Pesos base en ONNX: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Reglas regex UltiMed: https://github.com/UltiMed-Org/UltiMed-ASR-FR-v2-regex-fixes
- Organización UltiMed: https://github.com/UltiMed-Org
- App Parakeet Web: https://parakeetweb.olicorne.org/
- Código de Parakeet Web: https://github.com/thiswillbeyourgithub/parakeet_web
- Proyecto Plumed: https://github.com/PlumedOrg/Plumed
- onnx-asr: https://github.com/istupakov/onnx-asr
- Sitio del autor: https://olicorne.org
- Prueba de estrés con voz real: REAL_VOICE_STRESS_TEST.md (en el repositorio del modelo)
