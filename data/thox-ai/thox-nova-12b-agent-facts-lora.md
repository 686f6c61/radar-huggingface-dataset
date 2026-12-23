# Thox-ai/thox-nova-12b-agent-facts-lora

## Resumen

`thox-nova-12b-agent-facts-lora` es un adaptador LoRA (PEFT) desarrollado por Thox-ai LLC que se aplica sobre el modelo base `google/gemma-4-12b-it`. Su proposito es inyectar conocimiento factual especifico de la empresa (denominado "THOX-facts" para el agente Nova) mediante ajuste supervisado (SFT), sin necesidad de reentrenar los 12.000 millones de parametros del modelo base.

El adaptador emplea una configuracion LoRA de rango 16 y alpha 32, lo que lo hace ligero (el repositorio ocupa unos 0,9 GB) y facil de cargar con la libreria `peft` junto al modelo base. Es relevante porque ilustra el patron habitual de personalizacion de modelos abiertos de gran tamano: mantener el modelo fundacional congelado y distribuir el conocimiento de dominio como un adaptador pequeno y versionable.

Segun la propia model card, el adaptador tiene estado "not-for-release" y no supera el control de calidad de hechos internos de la compania ("THOX company-facts gate"), por lo que el autor desaconseja su publicacion o promocion. Aunque el repositorio es publico en Hugging Face desde el 23 de diciembre de 2026, su uso en produccion no esta recomendado por el propio desarrollador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `google/gemma-4-12b-it` |
| Parametros totales | Modelo base de 12B (parametros exactos del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador puede combinarse con cuantizaciones del base, pero no se especifican) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma (terminos de la licencia Gemma de Google) |
| Formato de pesos | safetensors (formato PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32 |
| Tamano del repositorio | 0,9 GB |
| Libreria | peft |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-12b-it`, un transformer decoder-only de 12.000 millones de parametros. La personalizacion se realiza mediante LoRA (Low-Rank Adaptation) con rango 16 y alpha 32, lo que anade matrices de bajo rango a las capas del modelo base sin modificar sus pesos originales. El entrenamiento se llevo a cabo mediante SFT (supervised fine-tuning) sobre un conjunto de datos de hechos internos de THOX ("THOX-facts") orientado al agente Nova.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas adicionales como RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas mas alla del propio esquema LoRA estandar de PEFT.

## Capacidades

- Generacion de texto y conversacion en ingles, heredadas del modelo base Gemma 4 12B IT.
- Inyeccion de conocimiento factual especifico de la empresa THOX (agente Nova), objeto del ajuste SFT.
- Capacidad de razonamiento y respuesta a instrucciones propia de un modelo instruct (`-it`).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el nombre del adaptador ("agent-facts") sugiere uso en un agente.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente interno de conocimiento corporativo: el adaptador inyecta hechos especificos de THOX sobre el modelo base, permitiendo responder preguntas sobre la empresa sin reentrenar el modelo completo.
- Prototipado de agentes conversacionales de dominio: sirve como ejemplo reproducible de como aplicar LoRA a un modelo de 12B para especializar un agente (Nova) en un conjunto cerrado de hechos.
- Evaluacion de pipelines PEFT: util para desarrolladores que quieran probar la carga de adaptadores LoRA con `peft` y `transformers` sobre Gemma 4 12B IT.
- Investigacion sobre control de calidad de adaptadores: el estado "not-for-release" y el fallo del "company-facts gate" lo convierten en un caso de estudio sobre evaluacion de fidelidad factual en adaptadores.
- Base para experimentos de comparacion de metodos de especializacion (LoRA vs. fine-tuning completo) en modelos de 12B.
- Uso educativo para entender la configuracion r=16/alpha=32 en LoRA y su impacto en el tamano del repositorio (0,9 GB frente a los ~24 GB en fp16 del modelo base).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica unicamente que el adaptador no supera el control de calidad de hechos internos de THOX ("fails the THOX company-facts gate"), sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base Gemma 4 12B. En fp16 se estiman aproximadamente 24-26 GB de VRAM; en cuantizacion 8 bits, unos 13-14 GB; en 4 bits, unos 7-8 GB. El adaptador LoRA anade una sobrecarga minima (repositorio de 0,9 GB).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para fp16; GPUs consumer de 12-16 GB para cuantizacion 4/8 bits.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en fp16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado en la model card); teoricamente compatible con vLLM o TGI fusionando el adaptador al base, aunque no se documenta en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| thox-nova-12b-agent-facts-lora | LoRA sobre 12B | No disponible | Gemma | PEFT/safetensors | not-for-release |
| google/gemma-4-12b-it (base) | 12B | No disponible | Gemma | safetensors | Publico |
| Otros adaptadores LoRA sobre Gemma | Variable | Heredado del base | Gemma | PEFT | No disponible |

La comparativa mas directa es con el propio modelo base `google/gemma-4-12b-it`, del que este adaptador hereda arquitectura, contexto y capacidades generales, anadiendo solo el conocimiento factual de THOX. No se dispone de datos de rendimiento comparado con otros adaptadores similares.

## Limitaciones y advertencias

- Estado "not-for-release": el autor indica explicitamente que el adaptador no supera el control de calidad de hechos internos y desaconseja su publicacion o promocion.
- Sesgos conocidos: no documentados, pero heredados del modelo base Gemma y del dataset SFT de THOX.
- Riesgo de alucinacion: presente, como en cualquier modelo generativo; el fallo del "company-facts gate" sugiere problemas de fidelidad factual en el dominio objetivo.
- Limitaciones de idioma: solo ingles.
- Restricciones de licencia: licencia Gemma de Google, con sus terminos de uso (incluidas posibles restricciones para uso comercial segun la politica de Gemma).
- Caveat para produccion: no usar en produccion segun la propia model card; el repositorio es publico pero su contenido se escribio como interno.
- El adaptador requiere cargar el modelo base `google/gemma-4-12b-it`, por lo que no es autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-nova-12b-agent-facts-lora
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- Documentacion de THOX: https://docs.thox.ai
