# Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4

## Resumen

Esta ficha describe la cuantización BFP4 de `ibm-granite/granite-4.2-30b`, publicada por Xylolabs bajo el identificador `Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4`. No es un modelo nuevo, sino una conversión de los pesos originales de IBM Granite 4.2 (30B) a formato block-floating-point de 4 bits (bfloat4_b) para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante la pila `tt-metal`/`ttnn`/`tt-forge`. El objetivo es hacer viable el despliegue del modelo base en hardware no-GPU con un coste de memoria notablemente inferior.

El modelo base es un transformer denso de 29.276.770.304 parámetros (unos 29,3B), con licencia Apache 2.0 y capacidades multilingües en 12 idiomas (en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh). La cuantización conserva en bf16 los módulos no cuantizados y aplica bfloat4_b a las capas de atención y MLP, lo que reduce el paquete a 17,651 GB frente a los 58,6 GB del repositorio completo.

La relevancia de esta publicación es doble: por un lado, demuestra una ruta de cuantización específica para Tensix con verificación de round-trip; por otro, ofrece una métrica objetiva de degradación (KL media de 0,09391 frente a BF16 sobre 16.216 posiciones de inglés y coreano). Es una pieza útil para quien evalúe servir modelos de 30B en NPUs de Tenstorrent en lugar de GPUs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 4.2); cuantización block-floating-point para Tensix |
| Parametros totales | 29.276.770.304 (29,3B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención y MLP; resto en bf16) |
| Idiomas soportados | en, de, es, fr, ja, pt, ar, cs, it, ko, nl, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de IBM Granite 4.2 con 29,3B parámetros. Esta publicación no entrena el modelo: parte de los pesos de `ibm-granite/granite-4.2-30b` y los transforma mediante un pipeline de cuantización block-floating-point (BFP4) implementado en el repositorio `XylolabsInc/tensix-bfp-gptq`. La cuantización afecta a las proyecciones de atención y de las capas MLP, que se almacenan como bfloat4_b, mientras que el resto de tensores permanece en bf16. El resultado empaquetado ocupa 17,651 GB.

La innovación técnica principal es el formato block-floating-point orientado al bloque de cómputo Tensix, junto con utilidades de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) que permiten comprobar que los valores empaquetados coinciden con los originales, incluyendo un round-trip opcional con `--device`. La calidad de la cuantización se mide con divergencia KL media (0,09391) frente al modelo BF16 sobre 16.216 posiciones de WikiText-2 y Wikipedia en coreano, en texto plano y con plantilla de chat, con un umbral de 1,5 veces la referencia Q4_K_M. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto en 12 idiomas, incluyendo español, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Inferencia en GPUs convencionales con `transformers` (cargando en bfloat16 con `device_map="auto"`).
- Ejecución en NPUs Tensix (Wormhole, Blackhole) mediante `ttnn` y `tt-metal`, con empaquetado de matrices en `TILE_LAYOUT` y memoria DRAM.
- Compatibilidad con la pila `tt-forge` para compilación y despliegue en hardware Tenstorrent.
- Verificación de integridad de pesos cuantizados mediante scripts incluidos.
- Capacidades específicas del modelo base (tool calling, agentes, matemáticas, código) no están documentadas en la información proporcionada para esta cuantización.

## Casos de uso

- Despliegue en NPUs Tenstorrent: cargar la carpeta `bfp4/` en un Wormhole o Blackhole para servir generación de texto con un consumo de memoria de ~17,7 GB empaquetados, aprovechando la ruta nativa `ttnn`.
- Evaluación de cuantización BFP4: usar la métrica de KL media (0,09391) y los scripts `pack_tensix.py` y `verify_grid.py` para validar que la pérdida de calidad es aceptable antes de adoptar el formato en producción.
- Servicio multilingüe de bajo coste: atender consultas en español, inglés, alemán, francés, japonés, portugués, árabe, checo, italiano, coreano, neerlandés y chino desde una única instancia cuantizada.
- Prototipado en `transformers`: cargar el modelo en bf16 con `device_map="auto"` para comparar salidas frente al modelo base y medir el impacto de la cuantización en tareas concretas.
- Integración en pipelines de compilación `tt-forge`: empaquetar matrices con `ttnn.as_tensor` y verificar el round-trip antes de desplegar el grafo completo en el acelerador.
- Investigación en hardware alternativo: emplear esta conversión como referencia para estudiar el rendimiento de modelos de 30B en NPUs frente a GPUs, dado el tamaño manejable del paquete.
- Chatbot de dominio general: usar la plantilla de chat del modelo base para asistentes conversacionales en entornos con restricciones de memoria y sin GPU dedicada.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KL media frente a BF16 | 0,09391 |
| Posiciones evaluadas | 16.216 |
| Corpus de evaluación | WikiText-2 test + Wikipedia en coreano (plano y con plantilla de chat) |
| Umbral de aceptacion | 1,5x la referencia Q4_K_M |
| Tamano empaquetado | 17,651 GB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~17,7 GB para el paquete BFP4; el repositorio completo ocupa 58,6 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con la pila `tt-metal`/`ttnn`.
- GPUs: ejecutable en GPUs convencionales vía `transformers` en bfloat16 (requiere memoria suficiente para 29,3B parámetros, aproximadamente 58 GB en bf16).
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bf16; el formato BFP4 está pensado para Tensix, no para CUDA.
- Despliegue: `transformers` (con `device_map="auto"`), `ttnn` para Tensix, scripts `pack_tensix.py` y `verify_grid.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs granite-4.2-30b-Tenstorrent-Tensix-BFP4 | 29,3B | no disponible | BFP4 (bfloat4_b) | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| ibm-granite/granite-4.2-30b | 29,3B | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones Q4_K_M del modelo base (referencia citada) | 29,3B | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU (llama.cpp) |

La comparativa se limita a las variantes del propio modelo base; no se dispone de datos de rendimiento de tareas para comparar con alternativas de otros autores.

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,09391 frente a BF16, con umbral de aceptación de 1,5 veces la referencia Q4_K_M.
- El formato BFP4 está diseñado específicamente para Tensix; no es portable a GPUs sin reconversión.
- La ejecución en GPUs requiere cargar en bfloat16, lo que anula la ventaja de memoria del paquete cuantizado.
- No se documentan en la información disponible los sesgos del modelo base, el riesgo de alucinación, la longitud de contexto ni las capacidades de tool calling o agentes.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para los cambios introducidos por Xylolabs.
- El modelo se actualizó el 2026-12-07 y fue renombrado el 2026-11-27 (antes `granite-4.2-30b-Tenstorrent-Tensix-BFP4`); verificar rutas y nombres de carpeta en despliegues existentes.
- Sin datos publicados de latencia ni throughput en Tensix, lo que dificulta planificar capacidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-4.2-30b-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
