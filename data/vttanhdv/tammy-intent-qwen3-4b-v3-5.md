# vttanhdv/tammy-intent-qwen3-4b-v3.5

## Resumen

Tammy intent classifier v3.5 es un ajuste fino (LoRA r32 fusionado, bf16) del modelo Qwen3-4B-Instruct-2507 de Qwen, publicado por el usuario vttanhdv. Su propósito es clasificar peticiones de voz en vietnamita recibidas en el decodificador TV360 y mapearlas a uno de los 41 pares de etiquetas `intent`/`sub_intent` de producción, o a `other`/`fallback` cuando la acción solicitada no está soportada por el dispositivo. La salida es un objeto JSON con dos campos, por ejemplo `{"intent": "content_open", "sub_intent": "open_channel"}`.

El modelo no es un asistente conversacional general: es un clasificador de intenciones especializado que requiere un prompt de sistema exacto (`deploy/system_prompt.txt` y el layout de `deploy/tammy_prompt.py`) y, según el autor, el contexto de la aplicación visible en pantalla (`app`) para desambiguar búsquedas entre TV360 y YouTube. La versión 3.5 introduce cambios de etiquetado para música y vídeo sin aplicación nombrada (redirigidos a TV360 en lugar de YouTube) y se entrena con el 87 % del conjunto FAT70 v2.

Con 4.022.468.096 parámetros y un repositorio de 8,1 GB, está pensado para despliegue con vLLM y un gateway propio sobre GPUs de datacenter (A30 en los ejemplos del autor). Su relevancia radica en que muestra un caso real de ajuste fino de un modelo de 4B para una tarea industrial cerrada, con métricas por conjunto de evaluación y un kit de despliegue reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), ajuste fino LoRA r32 fusionado en bf16 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16, safetensors) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |
| Tamano del repo | 8,1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4.022.468.096 parámetros, y se ajusta mediante LoRA con rango 32, posteriormente fusionado y guardado en bf16. El autor no detalla el número de tokens de entrenamiento ni la composición completa del dataset, pero sí indica que el 87 % del conjunto FAT70 v2 (14.911 filas en total) se incorporó al entrenamiento y que, en caso de conflicto con datos anteriores, prevaleció FAT70 v2. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación adicionales.

La innovación destacable no es arquitectónica sino de producto: el modelo está entrenado para emitir exactamente uno de los 41 pares `intent`/`sub_intent` definidos por el equipo de TV360, con una regla nueva (regla 7 del prompt de sistema) que redirige peticiones de música y vídeo sin aplicación nombrada hacia TV360 en lugar de YouTube. Esta regla exige que el llamador envíe la aplicación visible en pantalla en el campo `app`; sin ese dato, una búsqueda en YouTube hecha con YouTube abierto se interpreta como búsqueda en TV360. El modelo depende de un prompt de sistema y un layout concretos, por lo que el autor recomienda usar su gateway para que los llamadores solo envíen el texto.

## Capacidades

- Clasificación de intenciones en vietnamita sobre 41 pares `intent`/`sub_intent` de producción, más `other`/`fallback`.
- Salida estructurada en JSON con los campos `intent` y `sub_intent`.
- Cobertura de las siguientes familias de intención: `device_control`, `volume_control`, `content_open`, `open_schedule`, `playback_control`, `navigate_screen`, `content_query`, `make_conversation`, `navigate_app`, `viettel_home`, `media_qa` y `other`.
- Desambiguación por aplicación en pantalla (`none`, `tammi`, `tv360`, `youtube`) mediante el campo `app`.
- Soporte de conversaciones multiturno (el autor reporta métricas separadas para single-turn y multi-turn en su informe).
- Compatible con vLLM y text-generation-inference; etiquetado como `endpoints_compatible`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de comandos de voz en el decodificador TV360: el modelo recibe la transcripción en vietnamita y devuelve el par `intent`/`sub_intent` que el middleware del dispositivo ejecuta, sustituyendo reglas heurísticas por un clasificador supervisado con 41 etiquetas de producción.
- Búsqueda y apertura de contenido: peticiones como "phát MV X" o "mở video Z" se mapean a `content_open/open_general_content` o `content_query/cmd_search`, redirigiendo a TV360 cuando no se nombra aplicación y manteniendo las etiquetas de YouTube cuando `app` es `youtube`.
- Control de reproducción y navegación: comandos de pausa, avance, retroceso, salto de intro o navegación entre pantallas se clasifican en `playback_control` y `navigate_screen` con subintenciones específicas.
- Enrutado de peticiones no soportadas: el par `other`/`fallback` permite derivar a un flujo de respuesta genérica o a un agente conversacional las peticiones que el decodificador no puede ejecutar.
- Integración en un gateway HTTP con vLLM: el kit de despliegue del autor levanta servidores vLLM en GPUs dedicadas (por ejemplo A30) y un gateway que inyecta el prompt de sistema, de modo que los clientes solo envían el texto y el campo `app`.
- Evaluación y regresión de flujos de voz: los conjuntos dev, regression y daily-fail del autor permiten medir el impacto de cambios de prompt o de etiquetado antes de desplegar una nueva versión en producción.
- Sustitución en caliente de versiones: el procedimiento documentado permite migrar de v3.2 a v3.5 GPU a GPU sin downtime en configuraciones de dos A30, manteniendo siempre un servidor y un prompt coherentes.

## Benchmarks y rendimiento

El autor publica métricas de exactitud (acc) y macro-F1 para v3.2 y v3.5 sobre varios conjuntos:

| Conjunto | Filas | v3.2 acc / macro-F1 | v3.5 acc / macro-F1 |
|---|---|---|---|
| FAT70 v2 held-out (nunca entrenado) | 1.458 | 98,1 / 95,1 | 98,7 / 97,1 |
| FAT70 v2, todas las filas (87 % entrenado) | 14.911 | 97,6 / 94,6 | 99,1 / 97,9 |
| Real-traffic held-out | 3.643 | 91,8 / 87,6 | 88,9 / 86,2 |
| Dev set | 2.516 | 93,0 / 81,3 | 93,4 / 80,8 |
| Regression set | 851 | 87,5 / 80,9 | 85,2 / 77,8 |
| Daily-fail set | 311 | 73,0 / 72,7 | 71,1 / 63,9 |

El autor advierte que los cuatro últimos conjuntos aún llevan la regla antigua (música sin aplicación nombrada se etiqueta como YouTube), por lo que v3.5 se marca como incorrecto cuando sigue la regla nueva. Excluyendo esas filas, las cifras quedan: real-traffic 92,0 → 92,3, dev 93,0 → 93,5, regression 87,5 → 87,7 y daily-fail 71,9 → 78,3. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.022.468.096 parámetros en bf16 los pesos ocupan aproximadamente 8 GB, por lo que se necesita margen adicional para KV cache y overhead de vLLM.
- GPU recomendadas: el autor documenta despliegues sobre NVIDIA A30 (una o dos unidades); no se mencionan otras GPU.
- Cabe en GPU de consumo: no confirmado en la documentación; por tamaño de pesos sería viable en GPUs de 16 GB o más con cuantización, pero el autor no lo documenta.
- Opciones de despliegue: vLLM (kit `deploy/docker/run_tammy_vllm.sh`), gateway propio (`run_tammy_gateway.sh`), text-generation-inference y transformers; etiquetado como `endpoints_compatible`.
- Latencia y throughput: no disponibles; el autor solo menciona que el reinicio del gateway tarda aproximadamente 2 segundos y que el arranque de vLLM informa "healthy after ...s".

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tammy intent v3.5 (este) | 4.022.468.096 | no disponible | Clasificación de intenciones en vietnamita (41 pares) | no disponible | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4B | no disponible | Generación de texto general | no disponible | Hugging Face |
| Tammy intent v3.2 | no disponible | no disponible | Clasificación de intenciones en vietnamita (versión previa) | no disponible | Repositorio del autor |

No se dispone de datos de benchmarks estándar ni de licencia para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo requiere su prompt de sistema exacto (`deploy/system_prompt.txt`) y el layout de `deploy/tammy_prompt.py`; usar el prompt de v3.2 produce la regla antigua de música y degrada la precisión.
- Es obligatorio enviar el campo `app` con la aplicación visible en pantalla; sin él, una búsqueda en YouTube con YouTube abierto se clasifica como búsqueda en TV360.
- El modelo y el prompt deben actualizarse juntos; el gateway lee `system_prompt.txt` al arrancar, por lo que hay que reiniciarlo desde la carpeta de v3.5.
- La licencia no está disponible en la información proporcionada, por lo que no puede confirmarse el uso comercial.
- Solo soporta vietnamita; no hay datos sobre otros idiomas.
- Riesgo de alucinación de etiquetas fuera del conjunto de 41 pares: no se documenta comportamiento ante entradas ambiguas o fuera de dominio.
- Los conjuntos real-traffic, dev, regression y daily-fail muestran descensos aparentes en v3.5 debido a que conservan la regla antigua de etiquetado; las cifras corregidas son las indicadas en la sección de benchmarks.
- No se documentan sesgos conocidos ni evaluación de robustez ante ruido de transcripción.

## Enlaces

- Hugging Face: https://huggingface.co/vttanhdv/tammy-intent-qwen3-4b-v3.5
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Informe de resultados (referenciado en la model card): `report/REPORT.md` y `report/tammy_v3.5_scores.xlsx` dentro del repositorio
- Kit de despliegue (referenciado en la model card): `deploy/system_prompt.txt`, `deploy/tammy_prompt.py`, `deploy/docker/run_tammy_vllm.sh`, `deploy/docker/run_tammy_gateway.sh`
