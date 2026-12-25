# ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4

## Resumen

Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4 es un checkpoint cuantizado y reorganizado del modelo DeepSeek-V4.1-Flash-1214 (arquitectura MoE de DeepSeek), publicado por ProprietaryLegal bajo licencia MIT. No es un checkpoint de proposito general: los pesos estan troceados para dos etapas de pipeline de cuatro tarjetas cada una (PP2xTP4) y dispuestos para un motor propio, ExLlamaV3 modificado para GPU Volta (SM70, V100-SXM2 de 32 GB).

El paquete redistribuye los 15.360 expertos enrutados en EXL3 a unos 2,8 bits por peso, las tablas Engram en filas de 144 bytes, un drafter DSpark para decodificacion especulativa y los pesos densos en un GGUF Q8_0/Q5_K. El conjunto completo ocupa unos 317 GB. Es relevante porque permite ejecutar un modelo MoE de gran tamano sobre hardware V100, que no soporta BF16 nativo ni las instrucciones de las generaciones posteriores, mediante cuantizacion agresiva y un layout de memoria adaptado a ese hardware.

La model card advierte explicitamente de que el repositorio estaba en proceso de subida en el momento de su publicacion y de que el modelo es solo texto: el tower de vision no esta incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con expertos enrutados) con tablas Engram; modelo base DeepSeek-V4.1-Flash-1214 |
| Parametros totales | no disponible (la model card no declara el recuento del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 ~2,8 bpw (expertos enrutados), Q8_0 y Q5_K (pesos densos), FP8/BF16/FP32 (vectores densos sin cuantizar), tablas Engram en filas de 144 bytes |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (expertos por capa y tarjeta, drafter), GGUF (pesos densos), binario propio (engram.bin) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, un MoE de DeepSeek con 40 capas (los archivos de expertos van de L00 a L39) y 15.360 expertos enrutados. Sobre esa arquitectura, este checkpoint aplica una reordenacion completa de los pesos: cada tarjeta de una etapa de pipeline (TP4) recibe 96 expertos completos por capa, de modo que un kernel lee una tira de matriz en una sola pasada. El reparto entre tarjetas se calculo a partir de los pesos publicos, equilibrando bytes por tarjeta y dispersando los expertos que los routers eligen con mas frecuencia para filas del embedding.

La conversion parte de tres fuentes: los expertos EXL3 de Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw (mismos bits, otro orden), las tablas Engram y el drafter del pack NVFP4 de LibertAIDAI (las tablas copiadas a filas de 144 bytes; el drafter, byte a byte), y los pesos densos convertidos a Q8_0, Q5_K, BF16 y FP32 con el cuantizador de llama.cpp. El layout de dense.gguf sigue el del GGUF de ISTA-DASLab, incluidos los nombres de tensor, tipos y cuatro tablas enteras del hash Engram. La configuracion base/config.json se copia byte a byte del checkpoint de DeepSeek.

No hay datos en la informacion disponible sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO). Como innovaciones tecnicas destacables de este build: cuantizacion EXL3 a 2,8 bits por peso para V100, decodificacion especulativa con drafter DSpark, y lectura en streaming de engram.bin desde NVMe durante la inferencia.

## Capacidades

- Generacion de texto en modo solo texto (el tower de vision no esta incluido).
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (capacidades concretas no documentadas en la informacion disponible).
- Decodificacion especulativa mediante el drafter DSpark incluido en drafter/.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion de inferencia MoE de gran escala sobre hardware Volta: el paquete permite ejecutar un MoE de 40 capas y 15.360 expertos en ocho V100-SXM2 de 32 GB sin disponer de A100/H100, usando el motor y los kernels del repositorio de GitHub.
- Evaluacion de cuantizacion EXL3 a 2,8 bpw: util para medir la degradacion de calidad frente a los pesos FP8 originales de DeepSeek en tareas de generacion de texto, ya que el autor no ha publicado benchmarks de este build.
- Servicio de generacion de texto en entornos con infraestructura V100 heredada: el despliegue con scripts/start.sh expone un servidor compatible con el motor incluido, con PP2xTP4 sobre dos placas NVLink de cuatro tarjetas.
- Experimentos con decodificacion especulativa: el drafter DSpark incluido permite comparar latencia y aceptacion de tokens frente a decodificacion autoregresiva estandar en el mismo hardware.
- Banco de pruebas para layouts de expertos por tarjeta: el reparto por frecuencia de routers (experts/index.json) sirve para estudiar balanceo de carga y localidad de memoria en MoE con TP4.
- Reproducibilidad de pipelines de conversion: los scripts de conversion y los checksums (SHA256SUMS) permiten reconstruir el checkpoint desde los dos checkpoints fuente y verificar cada archivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun conjunto de benchmarks sobre este build y que su calidad frente a los pesos originales de DeepSeek no esta establecida.

## Requisitos de hardware

- Hardware minimo: ocho GPU V100-SXM2 de 32 GB en dos placas NVLink de cuatro tarjetas, con Ubuntu 24.04.
- Almacenamiento: unos 317 GB en disco NVMe rapido, porque el servidor lee engram.bin (110,6 GB) durante la respuesta.
- VRAM: el reparto PP2xTP4 asigna 160 archivos de expertos (190,6 GB en total, 0,88 a 1,38 GB cada uno) entre las tarjetas; el detalle por tarjeta no esta disponible en la informacion proporcionada.
- No cabe en GPU de consumo: el checkpoint esta disenado exclusivamente para el motor del repositorio de GitHub sobre V100.
- Opciones de despliegue: solo el motor y los scripts del repositorio Volta-8X-AmPLIfy (scripts/check.sh, toolchain.sh, build.sh, start.sh, smoke.sh). ExLlamaV3, Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden cargar estos archivos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Volta 8X AmPLIfy) | no disponible (base DeepSeek-V4.1-Flash-1214) | no disponible | EXL3 2,8 bpw + Q8_0/Q5_K | MIT | Hugging Face, solo para el motor propio en 8x V100 |
| Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | EXL3 2,8 bpw | no disponible | Hugging Face; fuente de los expertos de este build |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | NVFP4 (tablas Engram con cosine 0,9934 frente a FP8) | no disponible | Hugging Face; fuente de Engram y drafter |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | FP8 original | no disponible | Hugging Face; checkpoint oficial |

## Limitaciones y advertencias

- Los expertos son una compresion de 2,8 bits y no hay benchmarks publicados: la calidad frente a los pesos originales de DeepSeek no esta establecida.
- Un saludo corto sin system prompt suele producir respuestas rotas: segun la model card, 18 de 36 saludos breves devolvieron saltos de linea o etiquetas espurias.
- El checkpoint no es de proposito general: los archivos estan troceados para PP2xTP4 y solo los carga el motor del repositorio; dense.gguf nombra los expertos enrutados pero no contiene sus pesos.
- Modelo solo texto: el tower de vision no esta incluido.
- Las tablas Engram provienen de un pack MXFP4 que pierde precision frente al FP8 de DeepSeek (cosine 0,9934 segun su model card).
- En el momento de la publicacion, la subida estaba incompleta: faltaban los expertos, engram.bin, dense.gguf, el drafter y los scripts, segun la propia model card.
- Licencia MIT declarada, pero la model card no detalla restricciones adicionales del modelo base; conviene revisar la licencia del checkpoint oficial de DeepSeek antes de uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Repositorio del motor: https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
- Checkpoint base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack EXL3 de Avifenesh: https://huggingface.co/Avifenesh/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack NVFP4 de LibertAIDAI: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- GGUF de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
