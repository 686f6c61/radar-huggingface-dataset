# WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una cuantización en formato GGUF del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen (Alibaba). El modelo base declara 35.000 millones de parámetros con 3.000 millones activos por token, e incorpora una capa PLE (probablemente "Parallel Layer Extension" o similar) que añade unos 20.000 millones de parámetros adicionales, elevando el total real a 55.518.086.414 parámetros según los pesos en safetensors. Esta capa adicional puede descargarse a SSD para reducir la presión sobre la VRAM.

La cuantización la firma el usuario WhiskyAKM y emplea una combinación de NVFP4 (formato de 4 bits de NVIDIA) para la mayor parte de las capas, Q8_0 para la atención, Q5_K o Q8_0 para las capas down del FFN e IQ4_NL para la capa PLE. El resultado son ficheros de 33 GB y 37 GB que caben en configuraciones de GPU de consumo alta o en estaciones de trabajo con 24-48 GB de VRAM, manteniendo una divergencia KL baja (0,088 y 0,085 respectivamente) respecto al modelo original.

El modelo es multimodal (image-text-to-text), multilingüe, con licencia Apache 2.0 y compatible con llama.cpp, lo que permite desplegarlo tanto en CLI como en un servidor con API compatible con OpenAI. Incluye además un módulo de visión (`mmproj.gguf`) y ficheros MTP (multi-token prediction) para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa PLE adicional (qwen4_moe) |
| Parametros totales | 55.518.086.414 (35B del MoE + ~20B de la capa PLE) |
| Parametros activos | 3B (según denominación A3B) |
| Longitud de contexto | 32.768 tokens (configurado en los ejemplos de uso; no se especifica máximo nativo) |
| Tipos de cuantizacion | NVFP4 (mayoría), Q8_0 (atención y FFN down en variante XL), Q5_K (FFN down en variante base), IQ4_NL (PLE) |
| Idiomas soportados | Multilingüe (sin listado explícito en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: de los 35.000 millones de parámetros del cuerpo principal, solo 3.000 millones se activan por token, lo que reduce el coste computacional en inferencia manteniendo una capacidad de representación elevada. Sobre esa base, el modelo incorpora una capa PLE de aproximadamente 20.000 millones de parámetros adicionales, que según la model card puede descargarse a SSD, lo que sugiere un diseño pensado para separar el coste de memoria del coste de cómputo.

La cuantización NVFP4 utiliza bloques de 4 bits con escalas compartidas, un formato soportado por hardware NVIDIA de última generación (Blackwell y posteriores) y emulado en otras arquitecturas. La model card reporta valores de divergencia KL de 0,088 (variante base) y 0,085 (variante XL) frente al modelo original, lo que indica una degradación moderada pero medible. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imágenes junto con texto (pipeline image-text-to-text, módulo `mmproj.gguf`).
- Razonamiento y respuesta a instrucciones en contexto largo (hasta 32.768 tokens en los ejemplos).
- Soporte multilingüe (etiqueta `multilingual`, sin listado de idiomas).
- Compatibilidad con API OpenAI a través de `llama-server`.
- Decodificación especulativa mediante los ficheros MTP (`mtp.gguf` y `mtp-nvfp4.gguf`).
- No se especifica en la información disponible soporte explícito de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional autoalojado: con `llama-server` se expone una API compatible con OpenAI que permite integrar el modelo en aplicaciones existentes sin cambiar el cliente, con contexto de 32.768 tokens para conversaciones largas.
- Análisis de documentos con imágenes: al ser multimodal, puede procesar capturas, diagramas o páginas escaneadas junto con preguntas en texto, útil para extracción de información de informes técnicos.
- Despliegue en estación de trabajo con GPU de consumo: la variante de 33 GB cabe en una RTX 5090 (32 GB) con offload parcial de la capa PLE a SSD o en configuraciones de 48 GB (RTX 6000 Ada, A6000) con holgura.
- Procesamiento por lotes en local: la baja divergencia KL (0,085-0,088) permite usar el modelo cuantizado para tareas de clasificación, resumen o extracción sin depender de servicios en la nube.
- Traducción y atención multilingüe: la etiqueta multilingüe y el contexto largo lo hacen adecuado para traducir documentos completos manteniendo coherencia terminológica.
- Experimentación e investigación: al ser Apache 2.0 y GGUF, sirve como banco de pruebas para estudiar el impacto de cuantizaciones NVFP4 en modelos MoE con capas PLE separables.
- Inferencia con decodificación especulativa: los ficheros MTP permiten acelerar la generación en llama.cpp, útil en entornos interactivos donde la latencia importa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta divergencia KL respecto al modelo original:

| Variante | Tamano | KLD |
|---|---|---|
| `iq4_nl-nvfp4` | 33,0 GB | 0,088 |
| `iq4_nl-nvfp4-xl` | 37,0 GB | 0,085 |

## Requisitos de hardware

- VRAM estimada: 33 GB (variante base) o 37 GB (variante XL) para pesos completos; con offload de la capa PLE a SSD se reduce sustancialmente la VRAM necesaria para el cuerpo MoE.
- GPU recomendadas: RTX 5090 (32 GB) para la variante base con offload parcial; RTX 6000 Ada, A6000 (48 GB) o A100 40/80 GB para carga completa sin offload.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) con offload de PLE, o en RTX 4090 (24 GB) con offload más agresivo y menor contexto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables ni referencias a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización introduce degradación medible (KLD de 0,085-0,088); para tareas sensibles a la fidelidad exacta conviene contrastar con el modelo original.
- NVFP4 es un formato optimizado para hardware NVIDIA reciente; en GPUs sin soporte nativo la inferencia puede ser más lenta o requerir emulación.
- El offload de la capa PLE a SSD introduce latencia dependiente del almacenamiento; no es adecuado para entornos con discos lentos.
- No se detallan sesgos conocidos, riesgos de alucinación específicos ni limitaciones idiomáticas en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B en su repositorio original.
- El modelo tiene solo 1 like y 5.797 descargas en el momento de la consulta; es una cuantización de la comunidad, no oficial, por lo que el soporte y las actualizaciones dependen del autor.
- El contexto máximo nativo no se especifica; los ejemplos usan 32.768 tokens, pero podría no ser el límite real.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WhiskyAKM/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggerganov/llama.cpp
