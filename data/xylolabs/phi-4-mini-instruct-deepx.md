# Xylolabs/Phi-4-mini-instruct-DEEPX

## Resumen

Phi-4-mini-instruct-DEEPX es una cuantizacion mixta de 6 y 8 bits del modelo microsoft/Phi-4-mini-instruct, empaquetada en grafos DXNN v9 para la NPU DEEPX DX-M1. La publica Xylolabs como proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd., bajo licencia MIT heredada del modelo base. El repositorio pesa 4,7 GB y contiene 50 grafos (una capa `l00_qkv`, 32 bloques transformer fusionados y 17 shards de LM-head) que permanecen residentes en 3,22 GiB de DRAM de la NPU sin intercambios de banco.

El modelo base es un transformer ligero de la familia Phi-4, centrado en razonamiento denso y con una ventana de contexto declarada de 128K tokens. Esta variante no anade capacidades nuevas: su proposito es ejecutar el modelo en hardware de borde con una NPU de bajo consumo mediante el runtime dx-open-runtime, manteniendo cotas de precision frente a la referencia en FP32 (KL de 0,0064 y top-1 del 95,3% en WikiText-2).

Su relevancia ahora es practica: permite desplegar un modelo de instrucciones de calidad razonable en un entorno de borde con una tarjeta DX-M1 sobre PCIe 3.0 x4, con un throughput medido de unos 10 tok/s de decodificacion, sin GPU dedicada ni servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Phi-4-mini-instruct), exportado a grafos DXNN v9 con cuantizacion mixta 6/8 bits |
| Parametros totales | No disponible en la informacion proporcionada (modelo base: Phi-4-mini-instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens en el modelo base; la demo de referencia ejecuta con `--ctx 512` |
| Tipos de cuantizacion | Mixta 6/8 bits (DXNN v9); KV en FP32 o int8 (opcion `--kv-dtype int8`) |
| Idiomas soportados | No disponible en la model card; la verificacion en silicona cubre EN y KO |
| Licencia | MIT (heredada de microsoft/Phi-4-mini-instruct) |
| Formato de pesos | Grafos DXNN v9 (no safetensors ni GGUF); tokenizer.json en `pack/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer denso de Phi-4-mini-instruct, entrenado por Microsoft sobre datos sinteticos y webs publicas filtradas, con foco en datos de alta calidad y densidad de razonamiento. El modelo base paso por ajuste fino supervisado (SFT) y optimizacion de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

La contribucion de esta variante es la cadena de compilacion y cuantizacion a DXNN v9. Los 50 grafos resultantes se cargan en 2,34-2,48 s sobre una DX-M1 M.2 (PCIe 3.0 x4), con un host Ryzen 5 9600X y dxm1-open. La ejecucion admite tres modos de KV cache: FP32, `--async-reap` bit-exacto respecto a FP32 e int8. El proyecto es independiente y no esta respaldado por DEEPX; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.

## Capacidades

- Generacion de texto e instrucciones en el modelo base Phi-4-mini-instruct, con enfasis en razonamiento matematico y logico.
- Ejecucion en NPU de borde mediante dx-open-runtime y el binario `dx_open_llm`, con carga residente de todos los grafos.
- Decodificacion con KV cache configurable (FP32 o int8) y modo `--fast --spin-us 2000`.
- Tokenizacion reproducible con `tokenizers<1` sobre `pack/tokenizer.json` y plantillas de chat `<|user|>...<|end|><|assistant|>`.
- Capacidades multilingues heredadas del modelo base; la verificacion en silicona citada cubre ingles y coreano (33 items, 24/33 correctos en ambos casos, sin perdida frente a FP32).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente local en dispositivo de borde: integracion de `dx_open_llm` en un equipo con tarjeta DX-M1 para atender consultas de texto con un footprint de 3,22 GiB de DRAM de NPU y sin GPU.
- Inferencia en entornos con restricciones de consumo y espacio: el modelo cabe en una unica tarjeta M.2 y un host x86-64 con AVX2/FMA, lo que permite desplegarlo en estaciones de trabajo o dispositivos empotrados.
- Prototipado de pipelines de generacion de texto offline: la licencia MIT y el formato abierto de runtime facilitan pruebas sin dependencia de servicios en la nube.
- Evaluacion de cuantizacion para investigacion: los datos de KL y top-1 frente a FP32 (0,0064/95,3% en WikiText-2 y 0,0056/97,3% en chat) sirven como referencia para estudios de degradacion por cuantizacion 6/8 bits.
- Automatizacion de tareas de texto de latencia acotada: con 10 tok/s de decodificacion se puede usar para generacion corta (resumenes, clasificacion con prompt, extraccion) en lugar de conversaciones largas.
- Desarrollo de aplicaciones de agentes locales via prompt encadenado: el quickstart orientado a agentes permite a un agente de codigo automatizar la descarga, instalacion y ejecucion del modelo en el host.
- Demostraciones y notebooks reproducibles: el paquete incluye tokenizer y graficos precompilados, de modo que la reproducibilidad no depende de compilar el modelo base.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 10,12 tok/s (98,9 ms/tok) |
| Decodificacion (`--async-reap`, bit-exacto vs KV FP32) | 10,05 tok/s (99,5 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 10,20 tok/s (98,0 ms/tok) |
| Footprint en NPU | 3,22 GiB (50 grafos, carga de 2,34-2,48 s) |
| Verificacion de respuestas en silicona (33 items, EN/KO) | 24/33 (FP32: 24/33, sin perdidas) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0064 / 95,3% |
| Chat KL / top-1 (225 filas) | 0,0056 / 97,3% |

Las mediciones se realizaron en una DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en placa fria a 57-69 grados C. La referencia de precision es PyTorch FP32. No se aportan resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4), con 3,22 GiB de DRAM de NPU ocupados por los 50 grafos residentes.
- Host validado: Ubuntu 26.04 x86-64 con AVX2/FMA, paquete `dxm1-open` y `curl`.
- Runtime: dx-open-runtime v0.7.4 (prebuilt), con `dx_open_llm` y descarga via `hf download`.
- GPU dedicada: no requerida ni empleada en el flujo documentado.
- Compatibilidad con GPU de consumo: no aplica a este formato; el modelo se distribuye como grafos DXNN, no como safetensors o GGUF, por lo que no es ejecutable en vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: 4,7 GB de repositorio; la carga de grafos requiere 2,34-2,48 s.
- Latencia y throughput medidos: 10,12 tok/s (98,9 ms/tok) en modo rapido con KV FP32; 10,20 tok/s con KV int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / objetivo | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-DEEPX (esta ficha) | No disponible | 128K (modelo base) | DXNN v9 / NPU DX-M1 | MIT | 3,22 GiB en NPU, ~10 tok/s |
| microsoft/Phi-4-mini-instruct | No disponible en la informacion | 128K | safetensors / GPU y CPU | MIT | Modelo base; precision FP32/FP16 de referencia |
| microsoft/Phi-4-mini-instruct-onnx | No disponible | 128K | ONNX / ejecucion en CPU/GPU via ONNX Runtime | MIT | Variante oficial de Microsoft, no orientada a NPU DX-M1 |
| microsoft/Phi-4-mini-reasoning | No disponible | No disponible | safetensors | MIT | Variante de razonamiento del mismo modelo base |

No se dispone de datos comparativos de rendimiento entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base no esta disenado ni evaluado para todos los propositos downstream; el autor recomienda evaluar precision, seguridad y equidad antes de usarlo en escenarios de alto riesgo.
- La model card advierte de diferencias de rendimiento entre idiomas; la verificacion en silicona solo cubre ingles y coreano, y no se declara la lista de idiomas soportados.
- Riesgo de alucinacion inherente al modelo base; no se documentan medidas adicionales de mitigacion en esta variante.
- La variante solo es ejecutable en hardware DEEPX DX-M1 con dx-open-runtime; no es portable a GPU, vLLM, llama.cpp ni Ollama.
- Los benchmarks se midieron con prompts de 128 tokens y 128 tokens generados; no hay datos de rendimiento en el contexto completo de 128K tokens ni de estabilidad a largo plazo.
- Licencia MIT heredada del modelo base: exige conservar aviso de copyright y licencia; ver NOTICE y NOTICE.md del repositorio.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El repositorio lleva creado desde el 19 de diciembre de 2026 y no registra descargas ni likes en la fecha de consulta, por lo que no hay evidencia de uso extendido ni soporte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-deepx/
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper del modelo base: https://huggingface.co/papers/2503.01743
- Blog de Microsoft sobre Phi-4-mini: https://aka.ms/phi4-feb2025
- Informe tecnico de Phi-4: https://aka.ms/phi-4-multimodal/techreport
- Phi Cookbook: https://github.com/microsoft/PhiCookBook
- Phi Portal: https://azure.microsoft.com/en-us/products/phi
- Demo en Azure: https://aka.ms/phi-4-mini/azure
- Demo en Hugging Face: https://huggingface.co/spaces/microsoft/phi-4-mini
- Variantes relacionadas: https://huggingface.co/microsoft/Phi-4-mini-reasoning , https://huggingface.co/microsoft/Phi-4-reasoning , https://huggingface.co/microsoft/Phi-4-multimodal-instruct , https://huggingface.co/microsoft/Phi-4-multimodal-instruct-onnx , https://huggingface.co/microsoft/Phi-4-mini-instruct-onnx
