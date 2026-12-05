# Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP es una cuantizacion del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Xylolabs y optimizada especificamente para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es una exportacion de pesos cuantizados en formatos de coma flotante por bloques (block floating point, BFP) que aprovechan las unidades matriciales de los NPU de Tenstorrent, un hardware alternativo a las GPU de NVIDIA.

El modelo base es un transformer denso de 13.506.073.600 parametros orientado a generacion de texto e instrucciones, con soporte para once idiomas (incluido el castellano) y licencia Apache 2.0. La variante aqui descrita aplica bfloat4_b a las capas MLP y bfloat8_b a las capas de atencion, manteniendo el resto en bf16, lo que reduce el peso empaquetado a 10,576 GB frente a los 27,01 GB del BF16 original.

Su relevancia es de nicho pero clara: permite ejecutar un modelo de 14B en hardware Tenstorrent con una degradacion de calidad medida (KL medio de 0,01849 frente a BF16) y una huella de memoria muy inferior, algo util para despliegues en entornos con NPU en lugar de GPU. La torre de vision y su proyector se han eliminado, por lo que la exportacion es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Mistral); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpeta alternativa text-bfp8 con bfloat8_b en atencion y MLP |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con ficheros auxiliares quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de Mistral AI (Ministral-3-14B-Instruct-2512), afinado para instrucciones. El trabajo de Xylolabs no reentrena el modelo: aplica cuantizacion GPTQ con formatos block floating point propios del hardware Tensix. Concretamente, en la carpeta text-bfp4 las capas MLP usan bfloat4_b, las de atencion bfloat8_b y el resto se mantiene en bf16. La carpeta text-bfp8 usa bfloat8_b tanto en atencion como en MLP.

La validacion de calidad se realizo mediante divergencia KL frente al modelo BF16, sobre 12.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat. El KL medio resultante es de 0,01849 para BFP4 y 0,00046 para BFP8, con un limite de referencia de 1,5 veces el KL del cuantizado Q4_K_M de llama.cpp (0,01473). La exportacion elimina la torre de vision y su proyector. El repositorio incluye scripts de empaquetado y verificacion (pack_tensix.py, verify_grid.py) y requiere tt-metal v0.81.1 y la opcion --use_hf_rope para su ejecucion en tt-transformers.

## Capacidades

- Generacion de texto e instrucciones en once idiomas, incluido el castellano.
- Razonamiento y conversacion multi-turno mediante plantilla de chat.
- Generacion de codigo y matematicas (heredadas del modelo base, no verificadas en esta ficha).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no incluida; la torre de vision y el proyector se han eliminado en esta exportacion.
- Ejecucion en NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-transformers.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar un modelo de 14B en NPU Wormhole o Blackhole usando tt-metal v0.81.1 y tt-transformers, aprovechando los formatos bfloat4_b y bfloat8_b para reducir la huella de memoria a 10,576 GB.
- Inferencia de texto en produccion con licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sin restricciones de uso mas alla de las del modelo base.
- Atencion al cliente multilingue: el soporte de once idiomas, incluido el castellano, permite atender conversaciones en varios mercados con un unico modelo.
- Generacion de contenido y resumenes: uso como modelo de instrucciones para tareas de redaccion y sintesis en entornos con NPU.
- Prototipado en investigacion de hardware alternativo: comparar la calidad BFP4/BFP8 frente a BF16 y Q4_K_M usando las metricas KL publicadas como referencia.
- Evaluacion de cuantizacion: el repositorio incluye scripts de empaquetado y verificacion que permiten reproducir el proceso y medir la fidelidad de los pesos empaquetados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de calidad son las divergencias KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| text-bfp4 | 10,576 | 0,01849 |
| text-bfp8 | 15,609 | 0,00046 |
| BF16 (base) | 27,01 | 0 |
| Q4_K_M (llama.cpp) | 8,239 | 0,01473 |

## Requisitos de hardware

- VRAM/memoria: 10,576 GB para la carpeta text-bfp4 y 15,609 GB para text-bfp8 (tamanos empaquetados).
- Hardware objetivo: NPU Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- GPU consumer: no es el objetivo; el modelo esta pensado para Tensix. La ejecucion en GPU no esta documentada en la informacion disponible.
- Software: tt-metal v0.81.1, tt-transformers con --use_hf_rope, ttnn; tambien se muestra un ejemplo con transformers y device_map="auto".
- Despliegue: tt-transformers (demo simple_text_demo.py), ttnn; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta exportacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Calidad (KL) |
|---|---|---|---|---|---|
| Este modelo (BFP4) | 13,5B | no disponible | Apache 2.0 | Tenstorrent Tensix | 0,01849 |
| Ministral-3-14B-Instruct-2512-BF16 | 13,5B | no disponible | Apache 2.0 | GPU/NPU generico | 0 (referencia) |
| Q4_K_M (llama.cpp) | 13,5B | no disponible | Apache 2.0 | CPU/GPU | 0,01473 |

## Limitaciones y advertencias

- Es una cuantizacion: introduce degradacion medible (KL 0,01849 en BFP4) frente al BF16 original.
- Sin torre de vision: no admite entrada de imagenes.
- Dependencia de hardware: requiere NPU Tenstorrent Tensix; no es un modelo de proposito general para GPU.
- Software muy especifico: exige tt-metal v0.81.1 y tt-transformers con --use_hf_rope.
- Sesgos y alucinaciones: heredados del modelo base; no se documentan evaluaciones especificas en la informacion disponible.
- Licencia: Apache 2.0, con la restriccion adicional del modelo base de no infringir derechos de terceros, incluidos los de propiedad intelectual.
- Longitud de contexto y soporte de tool calling no documentados en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
