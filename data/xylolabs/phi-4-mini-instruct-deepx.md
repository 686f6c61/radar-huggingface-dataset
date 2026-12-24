# Xylolabs/Phi-4-mini-instruct-DEEPX

## Resumen

Phi-4-mini-instruct-DEEPX es una compilacion cuantizada y empaquetada de `microsoft/Phi-4-mini-instruct` (commit `cfbefacb9925`) generada por Xylolabs para ejecutarse en NPU DEEPX DX-M1. No es un modelo nuevo: es una conversion a grafos DXNN v9 de precision mixta 6/8 bits, pensados para el runtime abierto `dx-open-runtime` de Xylolabs. Su interes esta en que permite llevar un LLM de la familia Phi-4 a un acelerador de borde (M.2 PCIe 3.0 x4) con 3,22 GiB de huella en DRAM de NPU y sin intercambio de bancos de memoria.

El modelo base, Phi-4-mini-instruct, es un transformer denso de aproximadamente 3,8 mil millones de parametros (dato del base model, no confirmado en la ficha de la conversion) entrenado con datos sinteticos y web filtrada, con foco en razonamiento, matematicas y una ventana de contexto de 128K en su version original. Esta conversion mantiene la licencia MIT y esta orientada a escenarios de baja latencia y recursos restringidos.

Es relevante porque documenta un caso real de despliegue de LLM en NPU de borde: 10,12 tokens/s de decodificacion con KV en FP32, KL de 0,0064 frente a FP32 en WikiText-2 y top-1 del 95,3%, lo que muestra que la cuantizacion 6/8 bits no degrada de forma apreciable la salida. La ficha incluye metricas de rendimiento y tiempos de carga, algo poco frecuente en releases de cuantizacion para hardware especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Phi-4-mini); compilado a grafos DXNN v9 de precision mixta 6/8 bits |
| Parametros totales | No disponible en la ficha de la conversion (el base model `microsoft/Phi-4-mini-instruct` declara ~3,8B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 128K en el modelo base; en la conversion, `--ctx 512` en el ejemplo de uso y 256 tokens en el benchmark (no se especifica el maximo en NPU) |
| Tipos de cuantizacion | Mixta 6/8 bits en pesos (grafos DXNN v9); KV en FP32 o int8 (`--kv-dtype int8`) |
| Idiomas soportados | No disponibles en la ficha de la conversion; el base model se declara multilingue y el benchmark usa EN/KO |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN v9 (formato DXRT/`dxrt`); tokenizer en `pack/tokenizer.json`; repo de 4,7 GB |

## Arquitectura y entrenamiento

El modelo es una compilacion de inferencia de `microsoft/Phi-4-mini-instruct`, que es un transformer decoder-only denso perteneciente a la familia Phi-4. La conversion de Xylolabs reemplaza los pesos safetensors originales por 50 grafos DXNN v9: un grafo `l00_qkv`, 32 bloques transformer fusionados y 17 shards de LM-head, todos residentes en 3,22 GiB de DRAM de la NPU DX-M1 sin swaps. La cuantizacion es mixta de 6 y 8 bits, producida con el toolchain `tensix-bfp-gptq` de Xylolabs y ejecutada con `dx-open-runtime` v0.5.0 sobre el driver `dxm1-open` y firmware 2.8.1.

Del entrenamiento solo se conoce lo que declara el modelo base: datos sinteticos combinados con web publica filtrada, un post-entrenamiento con supervised fine-tuning y direct preference optimization para alineamiento de instrucciones y seguridad. El informe tecnico del base model referencia los trabajos `arxiv:2503.01743` y el report de Phi-4 multimodal. La ficha de la conversion no aporta detalles adicionales sobre el dataset, las proteinas de entrenamiento ni la tecnica de cuantizacion mas alla de la mencion a `tensix-bfp-gptq`.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy; el benchmark usa 128 tokens generados.
- Razonamiento, matematicas y logica, heredados del modelo base y coherentes con el resultado 24/33 en la verificacion "live silicon answer check" (EN/KO).
- Soporte multilingue declarado en el base model; el benchmark concreto cubre ingles y coreano.
- Compatibilidad con la plantilla de chat del base model, aplicada mediante el tokenizer empaquetado en `pack/tokenizer.json`.
- Inferencia con KV cache configurable (FP32 o int8) y modo `--fast` con spin-wait (`--spin-us 2000`) y `--async-reap` para hace exacta la KV en FP32.
- Ejecucion en NPU de borde DX-M1 con 50 grafos residentes y carga inicial de 2,34-2,48 s.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistente de chat local en dispositivo de borde: el modelo atiende conversaciones multi-turno en una NPU DX-M1 con 3,22 GiB de DRAM y 10 tokens/s, suficiente para asistentes por voz transcrita o chat de bajo volumen sin depender de nube.
- Clasificacion y respuesta a preguntas en entornos industriales o de punto de venta: donde se requiere un LLM embebido en cajas o PoS con restricciones de consumo y sin GPU.
- Razonamiento matematico y logico en herramientas de escritorio: el modelo base esta disenado para tareas de matematicas y logica; la conversion mantiene un KL de 0,0056 en chat frente a FP32.
- Generacion de texto multilingue (ingles/coreano en los benchmarks) en kioscos o dispositivos de interaccion publica, con respuesta por debajo de 100 ms por token.
- Prototipado de aplicaciones de IA en hardware DEEPX dentro de laboratorios e investigacion, usando el runtime abierto `dx-open-runtime` y el driver `dxm1-open`.
- Evaluacion comparativa de cuantizacion 6/8 bits frente a FP32 en NPU: el repositorio publica KL, top-1 y comprobaciones de respuestas sobre hardware real, util para validar pipelines de cuantizacion.
- Despliegue en entornos aislados (air-gapped): al no requerir conexion, el modelo y su runtime se instalan localmente con `hf download` y compilacion del binario de `dx-open-runtime`.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens sobre WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones con placa fria (57-69 C):

| Metrica | Valor |
|---|---:|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 10,12 tok/s (98,9 ms/tok) |
| Decodificacion (`--async-reap`, exacto respecto a KV FP32) | 10,05 tok/s (99,5 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 10,20 tok/s (98,0 ms/tok) |
| Huella en NPU | 3,22 GiB (50 grafos, carga de 2,34-2,48 s) |
| Verificacion de respuestas en silicio (33 items, EN/KO) | 24/33 (FP32: 24/33, sin perdidas) |
| WikiText-2 KL / top-1 (4.088 filas) | 0,0064 / 95,3% |
| Chat KL / top-1 (225 filas) | 0,0056 / 97,3% |

No se publican resultados de benchmarks academicos clasicos (MMLU, HumanEval, GSM8K) para esta conversion. El desglose por prompt y tiempos esta en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2) con al menos 3,22 GiB de DRAM de NPU disponibles; se usan 50 grafos residentes sin intercambio de bancos.
- Host x86-64 (el benchmark usa Ryzen 5 9600X) con enlace PCIe 3.0 x4.
- Firmware 2.8.1 del DX-M1 y driver `dxm1-open`; runtime `dx-open-runtime` v0.5.0 compilado en Linux con Rust (Cargo).
- No cabe en GPU consumer: la conversion es especifica para DXNN/DX-M1 y no se distribuyen pesos en safetensors ni GGUF para CUDA.
- Opciones de despliegue: `dx_open_llm` (binario de `dx-open-runtime`) con `--pack` y `--graphs`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~99 ms/token (10,05-10,20 tok/s segun modo), carga de grafos 2,34-2,48 s, con `--ctx 512` en el ejemplo de uso.
- Prompt formateado a IDs de token mediante `pack/tokenizer.json` (requiere `tokenizers<1`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phi-4-mini-instruct-DEEPX (esta ficha) | No disponible (~3,8B base) | 128K en base; 512+ en NPU | Grafos DXNN v9 para DX-M1 | 10,1 tok/s; KL 0,0064 WikiText-2 | MIT | HF, runtime abierto |
| `microsoft/Phi-4-mini-instruct` | ~3,8B | 128K | Safetensors, ONNX | Benchmark estandar no reproducido aqui | MIT | HF, Azure, Spaces |
| `microsoft/Phi-4-mini-instruct-onnx` | ~3,8B | 128K | ONNX (CPU/DirectML) | No disponible | MIT | HF |
| Otro LLM de borde en NPU (p. ej., ~3B cuantizado a 4 bits) | No disponible | Depende | GGUF / ONNX | No disponible en esta informacion | Variable | Variable |

La comparacion con modelos de la misma categoria (tamano ~3-4B, uso en borde) queda limitada porque la informacion disponible solo detalla la conversion DEEPX y el base model. No se dispone de datos de rendimiento de alternativas sobre el mismo hardware DX-M1.

## Limitaciones y advertencias

- La conversion depende de hardware y firmware concretos: DX-M1, firmware 2.8.1 y `dx-open-runtime` v0.5.0; sin ese entorno no hay ejecucion oficial documentada.
- No hay pesos en safetensors ni GGUF en este repositorio: no se puede usar directamente en CUDA, CPU o con utilidades genericas de cuantizacion.
- El benchmark de "live silicon" pierde 9 de 33 items respecto al maximo esperado (24/33), ambos en el modelo cuantizado y en FP32; no se detalla la distribucion por idioma.
- La cuantizacion mixta 6/8 bits introduce diferencias minimas pero no nulas (KL 0,0064 y 0,0056); para tareas sensibles conviene comparar contra el base model en FP32.
- El contexto maximo en NPU no esta documentado; el ejemplo usa `--ctx 512`, muy por debajo de los 128K del base model.
- Las limitaciones heredadas del base model (sesgos, riesgo de alucinacion, rendimiento desigual entre idiomas) no desaparecen en la conversion; el autor no detalla el conjunto multilingue evaluado.
- El proyecto es independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DX-M1 es marca registrada de DEEPX.
- El repositorio tiene 0 descargas y 0 likes, y se creo en diciembre de 2026; no hay validacion independiente publicada.

## Enlaces

- Repositorio de la conversion: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Toolchain de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Phi-4: https://aka.ms/phi-4-multimodal/techreport
- Blog Microsoft Phi-4: https://aka.ms/phi4-feb2025
- Cookbook: https://github.com/microsoft/PhiCookBook
- Portal Phi: https://azure.microsoft.com/en-us/products/phi
- Demo en Hugging Face: https://huggingface.co/spaces/microsoft/phi-4-mini
- Paper: https://huggingface.co/papers/2503.01743
- Papers relacionados: https://arxiv.org/abs/2503.01743
