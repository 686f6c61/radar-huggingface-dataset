# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Gemma 4 E2B para Tenstorrent Tensix es una distribución cuantizada del modelo base google/gemma-4-E2B, publicada por Xylolabs. El repositorio no contiene un modelo nuevo, sino los pesos del Gemma 4 E2B reempaquetados en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole), mediante el stack tt-metal/ttnn y las herramientas tt-forge. El objetivo es permitir la inferencia del modelo sobre hardware de aceleración de Tenstorrent sin necesidad de reconvertir los pesos en el momento del despliegue.

El modelo base pertenece a la familia Gemma 4, publicada por Google en 2026 y documentada en el informe técnico arXiv:2607.02770. El repositorio se distribuye con licencia Apache 2.0 y un tamaño total de 14,8 GB, que incluye dos carpetas de cuantización (bfp4 y bfp8). La model card describe el modelo como "pretrained": continúa texto y no incluye plantilla de chat, por lo que no está pensado para uso conversacional directo sin un ajuste posterior.

La relevancia de esta ficha radica en que documenta una vía de despliegue alternativa a las GPU convencionales: cuantización de bajo ancho de bits adaptada a un acelerador específico, con métricas de degradación (KL frente a BF16) publicadas por el autor. No obstante, la información disponible sobre el modelo base es escasa y la mayor parte de los datos técnicos del Gemma 4 E2B original no se detallan en esta model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base google/gemma-4-E2B; pesos reempaquetados para NPU Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16) y BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado BFP para Tensix (carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: parte de los pesos de google/gemma-4-E2B y aplica una cuantizacion de coma flotante por bloques orientada a las NPU Tensix de Tenstorrent. La carpeta bfp4 usa bfloat4_b en las capas MLP y bfloat8_b en la atencion, manteniendo el resto en bf16; la carpeta bfp8 usa bfloat8_b tanto en atencion como en MLP. El empaquetado se realiza con las herramientas pack_tensix.py y verify_grid.py, que generan tensores en formato TILE_LAYOUT listos para ttnn y permiten verificar la ida y vuelta de los valores empaquetados.

La model card no detalla la arquitectura interna del Gemma 4 E2B (número de capas, dimensión de atención, tipo de atención, datos de entrenamiento, uso de RLHF/DPO ni composición del dataset). Solo se referencia el informe técnico Gemma 4 Technical Report (arXiv:2607.02770) como fuente de información del modelo base. La validación de la cuantización se hace mediante divergencia KL frente a BF16 sobre 8.176 posiciones de texto en inglés (WikiText-2 test) y coreano (Wikipedia en coreano), con un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto y continuación de texto: el modelo es de tipo pretrained y no incluye plantilla de chat.
- Capacidades multimodales potenciales: el pipeline declarado es any-to-any, aunque la model card no detalla qué modalidades cubre el modelo base.
- Idiomas: la evaluación de cuantización cubre inglés y coreano; no se especifica la lista completa de idiomas soportados.
- Despliegue en NPU Tensix: los pesos están empaquetados para ttnn con dtypes bfloat4_b y bfloat8_b.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, modo thinking, visión o audio.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar el Gemma 4 E2B sobre NPU Wormhole o Blackhole usando tt-metal/ttnn, aprovechando los pesos ya empaquetados en BFP4 o BFP8 para evitar conversiones en tiempo de ejecución.
- Investigación en cuantización de bajo ancho de bits: comparar la degradación de BFP4 y BFP8 frente a BF16 mediante la KL publicada, útil para estudiar el impacto del formato de bloque en la calidad del modelo.
- Evaluación de pipelines tt-forge: usar el repositorio como caso de prueba para validar el flujo de empaquetado (pack_tensix.py) y verificación (verify_grid.py) sobre un modelo de tamaño medio.
- Prototipado de inferencia en entornos con NPU: entornos donde no hay GPU disponible pero sí aceleradores Tensix, con la carpeta bfp8 como opción de mayor fidelidad (KL 0,00151) y bfp4 como opción de menor huella (6,778 GB empaquetados).
- Benchmarking de cuantización: reproducir las métricas de KL sobre WikiText-2 y Wikipedia en coreano para validar el impacto de la cuantización en un modelo concreto.
- Base para ajuste posterior: al ser un modelo pretrained, puede servir como punto de partida para fine-tuning en tareas específicas antes de volver a empaquetar los pesos para Tensix.

## Benchmarks y rendimiento

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (bfp4/) | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,778 | 0,03708 |
| Xylolabs BFP8 (bfp8/) | Atencion y MLP bfloat8_b; resto bf16 | 7,556 | 0,00151 |

La KL se calcula sobre 8.176 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un límite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, arquitecturas Wormhole y Blackhole, mediante tt-metal y ttnn.
- Huella de pesos: 6,778 GB empaquetados para BFP4 y 7,556 GB para BFP8; el repositorio completo ocupa 14,8 GB.
- VRAM estimada para inferencia en GPU: no disponible; el repositorio está orientado a NPU Tensix, aunque la model card muestra un ejemplo de carga con transformers y device_map="auto".
- GPU recomendadas: no disponible.
- Opciones de despliegue: ttnn (tt-metal) para Tensix; transformers para carga en GPU según el ejemplo de la model card; no se documentan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix | no disponible (base Gemma 4 E2B) | no disponible | BFP4 / BFP8 para Tensix | Apache 2.0 | Hugging Face, 149 descargas |
| google/gemma-4-E2B | no disponible | no disponible | BF16 original | Apache 2.0 (según la model card) | Hugging Face |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M (GGUF) | no disponible | no disponible |

La información disponible no permite comparar parámetros, contexto ni rendimiento de tareas con alternativas; solo se ofrece la comparación de KL frente a BF16 y la referencia Q4_K_M.

## Limitaciones y advertencias

- Es un modelo pretrained: no incluye plantilla de chat ni ajuste conversacional; su uso directo para diálogo requiere un ajuste posterior.
- La model card no detalla sesgos, riesgos de alucinación ni limitaciones idiomáticas del modelo base.
- La cuantización introduce degradación: la KL media de BFP4 (0,03708) es notablemente superior a la de BFP8 (0,00151), por lo que BFP4 puede afectar a la calidad en tareas sensibles.
- La evaluación de la cuantización se limita a inglés y coreano sobre 8.176 posiciones; no cubre otros idiomas ni tareas de razonamiento o código.
- Los pesos están empaquetados para Tensix; su uso en GPU requiere el flujo de transformers mostrado, sin garantías de rendimiento documentadas.
- No se documentan requisitos de memoria, latencia ni throughput para producción.
- La licencia Apache 2.0 se hereda del modelo base según la model card; conviene verificar las condiciones del Gemma 4 original para uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks del repositorio: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
