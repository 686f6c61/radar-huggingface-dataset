# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una exportación cuantizada del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, preparada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No es un modelo entrenado desde cero, sino una conversión de pesos que aplica cuantización de bloque en punto flotante (block floating point, BFP) a las capas MLP y de atención, dejando el resto en bf16, con el objetivo de reducir el peso en memoria y acelerar la inferencia en hardware TT-NN.

El modelo base es un transformer denso de aproximadamente 13.500 millones de parámetros, con licencia Apache 2.0 y capacidades multilingües declaradas para once idiomas, incluido el castellano. La exportación elimina la torre de visión y su proyector, por lo que el resultado es un modelo puramente de generación de texto. Se distribuye en dos variantes de cuantización: BFP4 (MLP en bfloat4_b, atención en bfloat8_b) y BFP8 (atención y MLP en bfloat8_b).

La relevancia de esta ficha radica en que es una de las pocas conversiones públicas orientadas específicamente al ecosistema Tenstorrent, con métricas de divergencia respecto al modelo BF16 (KL media) y cifras de rendimiento medidas sobre un chip Blackhole. Para equipos que despliegan inferencia en NPU Tensix, esta exportación evita tener que realizar la cuantización internamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Mistral Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para TT-NN; incluye index y ficheros quant4.json) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Mistral, del que esta exportación hereda la arquitectura completa salvo la torre de visión y su proyector, que se eliminan explícitamente. La conversión no reentrena pesos: aplica cuantización de bloque en punto flotante sobre las matrices de las capas MLP y de atención, manteniendo el resto de tensores en bf16. El repositorio incluye scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) para adaptar los pesos al formato de tile de TT-NN.

La validación de la cuantización se realizó midiendo la divergencia KL respecto al modelo BF16 sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como aplicando la plantilla de chat. La variante BFP8 presenta una KL media de 0,00046, mientras que BFP4 sube a 0,01849, con un límite de referencia fijado en 1,5 veces la KL de una cuantización Q4_K_M. Además, se comprobó que 32 tokens generados con decodificación greedy en dispositivo coinciden con transformers sobre los mismos pesos, y que las capas 0, 20 y 39 mantienen una PCC de al menos 0,99996.

No se dispone de información sobre el dataset de entrenamiento original del modelo base, el número de tokens, ni si se aplicaron fases de RLHF o DPO. Tampoco se detalla ninguna innovación de decodificación especulativa en esta exportación; la model card indica decodificación trazada sin MTP.

## Capacidades

- Generación de texto en once idiomas, incluido castellano, con soporte de plantilla de chat.
- Razonamiento y respuesta a instrucciones heredados del modelo Instruct base.
- Generación de código y matemáticas (capacidad del modelo base, no verificada de forma independiente en esta exportación).
- Ejecución en aceleradores Tenstorrent Tensix mediante TT-NN y tt-transformers.
- Compatibilidad con transformers para inferencia en GPU/CPU sobre los pesos cuantizados.
- No incluye visión: la torre de visión y el proyector fueron eliminados.
- No se documenta soporte explícito de tool calling ni de modo thinking en la información disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está empaquetado para TT-NN y se ejecuta sobre Wormhole o Blackhole, lo que permite servir generación de texto en NPU sin conversión adicional.
- Inferencia de bajo consumo en borde: la variante BFP8 consume 76,1 W en decodificación sobre un chip Blackhole, adecuada para entornos con restricciones energéticas.
- Asistentes conversacionales multilingües: cubre castellano, inglés, francés, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe con una sola implementación.
- Procesamiento por lotes de texto: con 2.937 tok/s de prefill en pp512 sobre Blackhole, es viable para tareas de resumen o clasificación sobre lotes moderados.
- Evaluación comparativa de cuantización: las métricas KL publicadas permiten usar el modelo como referencia para estudiar el impacto de BFP4 frente a BFP8 en calidad.
- Prototipado en investigación de hardware: los scripts de empaquetado y verificación facilitan experimentar con formatos de tile y precisión en TT-NN.
- Generación de código en pipelines internos: el modelo base es Instruct y puede integrarse en flujos de autocompletado, aunque no se documenta tool calling en esta exportación.

## Benchmarks y rendimiento

Rendimiento medido sobre un chip Blackhole de una placa p300c, batch 1, decodificación trazada sin MTP, relojes de fábrica, media de 3 ejecuciones con tensix-runner sobre TT-NN 0.83.0:

| Metrica | text-bfp8 |
|---|---|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token, prompt de 512 tokens (ms) | 174,3 |
| Decode tg128 (tok/s) | 20,4 |
| Decode a profundidad 4096 (tok/s) | 19,6 |
| Potencia en decodificacion (W) | 76,1 |

Calidad de cuantización respecto a BF16:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atencion y MLP bfloat8_b, resto bf16 | 15,609 | 0,00046 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso empaquetado es de 10,576 GB (BFP4) y 15,609 GB (BFP8), por lo que se requiere al menos esa cantidad de memoria más overhead de activaciones.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las cifras publicadas corresponden a un chip Blackhole de una placa p300c (TT-QuietBox 2).
- GPU convencionales: no se documentan requisitos ni rendimiento en A100, H100 o RTX 4090; la carga vía transformers con `dtype="bfloat16"` es posible pero sin métricas publicadas.
- Despliegue: TT-NN 0.83.0 con tt-transformers (requiere tt-metal v0.81.1 y `--use_hf_rope`), además de tensix-runner para las mediciones; también es cargable con transformers.
- Latencia y throughput: primer token en 174,3 ms con prompt de 512 tokens; decodificación de 20,4 tok/s a batch 1 en Blackhole.
- Consumo: 76,1 W en decodificación sobre el chip Blackhole medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B Tensix BFP4 (este) | 13,5 B | no disponible | Apache 2.0 | Hugging Face | Cuantizado para Tenstorrent, sin visión |
| Xylolabs Ministral-3-14B Tensix BFP8 | 13,5 B | no disponible | Apache 2.0 | Hugging Face | Mayor fidelidad (KL 0,00046) a costa de tamaño |
| mistralai Ministral-3-14B-Instruct-2512-BF16 | 13,5 B | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar, incluye visión |

No se dispone de datos de benchmarks de tareas para establecer una comparación de rendimiento con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Es una exportación cuantizada: la variante BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, lo que puede degradar respuestas en tareas sensibles a precisión.
- No incluye torre de visión ni proyector; no sirve para tareas multimodales.
- No se documenta longitud de contexto en la información disponible; conviene verificar la del modelo base antes de usarlo en conversaciones largas.
- Los benchmarks de rendimiento se limitan a un chip Blackhole con batch 1; no hay datos para otros hardware ni para lotes mayores.
- No se documenta soporte de tool calling ni de agentes multi-paso en esta exportación.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base no documentados en la model card.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que las dependencias de Tenstorrent (tt-metal, TT-NN) tengan condiciones compatibles.
- El repositorio tiene 157 descargas y 0 likes, con validación limitada por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks completos: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
