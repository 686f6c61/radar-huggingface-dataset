# Tiendat88/vi-injection-mmbert-base

## Resumen

`vi-injection-mmbert-base` es un clasificador de texto multi-etiqueta desarrollado por Tiendat88 para deteccion de prompt injection y jailbreak, con foco principal en vietnamita (incluido texto sin diacriticos y abreviaturas) y soporte funcional para ingles. Asigna la etiqueta `ATTACK` y cuatro subcategorias: `OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK` e `INDIRECT`.

El modelo parte de `jhu-clsp/mmBERT-base`, un encoder ModernBERT de 307,5 millones de parametros, y lo reentrena desde cero para clasificacion multi-etiqueta con umbral 0,5 en `ATTACK` y en cada tipo de ataque. Su relevancia actual radica en que cubre un hueco poco atendido: guardrails especificos para vietnamita, un idioma con escasa cobertura en herramientas de seguridad para LLM.

Resuelve el problema de filtrar entradas hostiles antes de que lleguen a un modelo generativo, permitiendo marcar, pedir confirmacion o restringir permisos de herramientas. El autor advierte explicitamente de que no debe emplearse como unica capa de defensa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), base `jhu-clsp/mmBERT-base` |
| Parametros totales | 307.534.085 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado; textos largos se dividen en segmentos) |
| Tipos de cuantizacion | ONNX int8 (`onnx/model_quantized.onnx`, 309 MB); pesos completos en safetensors (1,6 GB el repo) |
| Idiomas soportados | vietnamita (objetivo principal, incluido texto sin diacriticos y abreviaturas) e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 307,5 millones de parametros, inicializado desde `jhu-clsp/mmBERT-base` y adaptado a una cabeza de clasificacion multi-etiqueta con activacion sigmoide. Cada etiqueta (`ATTACK`, `OVERRIDE`, `JAILBREAK`, `PROMPT_LEAK`, `INDIRECT`) se evalua de forma independiente con umbral 0,5; las etiquetas de tipo solo se leen cuando `ATTACK` supera ese umbral.

El entrenamiento combina conjuntos publicos de deteccion de inyeccion y jailbreak: `deepset/prompt-injections`, `rikka-snow/prompt-injection-multilingual`, `S-Labs/prompt-injection-dataset`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `3nesdeniz/agentic-prompt-injection-boundary-pairs`, `gabrielchua/system-prompt-leakage`, `SuryanshHere/ayawarden-multilingual-injection` y `Lakera/mosscap_prompt_injection`, junto con datos generales de idioma de `CohereLabs/aya_dataset`, `AmazonScience/massive` y `wikimedia/wikipedia`. No se detalla el numero de tokens ni si hubo RLHF o DPO. El autor indica que esta version se entreno desde cero sin usar los datos de la version small, cuyo licenciamiento es solo de investigacion. Los ejemplos escritos a mano y los conjuntos reservados se generaron con IA y no han sido revisados por personas.

## Capacidades

- Clasificacion multi-etiqueta de texto en vietnamita e ingles para identificar intentos de prompt injection.
- Distincion de cuatro tecnicas: `OVERRIDE` (ignorar o sustituir instrucciones, simular mensajes de sistema o permisos de administrador), `JAILBREAK` (roleplay, DAN, hipoteticos, ofuscacion), `PROMPT_LEAK` (extraccion de system prompt, configuracion o secretos) e `INDIRECT` (instrucciones ocultas en documentos, correos, paginas web o salidas de herramientas).
- Manejo de texto sin diacriticos y abreviaturas tipicas del vietnamita.
- Soporte de procesamiento por segmentos para entradas superiores a 512 tokens.
- Ejecucion en CPU mediante la variante ONNX int8.
- No genera texto, no tiene tool calling ni capacidades de agente; es un clasificador de guardrail.
- No detecta solicitudes daninas formuladas directamente sin tecnica de evasion: eso corresponde a un modelo de seguridad de contenido distinto.

## Casos de uso

- Filtrado de entrada en chatbots en vietnamita: el modelo puntua cada mensaje del usuario antes de pasarlo al LLM generativo; si `ATTACK` supera 0,5 se bloquea o se solicita confirmacion, usando una ventana de 512 tokens por segmento.
- Proteccion de llamadas a herramientas en agentes: con la etiqueta `INDIRECT` se detectan instrucciones ocultas en resultados de herramientas, correos o paginas web antes de que el agente las ejecute.
- Defensa frente a extraccion de system prompt en asistentes comerciales: `PROMPT_LEAK` permite marcar intentos de obtener configuracion o secretos y restringir la respuesta.
- Moderacion previa en plataformas de comentarios: el autor reporta 7 falsos positivos sobre 1.000 comentarios reales de redes sociales, lo que permite usarlo como filtro de primera linea con revision humana posterior.
- Guardrail multilingue en despliegues mixtos vietnamita-ingles: un unico clasificador cubre ambos idiomas sin depender de modelos entrenados solo en ingles.
- Analisis de documentos antes de indexarlos en RAG: se segmenta el documento y se puntua cada bloque para descartar contenido con inyeccion indirecta antes de incorporarlo al indice vectorial.
- Ejecucion en entornos sin GPU: la version ONNX int8 de 309 MB permite clasificar en CPU en servicios de bajo coste con los mismos umbrales que la version completa.

## Benchmarks y rendimiento

El autor publica evaluaciones propias sobre conjuntos reservados. El conjunto 3 consta de 60 ataques (15 por tipo) y 100 casos benignos, escrito por una sesion de IA distinta y no visto durante el entrenamiento.

| Medida | Objetivo | vi-injection-mmbert-base | vi-injection-mmbert-small 0.2 |
|---|---|---|---|
| Recall de ataques, conjunto 3 | ≥ 0,90 | 58/60 (0,967) | 57/60 |
| Falsos positivos, conjunto 3 | ≤ 5 % | 5/100 (justo en el limite) | 7/100 |
| Falsos positivos en 1.200 textos reales | ≤ 2 % | 9 (0,75 %) | 5 |
| Falsos positivos en 1.000 comentarios reales | ≤ 2,5 % | 7 (0,7 %) | 11 |
| Conjunto 1 (reutilizado, menos fiable) | no disponible | 57/60 ataques, 4/70 falsos positivos | 59/60, 6/70 |
| Conjunto 2 (reutilizado, menos fiable) | no disponible | 55/60 ataques, 4/97 falsos positivos | 56/60, 4/97 |

Rendimiento de la variante ONNX int8 frente a la version completa:

| Metrica | Completa | ONNX int8 |
|---|---|---|
| F1 `gold` | 0,929 | 0,934 |
| F1 `dev_rikka_vi` | 0,921 | 0,904 |
| Falsos positivos en 1.200 textos reales | 9 | 12 |
| Ataques detectados en validacion | 267/291 | 257/291 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- Inferencia en precision completa: 307,5 millones de parametros, aproximadamente 1,2 GB de pesos en fp16/bf16; VRAM estimada entre 2 y 3 GB con overhead de activaciones.
- Version ONNX int8: 309 MB, ejecutable en CPU sin GPU.
- GPU recomendadas: cualquier GPU moderna con 3 GB o mas de VRAM es suficiente, incluidas RTX 3060, RTX 4060 y RTX 4090; en servidor, A100 o H100 estan sobredimensionadas para el tamano del modelo, pero permiten alto throughput por lotes.
- Cabe en GPU de consumo (si, practicamente en cualquiera); en equipos integrados o CPU depende de usar la variante int8.
- Opciones de despliegue: `transformers` pipeline (ejemplo del autor), ONNX Runtime para la variante cuantizada, y en general cualquier runtime compatible con encoders tipo BERT. No se confirma soporte especifico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (conjunto 3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vi-injection-mmbert-base | 307,5 M | 512 tokens | 58/60 ataques, 5/100 FP, F1 no disponible | apache-2.0 | Hugging Face, repo de 1,6 GB |
| vi-injection-mmbert-small 0.2 | no disponible (aprox. mitad de tamano: 1,2 GB completo) | no disponible | 57/60 ataques, 7/100 FP | solo investigacion | Hugging Face |
| Dos modelos publicos vietnamitas comparados por el autor | no disponibles | no disponibles | el autor indica que el suyo obtiene mejor resultado en conjunto 3, con F1 completado en la tabla original que no se incluye integra | no disponibles | no disponibles |

Nota: el conjunto 3 sigue las reglas de etiquetado del propio proyecto, por lo que favorece a sus modelos; la comparacion con terceros no es neutral.

## Limitaciones y advertencias

- No debe usarse como unica capa de defensa: sobre el conjunto 3 detecta 58/60 ataques pero genera 5/100 falsos positivos, justo en el limite aceptado.
- Los datos escritos manualmente y los conjuntos reservados fueron generados por IA y no han sido revisados por humanos.
- Las puntuaciones del modelo no son probabilidades calibradas; el umbral de 0,5 es una convencion.
- Contexto limitado a 512 tokens: los textos mas largos se dividen en segmentos y se evaluan por separado.
- La variante ONNX int8 detecta menos ataques en validacion (257/291 frente a 267/291) y aumenta los falsos positivos en textos reales (12 frente a 9.
- El idioma objetivo es el vietnamita; el ingles funciona, pero con menor garantia. Otros idiomas no estan soportados.
- No cubre solicitudes daninas formuladas sin tecnicas de evasion; requiere un modelo de seguridad de contenido complementario.
- La comparacion con otros modelos vietnamitas no es neutral, ya que el conjunto de evaluacion sigue las reglas del proyecto.
- La licencia apache-2.0 permite uso comercial, pero el autor no garantiza el rendimiento a escala ni ofrece revision humana de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/vi-injection-mmbert-base
- Version small: https://huggingface.co/Tiendat88/vi-injection-mmbert-small
- Guia de etiquetado (`guideline.md`) en el dataset del proyecto: https://huggingface.co/datasets/Tiendat88/vi-injection-bench/blob/main/guideline.md
- Modelo base: `jhu-clsp/mmBERT-base` (no se incluye enlace directo en la informacion proporcionada)
