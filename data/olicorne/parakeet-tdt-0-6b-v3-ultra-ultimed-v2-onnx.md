# Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx

## Resumen

parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx es un ajuste fino (fine-tune) especializado en dictado médico en francés del modelo de reconocimiento automático del habla (ASR) moondream/parakeet-ultra, que a su vez es un post-entrenamiento a precisión completa de nvidia/parakeet-tdt-0.6b-v3. Lo desarrolla Olicorne, un proyecto auto-financiado, y se distribuye en formato ONNX para inferencia en CPU y navegador. El modelo forma parte del esfuerzo UltiMed, compuesto por un dataset de más de 3.300 horas de dictado médico francés, este modelo ajustado y un conjunto de reglas regex de corrección de términos médicos.

La arquitectura subyacente es NeMo Conformer con decodificación TDT (Token-and-Duration Transducer), con aproximadamente 0,6 mil millones de parámetros. El modelo está pensado para transcribir dictados médicos en francés con mayor precisión que el modelo base, corrigiendo errores típicos en nombres de fármacos y terminología clínica. El repositorio incluye varias precisiones del encoder (fp32, int8, entre otras) para adaptarse a distintos presupuestos de cómputo.

Es relevante ahora porque aborda un nicho concreto (ASR médico en francés) con un dataset propio sustancial y porque su exportación a ONNX permite ejecución totalmente local en el navegador sin enviar audio a servidores externos, algo crítico en el ámbito sanitario. No obstante, el propio autor advierte que esta v2 es experimental y rinde peor que la v1 en dictado humano real, recomendando usar la v1 hasta la llegada de la v3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (audio; se documenta un pase único de 10 minutos en VoxPopuli) |
| Tipos de cuantizacion | fp32 e int8 del encoder (varias precisiones en carpetas separadas) |
| Idiomas soportados | francés (fr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (con shards `.onnx.data.000` y `.data.001` para fp32) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de moondream/parakeet-ultra, que a su vez deriva de nvidia/parakeet-tdt-0.6b-v3. La arquitectura es NeMo Conformer con decodificador TDT, un esquema transducer que predice conjuntamente tokens y duraciones, lo que permite decodificación eficiente y streaming. El entrenamiento partió de la reconstrucción en NeMo de los pesos publicados en Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx, y el resultado se exportó a ONNX para inferencia en CPU y navegador, con varias precisiones del encoder en un mismo repositorio.

Los datos de entrenamiento provienen del dataset Olicorne/UltiMed-ASR-FR-v2, con más de 3.300 horas de dictado médico francés. El autor señala que la receta de entrenamiento de la v2 (tasa de aprendizaje 5 veces mayor y rehearsal solo en francés) es la causa probable del peor rendimiento frente a la v1 en dictado humano real, no el dataset, que considera mejor que el de la v1. No se detalla en la información disponible el número exacto de tokens de audio procesados ni si hubo etapas de RLHF o DPO (no aplicables típicamente a ASR).

## Capacidades

- Reconocimiento automático del habla (ASR) en francés, orientado a dictado médico.
- Transcripción de audio con decodificación greedy y beam search (beam 5 con MAES).
- Soporte de phrase boosting para sesgar la decodificación hacia términos concretos.
- Integración con reglas regex de corrección de nombres de fármacos y términos médicos.
- Ejecución en navegador mediante ONNX (app parakeetweb.olicorne.org), con transcripción totalmente en cliente.
- Inferencia en CPU gracias a la exportación ONNX y a las precisiones int8.
- Manejo de audio largo en un solo pase (documentado con 10 minutos en VoxPopuli francés).
- Compatibilidad drop-in con la v1: mismo tokenizer, config.json y estructura de archivos, solo cambian los pesos.
- No soporta tool calling, agentes ni visión; es un modelo puramente ASR.

## Casos de uso

- Dictado médico clínico: transcripción de notas de consulta en francés con corrección de nombres de fármacos mediante phrase boosting y reglas regex, reduciendo el CER frente al modelo base (2,5 % en int8 frente a 4,9 % del base en el stress test del autor).
- Documentación hospitalaria en local: despliegue en navegador con parakeetweb.olicorne.org para que el audio no salga del equipo, cumpliendo requisitos de privacidad en entornos sanitarios.
- Asistencia a la prescripción: el modelo transcribe dictados de recetas y las reglas regex corrigen términos como nombres comerciales o principios activos, aunque el autor advierte de errores en esta v2 (por ejemplo, "venlafaxine" transcrito como "devant l'accès").
- Transcripción de audio largo: gracias al pase único de 10 minutos documentado, adecuado para informes clínicos dictados de forma continua.
- Evaluación y entrenamiento de ASR médico: el dataset UltiMed-ASR-FR-v2 y este modelo sirven como referencia para investigar ASR en dominio sanitario francés.
- Integración en pipelines de investigación: al compartir arquitectura y tokenizer con la v1, permite comparar recetas de entrenamiento cambiando solo el model id.
- Prototipado en CPU sin GPU: las precisiones int8 y el formato ONNX permiten desplegar en servidores sin acelerador dedicado.

## Benchmarks y rendimiento

| Benchmark / escenario | Modelo base | Este fine-tune (v2) |
|---|---|---|
| CER normalizado, beam 5 (stress test de voz real del autor) | 4,9 % | 2,5 % (int8); 2,4 % con phrase boosting y reglas de corrección |

El autor indica que, pese a estas cifras, en dictado humano real la v2 rinde peor que la v1 por sobreajuste a plantillas de frases del entrenamiento. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar (no aplicables a un modelo ASR). Tampoco se detallan cifras de FLEURS más allá de la sección de retención multilingüe mencionada en el índice de la model card.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 0,6B en ONNX, la inferencia en int8 requiere del orden de 1 GB o menos; fp32 en torno a 2-3 GB (estimación, no confirmada en la información disponible).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrena en una única GPU consumer y solicita una RTX 5090 para acelerar el desarrollo.
- Cabe en GPU consumer: sí, en cualquier GPU con suficiente memoria para el encoder en la precisión elegida; también en CPU.
- Opciones de despliegue: onnx-asr, la app Parakeet Web (navegador), y ejecución en CPU mediante ONNX Runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx (este) | 0,6B | pase único de 10 min documentado | fr | CC BY 4.0 | Fine-tune médico; v2 experimental, peor que v1 en dictado real |
| Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v1-onnx | 0,6B | igual arquitectura | fr | CC BY 4.0 | Versión recomendada por el autor hasta la v3 |
| moondream/parakeet-ultra | 0,6B | no disponible | multilingüe (base) | no disponible | Modelo base de precisión completa |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | no disponible | multilingüe | no disponible | Modelo original de NVIDIA |

## Limitaciones y advertencias

- El autor marca esta v2 como experimental y recomienda usar la v1 hasta la llegada de la v3.
- En dictado humano real rinde peor que la v1: sobreajuste a plantillas de frases del entrenamiento (ejemplo: "la prescription venlafaxine" transcrito como "la prescription devant l'accès").
- Causa probable: receta de entrenamiento de la v2 (tasa de aprendizaje 5 veces mayor y rehearsal solo en francés), no el dataset.
- Solo soporta francés; no está pensado para otros idiomas.
- Riesgo de alucinación de términos médicos por sesgo hacia plantillas vistas en entrenamiento.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero conviene verificar condiciones y citar al autor.
- No es un modelo de propósito general: no hace texto, código, visión ni tool calling.
- Para producción se recomienda la v1 más las reglas regex de corrección de la v2.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v2-onnx
- Modelo v1: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-UltiMed-v1-onnx
- Modelo base moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo original nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Rebuild NeMo en ONNX: https://huggingface.co/Olicorne/parakeet-tdt-0.6b-v3-ultra-onnx
- Dataset UltiMed-ASR-FR-v2: https://huggingface.co/datasets/Olicorne/UltiMed-ASR-FR-v2
- Reglas regex de corrección: https://github.com/UltiMed-Org/UltiMed-ASR-FR-v2-regex-fixes
- Organización UltiMed-Org: https://github.com/UltiMed-Org
- App Parakeet Web: https://parakeetweb.olicorne.org/
- Código de Parakeet Web: https://github.com/thiswillbeyourgithub/parakeet_web
- onnx-asr: https://github.com/istupakov/onnx-asr
- Contacto del autor: https://olicorne.org
