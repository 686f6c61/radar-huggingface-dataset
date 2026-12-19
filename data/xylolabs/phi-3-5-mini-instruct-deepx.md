# Xylolabs/Phi-3.5-mini-instruct-DEEPX

## Resumen

Phi-3.5-mini-instruct-DEEPX es una conversion cuantizada del modelo Phi-3.5-mini-instruct de Microsoft, empaquetada por Xylolabs en grafos DXNN v9 para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El modelo base es un transformer denso de 3.800 millones de parametros con 128.000 tokens de contexto, entrenado con datos sinteticos y web filtrada de alta calidad, y afinado con SFT, PPO y DPO para seguir instrucciones con precision.

La relevancia de esta ficha radica en que traslada un modelo de razonamiento de tamano medio a hardware de borde: los 37 grafos (una capa QKV, 32 bloques transformer fusionados y 4 shards de LM-head) permanecen residentes en 3,11 GiB de DRAM de la NPU sin intercambio de bancos de memoria. El resultado es una inferencia de aproximadamente 10 tokens por segundo sobre una tarjeta DX-M1 en formato M.2 con PCIe 3.0 x4, lo que abre la puerta a despliegues locales de bajo consumo en entornos sin GPU dedicada.

La cuantizacion es mixta de 6 y 8 bits, con un promedio de 7,135 bits por peso, y la fidelidad respecto al modelo en FP32 se documenta con metricas de divergencia KL y coincidencia top-1 medidas sobre silicio real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3), grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 3.800 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (modelo base); el runtime de ejemplo usa `--ctx 512` |
| Tipos de cuantizacion | Mixta 6/8 bits, 7,135 bits por peso (bpw) |
| Idiomas soportados | No disponible en la model card; el benchmark de respuesta incluye EN y KO |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN v9 (37 grafos) y `pack/tokenizer.json`; no es safetensors ni GGUF |
| Tamano del repo | 3,5 GB |
| Huella en NPU | 3,11 GiB (37 grafos, carga en 1,99-2,04 s) |
| Libreria | dxrt |
| Modelo base | microsoft/Phi-3.5-mini-instruct (commit `2fe192450127`) |

## Arquitectura y entrenamiento

El modelo base Phi-3.5-mini-instruct es un transformer denso de 3.800 millones de parametros entrenado por Microsoft sobre datos sinteticos y sitios web publicos filtrados, con enfasis en datos densos en razonamiento. El proceso de entrenamiento incluye ajuste supervisado (SFT), optimizacion de politica proximal (PPO) y optimizacion de preferencias directa (DPO) para mejorar el seguimiento de instrucciones y las medidas de seguridad. Soporta una ventana de contexto de 128.000 tokens, con factores cortos de LongRoPE precalculados en el tensor `rotary.f32` de la conversion.

La conversion de Xylolabs reorganiza el modelo en 37 grafos DXNN v9: un grafo `l00_qkv`, 32 bloques transformer fusionados y 4 shards de LM-head. La cuantizacion mixta de 6 y 8 bits reduce el peso a 7,135 bpw manteniendo una divergencia KL de 0,0096 frente a FP32 en WikiText-2 (512 tokens), con coincidencia top-1 del 95,5 % y top-5 del 100 %. En silicio real, la KL sobre 8 prompts es de 0,0045, el coseno de 0,9967 y la coincidencia top-1 de 8/8. La ejecucion usa el runtime dx-open-runtime (binario `dx_open_llm`) y el driver dxm1-open sobre Linux.

## Capacidades

- Generacion de texto en modo instructivo, con plantilla de chat de Phi-3.
- Razonamiento, matematicas y logica, segun el diseno del modelo base.
- Generacion de codigo, con soporte para tareas de programacion.
- Seguimiento de instrucciones multi-turno mediante la plantilla de chat.
- Inferencia en modo greedy determinista (los benchmarks usan 128 tokens greedy).
- Soporte de KV cache en FP32 o int8 (opcion `--kv-dtype int8`).
- Decodificacion asincrona bit-exacta respecto a FP32 (`--async-reap`).
- Capacidades multilingues: el modelo base declara uso en varios idiomas, aunque la model card de esta conversion no lista idiomas; el benchmark de respuesta cubre ingles y coreano.
- No se documenta soporte de tool calling, function calling, agentes ni vision en esta conversion.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en 3,11 GiB de DRAM de NPU y ejecuta a unos 10 tokens por segundo, lo que permite asistentes conversacionales en equipos industriales o embebidos sin GPU.
- Clasificacion y extraccion de informacion en tiempo real: con 128.000 tokens de contexto en el modelo base y 512 tokens en la configuracion de ejemplo, se pueden procesar documentos cortos o registros de sensores en la propia NPU.
- Generacion de codigo en entornos aislados: el modelo base rinde bien en tareas de programacion y puede integrarse en estaciones de desarrollo sin conexion a la nube.
- Razonamiento matematico en aplicaciones educativas: el enfasis del entrenamiento en datos de razonamiento lo hace adecuado para tutores locales de matematicas y logica.
- Procesamiento de texto en sistemas de bajo consumo: al no requerir GPU y mantener todos los grafos residentes, encaja en cajas de borde con restricciones termicas (58-62 C en las pruebas).
- Evaluacion y prototipado de pipelines de IA en NPU: el runtime abierto y los benchmarks reproducibles permiten comparar cuantizaciones (FP32 KV, int8 KV, `--async-reap`) antes de pasar a produccion.
- Filtrado y resumen de contenido en el borde: la ventana de contexto y la velocidad de decodificacion permiten resumir articulos o tickets en dispositivos con PCIe 3.0 x4.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`dx_open_llm` de dx-open-runtime `d4af7ab3`), prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en frio a 58-62 C.

| Metrica | Valor |
|---|---|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 9,95 tok/s (100,5 ms/tok) |
| Decodificacion (`--async-reap`, bit-exact vs KV FP32) | 10,08 tok/s (99,2 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 10,35 tok/s (96,6 ms/tok) |
| Huella en NPU | 3,11 GiB (37 grafos, carga 1,99-2,04 s) |
| KL / coseno / top-1 en silicio (8 prompts) | 0,0045 / 0,9967 / 8/8 |
| Verificacion de respuestas (33 items, EN/KO) | 25/33 (igual que FP32: 25/33) |
| KL en WikiText-2 fuera de dispositivo (512 tokens) | 0,0096 (top-1 95,5 %, top-5 100,0 %) |

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 con PCIe 3.0 x4; la huella completa es de 3,11 GiB de DRAM de la NPU.
- Host Linux con Ryzen 5 9600X como referencia de las pruebas; no se especifican requisitos minimos de CPU.
- No cabe en GPU de consumo: el formato DXNN v9 esta disenado exclusivamente para la NPU DX-M1.
- Despliegue mediante dx-open-runtime (binario `dx_open_llm` compilado con Cargo) y driver dxm1-open.
- No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,95-10,35 tok/s segun configuracion de KV cache y reaping; carga de grafos en 1,99-2,04 s.
- Temperatura de operacion observada: 58-62 C en las pruebas de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Phi-3.5-mini-instruct-DEEPX | 3.800 M (7,135 bpw) | 128.000 (base) | DXNN v9 | MIT | NPU DX-M1 |
| microsoft/Phi-3.5-mini-instruct | 3.800 M | 128.000 | safetensors, ONNX | MIT | GPU/CPU |
| Phi-3.5-mini-instruct-onnx | 3.800 M | 128.000 | ONNX | MIT | CPU/GPU via ONNX Runtime |
| Phi-4-mini-instruct | No disponible en la informacion | No disponible | safetensors, ONNX | No disponible | GPU/CPU |

La comparativa se limita al ecosistema Phi-3.5/Phi-4 referenciado en la model card; no se dispone de datos de rendimiento de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que el modelo no esta disenado ni evaluado para todos los propositos downstream; los desarrolladores deben evaluar y mitigar precision, seguridad y equidad antes de usarlo en escenarios de alto riesgo.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- La conversion esta atada al hardware DX-M1 y al runtime dx-open-runtime; no es portable a GPU ni CPU sin reconversion.
- La ventana de contexto efectiva en el ejemplo de uso es de 512 tokens (`--ctx 512`), muy inferior a los 128.000 del modelo base.
- La model card de la conversion no lista idiomas soportados; el benchmark de respuesta solo cubre ingles y coreano.
- La licencia MIT proviene del modelo base; deben revisarse NOTICE y NOTICE.md del upstream para obligaciones adicionales.
- Proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Phi-3.5-mini-instruct-DEEPX
- Modelo base: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Phi-3: https://arxiv.org/abs/2404.14219
- Blog Phi-3.5: https://aka.ms/phi3.5-techblog
- Portal Phi-3: https://azure.microsoft.com/en-us/products/phi-3
- Cookbook Phi-3: https://github.com/microsoft/Phi-3CookBook
- Demo: https://aka.ms/try-phi3.5mini
- Phi-3.5-mini-instruct ONNX: https://huggingface.co/microsoft/Phi-3.5-mini-instruct-onnx
- Phi-3.5-MoE-instruct: https://huggingface.co/microsoft/Phi-3.5-MoE-instruct
- Phi-3.5-vision-instruct: https://huggingface.co/microsoft/Phi-3.5-vision-instruct
- Phi-4-mini-instruct: https://huggingface.co/microsoft/Phi-4-mini-instruct
