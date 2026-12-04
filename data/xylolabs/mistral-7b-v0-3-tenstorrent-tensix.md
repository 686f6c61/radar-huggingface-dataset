# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix es una distribucion cuantizada del modelo base mistralai/Mistral-7B-v0.3, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). El modelo no introduce cambios en los pesos originales mas alla de la cuantizacion: se trata de una adaptacion de formato para que el transformer de Mistral pueda ejecutarse de forma eficiente sobre el stack tt-metal / ttnn / tt-forge, empleando formatos de bloque en coma flotante (block-floating-point, BFP) nativos del hardware.

La relevancia de esta ficha radica en su caracter de caso practico de portabilidad de un LLM de 7B parametros a un acelerador no-GPU. Frente a las cuantizaciones habituales para GPU (GPTQ, AWQ, GGUF), aqui se ofrece una version empaquetada en bfloat4_b y bfloat8_b, con metricas de divergencia (KL) frente al modelo en BF16 y frente a la referencia Q4_K_M de llama.cpp. El repositorio incluye scripts de empaquetado y verificacion, lo que lo convierte en material util para quienes trabajan con hardware Tenstorrent.

El modelo base, Mistral-7B-v0.3, es un transformer denso de 7.000 millones de parametros con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. Esta distribucion conserva esa licencia y el caracter de modelo preentrenado (sin plantilla de chat). El tamano del repositorio es de 28,5 GB porque contiene varias carpetas de formato (bfp4 y bfp8) en un mismo espacio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (base Mistral-7B-v0.3), cuantizado en block-floating-point para Tensix |
| Parametros totales | 7.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atencion y MLP; resto en bf16 |
| Idiomas soportados | no disponible (el modelo base es multilingue, pero la model card no detalla el conjunto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / index.json para el mapeo de formatos) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion de tipo grouped-query attention (GQA) y ventana de contexto de 32.768 tokens, entrenado originalmente por Mistral AI sobre datos web multilingues. Esta distribucion no reentrena ni aplica ajuste fino: parte de los pesos publicados por Mistral AI y los transforma mediante cuantizacion de bloque en coma flotante (block-floating-point) para adaptarlos a los nucleos Tensix.

La innovacion tecnica reside en el esquema de cuantizacion. En lugar de cuantizacion por entero (como Q4_K_M), se emplea bfloat4_b y bfloat8_b, formatos de bloque que comparten exponente entre grupos de valores, lo que encaja con las unidades de computo de los NPU Tenstorrent. La model card reporta la divergencia KL media frente a BF16: 0,01882 para BFP4 y 0,00040 para BFP8, calculada sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana). El limite de aceptacion fijado es 1,5 veces la KL de la referencia Q4_K_M (0,01285), por lo que BFP4 queda por encima de esa referencia y BFP8 muy por debajo. El repositorio incluye `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar la ida y vuelta de valores empaquetados.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo preentrenado, sin plantilla de chat).
- Razonamiento basico y respuesta a instrucciones solo si se aplica un ajuste posterior o una plantilla adecuada; el modelo entregado no incluye chat template.
- Generacion de codigo y matematicas a nivel del modelo base Mistral-7B-v0.3 (sin garantias especificas documentadas en esta distribucion).
- Soporte multilingue heredado del modelo base (no detallado en la model card).
- Ejecucion sobre NPU Tenstorrent mediante ttnn (bfloat4_b / bfloat8_b) y verificacion de empaquetado.
- Compatibilidad con el ecosistema Hugging Face Transformers para carga en bf16 (carpeta bfp4/bfp8 con pesos empaquetados y metadatos).
- No se documentan capacidades de tool calling, agentes, vision ni audio en esta distribucion.

## Casos de uso

- Despliegue de un LLM de 7B en hardware Tenstorrent: permite ejecutar Mistral-7B-v0.3 sobre NPU Wormhole o Blackhole usando los formatos nativos bfloat4_b/bfloat8_b, sin depender de GPU NVIDIA.
- Evaluacion de cuantizacion en coma flotante de bloque: util para investigadores que comparan BFP4/BFP8 frente a Q4_K_M y BF16 usando la metrica KL reportada sobre WikiText-2 e Wikipedia coreana.
- Prototipado de pipelines de generacion de texto en entornos con aceleradores Tenstorrent: carga via Transformers en bf16 para validar comportamiento antes de empaquetar en ttnn.
- Investigacion sobre portabilidad de LLM: el repositorio sirve como referencia reproducible (scripts `pack_tensix.py` y `verify_grid.py`) para portar otros modelos al stack tt-metal.
- Generacion de texto en ingles y coreano: la validacion KL cubre ambos idiomas, por lo que es adecuado para tareas de continuacion de texto en esos idiomas.
- Base para ajuste fino posterior: al ser un modelo preentrenado con licencia Apache 2.0, puede servir como punto de partida para fine-tuning orientado a tareas concretas antes de cuantizar de nuevo.
- Benchmarking de hardware: comparacion de latencia y throughput de BFP4 frente a BFP8 en el mismo dispositivo Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta metricas de divergencia de cuantizacion:

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 (BFP4) | 4,463 | 0,01882 |
| bfp8 (BFP8) | 7,953 | 0,00040 |
| BF16 (referencia) | 14,50 | 0 |
| Q4_K_M (llama.cpp, referencia) | 4,373 | 0,01285 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia coreana), en texto plano, con un limite de aceptacion de 1,5 veces la KL de Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: BFP4 ocupa 4,463 GB empaquetado y BFP8 7,953 GB; el modelo completo en BF16 requiere 14,50 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (nucleos Tensix), con el stack tt-metal / ttnn / tt-forge.
- GPU consumer: no es el objetivo de esta distribucion; la carga en Transformers con `device_map="auto"` en bf16 requeriria al menos ~15 GB de memoria, por lo que cabria en GPUs de 16 GB o mas (por ejemplo, RTX 4090 de 24 GB) solo para validacion, no para el modo Tensix.
- Opciones de despliegue: ttnn (formato nativo Tensix), Transformers con safetensors (bf16), y scripts propios de empaquetado/verificacion (`pack_tensix.py`, `verify_grid.py`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix | 7B | 32.768 | BFP4 / BFP8 | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 (base) | 7B | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 en Q4_K_M (llama.cpp) | 7B | 32.768 | Q4_K_M (4 bits entero) | Apache 2.0 | Hugging Face / llama.cpp |
| Mistral-7B-Instruct-v0.3 | 7B | 32.768 | BF16 / GGUF | Apache 2.0 | Hugging Face |

La diferencia clave frente a las alternativas es el destino de hardware: esta distribucion esta pensada para NPU Tenstorrent, mientras que las versiones Q4_K_M y GGUF se orientan a CPU/GPU. No se dispone de datos de rendimiento de tareas que permitan comparar calidad mas alla de la KL reportada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no debe usarse directamente como asistente conversacional sin un paso de ajuste o prompting adecuado.
- La cuantizacion BFP4 presenta una KL media (0,01882) superior a la referencia Q4_K_M (0,01285), lo que implica mayor degradacion de la distribucion de salida; BFP8 es notablemente mas fiel (0,00040).
- La validacion KL solo cubre ingles y coreano; el comportamiento en castellano u otros idiomas no esta documentado en esta distribucion.
- Riesgo de alucinacion inherente al modelo base Mistral-7B-v0.3; no se han publicado evaluaciones de fidelidad en esta version cuantizada.
- Dependencia de hardware Tenstorrent para el modo nativo; fuera de ese stack, la utilidad practica se reduce a la carga en bf16.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (`NOTICE`) y la atribucion al modelo base.
- El repositorio agrupa varios formatos (28,5 GB en total); es necesario descargar selectivamente la carpeta deseada para no consumir espacio innecesario.
- No se documentan sesgos especificos ni evaluaciones de seguridad para esta distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Repositorio de codigo (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
