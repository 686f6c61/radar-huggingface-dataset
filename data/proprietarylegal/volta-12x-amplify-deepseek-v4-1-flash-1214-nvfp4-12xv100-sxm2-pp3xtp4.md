# ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta-12X-AmPLIfy es un paquete de pesos derivado de DeepSeek-V4.1-Flash-1214, cuantizado en MXFP4/NVFP4 y reorganizado para ejecutarse en doce tarjetas V100-SXM2 de 32 GB con paralelismo de pipeline x tensor (PP3xTP4). Lo publica Nick Mermiges (PLI Labs, proprietarylegal.ai) como material de acompañamiento de su motor de inferencia Volta-12X-AmPLIfy, distribuido en GitHub.

El modelo base es un transformer de tipo mixture-of-experts con 40 capas, 15.360 expertos enrutados y dos tablas Engram (capas 1 y 14). El paquete no es un checkpoint general: los expertos enrutados se distribuyen en 160 ficheros binarios (`experts/L00-r0-hot.bin` a `L39-r3-hot.bin`, 1,80 GB cada uno) que solo entiende el motor propietario del autor, mientras que el resto de pesos (atención, expertos compartidos, routers, embeddings y cabeza) se agrupan en un `dense.gguf` de 7,47 GB. Transformers, llama.cpp, Ollama, LM Studio y vLLM estándar no pueden cargarlo.

Su relevancia es de nicho: permite ejecutar un modelo de la familia DeepSeek-V4.1 sobre hardware Volta (SM70) sin acceso a GPUs Hopper o Blackwell, a cambio de atarse a un engine y a una topología muy concreta. Es texto únicamente; la torre de visión no está incluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (transformer) con 40 capas, 15.360 expertos enrutados y 2 tablas Engram |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (potencia de dos cada 32 elementos), MXFP4 en Engram, Q8_0 / Q5_K / BF16 / FP32 en densos y drafter |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (solo el drafter), GGUF (densos), BIN propio (expertos y Engram) |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint `LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4` (revisión `cfb4d6fa`), a su vez cuantización del modelo oficial `deepseek-ai/DeepSeek-V4.1-Flash-1214` (revisión `8108c1f4`). Los expertos enrutados se recuantizan de FP8 a MXFP4 con un factor de potencia de dos cada 32 elementos; segun la tarjeta del autor, los valores se conservan sin redondeo. Las tablas Engram se copian en filas de 144 bytes (el pack original las guarda en MXFP4, con una pérdida señalada de coseno 0,9934 frente al FP8 de DeepSeek). El drafter (DSpark) para decodificación especulativa se incluye byte a byte, en 7,93 GB.

Los pesos densos se convierten con el cuantizador de llama.cpp (`1acee6bf`), y el andamiaje de `dense.gguf` (metadatos, nombres y tipos de tensor y cuatro tablas enteras del hash de Engram) proviene de `ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF` (`ad1e8991`), sin usar sus pesos. No se describe el conjunto de datos de entrenamiento original ni fases de RLHF/DPO en la información disponible. La innovación principal del paquete es el particionado en tres etapas de pipeline y cuatro tarjetas por etapa, con los expertos residiendo en dispositivos y lectura directa de `engram.bin` desde NVMe.

## Capacidades

- Generación de texto en inglés y otros idiomas (los idiomas concretos no están declarados en el repositorio).
- Razonamiento y modelo de mezcla de expertos con 15.360 expertos enrutados: no se especifica el número de expertos activos por token.
- Decodificación especulativa mediante el drafter DSpark incluido en el paquete.
- Solo texto: la torre de visión del modelo base no se incluye.
- No hay información sobre tool calling, function calling, uso como agente ni modo de razonamiento extendido en la documentación publicada.
- Motor de inferencia propio (Volta-12X-AmPLIfy) con soporte de PP3xTP4 y de ranking de expertos por uso (desactivado en este paquete con `even-counts.npz`).

## Casos de uso

- Servir modelos DeepSeek-V4.1 en infraestructura Volta: el caso de uso directo es ejecutar el modelo base en servidores con V100-SXM2 de 32 GB cuando no hay GPUs de arquitecturas más recientes. El engine del autor es el único que carga los packs.
- Investigación sobre cuantización MXFP4 en hardware SM70: el paquete mantiene los expertos en MXFP4 y expone los ficheros por etapa y tarjeta, lo que permite estudiar calidad y rendimiento por rango de expertos.
- Integración en pipelines de conversión a gran escala: los scripts `scripts/install.sh --convert` reconstruyen el paquete a partir del checkpoint de 429 GB, útil como referencia para convertir checkpoints FP8/NVFP4 a packs ejecutables en Volta.
- Decodificación especulativa experimental: el drafter DSpark, con safetensors propios, permite medir ganancias de throughput frente a decodificación sin drafter.
- Recuperación con Engram sobre NVMe: las dos tablas de 110,6 GB leídas desde disco rápido permiten experimentar con memoria de expertos en almacenamiento local en lugar de VRAM.
- Evaluación de robustez de prompts: se documenta un fallo reproducible en greets cortos sin system prompt (17 de 36 respuestas corruptas), útil como caso de prueba para sistemas de filtrado previo de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La tarjeta indica explícitamente que no se ha ejecutado ningún conjunto de evaluación de calidad sobre la versión 1214 con este build. Tampoco se publican latencia ni throughput en los datos disponibles.

## Requisitos de hardware

- VRAM: doce tarjetas V100-SXM2 de 32 GB (384 GB totales) repartidas en tres placas NVLink de cuatro GPUs.
- Topología: paralelismo de pipeline 3 x tensor 4 (PP3xTP4) sobre tres etapas, con los expertos repartidos en 160 ficheros de 1,80 GB (cuatro por capa y por tarjeta de etapa).
- Almacenamiento: aproximadamente 450 GB libres para motor y modelo; el servidor lee `engram.bin` (110,6 GB) durante la inferencia, por lo que se recomienda NVMe rápido y la variable `MODEL_DIR` para moverlo.
- Sistema operativo: Ubuntu 24.04.
- No cabe en GPU consumer (RTX 4090, RTX 3090) ni con cuantización alternativa de este build: el formato y la disposición son específicos del motor.
- Despliegue: solo con el engine Volta-12X-AmPLIfy (`scripts/install.sh`). No es compatible con vLLM estándar, llama.cpp, Ollama, LM Studio ni Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Hardware objetivo | Contexto | Licencia | Uso con vLLM estándar |
|---|---|---|---|---|---|
| Volta-12X-AmPLIfy (este paquete) | Packs BIN + `dense.gguf` + safetensors del drafter | 12 x V100-SXM2 32 GB (JD) | no disponible | MIT | No |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | Safetensors NVFP4 | GPUs con NVFP4 (no especificado) | no disponible | no disponible | Segun su tarjeta |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Checkpoint original | Infraestructura Hopper/Blackwell | no disponible | no disponible | Si |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | GGUF | llama.cpp / GGUF | no disponible | no disponible | Parcial |

## Limitaciones y advertencias

- Paquete no portátil: solo lo carga el engine Volta-12X-AmPLIfy. `dense.gguf` nombra los expertos enrutados pero no contiene sus pesos.
- No incluye la torre de visión; es un modelo solo de texto.
- Fallo conocido en saludos cortos sin system prompt: según la tarjeta, 17 de 36 greets breves devolvieron saltos de línea o etiquetas extra en esta build (2026-12-24), atribuido a los pesos 1214 y reportado también en sglang #58929 y vLLM #77409. Los mensajes iniciales más largos lo mitigan.
- Sin benchmarks de calidad publicados para este build.
- La cuantización MXFP4 de los expertos y de las tablas Engram puede introducir pérdida; el autor cita un coseno de 0,9934 en Engram frente al FP8 original.
- Licencia MIT declarada, pero sin declaración de idiomas ni de condiciones de uso adicionales del modelo base más allá de la proteccion limitada a ownership de los derechos de autor por Nick Mermiges.
- La dependencia de NVMe para `engram.bin` puede dominar la latencia si el almacenamiento no es suficientemente rápido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Motor y scripts: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Web del autor: https://proprietarylegal.ai
- Labs del autor: https://proprietarylegal.ai/labs.html
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de referencia: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- GGUF de referencia de layout: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Cuantizador llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue sglang #58929: https://github.com/sgl-project/sglang/pull/58929
- Issue vLLM #77409: https://github.com/vllm-project/vllm/pull/77409
