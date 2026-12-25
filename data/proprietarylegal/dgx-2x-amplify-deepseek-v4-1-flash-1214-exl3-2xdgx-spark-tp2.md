# ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un paquete de pesos cuantizados a 2,8 bits por parametro (EXL3) del modelo DeepSeek-V4.1-Flash-1214, preparado por ProprietaryLegal (PLI Labs) para ejecutarse en dos NVIDIA DGX Spark en configuracion tensor-parallel de 2 vias. No es un modelo nuevo ni una cuantizacion propia: reempaqueta los 45 ficheros de pesos de Plus-Ten sin modificar y anade seis tensores Engram procedentes del pack de Mia-AiLab en un unico fichero `model-engram-from-mia.safetensors`.

El modelo base es un transformer MoE multimodal (pipeline `image-text-to-text`) de DeepSeek, con un drafter MTP para decodificacion especulativa, vision integrada y capas Engram. El repo ocupa 203,8 GB, pero su uso esta restringido a un motor concreto: la model card advierte explicitamente de que Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo, porque cada experto tiene una anchura distinta y algunos usan medios bits.

Su relevancia es acotada: sirve como carpeta de modelo para el servidor Mega Speed Honeypot (DGX 2X AmPLIfy) descrito en el repositorio de GitHub del autor. No hay descargas ni likes, no se publican benchmarks en la informacion disponible y la licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (DeepSeek-V4.1) con capas Engram y drafter MTP; cuantizacion EXL3 mixta |
| Parametros totales | No disponible (el recuento del repo no esta verificado y la model card no publica cifra) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 mixta a 2,8 bits por peso; anchura por experto variable, algunos en medio bit |
| Idiomas soportados | No disponible |
| Licencia | MIT (copyright DeepSeek) |
| Formato de pesos | safetensors (indice `model.safetensors.index.json` + `SHA256SUMS`) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos con capacidades de vision (pipeline `image-text-to-text`), un drafter MTP (multi-token prediction) que ocupa los ficheros `model-mtp0` a `model-mtp2` (7,2 GB) y capas Engram que aportan tensores `k_weight`, `q_weight` y `wkv.weight` en las capas 1 y 14. La vision se sirve desde `model-vision.safetensors` (1,0 GB). El repo no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

Sobre la cuantizacion: Plus-Ten aplico EXL3 (formato de ExLlamaV3, de turboderp) a 2,8 bits por peso, con anchuras heterogeneas por experto, lo que produce un layout incompatible con los cargadores estandar. PLI Labs no cuantizo ni convirtio nada: solo anadio `model-engram-from-mia.safetensors` (0,6 GB, seis tensores copiados byte a byte del pack de Mia-AiLab, revision `d6b31baf100cc5952ca854a1111f7bbf0bf7545f`) y los anadio al indice de tensores. Las capas 0 a 39 suman 193,1 GB y la cabeza de salida con embeddings y norm final 1,8 GB.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat incluida (`chat_template.jinja`).
- Entrada de imagen y texto (pipeline `image-text-to-text` declarado).
- Decodificacion especulativa mediante el drafter MTP incluido en el pack.
- Razonamiento y generacion de codigo: no documentados en la informacion disponible.
- Soporte de tool calling / function calling: no documentado.
- Agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles; el campo de idiomas del repo esta vacio.
- Capacidades especiales: capas Engram y cuantizacion mixta EXL3; nada mas documentado.

## Casos de uso

- Ejecucion de referencia en dos DGX Spark: el servidor Mega Speed Honeypot del autor carga esta carpeta directamente, usando su `scripts/download.sh` con revision fijada y verificacion de checksums SHA256 de todos los ficheros.
- Servidor de inferencia multimodal experimental: el pipeline `image-text-to-text` permite servir conversaciones con imagen y texto desde el motor con los parches proporcionados en el repositorio de GitHub.
- Pruebas de decodificacion especulativa: el drafter MTP de 7,2 GB permite medir aceleracion respecto a decodificacion autoregresiva pura en el hardware objetivo.
- Investigacion de cuantizacion por debajo de 3 bits: el layout heterogeneo por experto sirve para comparar comportamiento de EXL3 a 2,8 bpw frente al checkpoint de DeepSeek a precision completa, siempre con el motor adecuado.
- Subtareas adversariales o de cebo controlado: el servidor asociado se llama Honeypot, de modo que el caso natural es exponer un backend multimodal para medir interacciones maliciosas, con el guard de saludos activado.
- Replicacion de la configuracion de 2 vias en tensor-parallel: util como referencia reproducible de despliegue TP2 en dos GB10 con pesos fijados por revision y hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub y a la pagina de Plus-Ten para las mediciones de exactitud y velocidad, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repo pesa 203,8 GB y ademas exige los ficheros 47 y 48 del checkpoint de DeepSeek (203 GB, revision `1589ebaad349c28fa53ee02584ff0b48c1728522`) para las tablas Engram.
- GPU recomendadas: dos NVIDIA DGX Spark (GB10) en tensor-parallel de 2 vias, segun el nombre del repo y la model card.
- GPU de consumo: no disponible; la model card indica que no carga en Ollama, LM Studio ni llama.cpp, por lo que no se documenta ninguna consumer GPU compatible.
- Opciones de despliegue: solo el motor del repositorio `ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2` con sus parches y scripts; Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo. ExLlamaV3/EXL3 es el formato subyacente.
- Latencia y throughput: no disponibles en esta informacion; se remite a la seccion de velocidad del repositorio de GitHub.

## Comparativa con modelos similares

| Modelo | Formato y bits | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 | EXL3 mixta, 2,8 bpw, 203,8 GB | No disponible | MIT | Repo Hugging Face, 0 descargas, solo con motor propio |
| Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | EXL3 mixta, 2,8 bpw, 45 ficheros | No disponible | MIT | Publicado en Hugging Face as la fuente de los pesos |
| Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | EXL3, 2,9 bpw, 6 tensores Engram | No disponible | No disponible | Publicado en Hugging Face |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | Precision completa, 203 GB | No disponible | MIT | Checkpoint oficial de DeepSeek |

El pack comparado con Plus-Ten se diferencia solo en el fichero Engram y el indice; frente a Mia-AiLab usa 2,8 frente a 2,9 bpw y toma prestados los seis tensores Engram. No hay datos de rendimiento para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo no general: la carga los expertos con anchura propia y medios bits, lo que rompe Transformers, llama.cpp, Ollama, LM Studio y vLLM.
- Falta un requisito externo: las tablas Engram no estan en el repo y hay que descargar los ficheros 47 y 48 del checkpoint de DeepSeek (203 GB).
- Cuantizacion a 2,8 bits por peso: no es el modelo completo; las mediciones de exactitud solo estan enlazadas en GitHub y en la pagina de Plus-Ten.
- Defecto conocido del base 1214: las respuestas a saludos muy cortos ("Hi") pueden romperse; el servidor trae un guard activado por defecto, los ficheros no.
- Sin datos de idiomas: los idiomas de soporte no estan declarados.
- Sin benchmarks publicados: no hay MMLU, HumanEval ni GSM8K en la informacion disponible.
- Sin trazabilidad de uso: 0 descargas y 0 likes; el repo se creo el 2026-12-25 y no hay validacion de terceros.
- Riesgo de alucinacion y sesgos: no documentados para este pack.
- Licencia MIT declarada, pero el copyright procede de DeepSeek y los pesos reempaquetados son obra de terceros (Plus-Ten, Mia-AiLab); conviene verificar obligaciones de atribucion antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Cuantizacion original de Plus-Ten: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Pack Engram de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Motor y scripts (GitHub): https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Script de union Engram: https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Creditos: https://github.com/ProprietaryLegal/DGX-2X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/CREDITS.md
- PLI Labs: https://proprietarylegal.com/labs.html
- Web del autor: https://proprietarylegal.com
- ExLlamaV3 / EXL3 (turboderp): https://github.com/turboderp-org
