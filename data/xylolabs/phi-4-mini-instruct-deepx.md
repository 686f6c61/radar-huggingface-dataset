# Xylolabs/Phi-4-mini-instruct-DEEPX

## Resumen

Phi-4-mini-instruct-DEEPX es una conversión cuantizada del modelo microsoft/Phi-4-mini-instruct, publicada por Xylolabs, destinada a ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No se trata de un modelo nuevo: el autor mantiene la arquitectura y los pesos del modelo base de Microsoft y los transforma en 50 grafos DXNN v9 con cuantización mixta de 6 y 8 bits, pensados para permanecer residentes en la memoria DRAM de la NPU sin intercambios de bancos.

La relevancia de esta ficha radica en que demuestra la viabilidad de ejecutar un modelo de razonamiento de la familia Phi-4 en hardware de borde especializado (edge NPU), con un consumo de memoria de 3,22 GiB y una velocidad de decodificación de aproximadamente 10 tokens por segundo en una tarjeta DX-M1 M.2 conectada por PCIe 3.0 x4. El modelo base soporta una longitud de contexto de 128K tokens y está orientado a entornos con restricciones de memoria y cómputo, así como a escenarios sensibles a la latencia.

La conversión conserva la licencia MIT del modelo original y se distribuye como un repositorio de 4,7 GB con la librería dxrt. Es un proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Phi-4-mini-instruct); grafos DXNN v9 con cuantización mixta 6/8 bits |
| Parametros totales | No disponible en la información proporcionada (modelo base Phi-4-mini-instruct de Microsoft) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K tokens en el modelo base; en la conversión DXNN se ejecuta con `--ctx 512` en el ejemplo de uso |
| Tipos de cuantizacion | Mixta 6/8 bits en grafos DXNN v9; KV cache en FP32 o int8 (opción `--kv-dtype int8`) |
| Idiomas soportados | No disponibles en la información proporcionada (el modelo base declara uso multilingüe; los benchmarks de la conversión incluyen inglés y coreano) |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-instruct) |
| Formato de pesos | Grafos DXNN v9 (`graphs/`), tokenizer en `pack/tokenizer.json`; no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base, Phi-4-mini-instruct, es un transformer decoder-only ligero entrenado por Microsoft sobre datos sintéticos y sitios web públicos filtrados, con énfasis en datos de alta calidad y densidad de razonamiento. El entrenamiento incluyó ajuste supervisado (SFT) y optimización de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. Soporta una ventana de contexto de 128K tokens.

La conversión de Xylolabs no reentrena el modelo: transforma los pesos del checkpoint `cfbefacb9925` de Microsoft en 50 grafos DXNN v9 (un grafo `l00_qkv`, 32 bloques transformer fusionados y 17 fragmentos de LM-head) con cuantización mixta de 6 y 8 bits. Todos los grafos permanecen residentes en 3,22 GiB de DRAM de la NPU sin intercambios de bancos. La ejecución se realiza con `dx_open_llm` del repositorio dx-open-runtime (commit `d4af7ab3` o posterior) sobre Linux con el driver dxm1-open. La precisión se mide contra PyTorch FP32: KL en silicio real de 0,0024, similitud coseno de 0,9998 y top-1 de 8/8 en 8 prompts; KL fuera de dispositivo en WikiText-2 (512 tokens) de 0,0079 con top-1 del 95,3 % y top-5 del 100,0 %.

## Capacidades

- Generación de texto en inglés y otros idiomas (el modelo base declara uso multilingüe; los benchmarks de la conversión cubren inglés y coreano).
- Razonamiento matemático y lógico, según la model card del modelo base.
- Seguimiento de instrucciones afinado mediante SFT y DPO.
- Ejecución en NPU de borde DEEPX DX-M1 con grafos residentes en memoria, sin intercambios de bancos.
- Decodificación con KV cache en FP32 o int8 (`--kv-dtype int8`), con modos `--fast`, `--spin-us` y `--async-reap`.
- Compatibilidad con la plantilla de chat del modelo base mediante `pack/tokenizer.json`.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito para esta conversión.

## Casos de uso

- Inferencia en dispositivos de borde con NPU DEEPX DX-M1: el modelo se ejecuta íntegramente en la NPU con 3,22 GiB de DRAM residente, lo que permite desplegar generación de texto en equipos embebidos sin GPU dedicada.
- Asistentes locales con requisitos de latencia: con unos 99 ms por token en decodificación, es adecuado para aplicaciones interactivas de longitud moderada en las que la respuesta debe llegar en pocos segundos.
- Procesamiento de documentos con contexto medio: el ejemplo de uso emplea `--ctx 512`, por lo que encaja en tareas de resumen, extracción o preguntas sobre fragmentos acotados; para contextos mayores habría que verificar la configuración de memoria de la NPU.
- Evaluación de cuantización en silicio real: los benchmarks incluidos (KL, coseno, top-1, comprobación de respuestas en 33 ítems EN/KO) sirven para validar la fidelidad de la conversión frente a FP32 antes de desplegar.
- Integración en pipelines de CI/CD de hardware: el repositorio incluye instrucciones reproducibles con `hf download`, compilación de `dx_open_llm` y ejecución con parámetros concretos, útil para pruebas de regresión de modelos en NPU.
- Investigación sobre eficiencia energética y de memoria en edge AI: el footprint de 3,22 GiB y los tiempos de carga de 2,34-2,48 s permiten estudiar el compromiso entre precisión y recursos en hardware especializado.
- Despliegue en entornos con restricciones de licencia permisiva: al heredar MIT, puede integrarse en productos comerciales sin restricciones adicionales más allá de las del modelo base.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`dx_open_llm` de dx-open-runtime `d4af7ab3`), prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frío a 57-69 °C. La precisión se mide contra PyTorch FP32.

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 10,12 tok/s (98,9 ms/tok) |
| Decode (`--async-reap`, bit-exact vs KV FP32) | 10,05 tok/s (99,5 ms/tok) |
| Decode (`--kv-dtype int8`) | 10,20 tok/s (98,0 ms/tok) |
| Huella en NPU | 3,22 GiB (50 grafos, carga de 2,34-2,48 s) |
| KL / coseno / top-1 en silicio real (8 prompts) | 0,0024 / 0,9998 / 8/8 |
| Comprobación de respuestas en silicio (33 ítems, EN/KO) | 24/33 (FP32: 24/33, ninguna perdida) |
| KL fuera de dispositivo en WikiText-2 (512 tok) | 0,0079 (top-1 95,3 %, top-5 100,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible para esta conversión.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) con 3,22 GiB de DRAM residente para los 50 grafos.
- Host Linux con Ryzen 5 9600X (referencia de los benchmarks) y driver dxm1-open.
- Compilación de `dx_open_llm` desde dx-open-runtime (Rust, `cargo build --release`).
- No cabe en GPU consumer convencional: el formato DXNN v9 está ligado a la NPU DX-M1 y no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Tiempo de carga de los grafos: 2,34-2,48 s.
- Throughput estimado: 10,05-10,20 tokens/s en decodificación; latencia de 98,0-99,5 ms por token.
- No se dispone de datos de VRAM para GPU ni de opciones de despliegue alternativas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-DEEPX | No disponible (base Phi-4-mini) | 128K en base; 512 en ejemplo de uso | DXNN v9 / NPU DX-M1 | MIT | Hugging Face (Xylolabs) |
| microsoft/Phi-4-mini-instruct | No disponible en la información | 128K | Safetensors / GPU, CPU | MIT | Hugging Face (Microsoft) |
| Phi-4-mini-instruct-onnx | No disponible en la información | 128K | ONNX / CPU, GPU | MIT | Hugging Face (Microsoft) |
| Phi-4-mini-reasoning | No disponible en la información | No disponible | Safetensors / GPU, CPU | MIT | Hugging Face (Microsoft) |

La comparativa se limita a variantes de la misma familia Phi-4-mini, ya que la información disponible no incluye modelos de otros autores con datos verificables.

## Limitaciones y advertencias

- La conversión está acoplada a la NPU DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU, CPU ni a otros aceleradores sin una nueva conversión.
- La cuantización mixta 6/8 bits introduce una pérdida de precisión medible (KL de 0,0024 en silicio, 0,0079 fuera de dispositivo), aunque el autor reporta que no se pierden respuestas correctas en la comprobación de 33 ítems.
- El ejemplo de uso fija `--ctx 512`; no se documenta en la información disponible el comportamiento con contextos cercanos a los 128K del modelo base.
- El modelo base no está diseñado ni evaluado para todos los usos downstream; se recomienda evaluar precisión, seguridad y equidad antes de desplegarlo en escenarios de alto riesgo.
- Riesgo de alucinación inherente a los modelos de lenguaje; la model card del base advierte de diferencias de rendimiento entre idiomas.
- La licencia MIT permite uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd., y las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para esta conversión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Checkpoint base referenciado: https://huggingface.co/microsoft/Phi-4-mini-instruct/tree/cfbefacb99257ffa30c83adab238a50856ac3083
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Phi-4-mini: https://aka.ms/phi4-feb2025
- Informe técnico: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face: https://huggingface.co/spaces/microsoft/phi-4-mini
- Paper: https://huggingface.co/papers/2503.01743
- Variantes Phi-4: https://huggingface.co/microsoft/Phi-4-mini-reasoning, https://huggingface.co/microsoft/Phi-4-reasoning, https://huggingface.co/microsoft/Phi-4-multimodal-instruct, https://huggingface.co/microsoft/Phi-4-mini-instruct-onnx
