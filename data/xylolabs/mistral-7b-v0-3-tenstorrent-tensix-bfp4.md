# Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4

## Resumen

Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 es una version cuantizada del modelo Mistral-7B-v0.3 de Mistral AI, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo conserva los 7.248 millones de parametros del original y aplica cuantizacion en formato block floating point (BFP4 y BFP8) a las capas de atencion y MLP, manteniendo el resto de pesos en bf16.

La relevancia de esta publicacion radica en que traslada un modelo de lenguaje de proposito general al ecosistema de aceleradores de Tenstorrent, un hardware alternativo a las GPU de NVIDIA que esta ganando traccion en entornos de inferencia de bajo consumo. La cuantizacion BFP4 reduce el peso empaquetado a 4,463 GB, frente a los 14,50 GB del modelo en BF16, lo que facilita el despliegue en dispositivos con memoria limitada.

El modelo es de tipo base (no instruct), por lo que no incluye plantilla de chat y su funcion es la continuacion de texto. La licencia Apache 2.0 del modelo original se mantiene, lo que permite uso comercial sin restricciones adicionales. Esta ficha se centra en la variante BFP4, aunque el repositorio incluye tambien la carpeta BFP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral 7B v0.3) |
| Parametros totales | 7.248.023.552 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Mistral-7B-v0.3 soporta 32.768 tokens, segun la documentacion de Mistral AI) |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en atencion y MLP; BFP8 (bfloat8_b) en carpeta alternativa; resto en bf16 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index) |

## Arquitectura y entrenamiento

El modelo base Mistral-7B-v0.3 es un transformer decoder-only con 7.248 millones de parametros, atencion con ventana deslizante (sliding window attention) y soporte de contexto extendido respecto a versiones anteriores. Esta variante no reentrena el modelo: aplica cuantizacion post-entrenamiento en formato block floating point, un esquema en el que bloques de valores comparten un exponente comun y cada elemento conserva una mantisa reducida. Xylolabs empaqueta los pesos para que coincidan con los formatos nativos `ttnn.bfloat4_b` y `ttnn.bfloat8_b` del stack tt-metal de Tenstorrent.

La cuantizacion se aplica a las capas de atencion y MLP, mientras que el resto de tensores permanece en bf16. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar los pesos en el dispositivo Tensix. La calidad de la cuantizacion se mide mediante divergencia KL frente a BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M de llama.cpp. Para BFP4, la KL media es 0,01882, frente a 0,01285 de Q4_K_M y 0,00040 de BFP8.

## Capacidades

- Generacion de texto y continuacion de secuencias (modelo base, sin ajuste instructivo).
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3.
- Generacion de codigo y matematicas a nivel del modelo base.
- Capacidades multilingues limitadas a las del modelo original (no se documentan idiomas especificos en esta ficha).
- No incluye plantilla de chat ni modo de razonamiento explicito.
- No se documenta soporte de tool calling ni function calling en la informacion proporcionada.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No dispone de vision ni audio.
- Ejecucion nativa en NPU Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.

## Casos de uso

- Inferencia en hardware Tenstorrent: el modelo esta empaquetado para ejecutarse en NPU Wormhole y Blackhole mediante ttnn, lo que permite desplegar un LLM de 7B en aceleradores de bajo consumo sin GPU de NVIDIA.
- Prototipado de pipelines de generacion de texto en entornos de borde: con 4,463 GB empaquetados en BFP4, cabe en dispositivos con memoria limitada y permite continuacion de texto en aplicaciones embebidas.
- Evaluacion de calidad de cuantizacion: los scripts de empaquetado y verificacion permiten comparar la fidelidad BFP4 frente a BF16 y Q4_K_M en tareas de lenguaje, util para investigacion sobre formatos de bloque.
- Generacion de documentacion tecnica y resumenes: al ser un modelo base, se puede usar para completar texto en herramientas de autocompletado o redaccion asistida sin necesidad de instrucciones.
- Fine-tuning posterior sobre tareas especificas: al mantener la licencia Apache 2.0 y los pesos en safetensors, se puede ajustar sobre dominios concretos y volver a cuantizar para Tensix.
- Servicio de continuacion de texto en ingles y coreano: la evaluacion KL cubre ambos idiomas, lo que respalda su uso en aplicaciones de generacion en esos idiomas.
- Benchmarking de aceleradores: util como carga de trabajo de referencia para medir throughput y latencia de las NPU Tensix en modelos de 7B.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | BF16 (base) | Q4_K_M (llama.cpp) |
|---|---|---|---|---|
| Tamano empaquetado (GB) | 4,463 | 7,953 | 14,50 | 4,373 |
| KL media a BF16 | 0,01882 | 0,00040 | 0 | 0,01285 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 4,463 GB para BFP4 y 7,953 GB para BFP8 en pesos empaquetados; el modelo en BF16 requiere 14,50 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- GPU consumer: no se documenta soporte nativo en GPU; la carga con transformers en bf16 requiere al menos 16 GB de VRAM, por lo que cabe en RTX 4090 (24 GB) y A100/H100 para pruebas, aunque el formato BFP no es nativo en CUDA.
- Despliegue: ttnn/tt-metal para Tensix; transformers para carga en bf16; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4 | 7,248 B | no disponible | safetensors BFP4/BFP8 | Apache 2.0 | Hugging Face |
| mistralai/Mistral-7B-v0.3 | 7,248 B | 32.768 tokens (segun Mistral AI) | safetensors BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-v0.3 Q4_K_M (llama.cpp) | 7,248 B | 32.768 tokens | GGUF | Apache 2.0 | llama.cpp |
| Mistral-7B-Instruct-v0.3 | 7,248 B | 32.768 tokens | safetensors | Apache 2.0 | Hugging Face |

La variante de Xylolabs se diferencia por su formato BFP orientado a Tensix y por su tamano empaquetado, pero no ofrece mejoras de calidad frente al modelo base; su KL media es superior a la de Q4_K_M, lo que indica mayor degradacion.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones ni mantiene conversaciones con plantilla de chat.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,01882 frente a BF16, superior a la de Q4_K_M (0,01285), lo que puede degradar la calidad en tareas sensibles.
- Riesgo de alucinacion inherente al modelo base de 7B; no se documentan mitigaciones.
- Idiomas: solo se evalua en ingles y coreano; el rendimiento en castellano no esta documentado.
- Dependencia de hardware Tenstorrent: los pesos estan empaquetados para tt-metal/ttnn y no son directamente utilizables en GPU sin conversion.
- El repositorio incluye BFP4 y BFP8 en un mismo espacio; es necesario descargar la carpeta correcta.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE con los cambios realizados.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-Tenstorrent-Tensix/blob/main/LICENSE
