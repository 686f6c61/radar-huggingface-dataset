# Xylolabs/gemma-4-12B-Tensix-BFP4

## Resumen

Gemma 4 12B Tensix BFP4 es una cuantización del modelo base google/gemma-4-12B, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent. El repositorio contiene los pesos en formato block floating point (BFP4 y BFP8) empaquetados para su ejecución sobre el stack tt-metal/ttnn, de modo que el modelo pueda desplegarse en hardware de inferencia dedicado en lugar de GPU convencionales.

El modelo conserva la arquitectura y capacidades del Gemma 4 12B original (13.000 millones de parámetros, pipeline any-to-any según la model card), pero sustituye los pesos de atención y MLP por representaciones bfloat4_b o bfloat8_b. Según la model card, la variante BFP4 ocupa 8,146 GB empaquetada con una divergencia media de KL de 0,07334 frente a BF16, mientras que BFP8 ocupa 13,596 GB con KL de 0,00201, medidos sobre 8.184 posiciones de texto en inglés y coreano.

Es relevante para quienes trabajan con aceleradores Tenstorrent o necesitan reducir el peso de memoria de un modelo de 12B manteniendo una fidelidad numérica controlada. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque la ejecución práctica requiere el ecosistema ttnn.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), cuantizado en block floating point para Tensix |
| Parametros totales | 12.966.363.184 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8); resto de capas en bf16 |
| Idiomas soportados | no disponible (evaluación KL en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn; carpetas bfp4/ y bfp8/) |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento del Gemma 4 12B de Google. No se trata de un entrenamiento nuevo: Xylolabs aplica un esquema de cuantización block floating point (BFP) sobre las capas de atención y MLP, dejando el resto en bf16. Los pesos se empaquetan para el formato de tile de ttnn (TILE_LAYOUT) y se almacenan en DRAM del dispositivo Tensix. La model card referencia el informe técnico Gemma 4 (arXiv:2607.02770) para los detalles del modelo original, pero no aporta información sobre el dataset de entrenamiento, número de tokens ni si hubo RLHF o DPO.

La innovación destacable es el uso de block floating point con exponente compartido por bloque, que permite representar pesos en 4 u 8 bits manteniendo un rango dinámico razonable. El repositorio incluye scripts (pack_tensix.py, verify_grid.py) para empaquetar y verificar la conversión contra el dispositivo, y la model card reporta una verificación de igualdad exacta tras el round-trip por DRAM.

## Capacidades

- Generación de texto autoregresiva (modelo preentrenado, sin plantilla de chat).
- Continuación de texto y modelado de lenguaje.
- Capacidades any-to-any declaradas en el pipeline tag, aunque la model card solo demuestra generación de texto.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Soporte multilingüe no confirmado; la evaluación KL incluye inglés y coreano.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: el modelo está empaquetado para ttnn y puede ejecutarse en NPU Tensix, lo que resulta adecuado para entornos con hardware Tenstorrent y sin GPU convencionales.
- Inferencia con presupuesto de memoria reducido: la variante BFP4 (8,146 GB) permite cargar un modelo de 12B en dispositivos con DRAM limitada, frente a los ~24 GB en bf16.
- Evaluación de fidelidad de cuantización: los scripts de verificación y las métricas KL permiten comparar BFP4 y BFP8 contra BF16 antes de adoptar una variante en producción.
- Prototipado de generación de texto: al ser un modelo preentrenado, sirve para tareas de continuación y experimentación con prompts en bruto.
- Investigación en formatos block floating point: el repositorio y el código tensix-bfp-gptq son un caso de referencia para estudiar el impacto de BFP en modelos de 12B.
- Benchmarking de hardware Tenstorrent: útil para medir latencia y throughput de un transformer de 12B sobre Tensix con distintos formatos.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 8,146 | 0,07334 |
| BFP8 | 13,596 | 0,00201 |

Las métricas KL se calculan sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 8,146 GB para BFP4 y 13,596 GB para BFP8 (pesos empaquetados), más memoria para activaciones y KV cache.
- Hardware objetivo: NPU Tensix de Tenstorrent con soporte tt-metal/ttnn.
- GPU consumer: no es el objetivo del repositorio; la ejecución está pensada para Tensix, aunque los pesos podrían cargarse en GPU vía transformers con el mapeo adecuado.
- Opciones de despliegue: ttnn (tt-metal), tt-forge; la model card muestra carga vía transformers con dtype bfloat16 y device_map auto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 12B Tensix BFP4 (este) | 12,97B | no disponible | Apache 2.0 | Hugging Face, formato Tensix |
| google/gemma-4-12B (base) | 12,97B | no disponible | Apache 2.0 | Hugging Face |
| Variante BFP8 del mismo repo | 12,97B | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuado para diálogo directo sin ajuste adicional.
- La cuantización BFP4 introduce una divergencia KL de 0,07334 frente a BF16, mayor que la de BFP8 (0,00201); puede degradar tareas sensibles a la precisión numérica.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero la ejecución práctica depende del stack ttnn y del hardware Tensix.
- El repositorio ha cambiado de nombre y estructura (BFP4 y BFP8 unificados el 2026-11-27); conviene revisar las rutas de descarga actualizadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
