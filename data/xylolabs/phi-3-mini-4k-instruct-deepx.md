# Xylolabs/Phi-3-mini-4k-instruct-DEEPX

## Resumen

Phi-3-mini-4k-instruct-DEEPX es una cuantización mixta de 6 y 8 bits (7,135 bits por peso) del modelo microsoft/Phi-3-mini-4k-instruct, publicada por Xylolabs y empaquetada como grafos DXNN v9 para la NPU DEEPX DX-M1. No es un modelo nuevo: es una compilación optimizada del Phi-3 Mini de 3,8 mil millones de parámetros para ejecutarse íntegramente en memoria de la NPU, sin intercambio de bancos de memoria.

El interés de esta ficha radica en que permite ejecutar un modelo de 3,8B en hardware de borde (edge) con un consumo y una huella de memoria muy reducidos: los 37 grafos (capa QKV, 32 bloques transformer fusionados y 4 fragmentos de LM-head) ocupan 3,11 GiB de DRAM de la NPU. El modelo base conserva la ventana de contexto de 4K tokens, la licencia MIT y el entrenamiento con datos sintéticos y web filtrada que caracteriza a la familia Phi-3.

La relevancia actual es de nicho pero clara: para desarrolladores que despliegan LLM en dispositivos con NPU DEEPX DX-M1 (tarjetas M.2 con PCIe 3.0 x4), esta es una de las pocas rutas documentadas para inferencia local de un modelo instructivo de 3,8B con métricas de precisión medidas frente a FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Phi-3 Mini), compilado a grafos DXNN v9 |
| Parametros totales | 3,8 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (variante 4K) |
| Tipos de cuantizacion | Mixta 6/8 bits, 7,135 bits por peso (bpw) |
| Idiomas soportados | No disponible en la ficha; el benchmark de respuesta incluye inglés y coreano (EN/KO) |
| Licencia | MIT (heredada de microsoft/Phi-3-mini-4k-instruct) |
| Formato de pesos | Grafos DXNN v9 (paquete `pack` + `graphs`) para runtime `dx-open-runtime`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-3 Mini 4K Instruct, un transformer decoder-only de 3,8B parámetros entrenado por Microsoft con los datasets Phi-3, que combinan datos sintéticos y datos web públicos filtrados orientados a alta calidad y densidad de razonamiento. El post-entrenamiento incluye ajuste supervisado (SFT) y optimización de preferencias directa (DPO) para seguimiento de instrucciones y seguridad.

La contribución de Xylolabs es de compilación y cuantización, no de entrenamiento: genera 37 grafos DXNN v9 con cuantización mixta de 6 y 8 bits (7,135 bpw) que permanecen residentes en 3,11 GiB de DRAM de la NPU. El runtime `dx-open-runtime` (binario `dx_open_llm`) ejecuta la inferencia con opciones como `--fast`, `--spin-us`, `--async-reap` y `--kv-dtype int8` para la caché KV. La precisión se valida contra PyTorch FP32: KL de 0,0014 en 8 prompts en silicio real, coseno de 0,9999 y top-1 de 8/8.

## Capacidades

- Generación de texto instructivo en inglés (y parcialmente en coreano, según el benchmark de respuesta).
- Razonamiento de sentido común, comprensión del lenguaje, matemáticas, código y razonamiento lógico, según la evaluación del modelo base.
- Seguimiento de instrucciones y medidas de seguridad tras SFT y DPO.
- Inferencia en NPU DEEPX DX-M1 con los 37 grafos residentes en memoria, sin swaps de bancos.
- Caché KV configurable: FP32 o int8 (esta última bit-exacta en el prompt).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en 3,11 GiB de DRAM de una NPU DX-M1, lo que permite desplegar un LLM instructivo de 3,8B en equipos con restricciones de consumo y espacio, sin GPU dedicada.
- Atención al cliente en kioscos o terminales: con 4K tokens de contexto y seguimiento de instrucciones, puede gestionar conversaciones multi-turno breves en entornos donde no hay conectividad a la nube.
- Generación de texto en pipelines industriales: integrado mediante `dx_open_llm` en flujos de automatización que requieren resúmenes o clasificación de texto en el propio dispositivo.
- Prototipado de aplicaciones de IA en borde: sirve como referencia para validar la precisión de la cuantización mixta 6/8 bits frente a FP32 antes de compilar modelos propios con el mismo pipeline.
- Evaluación de hardware DEEPX: las métricas publicadas (9,98-10,37 tok/s, 100,2-96,5 ms/token) permiten comparar el rendimiento real de la DX-M1 frente a alternativas.
- Educación e investigación en cuantización: el paquete incluye `BENCHMARKS.md` con métricas por prompt, útil para estudiar el impacto de la cuantización mixta en la fidelidad de la distribución de salida.

## Benchmarks y rendimiento

Medido en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`dx_open_llm` de `dx-open-runtime` d4af7ab3): prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frío a 57-65 °C. Precisión medida frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,98 tok/s (100,2 ms/token) |
| Decode (`--async-reap`, bit-exact vs KV FP32) | 10,10 tok/s (99,0 ms/token) |
| Decode (`--kv-dtype int8`, bit-exact en prompt) | 10,37 tok/s (96,5 ms/token) |
| Huella en NPU | 3,11 GiB (37 grafos, carga de 2,26-2,37 s) |
| KL / coseno / top-1 en silicio real (8 prompts) | 0,0014 / 0,9999 / 8/8 |
| Verificación de respuestas en silicio (33 items, EN/KO) | 25/33 (FP32: 24/33) |
| KL fuera de dispositivo en WikiText-2 (512 tokens) | 0,0083 (top-1 95,3 %, top-5 100,0 %) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM de NPU: 3,11 GiB para los 37 grafos residentes en la DX-M1.
- Hardware objetivo: tarjeta DEEPX DX-M1 M.2 con PCIe 3.0 x4; no se documenta ejecución en GPU convencional.
- No cabe en GPU consumer mediante este paquete: el formato DXNN v9 está atado al runtime `dx_open-runtime` y al driver `dxm1-open` en Linux.
- Host de pruebas: Ryzen 5 9600X; el runtime se compila con Cargo (`cargo build --release --manifest-path runtime/Cargo.toml`).
- Despliegue: binario `dx_open_llm` con `--pack` y `--graphs`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: 9,98-10,37 tok/s (96,5-100,2 ms/token) en las condiciones medidas; carga de grafos de 2,26-2,37 s.
- Temperatura de operación reportada: 57-65 °C en placa fría.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3-mini-4k-instruct-DEEPX | 3,8B | 4K | 9,98-10,37 tok/s en DX-M1 | MIT | Paquete DXNN v9 para DX-M1 |
| microsoft/Phi-3-mini-4k-instruct | 3,8B | 4K | No disponible en esta ficha | MIT | Hugging Face (safetensors, ONNX, GGUF) |
| microsoft/Phi-3-mini-128k-instruct | 3,8B | 128K | No disponible en esta ficha | MIT | Hugging Face |
| microsoft/Phi-3.5-mini-instruct | 3,8B | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face |

La comparativa se limita a variantes de la misma familia porque la información proporcionada no incluye modelos de otros autores. La diferencia clave de la versión DEEPX es el formato y el hardware objetivo, no la arquitectura ni el tamaño.

## Limitaciones y advertencias

- El paquete solo es ejecutable en NPU DEEPX DX-M1 con `dx-open-runtime` y el driver `dxm1-open` en Linux; no es portable a GPU ni a CPU sin reconversión.
- La cuantización mixta 6/8 bits introduce una desviación medible frente a FP32 (KL de 0,0083 en WikiText-2 fuera de dispositivo), aunque el top-5 se mantiene en 100 %.
- La verificación de respuestas en silicio fue de 25/33 en inglés y coreano; el modelo base obtuvo 24/33 en FP32 en la misma prueba, por lo que el margen es estrecho.
- Contexto limitado a 4K tokens: no apto para documentos largos ni conversaciones extensas.
- Idiomas soportados no documentados en la ficha; el benchmark sugiere inglés y coreano, sin garantías para castellano.
- No se documenta soporte de tool calling, agentes ni visión.
- Riesgo de alucinación inherente a un modelo de 3,8B; no hay evaluación de seguridad específica para esta cuantización.
- Licencia MIT heredada, sin restricciones de uso comercial conocidas, pero el proyecto es comunitario y no está afiliado a DEEPX Co., Ltd.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-3-mini-4k-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Portal Phi-3: https://azure.microsoft.com/en-us/products/phi-3
- Blog de Microsoft: https://aka.ms/Phi-3Build2024
- Informe técnico: https://aka.ms/phi3-tech-report
- Phi-3 en Azure AI Studio: https://aka.ms/phi3-azure-ai
- Phi-3 Cookbook: https://github.com/microsoft/Phi-3CookBook
- Demo: https://aka.ms/try-phi3
- Variante 128K: https://huggingface.co/microsoft/Phi-3-mini-128k-instruct
- Variante GGUF: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf
- Variante ONNX: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-onnx
