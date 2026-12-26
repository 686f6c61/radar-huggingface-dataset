# Xylolabs/Qwen3-1.7B-DEEPX

## Resumen

Qwen3-1.7B-DEEPX es una compilacion cuantizada en 6 bits del modelo Qwen/Qwen3-1.7B (revision `70d244cc86cc`), publicada por Xylolabs el 14 de diciembre de 2026. No es un modelo entrenado desde cero: son grafos DXNN (formato propietario de la libreria `dxrt`) empaquetados para ejecutarse en aceleradores NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`.

El reparto de trabajo es mixto: la NPU ejecuta las proyecciones lineales y el LM head, mientras que el host (CPU) se encarga de los embeddings, las normalizaciones, el RoPE, la atencion sobre la cache KV y el muestreo. El pack incluye grafos de decodificacion de 6 bits (1,21 GiB), grafos de prefill en INT8 y variantes reducidas de 5,5 y 5,0 bits para entornos con poca memoria de tarjeta.

Su relevancia es de nicho pero concreta: permite ejecutar un LLM de 1,7 mil millones de parametros sobre hardware de IA de borde por PCIe, con 23,9 tokens/s de decodificacion y calidad cercana al modelo original (90,8 % de top-1 frente a FP32 en WikiText-2, 95,0 % en filas de chat) a cambio de una longitud de contexto recortada a 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de Qwen3 (modelo base Qwen/Qwen3-1.7B), compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 1.700 millones (heredados de Qwen3-1.7B); valor exacto no disponible en la model card |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (limite impuesto por los grafos de prefill INT8) |
| Tipos de cuantizacion | W6 (grafos de decodificacion, 1,21 GiB), INT8 en el prefill, y variantes W5.5 (1,11 GiB) y W5.0 (1,01 GiB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Grafos DXNN para `dxrt` / `dx-open-runtime`, mas `pack/tokenizer.json` para la tokenizacion; no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parametros. Sobre esa base, Xylolabs no realiza entrenamiento adicional, sino una cuantizacion y compilacion hacia el formato DXNN ejecutable en la NPU DEEPX DX-M1. Los grafos cubren las proyecciones y la cabecera de salida (LM head); el resto del grafo de inferencia —embeddings, normas, RoPE, atencion sobre la cache KV y muestreo— se ejecuta en el host con `dx_open_llm` del proyecto `dx-open-runtime`.

La cuantizacion de 6 bits se apoya en el repositorio de herramientas `tensix-bfp-gptq` de Xylolabs, que sugiere una base de cuantizacion post-entrenamiento con GPTQ sobre el formato BFP del fabricante; la model card no detalla el algoritmo ni el conjunto de calibracion. El pack incluye asimismo grafos de prefill en INT8 (`prefill_s16/` con `pack/balanced_prefill.f32`) que habilitan una prefill de proceso completo con primer token en 0,64 s, frente a los 4,5 s de las variantes `t5.5` y `t5`, que procesan el prompt token a token. No se documenta en la informacion disponible el uso de RLHF, DPO u otras etapas de alineamiento posteriores, ni el numero de tokens de entrenamiento del modelo base.

## Capacidades

- Generacion de texto autoregresiva y conversacional, heredada de Qwen3-1.7B, con calidad medida frente a FP32: 90,8 % de top-1 en WikiText-2 y 95,0 % en filas de chat (build principal).
- Prefill acelerado en INT8 con primer token en 0,64 s para prompts de hasta 1.024 tokens.
- Ejecucion sobre hardware de borde mediante NPU DEEPX DX-M1 conectada por PCIe 3.0 x4.
- Cuantizacion selectiva en decodificacion (6 bits) con variantes de 5,5 y 5,0 bits para restricciones de memoria.
- Alternativa de respuesta libre o guiada: la card reporta 29/33 respuestas correctas en BF16 y 29/33 en el build principal (30/33 si se anaden los grafos de prompt).
- Capacidades adicionales del modelo base (razonamiento, codigo, matematicas, tool calling, multilingue) no estan verificadas ni documentadas para esta compilacion; su contexto de 1.024 tokens limita severamente el razonamiento en varios pasos y el uso de agentes.

## Casos de uso

- Asistentes locales en dispositivos de borde: con 1,21 GiB de grafos y 23,9 tokens/s de decodificacion, el modelo cabe en un mini-PC o equipo industrial con una tarjeta DX-M1 M.2, apropiado para asistentes de voz o texto sin conexion con respuestas cortas.
- Clasificacion y etiquetado de texto en linea de produccion: el contexto de 1.024 tokens es suficiente para resenas, tickets o fragmentos de documentos, y el prefill en INT8 con 0,64 s de primer token permite procesar lotes pequenos con baja latencia.
- Soporte al cliente de un solo turno o dos turnos: el build principal obtiene 95,0 % de top-1 en filas de chat frente a FP32, adecuado para respuestas de FAQ o enrutado de consultas con historial corto.
- Automatizacion de back-office con documentos acotados: extraccion de campos, resumenes de correos o actas con prompts de hasta 1.024 tokens, ejecutados en hardware de bajo consumo.
- Prototipado y ensenanza de inferencia en NPU: el paquete incluye tokenizador, grafos, benchmarks y script de arranque reproducible, util para estudiar el reparto NPU/host en un modelo real.
- Despliegue en entornos con restricciones termicas o de espacio: la DX-M1 M.2 consume poco y los 41,8 ms por token permiten sesiones interactivas en kioscos o terminales embebidos.
- Evaluacion comparativa de cuantizacion: las tres variantes (W6, W5.5, W5.0) con sus metricas de KL, top-1 y velocidad permiten medir el compromiso calidad/memoria antes de elegir build para produccion.

## Benchmarks y rendimiento

Datos de la model card en DX-M1 M.2 (PCIe 3.0 x4), Ryzen 5 9600X, `dxm1-open 3.2.2`, prompt de 128 tokens, 128 tokens greedy, media de 3 ejecuciones; precision medida frente a FP32 en 4.088 filas de WikiText-2 y 317 filas de chat.

| Metrica | Build principal | `t5.5/` | `t5/` |
|---|---:|---:|---:|
| Decodificacion (tokens/s) | 23,9 (41,8 ms) | 24,3 (41,1 ms) | 24,5 (40,8 ms) |
| Primer token | 0,64 s | 4,5 s | 4,5 s |
| WikiText-2 KL / top-1 | 0,044 / 90,8 % | 0,059 / 89,3 % | 0,081 / 88,0 % |
| Chat KL / top-1 | 0,033 / 95,0 % | 0,089 / 92,4 % | 0,107 / 87,7 % |
| Respuestas correctas (BF16: 29/33) | 29/33 | 26/33 | 25/33 |
| Grafos de decodificacion | 1,21 GiB, 6 bits | 1,11 GiB, 5,5 bits | 1,01 GiB, 5,0 bits |

No se han publicado resultados de benchmarks estandar tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- NPU obligatoria: DEEPX DX-M1 (probado en formato M.2 con PCIe 3.0 x4), con firmware 2.7.6 para precision y 2.8.1 para rendimiento.
- Host x86 Linux con el driver abierto `dxm1-open` y `dx-open-runtime` compilado (Rust, `cargo build --release --locked`).
- En el ejemplo de la card se usa un Ryzen 5 9600X y se lanza `dx_open_llm` con `--threads 6`, `--spin-us 2000` y `--fast`.
- Memoria de tarjeta: 1,21 GiB de grafos de decodificacion (build W6), mas 1,32 GiB adicionales si se anaden grafos de prompt; las variantes reducidas ocupan 1,11 GiB y 1,01 GiB.
- VRAM en GPU convencional: no aplica; el paquete no incluye pesos en safetensors ni GGUF, por lo que no se puede ejecutar en CUDA con vLLM, llama.cpp, Ollama o TGI tal como esta publicado.
- Latencia y rendimiento: 41,8 ms por token y 23,9 tokens/s en decodificacion; primer token en 0,64 s con el build principal.
- Espacio en disco: tamano del repositorio 7,0 GB, aunque la model card no desglosa que parte corresponde a cada conjunto de grafos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-1.7B-DEEPX (6 bits) | 1,7 B | 1.024 tokens | 90,8 % top-1 vs FP32 (WikiText-2), 95,0 % (chat); 23,9 tok/s | Apache 2.0 | NPU DEEPX DX-M1 + host Linux |
| Qwen/Qwen3-1.7B (BF16) | 1,7 B | Contexto original de Qwen3-1.7B (no disponible en la informacion) | Referencia de precision (29/33 respuestas) | Apache 2.0 | GPU o CPU de gama media |
| Qwen3-1.7B en GGUF cuantizado | 1,7 B | Contexto original del modelo base | No disponible | Apache 2.0 | CPU, Apple Silicon, GPU con llama.cpp |

La diferencia clave frente a las alternativas es el destino de ejecucion: DEEPX es una compilacion ligada a la NPU DX-M1 con contexto limitado a 1.024 tokens, mientras que las versiones BF16 y GGUF conservan el contexto nativo del modelo base y son ejecutables en hardware general. No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 1.024 tokens por diseno de los grafos de prefill INT8; los usos con documentos largos, RAG profundo o agentes multi-paso no son viables.
- Dependencia estricta de hardware y software: requiere NPU DEEPX DX-M1, Linux, driver `dxm1-open` y `dx-open-runtime` v0.5.0; no es portable a GPU NVIDIA/AMD ni a otros aceleradores sin recompilacion.
- El tokenizador del paquete requiere `pip install 'tokenizers<1'`; el rango de versiones es restrictivo.
- La cuantizacion introduce degradacion medible: KL de 0,044 en WikiText-2 y de 0,033 en chat respecto a FP32, con 90,8 % de top-1 en el primer conjunto.
- El proyecto es independiente y no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a dicha compania.
- Licencia Apache 2.0, apta para uso comercial, pero el uso de la marca y las patentes de terceros quedan fuera del alcance de la misma.
- Riesgo de alucinacion y sesgos del modelo base Qwen3-1.7B no cuantificados en la informacion disponible; la model card no documenta idiomas ni evaluaciones de seguridad.
- Adopcion muy baja (80 descargas, 0 likes) y ausencia de pipeline declarado en Hugging Face, lo que implica escaso soporte comunitario y pocas pruebas independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio `XylolabsInc/dx-open-suite`: https://github.com/XylolabsInc/dx-open-suite
- Repositorio `XylolabsInc/dx-open-runtime`: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio `XylolabsInc/dx-open-driver`: https://github.com/XylolabsInc/dx-open-driver
- Repositorio `XylolabsInc/tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base Qwen/Qwen3-1.7B (revision `70d244cc86cc`): https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX/blob/main/BENCHMARKS.md
