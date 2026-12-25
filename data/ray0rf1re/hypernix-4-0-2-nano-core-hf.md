# ray0rf1re/hyperNix.4.0.2-nano-core-hf

## Resumen

hyperNix.4.0.2-nano-core-hf es un modelo de lenguaje de tipo "small language model" desarrollado por ray0rf1re, con 3.481.172 parámetros y arquitectura propietaria HyperNix0xV3. Se trata de un modelo entrenado desde cero (from-scratch) en inglés, presentado como copia en formato Transformers del modelo original ray0rf1re/hyperNix.4.0.2-nano-core, que a su vez continúa el entrenamiento de ray0rf1re/hyperNix.4.0.1-nano.

El modelo aborda la generación de texto conversacional en un régimen de parámetros extremadamente reducido (3,48 millones), lo que lo sitúa en la categoría de modelos de investigación educativa o experimentos de arquitectura más que en la de modelos de producción. Su relevancia actual es limitada: apenas se publican resultados de benchmarks ("Benchmarks have not finished yet") y las muestras sin editar incluidas en la model card muestran texto incoherente, código roto y aritmética incorrecta.

La ventana de contexto se ha ampliado de 128 a 512 tokens en esta etapa (configuración "Tidepool"), manteniendo el mismo diseño de pesos y el mismo tokenizador. La licencia es MITNC-1.0, una licencia source-available no aprobada por la OSI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (arquitectura propietaria, transformer; detalles internos no disponibles) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 512 tokens (ventana Tidepool) |
| Tipos de cuantizacion | no disponible (entrenado y distribuido en fp32; no se documentan cuantizaciones GGUF ni otras) |
| Idiomas soportados | inglés (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0), source-available, no aprobada por la OSI |
| Formato de pesos | safetensors (libreria hypernix; copia Transformers con custom_code) |

## Arquitectura y entrenamiento

La arquitectura es HyperNix0xV3, una arquitectura propietaria del autor implementada en la libreria hypernix (version 0.73.3). No se detallan en la informacion disponible el numero de capas, dimensiones de atencion, tipo de normalizacion ni innovaciones concretas de atencion. El modelo es un transformer de 3,48 millones de parametros entrenado desde cero en fp32 sobre una NVIDIA GeForce GTX 1080 (8 GB), con PyTorch 2.14.1+cu126 y CUDA 12.6.

Esta etapa de "continued pretraining" (denominada "finishing school") consumio 149.413.888 tokens en 2.806 pasos, con 53.248 tokens por paso y una longitud de contexto de 1.664 tokens por paso durante el entrenamiento. El optimizador fue PressureCookerV7 balanced con momento en fp32 y LR pico de 0.0008 con decaimiento coseno. La perdida en held-out descendio de 5.514 a 3.700. Los datos se transmitieron en streaming desde fineweb-edu (85,2M tokens), smollm-corpus (31,0M), wikipedia (25,0M), finemath (8,0M) y un conjunto personalizado de citas de Abirate/english_quotes (176.384 tokens). El modelo padre se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se menciona RLHF, DPO ni ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles en un regimen de parametros muy reducido.
- Generacion conversacional (pipeline text-generation, tag conversational).
- Capacidad nominal de continuacion de codigo y respuesta a preguntas matematicas, aunque las muestras publicadas muestran resultados deficientes (codigo roto, aritmetica incorrecta).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking) ni etiquetas think.
- No se documenta vision, audio ni multimodalidad.
- Multilingue: no, solo ingles.

## Casos de uso

- Investigacion educativa sobre arquitecturas transformer de escala minima: el modelo permite estudiar curvas de perdida y comportamiento de entrenamiento desde cero con 3,48M de parametros en una GPU de consumo de 8 GB, util para experimentos de laboratorio o docencia.
- Prototipado de pipelines de la libreria hypernix: sirve como caso de prueba para validar la integracion de `hypernix.wrap.from_pretrained` y el flujo de carga de pesos safetensors con custom_code.
- Experimentos de ampliacion de contexto a bajo coste: la ventana de 512 tokens permite probar tecnicas de extension de contexto (Tidepool) sobre un modelo pequeno antes de escalar a arquitecturas mayores.
- Reproduccion de entrenamiento en hardware modesto: con 6,5 horas de entrenamiento en una GTX 1080, es adecuado para replicar experimentos de pretraining continuado con presupuestos minimos.
- Evaluacion comparativa de tokenizadores y datasets: el modelo emplea un tokenizador propio y datos de fineweb-edu, smollm-corpus, wikipedia y finemath, por lo que puede usarse como banco de pruebas para medir el efecto de mezclas de datos en modelos diminutos.
- Generacion de texto de relleno o continuacion muy acotada en entornos de prueba (no en produccion): su coherencia limitada lo hace apto solo para demos internas o tests de infraestructura, nunca para atencion al cliente ni generacion de codigo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Benchmarks have not finished yet". Unico dato de rendimiento disponible: perdida en held-out de 5.514 a 3.700 tras 149,4M tokens de entrenamiento continuado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48M de parametros, aproximadamente 14 MB de pesos), mas overhead de runtime; no se documentan cuantizaciones.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el propio autor entreno en una NVIDIA GeForce GTX 1080 (8 GB).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 4090, RTX 3060, GTX 1080, incluso GPUs integradas con suficiente memoria).
- Opciones de despliegue: libreria hypernix (`pip install "hypernix[wrap]==0.73.3"`), copia en formato Transformers con `trust_remote_code=True` y HyperNix. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4.0.2-nano-core-hf | 3,48M | 512 | en | MITNC-1.0 (source-available) | Hugging Face, libreria hypernix |
| ray0rf1re/hyperNix.4.0.1-nano (modelo base) | no disponible en la informacion | 128 (ventana Tidepool previa) | en | MITNC-1.0 | Hugging Face |
| Alternativas de la misma categoria (SLM < 10M) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo de investigacion diminuto: el propio autor advierte de "wrong facts, broken code and bad arithmetic".
- Las muestras sin editar publicadas muestran texto incoherente, tokens corruptos en la salida de codigo y respuestas erroneas a preguntas aritmeticas simples (12 + 30).
- Sin ajuste de seguridad (no safety tuning): no debe desplegarse en entornos de produccion ni orientados al usuario final.
- Solo ingles; no hay soporte multilingue.
- Contexto muy limitado (512 tokens), insuficiente para tareas de razonamiento de contexto largo.
- Licencia MITNC-1.0: source-available, no aprobada por la OSI. Excluye explicitamente a Anthropic, PBC y afiliados, y reserva derechos de text-and-data-mining frente a esas partes. No es una licencia open source estandar; revisar el archivo LICENSE antes de cualquier uso comercial o de redistribucion.
- Los datasets y componentes upstream conservan sus propios terminos; la licencia del modelo no los relicencia.
- Requiere `trust_remote_code=True` y la libreria hypernix para cargar la copia Transformers, lo que implica ejecutar codigo personalizado del autor.
- Riesgo elevado de alucinacion y de degradacion de la coherencia incluso en generaciones cortas.
- Sin resultados de benchmarks publicados, no es posible validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face (copia Transformers): https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core-hf
- Modelo original (libreria hypernix): https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset HuggingFaceTB/smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset HuggingFaceTB/finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Abirate/english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
