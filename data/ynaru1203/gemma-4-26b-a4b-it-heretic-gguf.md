# ynaru1203/gemma-4-26b-a4b-it-heretic-GGUF

## Resumen

Gemma 4 26B A4B IT Heretic GGUF es una conversión comunitaria a formato GGUF de una variante modificada del modelo google/gemma-4-26B-A4B-it, publicada por el usuario ynaru1203 en Hugging Face. El modelo base es un transformer de tipo mezcla de expertos (MoE) de Google con 25.233.142.046 parámetros totales y, por su nomenclatura A4B, aproximadamente 4.000 millones de parámetros activos por token. La modificación "Heretic" consiste en una intervención sobre los pesos en las capas 15 a 28 orientada a reducir el comportamiento de rechazo (refusals) del modelo original.

El interés de esta ficha radica en que documenta un caso de fine-tuning conductual no oficial sobre un modelo de pesos abiertos: el autor reporta una reducción de rechazos hasta 7 de 100 en el conjunto de prueba de Heretic, con una divergencia KL de 0,0280 respecto al modelo base en el trial 232 de 260. Es relevante para desarrolladores que evalúan variantes "uncensored" o con alineamiento relajado, pero también como ejemplo de los riesgos de trazabilidad cuando la model card reconoce que la conversión GGUF y los detalles técnicos aún no estaban disponibles en el momento de la publicación.

La licencia declarada es Apache 2.0, aunque conviene verificar la compatibilidad con los términos del modelo base de Google antes de cualquier uso comercial. El repositorio ocupa 23,8 GB, coherente con una cuantización Q6 de un modelo de ~25.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base google/gemma-4-26B-A4B-it |
| Parametros totales | 25.233.142.046 |
| Parametros activos | Aproximadamente 4.000 millones (inferido de la nomenclatura A4B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q6 GGUF (formato exacto Q6_K, Q6_0 u otro: no disponible) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF; el repositorio safetensors del modelo base esta disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Gemma 4 de Google, con 25.233.142.046 parámetros totales y una designación A4B que sugiere unos 4.000 millones de parámetros activos por token. La variante IT indica un ajuste de instrucciones sobre el modelo preentrenado. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las técnicas de alineamiento (RLHF, DPO u otras) empleadas por Google.

La modificación Heretic es una intervención sobre los pesos del modelo base en el rango de capas 15 a 28, con parámetros de optimización concretos reportados para el trial 232 de 260: start_layer_index 15, end_layer_index 28, preserve_good_behavior_weight 0,2585, steer_bad_behavior_weight 0,0002, overcorrect_relative_weight 0,8618 y neighbor_count 11. El objetivo declarado es reducir la tasa de rechazos manteniendo una divergencia KL baja (0,0280) respecto al comportamiento original. La conversión a GGUF Q6 se anuncia como pendiente en la model card, por lo que la trazabilidad del proceso de cuantización (herramienta, versión, formato exacto) no está confirmada.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base IT.
- Razonamiento y respuesta a instrucciones, con el alineamiento relajado propio de la modificación Heretic.
- Generación de código y matemáticas: capacidad esperable del modelo base, aunque no verificada en la información disponible.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el modelo base Gemma suele cubrir múltiples idiomas, pero no se especifica en esta ficha.
- Capacidad de visión: la model card indica que el soporte de imágenes y el archivo mmproj están "por confirmar".
- Modo thinking o etiquetas think: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y rechazos: el modelo permite estudiar empíricamente cómo una intervención en capas intermedias (15-28) altera la tasa de refusals manteniendo una divergencia KL de 0,0280, útil para laboratorios que analizan técnicas de edición de comportamiento.
- Evaluación de variantes comunitarias en pipelines de CI: sirve para comparar el comportamiento de un modelo "heretic" frente al original en conjuntos de prompts controlados, detectando regresiones antes de desplegar.
- Generación de texto creativo sin filtros excesivos: para aplicaciones de escritura asistida donde el modelo base rechaza peticiones legítimas, esta variante reduce los rechazos a 7 de 100 en el conjunto de prueba reportado.
- Despliegue local con llama.cpp u Ollama: el formato GGUF Q6 y el tamaño de 23,8 GB permiten ejecución en estaciones de trabajo con suficiente memoria, sin depender de APIs externas.
- Prototipado de asistentes conversacionales: la naturaleza IT del modelo base facilita conversaciones multi-turno, aunque el contexto máximo no está documentado y debe validarse.
- Análisis de robustez y seguridad: útil como caso de estudio de los riesgos de distribuir modelos con alineamiento modificado sin evaluación exhaustiva publicada.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---:|---|
| Rechazos (refusals) | 7 / 100 | Conjunto de prueba de Heretic, trial 232 de 260 |
| Divergencia KL | 0,0280 | Respecto al modelo base, mismo trial |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos anteriores corresponden exclusivamente al conjunto de evaluación interno de Heretic y no deben interpretarse como rendimiento general.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF Q6 ocupa 23,8 GB, por lo que se necesitan al menos ~24 GB de memoria para cargar los pesos, más overhead de contexto KV.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, al límite para Q6 con contexto corto).
- GPU de consumo: posible en RTX 3090/4090 de 24 GB con cuantización Q6 y contexto reducido; para contextos largos conviene bajar a Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; vLLM y TGI requerirían pesos safetensors, no incluidos en este repositorio.
- Latencia y throughput: no disponibles; dependen del hardware y de la implementación MoE.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Gemma 4 26B A4B IT Heretic GGUF (este) | 25.233.142.046 | no disponible | apache-2.0 | GGUF comunitario, 0 descargas | Variante con rechazos reducidos |
| google/gemma-4-26B-A4B-it | 25.233.142.046 | no disponible | términos de Google (verificar) | Pesos oficiales en Hugging Face | Modelo base sin modificar |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- La modificación Heretic reduce rechazos, lo que puede aumentar la probabilidad de generar contenido inapropiado, inseguro o no alineado con políticas de uso.
- Los resultados de evaluación (7/100 rechazos, KL 0,0280) provienen de un único trial y un conjunto de 100 prompts; no garantizan comportamiento en otros dominios.
- La conversión GGUF y sus detalles (herramienta, versión, formato Q6 exacto) no estaban confirmados en la model card en el momento de la publicación.
- El soporte de visión y el archivo mmproj están por confirmar.
- La licencia Apache 2.0 declarada debe contrastarse con los términos del modelo base de Google, que pueden imponer restricciones adicionales al uso comercial.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Idiomas soportados y longitud de contexto no documentados; validar antes de producción.
- Es una modificación comunitaria, no una versión oficial de Google; sin soporte ni garantías del fabricante original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ynaru1203/gemma-4-26b-a4b-it-heretic-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Proyecto Heretic: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
