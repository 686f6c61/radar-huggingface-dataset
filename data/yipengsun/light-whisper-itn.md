# yipengsun/light-whisper-itn

## Resumen

Light Whisper ITN r2 es un modelo de lenguaje de 0,6 mil millones de parámetros especializado en normalización inversa de texto (inverse text normalization, ITN) para mandarín. Su función es convertir la salida en bruto de un sistema de reconocimiento automático de voz (ASR) en texto escrito correctamente formateado: cifras, horas, nombres de dispositivos, versiones de software y lecturas mixtas dentro de identificadores. Por ejemplo, transforma `宝马叉六` en `宝马X6`.

Lo desarrolla el autor independiente yipengsun (repositorio `sypsyp97/light-whisper`) y se construye mediante un ajuste LoRA de rango 8 en BF16 sobre Qwen/Qwen3-0.6B, partiendo del modelo base original y entrenando con pares sintéticos de texto hablado y escrito, con una segunda pasada centrada en recuentos aproximados y ratios numéricos. El adaptador se fusiona en el modelo base y se exporta como GGUF en BF16 para su uso con llama.cpp.

Su relevancia es práctica: el ITN es un paso crítico en cualquier pipeline de dictado o transcripción, y un modelo dedicado de tamaño reducido permite ejecutarlo en local con latencia baja y sin depender de servicios externos. La model card advierte que el modelo está pensado para usarse junto con la aplicación Light Whisper, que añade comprobaciones de entrada, valida las ediciones propuestas y recurre a reglas locales cuando es necesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 GGUF (el repo incluye el GGUF BF16; no se documentan otras cuantizaciones) |
| Idiomas soportados | zh (mandarín) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16), 1.198.182.080 bytes; SHA-256 `c5d6f2eeed791b97bd332dd713f68c38352387572acabd58758534e331725d76` |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros, y se ajusta mediante un LoRA de rango 8 en BF16 entrenado sobre el modelo base original. El corpus de entrenamiento consiste en pares sintéticos de texto hablado y texto escrito, con una segunda pasada dedicada a recuentos aproximados y ratios numéricos. El conjunto incluye además contextos en los que el texto no debe modificarse, de modo que el modelo aprenda a no alterar fragmentos fuera del ámbito de normalización.

El adaptador resultante se fusiona en los pesos base y se exporta como GGUF en BF16 para inferencia con llama.cpp. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron fases de RLHF o DPO. La innovación principal no es arquitectónica sino de propósito: un modelo pequeño y especializado que sustituye a reglas heurísticas o a modelos generalistas grandes en el paso de ITN de un pipeline de dictado.

## Capacidades

- Normalización inversa de texto para mandarín: convierte cantidades, horas, nombres de dispositivos y versiones de software de su forma hablada a su forma escrita.
- Manejo de lecturas mixtas dentro de identificadores, por ejemplo `宝马叉六` a `宝马X6`.
- Tratamiento de recuentos aproximados y ratios numéricos (segunda pasada de entrenamiento).
- Capacidad de dejar texto sin cambios cuando el contexto así lo indica, gracias a los ejemplos de contexto incluidos en el corpus.
- Generación de texto conversacional (pipeline text-generation, tag `conversational`).
- No se documentan soporte de tool calling, capacidades de agente, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en mandarín: el modelo recibe la transcripción en bruto del ASR y devuelve el texto formateado con cifras, horas y unidades correctas, integrándose en la aplicación Light Whisper que valida las ediciones.
- Postprocesado de transcripciones de reuniones: convierte referencias habladas a versiones de software y nombres de dispositivos en su forma escrita canónica antes de archivarlas o indexarlas.
- Asistentes de voz en local: al ser un modelo de 0,6B en GGUF, puede ejecutarse en el mismo dispositivo que el ASR sin enviar audio ni texto a la nube.
- Normalización de notas de campo: transcripciones de técnicos o comerciales que incluyen modelos de producto, números de serie y cantidades se formatean de forma consistente.
- Preprocesado para motores de búsqueda o bases de datos: homogeniza cifras y horas en las transcripciones antes de la indexación, mejorando la coincidencia de consultas numéricas.
- Sustitución de reglas heurísticas de ITN: allí donde las expresiones regulares fallan con lecturas mixtas o recuentos aproximados, el modelo aporta generalización, con la aplicación actuando como red de seguridad.
- Evaluación y desarrollo de pipelines ASR: sirve como componente de referencia para medir la calidad del formateo en un flujo de dictado completo.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Casos de texto reservados (held-out), con comprobaciones de la aplicación activadas | 93 de 96 coincidencias exactas |
| Reproducción de transcripciones de 30 grabaciones humanas | 29 objetivos de formateo coincidentes |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores proceden de la model card y corresponden a evaluaciones propias del autor sobre la tarea de ITN.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF BF16 ocupa 1.198.182.080 bytes (aproximadamente 1,2 GB), por lo que la inferencia requiere del orden de 1,5 a 2 GB de memoria, incluyendo overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; cabe en tarjetas de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna de consumo e incluso en placas integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (formato nativo del repo), y por extensión servidores compatibles con GGUF como Ollama o llama-server. No se documenta soporte para vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia de milisegundos en GPU y de decenas a cientos de milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| Light Whisper ITN r2 | 0,6B | no disponible | Apache 2.0 | GGUF BF16 | ITN para mandarín |
| Qwen3-0.6B (base) | 0,6B | no disponible | Apache 2.0 | safetensors, GGUF | LLM generalista |
| Qwen3-1.7B (base) | 1,7B | no disponible | Apache 2.0 | safetensors, GGUF | LLM generalista |

La comparación relevante es con el modelo base: Light Whisper ITN r2 añade la tarea específica de normalización inversa sobre Qwen3-0.6B, a costa de un uso más restringido. Frente a un LLM generalista del mismo tamaño, la ventaja es la especialización y el tamaño reducido del artefacto; la desventaja es que no se documentan sus capacidades generales. No se dispone de datos de benchmarks comparativos con otros modelos de ITN.

## Limitaciones y advertencias

- El modelo espera una transcripción como entrada; no está diseñado para otras tareas de generación.
- Sin las comprobaciones de la aplicación Light Whisper, el modelo puede omitir formateos o modificar texto fuera del ámbito previsto. La model card recomienda explícitamente usar la aplicación o llama.cpp con el system prompt suministrado.
- En algunas entradas, horas sin contexto o dígitos dentro de identificadores pueden quedar en su forma hablada; se documenta el caso de `一百多位` que se convirtió en `100多位` en una grabación.
- Solo soporta mandarín (zh); no se documentan otros idiomas.
- No se documentan sesgos específicos, pero al ser un modelo ajustado sobre datos sintéticos puede presentar un comportamiento limitado ante dominios no cubiertos en el corpus.
- Riesgo de alucinación inherente a los modelos generativos: puede proponer ediciones no deseadas, mitigado por la validación de la aplicación.
- Licencia Apache 2.0, permisiva para uso comercial, sin restricciones adicionales documentadas.
- No se documentan la longitud de contexto ni el número de tokens de entrenamiento, lo que dificulta estimar su comportamiento con transcripciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yipengsun/light-whisper-itn
- Repositorio Light Whisper: https://github.com/sypsyp97/light-whisper
- Notas y scripts de entrenamiento ITN: https://github.com/sypsyp97/light-whisper/blob/main/docs/itn-sft-model.md
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
