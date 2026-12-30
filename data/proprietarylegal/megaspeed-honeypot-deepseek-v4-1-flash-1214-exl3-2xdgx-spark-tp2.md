# ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2

## Resumen

MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2 es un empaquetado de pesos cuantizados en EXL3 (2,8 bits por peso) del modelo DeepSeek-V4.1-Flash-1214, preparado por ProprietaryLegal (PLI Labs) para ejecutarse en dos NVIDIA DGX Spark con paralelismo tensorial de grado 2 (TP2). No se trata de un modelo nuevo ni de una cuantizacion propia: PLI Labs reune la cuantizacion de Plus-Ten (45 ficheros de pesos sin modificar) y seis tensores Engram de Mia-AiLab, y anade un indice y checksums para que su servidor de inferencia pueda cargar el conjunto completo.

El resultado es un directorio de 203,8 GB destinado exclusivamente a un motor de servidor propietario asociado al proyecto DGX Megaspeed Honeypot. Es relevante ahora porque demuestra un patron concreto de despliegue de modelos MoE de gran tamano en hardware de escritorio NVIDIA (DGX Spark / GB10) mediante cuantizacion agresiva de precision mixta y sharding por expertos, aunque a costa de sacrificar compatibilidad con el ecosistema estandar de inferencia.

El modelo base, DeepSeek-V4.1-Flash-1214, es una arquitectura MoE multimodal (image-text-to-text) de DeepSeek publicada bajo licencia MIT. De la cuantizacion se conoce el ratio (2,8 bpw), el formato EXL3 y el numero de capas (40, mas 3 modulos MTP drafter), pero no los parametros totales ni la longitud de contexto, que no aparecen en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) multimodal con modulos Engram y drafter MTP; cuantizacion EXL3 de precision mixta por experto |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 2,8 bits por peso (ancho variable por experto, algunos en medio bit) |
| Idiomas soportados | no disponible |
| Licencia | MIT (copyright DeepSeek) |
| Formato de pesos | safetensors (52 ficheros verificables con SHA256SUMS) |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 emplea una arquitectura MoE con 40 capas principales, tres modulos drafter MTP (`model-mtp0` a `model-mtp2`, 7,2 GB) para decodificacion especulativa, una torre de vision (`model-vision.safetensors`, 1,0 GB) y capas Engram en las capas 1 y 14. La cuantizacion EXL3 de Plus-Ten asigna a cada experto un ancho de bits distinto, con algunos expertos en medio bit, lo que produce un total de 2,8 bits por peso. No se dispone de datos sobre tokens de entrenamiento, composicion del dataset, RLHF o DPO del modelo base.

No hubo entrenamiento, ajuste ni cuantizacion por parte de ProprietaryLegal: su aportacion consiste en anadir `model-engram-from-mia.safetensors` (0,6 GB, seis tensores copiados byte a byte de los ficheros 1 y 14 de Mia-AiLab) y modificar `model.safetensors.index.json` para incluir esos seis nombres. Las tablas Engram no se incluyen: el servidor necesita ademas los ficheros 47 y 48 del checkpoint original de DeepSeek (203 GB, revision `1589ebaad349c28fa53ee02584ff0b48c1728522`). El motor de inferencia es un servidor propio parcheado para dos DGX Spark con TP2, accesible solo desde el repositorio de GitHub.

## Capacidades

- Generacion de texto conversacional en pipeline `image-text-to-text` (el modelo base acepta imagenes y texto).
- Razonamiento multietapa y decodificacion especulativa mediante los tres modulos MTP drafter.
- Cuantizacion de precision mixta que preserva las capas criticas (embedding, norm final, output head, vision y drafter) en mayor precision que los expertos.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No es un checkpoint general: cada experto tiene un ancho de bits propio y algunos estan en medio bit, por lo que Transformers, llama.cpp, Ollama, LM Studio y vLLM no pueden cargarlo.

## Casos de uso

- Despliegue de un endpoint multimodal propio en dos DGX Spark (GB10): el paquete proporciona los 52 ficheros y los checksums que consume el servidor de DGX Megaspeed Honeypot, con `scripts/download.sh` para descargarlos en una revision fijada.
- Reproducibilidad de entornos de investigacion: `SHA256SUMS` y el script `weights/engram_from_mia.py` permiten auditar byte a byte la procedencia de cada tensor y comparar con las revisiones de Plus-Ten y Mia-AiLab.
- Experimentacion con cuantizacion EXL3 a 2,8 bpw sobre un MoE multimodal: util para medir la perdida de precision de precision mixta con anchos variables por experto frente al checkpoint original de DeepSeek.
- Servidores de inferencia de precision mixta con paralelismo tensorial TP2 en hardware compacto: el formato EXL3 con expertos de ancho variable esta disenado para repartir capas entre dos GB10.
- Evaluacion de la viabilidad de decodificacion especulativa con drafters MTP cuantizados (los tres ficheros `model-mtp*` se incluyen en el paquete).
- Deteccion de fallos conocidos del checkpoint 1214 (respuestas rotas ante saludos cortos como "Hi"): el servidor incluye una guarda activada por defecto que los ficheros por si solos no traen, util para disenar politicas de filtrado de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la seccion `#what-it-costs-in-accuracy` del repositorio de GitHub y a la pagina de Plus-Ten para las medidas de precision, y a `#speed` para las metricas de velocidad; ninguna de esas cifras aparece en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repo es de 203,8 GB, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU objetivo: dos NVIDIA DGX Spark (GB10) con paralelismo tensorial TP2, segun indica el nombre del paquete y la documentacion del proyecto.
- Compatibilidad con consumer GPU: no disponible; los formatos estandar (llama.cpp, Ollama, LM Studio, vLLM, Transformers) no cargan estos pesos.
- Opciones de despliegue: exclusivamente el servidor del repositorio `DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2`, que incluye los parches del motor, la configuracion y los scripts.
- Ficheros adicionales necesarios: los ficheros 47 y 48 del checkpoint DeepSeek-V4.1-Flash-1214 (revision `1589ebaad349c28fa53ee02584ff0b48c1728522`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Compatibilidad | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Transformers, vLLM, llama.cpp | Hugging Face (deepseek-ai) |
| Plus-Ten DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw | no disponible | no disponible | MIT | Motor EXL3 correspondiente | Hugging Face (revision `f3c6ccf6...`; la original `3953ff76...` ya no esta) |
| Mia-AiLab DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw | no disponible | no disponible | MIT | Motor EXL3 | Hugging Face (revision `d6b31baf...`) |
| Este paquete | no disponible | no disponible | MIT | Solo servidor DGX Megaspeed Honeypot TP2 | Hugging Face (ProprietaryLegal) |

## Limitaciones y advertencias

- Cuantizado a 2,8 bits por peso: no equivale al modelo completo. Las medidas de precision estan en la pagina de Plus-Ten y en el repositorio de GitHub.
- Los pesos originales 1214 pueden romper una respuesta ante un saludo muy corto ("Hi"); estos tambien. La guarda existe en el servidor y esta activada por defecto, pero no en los ficheros.
- Cada experto tiene su propio ancho de bits (algunos en medio bit): no se puede cargar en Transformers, llama.cpp, Ollama, LM Studio ni vLLM.
- No se puede usar como checkpoint general; requiere el servidor parcheado y las tablas Engram del checkpoint original de DeepSeek (ficheros 47 y 48, 203 GB).
- El indice `model.safetensors.index.json` ha sido modificado por ProprietaryLegal para incluir los seis tensores Engram de Mia-AiLab; contradice al indice original de Plus-Ten.
- Los parametros totales no estan verificados y no sirven para estimar VRAM o rendimiento.
- Riesgos de sesgo y alucinacion del modelo base: no disponibles en la informacion proporcionada.
- Licencia MIT, con copyright atribuido a DeepSeek; las cuantizaciones de Plus-Ten y Mia-AiLab y el servidor estan creditados en `CREDITS.md`.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Repositorio GitHub del servidor: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2
- Creditos: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/CREDITS.md
- Script de union de tensores Engram: https://github.com/ProprietaryLegal/DGX-MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/weights/engram_from_mia.py
- Cuantizacion de Plus-Ten: https://huggingface.co/Plus-Ten/DeepSeek-V4.1-Flash-1214-EXL3-2.8bpw
- Cuantizacion de Mia-AiLab: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-EXL3-v3-2.9bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia MIT: https://huggingface.co/ProprietaryLegal/MegaSpeed-Honeypot-DeepSeek-V4.1-Flash-1214-EXL3-2xDGX-Spark-TP2/blob/main/LICENSE
- PLI Labs: https://proprietarylegal.com/labs.html
- ExLlamaV3 (formato EXL3): https://github.com/turboderp-org
