# Xylolabs/LFM3-1.7B-DX-M1

## Resumen

LFM3-1.7B-DX-M1 es un paquete de despliegue compilado para el modelo LiquidAI/LFM3-1.7B, elaborado por Xylolabs. No se trata de un modelo nuevo entrenado desde cero, sino de una cuantizacion INT8 acompanada de 114 grafos DXNN v9 y un runtime de host en C++20 disenados para ejecutar el modelo sobre aceleradores DEEPX DX-M1 (NPU de borde). El objetivo es llevar un modelo hibrido de 1.700 millones de parametros a hardware de bajo consumo con un rendimiento medido de unos 17,8 tokens por segundo.

El modelo base LFM3-1.7B es un transformer hibrido de LiquidAI con 24 capas que combina convoluciones cortas con compuerta, atencion completa y atencion de ventana deslizante. Xylolabs calibra las proyecciones lineales con SmoothQuant, las compila a INT8 para la NPU y deja en el host (CPU) las partes que no se benefician de la aceleracion: embeddings, normalizaciones RMSNorm tipo sandwich, estado de convolucion, RoPE, atencion con cache y muestreo.

La relevancia de esta ficha es practica: demuestra como ejecutar un LLM de casi 2 GB en una tarjeta M.2 de bajo consumo con una fidelidad de logits frente a FP32 del 99,69 % en coseno medio. Es un caso de referencia para quienes quieran portar modelos LiquidAI a NPUs de borde con el runtime abierto dxm1-open-runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (13 convoluciones cortas con compuerta, 6 capas de atencion completa, 5 capas de atencion de ventana deslizante) |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; los benchmarks usan ctx=1280 |
| Tipos de cuantizacion | INT8 (pesos de proyecciones y LM-head) con I/O de grafo en FP32; embeddings en BF16; normas, RoPE y cache KV en FP32 |
| Idiomas soportados | no disponible (los prompts de evaluacion son en ingles, coreano, matematicas y codigo) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | DXNN v9 compilado (.dxnn), pack de host (embed.bf16, host.f32, scales.f32), tokenizer y config en JSON |
| Tamano del repo | 2,3 GB |
| Memoria residente en DX-M1 | 1.739.259.904 bytes (1,62 GiB, 41,3 % de 3,92 GiB LPDDR5) |
| Grafo compilado | 114 grafos DXNN v9, todos en particion NPU 1 / CPU 0 |
| Libreria | dxrt (runtime dxm1-open-runtime v3) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B emplea una arquitectura hibrida de 24 capas que alterna convoluciones cortas con compuerta (13 capas), atencion completa (6 capas) y atencion de ventana deslizante (5 capas). Esta mezcla reduce el coste de atencion cuadratica manteniendo capacidad de modelado de largo alcance. El LM-head esta atado (tied) a los embeddings y se reparte en 18 fragmentos para su ejecucion en la NPU.

El paquete de Xylolabs no reentrena el modelo: parte del checkpoint `f382538cba9c` de LiquidAI y aplica un pipeline de cuantizacion post-entrenamiento. Las proyecciones lineales de las 24 capas y los 18 fragmentos del LM-head se cuantizan a INT8 con calibracion SmoothQuant; los embeddings se mantienen en BF16 y las normas, kernels de convolucion depthwise, frecuencias inversas de RoPE, escalas SmoothQuant y la cache KV del host permanecen en FP32. Los 114 grafos se compilan a DXNN v9 (perfil `M1A_4K`, dx-com 2.5.1) y todos quedan residentes en la NPU. El runtime selecciona automaticamente la ruta v3 `EXEC_BATCH` sobre el driver parcheado (`exec_abi=3`) y cae a v2 con el driver estandar v2.7.0.

## Capacidades

- Generacion de texto autoregresiva en ingles, coreano, matematicas y codigo (segun los conjuntos de prompts evaluados).
- Razonamiento y resolucion de problemas matematicos basicos.
- Generacion de codigo, con evaluacion en prompts de codigo incluidos en los benchmarks.
- Conversacion multi-turno mediante plantilla de chat (`chat_template.jinja` incluida en el pack).
- Inferencia en hardware de borde con NPU DEEPX DX-M1 y runtime abierto en C++20.
- Soporte de contexto moderado: los benchmarks validan paridad hasta ctx=1280 (1.060 tokens de prompt + 16 de decodificacion).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el paquete permite ejecutar un LLM de 1,7B en una tarjeta M.2 de 3,92 GiB LPDDR5 con 1,62 GiB residentes, adecuado para equipos embebidos con restricciones termicas y de energia.
- Asistentes conversacionales locales: la plantilla de chat incluida y la decodificacion a ~17,8 tok/s permiten construir un asistente de texto en ingles o coreano que no depende de la nube.
- Generacion de codigo en entornos aislados: los prompts de codigo evaluados y la fidelidad de logits del 99,69 % en coseno medio permiten usar el modelo para autocompletado o generacion de fragmentos en herramientas de desarrollo offline.
- Procesamiento de documentacion y resumenes cortos: con contexto validado de hasta 1.280 tokens, es apto para resumir parrafos, extraer datos o responder preguntas sobre textos breves.
- Evaluacion y prototipado de pipelines de cuantizacion: los manifiestos, recibos de paridad FP32 y datos de latencia en silicio sirven como referencia para portar otros modelos a DXNN.
- Educacion e investigacion en inferencia de borde: el runtime abierto y los benchmarks multi-stack permiten estudiar el impacto de INT8 + SmoothQuant frente a FP32 en un modelo hibrido real.
- Traduccion y procesamiento multilingue limitado: aunque los idiomas no estan declarados formalmente, los prompts en coreano sugieren utilidad para pares ingles-coreano en tareas acotadas.

## Benchmarks y rendimiento

Datos medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3,92 GiB LPDDR5) con dxm1-open-runtime v3 sobre ocho prompts en ingles, coreano, matematicas y codigo (302 filas teacher-forced, 106 pasos de decodificacion).

| Metrica | Valor |
|---|---|
| Grafos compilados | 114 DXNN v9 (M1A_4K, 114/114 NPU 1 / CPU 0) |
| Memoria residente en DX-M1 | 1.739.259.904 bytes (1,62 GiB, 41,3 % de LPDDR5) |
| Tiempo de carga del modelo | 1.010 ms |
| Throughput de decodificacion (trace / greedy) | 17,77 / 17,75 tok/s (56,279 / 56,324 ms por token) |
| Paridad de logits FP32 (8 prompts, 302 filas) | coseno medio 0,996870 (min 0,977616), top-1 278/302 (92,05 %) |
| Paridad en contexto largo (ctx=1280) | coseno medio 0,997446 (min 0,991368), top-1 15/16 (93,75 %) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para este paquete.

## Requisitos de hardware

- NPU: tarjeta DEEPX DX-M1 M.2 con 3,92 GiB LPDDR5 y firmware 2.7.6; se accede como `/dev/dxrt0`.
- Memoria residente en la NPU: 1,62 GiB (41,3 % de la LPDDR5 de la tarjeta).
- Host: Linux de 64 bits con compilador C++20 y CMake; el runtime se compila con `-DDX_OPEN_NATIVE=ON`.
- Driver: driver parcheado `exec_abi=3` para la ruta v3 `EXEC_BATCH`; con el driver estandar v2.7.0 el runtime cae a v2.
- GPU: no aplica; el modelo esta compilado para NPU DEEPX, no para CUDA.
- Despliegue: dxm1-open-runtime (binario `dx_open_llm`), con opcion de inspeccion mediante `--plan` sin abrir el dispositivo.
- Latencia medida: 56,3 ms por token en decodificacion; carga del modelo en 1.010 ms.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato DXNN es especifico de esta NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-DX-M1 (este) | 1,7B | validado a 1.280 tokens | DXNN v9 INT8, NPU DEEPX DX-M1 | LFM Open License v1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | safetensors / BF16, GPU o CPU | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| Otros paquetes de borde INT8 para DX-M1 | no disponible | no disponible | DXNN | no disponible | no disponible |

La comparativa con alternativas fuera del ecosistema DEEPX no esta disponible en la informacion proporcionada; el modelo base LiquidAI/LFM3-1.7B es la referencia directa en precision completa.

## Limitaciones y advertencias

- El paquete esta atado al hardware DEEPX DX-M1 y al runtime dxm1-open-runtime; no es ejecutable en GPU convencional ni en CPU generica sin recompilar.
- La cuantizacion INT8 introduce una perdida de fidelidad: el top-1 frente a FP32 es del 92,05 % en el conjunto de 302 filas y del 93,75 % en contexto largo, por lo que pueden aparecer divergencias en generaciones largas.
- El contexto validado es de 1.280 tokens; no se documenta la longitud maxima nativa del modelo base ni su comportamiento mas alla de ese limite.
- Los idiomas soportados no estan declarados formalmente; la evaluacion cubre ingles, coreano, matematicas y codigo, por lo que el rendimiento en castellano no esta verificado.
- No se documentan mecanismos de tool calling, agentes, vision ni audio.
- Riesgo de alucinacion inherente al modelo base de 1,7B; no se han publicado evaluaciones de sesgo ni de seguridad en la informacion disponible.
- La licencia LFM Open License v1.0 puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE incluido antes de desplegar en produccion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validacion externa de la comunidad.
- El rendimiento de 17,8 tok/s esta medido en una configuracion concreta (PCIe Gen3 x4, firmware 2.7.6, driver parcheado); en otras configuraciones puede degradarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-DX-M1
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del runtime y compilador: https://github.com/XylolabsInc/dxm1-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de herramientas de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del paquete (BENCHMARKS.md): incluido en el repositorio de Hugging Face
- Manifiesto de ficheros (MANIFEST): incluido en el repositorio de Hugging Face
