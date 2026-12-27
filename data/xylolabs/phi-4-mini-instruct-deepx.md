# Xylolabs/Phi-4-mini-instruct-DEEPX

## Resumen

Phi-4-mini-instruct-DEEPX es una versión cuantizada y empaquetada del modelo Microsoft Phi-4-mini-instruct para la NPU DEEPX DX-M1, publicada por Xylolabs. No es un modelo nuevo: reproduce los pesos del instructivo de 3.800 millones de parámetros de Microsoft y los convierte en 50 grafos DXNN v9 (una capa QKV, 32 bloques transformer fusionados y 17 fragmentos de LM-head) ejecutables con el runtime abierto dx-open-runtime.

La propuesta es despliegue en el borde: los 50 grafos residen de forma permanente en 3,22 GiB de DRAM de la NPU sin intercambio de bancos, lo que permite generar a unos 10 tokens/s en un formato M.2 con interfaz PCIe 3.0 x4. La cuantización es mixta de 6 y 8 bits.

Es relevante porque demuestra una ruta reproducible para llevar un modelo instructivo con contexto de 128K a aceleradores de borde no-GPU, con métricas de fidelidad frente a PyTorch FP32 (KL de 0,0064 en WikiText-2 y top-1 del 95,3 %) en lugar de afirmaciones genéricas de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder solo, con atención por multiplos de capas y bloques fusionados en grafo DXNN v9 |
| Parametros totales | 3.800 millones (heredados de microsoft/Phi-4-mini-instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; el ejemplo de ejecución usa --ctx 512 |
| Tipos de cuantizacion | Mixta 6/8 bits (representación BFP/GPTQ según el repositorio de herramientas tensix-bfp-gptq) |
| Idiomas soportados | No disponible (la model card solo cita comprobaciones en inglés y coreano) |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN v9 para dx-open-runtime (no safetensors ni GGUF); tokenizador en model/pack/tokenizer.json |
| Acelerador objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) |
| Huella en NPU | 3,22 GiB para los 50 grafos, con carga de 2,34-2,48 s |
| Tamano del repositorio | 4,7 GB |
| Libreria | dxrt (dx-open-runtime) |

## Arquitectura y entrenamiento

El modelo subyacente, Phi-4-mini-instruct (revisión `cfbefacb9925`), es un transformer decoder de 3.800 millones de parámetros entrenado por Microsoft sobre datos sintéticos y webs públicas filtradas, con énfasis en datos densos en razonamiento. Tras el preentrenamiento recibió ajuste supervisado y optimización directa de preferencias (DPO) para mejorar el seguimiento de instrucciones y la seguridad. La ficha del modelo base no detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

El trabajo de Xylolabs es de conversión y despliegue, no de entrenamiento: los pesos se cuantizan a precisión mixta de 6 y 8 bits y se compilan en 50 grafos DXNN v9 que cubren la proyección QKV, los 32 bloques transformer fusionados y 17 fragmentos de la cabeza de salida. El runtime dx-open-runtime permite decodificación con KV en FP32, KV en int8 y un modo `--async-reap` que mantiene equivalencia bit a bit frente a KV en FP32. La atención usa un patrón de ventana deslizante con un tramo de atención completa por cada cierto número de capas, según el informe técnico del modelo base.

## Capacidades

- Generación de texto en inglés y otros idiomas (la model card del empaquetado solo verifica inglés y coreano).
- Razonamiento matemático y lógico, con modo de pensamiento opcional mediante etiquetas think en el modelo base.
- Generación y análisis de código.
- Seguimiento de instrucciones multi-turno y plantillas de chat (hay que aplicar la plantilla del modelo antes de codificar).
- Contexto de hasta 128K tokens en el modelo original, útil para documentos largos.
- Ejecución totalmente en NPU DX-M1 con el runtime dx-open-runtime, sin intercambio de bancos de memoria.
- No dispone de visión, audio ni tool calling nativo documentado en esta conversión.

## Casos de uso

- Asistentes en dispositivos de borde: el modelo cabe en 3,22 GiB de DRAM de una NPU DX-M1, lo que permite desplegar un instructivo en cajas, cámaras o equipos industriales sin GPU dedicada.
- Procesamiento de documentos en local: con hasta 128K tokens de contexto en el modelo base se pueden resumir informes o extraer datos de contratos sin enviar el texto a la nube.
- Atención al cliente en intranet: conversaciones multi-turno con plantilla de chat y latencia predecible (unos 99 ms por token), adecuadas para equipos de bajo consumo.
- Generación de código asistida en entornos aislados: el modelo base rinde en tareas de programación y puede ejecutarse sin conexión en estaciones con NPU.
- Educación y tutoría: razonamiento matemático y paso a paso para aplicaciones locales de estudio.
- Automatización de pruebas de regresión de cuantización: las métricas KL y top-1 publicadas frente a FP32 permiten usar este empaquetado como referencia para validar otras conversiones de modelos Phi-4-mini.
- Filtrado y clasificación de texto en borde: colas de correo, registros o alertas que necesitan un modelo generativo pequeño con baja latencia.

## Benchmarks y rendimiento

Medidas en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con CPU Ryzen 5 9600X y `dx_open_llm` de dx-open-runtime, con prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frío a 57-69 °C. La exactitud se mide contra PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 10,12 tok/s (98,9 ms/tok) |
| Decodificacion (`--async-reap`, bit a bit con KV FP32) | 10,05 tok/s (99,5 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 10,20 tok/s (98,0 ms/tok) |
| Huella en NPU | 3,22 GiB (50 grafos, carga de 2,34-2,48 s) |
| Comprobacion de respuestas en silicio (33 items, EN/KO) | 24/33 (FP32: 24/33, ninguna perdida) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0064 / 95,3 % |
| Chat KL / top-1 (225 filas) | 0,0056 / 97,3 % |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 en formato M.2 con enlace PCIe 3.0 x4; los 50 grafos ocupan 3,22 GiB de DRAM de la NPU.
- CPU anfitriona: x86-64 con AVX2/FMA; el ejemplo usa Ryzen 5 9600X y Ubuntu 26.04.
- Almacenamiento: aproximadamente 4,7 GB para el repositorio descargado con `hf download`.
- Software: dxm1-open, dx-open-runtime v0.7.2 o superior, Python con tokenizers <1 y `uv`/`hf` para la descarga.
- No utiliza GPU: no se especifican requisitos de VRAM CUDA ni compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia: unos 98-99,5 ms por token en decodificación; 10,05-10,20 tok/s.
- Carga inicial: 2,34-2,48 s para los 50 grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-DEEPX (Xylolabs) | 3.800 M | 128K (modelo base) | Grafos DXNN v9, 6/8 bits | MIT | Solo NPU DX-M1, 3,22 GiB, ~10 tok/s |
| microsoft/Phi-4-mini-instruct | 3.800 M | 128K | Safetensors en BF16/FP16 | MIT | Referencia en GPU o CPU; el empaquetado se valida contra su FP32 |
| microsoft/Phi-4-mini-instruct-onnx | 3.800 M | 128K | ONNX cuantizado | MIT | Pensado para DirectML y entornos Windows |
| Phi-4-mini-reasoning | 3.800 M | No disponible | Safetensors | MIT | Variante orientada a razonamiento, sin empaquetado para DX-M1 |

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y del runtime dx-open-runtime (librería `dxrt`): los grafos no son portables a GPU ni a CPU convencional.
- La cuantización mixta 6/8 bits introduce desviaciones medibles frente a FP32 (KL de 0,0064 en WikiText-2), y la comprobación en silicio pierde 9 de 33 respuestas frente a la referencia (24/33 en ambos casos, pero no todas coinciden).
- El ejemplo de ejecución fija `--ctx 512`; no se documenta el rendimiento real con contextos largos cercanos a 128K.
- Idioma: la validación solo cubre inglés y coreano; no hay datos sobre el resto de idiomas.
- Riesgo de alucinación habitual en modelos pequenos de 3.800 M, mayor en tareas de conocimiento factual.
- Licencia MIT heredada del modelo base; se recomienda revisar NOTICE y NOTICE.md del repositorio antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd., cuyas marcas se mencionan solo con fines identificativos.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, por lo que la base de usuarios y el soporte son muy reducidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico y paper: https://huggingface.co/papers/2503.01743
- Blog de Microsoft sobre Phi-4-mini: https://aka.ms/phi4-feb2025
- Informe tecnico Phi-4-multimodal: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo: https://huggingface.co/spaces/microsoft/phi-4-mini
- Variante ONNX del modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct-onnx
