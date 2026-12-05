# Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4

## Resumen

Arete-27B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo NousResearch/Arete-27B (a su vez un ajuste supervisado de Qwen/Qwen3.8-27B) realizada por Xylolabs para su ejecucion sobre aceleradores NPU Tenstorrent Tensix. El modelo emplea formatos de coma flotante por bloques (block floating point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b, que reducen el peso de los pesos de 53,79 GB en BF16 a 17,596 GB en la variante BFP4. El objetivo es permitir inferencia de un modelo de 27.356 millones de parametros en hardware Tenstorrent con una perdida de calidad medida y acotada.

La relevancia de esta ficha reside en que no se trata de una cuantizacion generica (GGUF, AWQ o GPTQ para GPU), sino de un empaquetado especifico para la pila tt-metal/ttnn de Tenstorrent, con scripts de empaquetado y verificacion incluidos. El autor reporta una divergencia KL media frente a BF16 de 0,02909 para BFP4 y 0,00071 para BFP8, lo que permite comparar la perdida de fidelidad con la de una cuantizacion Q4_K_M de llama.cpp (0,02036).

El repositorio aloja dos formatos (bfp4 y bfp8) en carpetas separadas, con licencia Apache 2.0 heredada del modelo base. Esta pensado para desarrolladores que despliegan modelos en infraestructura Tenstorrent y necesitan una version cuantizada de un modelo de 27B con contexto y capacidades propias de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B, con modulos DeltaNet segun la model card) |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b); LM head en bfloat8_b en la variante BFP4; resto en bf16 |
| Idiomas soportados | No disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix); tambien disponible BF16 y Q4_K_M en el modelo base |

## Arquitectura y entrenamiento

El modelo base es NousResearch/Arete-27B, un ajuste supervisado (SFT) de Qwen/Qwen3.8-27B. La model card menciona explicitamente modulos de atencion, DeltaNet y MLP como los bloques cuantizados, lo que sugiere una arquitectura hibrida que combina atencion con capas DeltaNet (mecanismo de estado lineal recurrente). No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La innovacion tecnica de esta release es la cuantizacion en formato block floating point nativo de Tensix. En BFP4, los pesos de atencion, DeltaNet y MLP se almacenan en bfloat4_b (bloques con exponente compartido y mantisa de 4 bits), mientras que la LM head se mantiene en bfloat8_b y el resto en bf16. En BFP8, esos mismos bloques pasan a bfloat8_b. El repositorio incluye `pack_tensix.py` para empaquetar las matrices en el layout de tiles de ttnn y `verify_grid.py` para verificar el round-trip de los valores empaquetados. La evaluacion de fidelidad se realiza sobre 16.240 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

## Capacidades

- Generacion de texto autoregresiva con transformers y con la pila ttnn/tt-metal.
- Razonamiento y conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Capacidades heredadas del modelo base Qwen3.8-27B (codigo, matematicas, multilingue), aunque no se detallan en la model card de esta cuantizacion.
- Ejecucion en hardware Tenstorrent Tensix mediante `ttnn.as_tensor` con dtypes `bfloat4_b` y `bfloat8_b`.
- Compatibilidad con el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` de tt-metal v0.81.1.
- No se documenta soporte explicito de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en NPU Tenstorrent: cargar la carpeta `bfp4/` o `bfp8/` en un dispositivo Tensix para servir generacion de texto con un modelo de 27B ocupando 17,6 GB o 31,0 GB respectivamente, en lugar de los 53,79 GB en BF16.
- Investigacion de cuantizacion en hardware alternativo: usar los scripts `pack_tensix.py` y `verify_grid.py` para reproducir el empaquetado y medir la divergencia KL frente a BF16 en dominios propios.
- Prototipado de asistentes conversacionales: emplear la plantilla de chat con `apply_chat_template` para construir dialogos multi-turno sobre la pila transformers antes de portar a Tensix.
- Evaluacion comparativa de fidelidad: contrastar la KL de BFP4 (0,02909) y BFP8 (0,00071) con la de Q4_K_M (0,02036) para decidir el formato segun el presupuesto de memoria y la tolerancia a degradacion.
- Integracion en pipelines de tt-metal: ejecutar el demo `text_demo.py` con `QWEN_PRECISION_CONFIG=baseline` para validar el modelo en un checkout de tt-metal v0.81.1 antes de llevarlo a produccion.
- Benchmarking de inferencia en NPU: medir throughput y latencia de un modelo de 27B en Tensix con distintos formatos BFP y comparar con alternativas en GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 | 17,596 | 0,02909 |
| bfp8 | 30,963 | 0,00071 |
| BF16 (base) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02036 |

La KL se calcula sobre 16.240 posiciones de ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/DRAM estimada: 17,6 GB para `bfp4/` y 31,0 GB para `bfp8/` (tamanos empaquetados reportados); el BF16 del modelo base ocupa 53,79 GB.
- Hardware objetivo: NPU Tenstorrent Tensix con pila tt-metal v0.81.1 y ttnn; el demo de referencia es `models/demos/qwen38_27b_qb2/`.
- GPU consumer: no se documenta soporte; la carga en transformers se hace con `dtype="bfloat16"` y `device_map="auto"`, lo que en la practica requiere memoria suficiente para BF16 (no confirmado en la model card).
- Opciones de despliegue: transformers (carga de pesos), ttnn/tt-metal (ejecucion en Tensix), llama.cpp solo para el formato Q4_K_M del modelo base (no incluido en este repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Arete-27B-Tenstorrent-Tensix-BFP4 (este) | 27,36B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| NousResearch/Arete-27B (base) | 27,36B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | 27B (aprox.) | No disponible | BF16 y otras | No disponible en la informacion | Hugging Face |
| Q4_K_M del modelo base (llama.cpp) | 27,36B | No disponible | GGUF Q4_K_M, 16,547 GB, KL 0,02036 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas para establecer una comparativa de calidad mas alla de la divergencia KL.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,02909 frente a BF16, superior a la de Q4_K_M (0,02036); puede degradar tareas sensibles a la precision.
- El formato esta ligado al hardware Tenstorrent Tensix y a la pila tt-metal/ttnn; no es portable a GPU sin reconversion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma especificas de esta cuantizacion.
- La evaluacion de fidelidad solo cubre ingles y coreano; el comportamiento en castellano no esta medido.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo `NOTICE` y la licencia del modelo base.
- El repositorio tiene 212 descargas y 0 likes, y la model card ha sufrido correcciones recientes (27 y 28 de noviembre de 2026); conviene verificar la version de tt-metal (v0.81.1) antes de desplegar.
- El modelo base es un SFT de Qwen3.8-27B; no se detallan en la informacion disponible las condiciones de entrenamiento ni las salvaguardas aplicadas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/NousResearch/Arete-27B
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Arete-27B-Tenstorrent-Tensix/blob/main/LICENSE
