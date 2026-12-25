# ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4

## Resumen

Volta 12X AmPLIfy es una conversion especifica de DeepSeek-V4.1-Flash-1214, un modelo de lenguaje de arquitectura MoE (mixture of experts) desarrollado originalmente por DeepSeek. Esta version, publicada por Nick Mermiges (PLI Labs) bajo el identificador ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4, reempaqueta los pesos para ejecutarse en un nodo de doce GPU NVIDIA V100-SXM2 de 32 GB organizadas en tres etapas de pipeline de cuatro tarjetas cada una, con paralelismo tensorial dentro de cada etapa (PP3xTP4).

El modelo conserva los 15.360 expertos enrutados en formato NVFP4 y reorganiza el resto de pesos (atencion, expertos compartidos, routers, embeddings y cabeza de salida) en un unico `dense.gguf` de 7,47 GB. Incluye ademas las dos tablas Engram (capas 1 y 14, 110,6 GB), un drafter DSpark para decodificacion especulativa (7,93 GB) y un conjunto de ficheros `experts/L..-r..-hot.bin` repartidos por capa y tarjeta. El repositorio ocupa 20,8 GB en Hugging Face, pero el conjunto completo de ficheros asciende a 415 GB segun la model card.

La relevancia de esta ficha es acotada: no se trata de un checkpoint general, sino de un artefacto ligado a un motor de inferencia concreto alojado en GitHub. Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden cargarlo. Es util unicamente para quien disponga exactamente de doce V100-SXM2 de 32 GB con NVLink y quiera evitar descargar el checkpoint original de 429 GB y ejecutar la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con tablas Engram y drafter DSpark para decodificacion especulativa |
| Parametros totales | no disponible (el modelo base es DeepSeek-V4.1-Flash-1214; la model card no indica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 para los 15.360 expertos enrutados; Q8_0, Q5_K, BF16 y FP32 para los pesos densos; tablas Engram en filas de 144 bytes |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | MIT |
| Formato de pesos | safetensors (drafter), GGUF (`dense.gguf`), ficheros binarios propios (`experts/*-hot.bin`, `engram.bin`) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una arquitectura MoE con 40 capas y 15.360 expertos enrutados, segun se deduce de los ficheros `experts/L00-r0-hot.bin` a `L39-r3-hot.bin` (40 capas x 4 tarjetas por etapa = 160 ficheros de 1,80 GB cada uno). Ademas de los expertos enrutados, el modelo incorpora "Engram tables" en las capas 1 y 14 (110,6 GB en total), que el motor lee durante la generacion desde disco NVMe. El resto de componentes (atencion, expertos compartidos, routers, embedding y cabeza de salida) se empaquetan en `dense.gguf` (7,47 GB).

La conversion parte del pack NVFP4 de LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 (revision `cfb4d6fa`) y aplica tres transformaciones: (1) los expertos enrutados conservan los mismos valores pero con una potencia de dos por cada 32 elementos en lugar de una escala FP8 por cada 16, sin redondeo; (2) las tablas Engram se copian a filas de 144 bytes, partiendo de MXFP4 (que segun la model card pierde precision frente al FP8 original de DeepSeek, con coseno 0,9934); (3) los pesos densos se cuantizan con el cuantizador de llama.cpp (revision `1acee6bf`) a Q8_0, Q5_K, BF16 y FP32. El layout de `dense.gguf` (metadatos, nombres y tipos de tensor, y cuatro tablas enteras del hash Engram) se toma de ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF (revision `ad1e8991`), sin reutilizar sus pesos. La configuracion `base/config.json` se copia byte a byte del checkpoint original de DeepSeek (revision `8108c1f4`).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto en modo texto unicamente; la model card indica explicitamente que la torre de vision no esta incluida.
- Razonamiento y generacion de codigo heredados del modelo base DeepSeek-V4.1-Flash-1214 (no se detallan capacidades especificas en la model card).
- Decodificacion especulativa mediante el drafter DSpark incluido en `drafter/` (7,93 GB, tres shards copiados byte a byte del pack de LibertAIDAI).
- Acceso a tablas Engram en las capas 1 y 14, leidas desde disco NVMe durante la generacion.
- Soporte de tool calling, agentes, modo thinking o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura V100 existente: organizaciones con doce V100-SXM2 de 32 GB en tres placas NVLink de cuatro tarjetas pueden ejecutar DeepSeek-V4.1-Flash-1214 sin adquirir GPU mas modernas, usando el motor del repositorio de GitHub y los ficheros ya convertidos.
- Evitar la conversion local: el repositorio evita descargar el checkpoint original de 429 GB y ejecutar los scripts `weights.sh` y `convert.sh`, que reproducen los mismos ficheros a partir del checkpoint.
- Servicio de generacion de texto en produccion interna: el motor expone un servidor HTTP (`scripts/start.sh`) con verificacion de integridad mediante `SHA256SUMS` y una prueba de humo (`scripts/smoke.sh`).
- Evaluacion comparativa del modelo base en hardware legacy: al conservar los valores NVFP4 sin redondeo en los expertos, el artefacto sirve para medir el comportamiento de DeepSeek-V4.1-Flash-1214 en V100 frente a otras plataformas.
- Reproduccion de la conversion: el directorio `convert/` del repositorio de GitHub y los checksums en `config/` permiten reconstruir y verificar cada fichero generado.
- Investigacion sobre decodificacion especulativa: el drafter DSpark incluido permite estudiar el impacto de la decodificacion especulativa sobre latencia en un MoE de 15.360 expertos.
- Base para adaptaciones a otros layouts: el layout de `dense.gguf` tomado de ISTA-DASLab puede servir de referencia para construir variantes con otros esquemas de cuantizacion o reparto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha ejecutado ningun conjunto de benchmarks de calidad de respuesta sobre la revision 1214 con esta build.

## Requisitos de hardware

- Doce GPU NVIDIA V100-SXM2 de 32 GB, obligatoriamente en tres placas NVLink de cuatro tarjetas, con Ubuntu 24.04.
- Reparto de paralelismo: pipeline de tres etapas (PP3) y paralelismo tensorial de cuatro (TP4), es decir, PP3xTP4.
- Almacenamiento: el conjunto completo de ficheros asciende a 415 GB segun la model card; `engram.bin` (110,6 GB) debe residir en un disco NVMe rapido porque el servidor lo lee durante la generacion.
- El repositorio de Hugging Face ocupa 20,8 GB, pero la model card advierte de que la subida esta en curso y faltan ficheros (`engram.bin`, `engram.json`, `experts/manifest.json`, `SHA256SUMS`, `complete`, parte de los `experts/*-hot.bin`, `drafter/*.safetensors` y `dense.gguf`).
- Opciones de despliegue: exclusivamente el motor del repositorio de GitHub (scripts `check.sh`, `toolchain.sh`, `build.sh`, `start.sh`, `smoke.sh`). Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden cargar estos ficheros.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a la seccion "Speed" de la pagina de GitHub.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta 12X AmPLIfy (esta ficha) | no disponible (MoE con 15.360 expertos enrutados) | no disponible | NVFP4 + GGUF + binarios propios | MIT | Hugging Face (subida en curso) + motor en GitHub |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | checkpoint original (429 GB) | MIT | Hugging Face |
| LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible | no disponible | NVFP4 | MIT | Hugging Face |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | no disponible | no disponible | GGUF | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un checkpoint general: los ficheros estan cortados para tres etapas de pipeline de cuatro tarjetas y un motor concreto. Transformers, llama.cpp, Ollama, LM Studio y vLLM estandar no pueden cargarlos.
- `dense.gguf` nombra los expertos enrutados pero no contiene sus pesos; sin los ficheros `experts/*-hot.bin` y `engram.bin` el modelo no funciona.
- La model card advierte de que la subida esta en curso: faltan `engram.bin`, `engram.json`, `experts/manifest.json`, `SHA256SUMS`, `complete` y varios ficheros de expertos, drafter y `dense.gguf`. No debe descargarse hasta que desaparezca el aviso.
- Un saludo corto ("Hi") sin system prompt produce respuestas rotas con frecuencia: segun la model card, 17 de 36 saludos breves devolvieron saltos de linea o etiquetas espurias (2026-12-24). Se atribuye a los pesos 1214 y se reporta tambien en sglang #58929 y vLLM #77409. Un primer mensaje mas largo evita el problema.
- No se ha ejecutado ningun benchmark de calidad de respuesta sobre esta build.
- El modelo es solo texto: la torre de vision no esta incluida.
- Las tablas Engram se copian desde MXFP4, que pierde precision frente al FP8 original de DeepSeek (coseno 0,9934 segun la model card del pack de origen).
- Licencia MIT, igual que el modelo base y todas las fuentes citadas; no se indican restricciones adicionales para uso comercial.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de contexto o idioma: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Repositorio del motor: https://github.com/ProprietaryLegal/Volta-12X-AmPLIfy-DeepSeek-V4.1-Flash-1214-NVFP4-12xV100-SXM2-PP3xTP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pack NVFP4 de origen: https://huggingface.co/LibertAIDAI/DeepSeek-V4.1-Flash-1214-NVFP4
- Layout GGUF de referencia: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Issue relacionado en sglang: https://github.com/sgl-project/sglang/pull/58929
- Issue relacionado en vLLM: https://github.com/vllm-project/vllm/pull/77409
- PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio del autor: https://proprietarylegal.ai
