# xThr45hx/LFM2.5-24B-A2B-Tensor_G6

## Resumen

LFM2.5-24B-A2B-Tensor_G6 es un paquete de programas compilados para la NPU Tensor G6 de Google (Pixel 11) que permite ejecutar el modelo LFM2.5-24B-A2B de LiquidAI de forma nativa en dispositivo. El modelo base es un MoE de 24.000 millones de parametros totales con 2.000 millones activos y 40 capas (30 de convolucion corta y 10 de atencion), y este bundle lo adapta a un formato mixto de cuantizacion int4/int2 con cache KV rotada de 4 bits para encajar en los 16 GB de RAM de un Pixel 11.

El paquete (~3,5 GB) incluye los programas NPU de decodificacion y prefill, expertos frios entrenados en 2 bits (2,1 GB), programas de matmul de expertos y el descriptor de arquitectura con tokenizador. Requiere ademas descargar el GGUF stock `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI para los embeddings q6k y los pesos de expertos calientes int4.

Su relevancia radica en que demuestra inferencia de un MoE de 24B en un telefono movil con velocidades medidas de 22,1 tok/s a 4k de contexto y de 15,4 a 11,2 tok/s hasta 59k de contexto, sin caidas, mediante un servidor compatible con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 40 capas (30 short-conv + 10 attention) |
| Parametros totales | 24B |
| Parametros activos | 2B |
| Longitud de contexto | Hasta 59k medido (configuracion de ejemplo con `--ctx 16384`) |
| Tipos de cuantizacion | int4 (expertos calientes, 8 por capa), int2 entrenado (expertos frios `x2h`), KV cache `uint4` rotada, embeddings q6k |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | Programas NPU propietarios Tensor G6 + GGUF stock de LiquidAI para pesos base |

## Arquitectura y entrenamiento

El modelo base LFM2.5-24B-A2B de LiquidAI emplea una arquitectura MoE de 40 capas que combina 30 capas de convolucion corta con 10 capas de atencion, con 24B de parametros totales y 2B activos. Este bundle de xThr45hx no reentrena el modelo completo, sino que compila programas NPU para Tensor G6 y entrena expertos frios en 2 bits (`x2h`, 2,1 GB) que se suman a los expertos calientes int4 (8 por capa) extraidos del GGUF stock.

La innovacion tecnica principal es la cache KV rotada en `uint4` para K y V (`progs24LK` / `pf24LK`), que reduce el tamano de la cache 1,9 veces respecto a int8 con una divergencia KL de 0,048 frente a int8, igualando la precision de int8 en pruebas de documentos multi-salto de 19k. El bundle separa programas de decodificacion (`progs24q4m`), prefill por lotes (`pf24q4`) y atencion de contexto largo (`progs24LK`, `pf24LK`), e incluye mapas de empaquetado (`map24_i4.g6m`, `map24_i2.g6m`) y programas de matmul de expertos (`exl24h_i4`, `exl24c_i2`). No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en dispositivo (pipeline `text-generation`, tag `conversational`).
- Razonamiento multi-paso sobre documentos largos: soporta hasta 59k de contexto con la cache KV rotada.
- Ejecucion nativa en NPU Tensor G6 sin depender de la GPU del telefono.
- Servidor compatible con la API de OpenAI en el puerto 8103 mediante `lfm_serve`.
- Soporte de plantilla de chat (`--template 24b`).
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Asistente conversacional offline en Pixel 11: el modelo corre integramente en la NPU con 22,1 tok/s a 4k de contexto, permitiendo un chatbot privado sin conexion a red ni envio de datos a la nube.
- Analisis de documentos largos en dispositivo: con hasta 59k de contexto y la cache KV rotada de 4 bits, se pueden procesar contratos, informes o articulos extensos localmente sin dividir el texto en fragmentos.
- Resumen y extraccion de informacion sensible: al ejecutarse en el telefono, es adecuado para datos medicos, financieros o personales que no deben salir del dispositivo.
- Prototipado de agentes locales: el servidor OpenAI-compatible en el puerto 8103 permite conectar clientes existentes (SDKs, frameworks de agentes) sin cambios de codigo en el cliente.
- Investigacion en cuantizacion extrema: el bundle sirve como referencia reproducible de un esquema mixto int4/int2 con expertos frios entrenados y cache KV rotada, util para estudiar el equilibrio precision/tamano en MoE.
- Evaluacion de inferencia en NPU movil: los scripts y programas permiten medir latencia y throughput en Tensor G6 para comparar con despliegues en GPU o CPU.
- Despliegue en entornos sin conectividad: escenarios de campo, aviacion o zonas rurales donde se necesita un modelo de 24B activo localmente.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Velocidad a 4k de contexto | 22,1 tok/s |
| Velocidad hasta 59k de contexto | 15,4 -> 11,2 tok/s |
| Caidas durante pruebas | 0 |
| Divergencia KL de KV rotada vs int8 | 0,048 |
| Reduccion de tamano de KV | 1,9x respecto a int8 |
| Pruebas de documentos multi-salto | 19k, igualando precision de int8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo obligatorio: Pixel 11 de 16 GB (Pro XL o Fold), con unos 7-8 GB de RAM libre al cargar.
- NPU: Tensor G6 con programas compilados especificos; no es ejecutable en otras NPU o GPU.
- Almacenamiento: ~3,5 GB del bundle mas el GGUF stock `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI en el mismo directorio.
- Sistema: Pixel 11 rooteado con Termux para ejecutar `lfm_serve`.
- Variables de entorno de ejemplo: `G6_MPS=6 G6_WL_TPU=6 G6_WL_MEM=6`.
- Opciones de despliegue: solo `lfm_serve` del repositorio `xThr45hx-npu/pixel-tensor-npu` (ruta `models/lfm2_onecall`); no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 22,1 tok/s a 4k y 15,4 a 11,2 tok/s hasta 59k, segun mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Ejecucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-Tensor_G6 (este) | 24B totales / 2B activos | Hasta 59k medido | NPU Tensor G6 (Pixel 11) | other | Hugging Face, 0 descargas |
| LFM2.5-24B-A2B (stock LiquidAI) | 24B totales / 2B activos | No disponible | GPU/CPU via GGUF | No disponible | GGUF publico de LiquidAI |
| LFM2.5-24B-A2B-QAD-Q4_0.gguf | 24B totales / 2B activos | No disponible | CPU/GPU con llama.cpp | No disponible | Requerido como dependencia de este bundle |

No se dispone de datos de benchmarks comparativos con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia total de hardware: solo funciona en Pixel 11 con Tensor G6 y 16 GB de RAM; no es portable a otros dispositivos.
- Requiere root y Termux, lo que limita su uso en produccion comercial o en dispositivos no modificados.
- Necesita el GGUF stock de LiquidAI como dependencia externa en el mismo directorio; sin el, la carga falla.
- Licencia `other` sin texto visible: hay que revisar los terminos del autor y de LiquidAI antes de cualquier uso comercial.
- El repo tiene 0 descargas y 0 likes y fue creado en diciembre de 2026: es un artefacto muy reciente y sin validacion comunitaria.
- La cuantizacion int2 en expertos frios y la KV rotada de 4 bits implican perdida de precision frente al modelo original; la divergencia KL de 0,048 es frente a int8, no frente a punto flotante.
- El contexto maximo medido es 59k; la configuracion de ejemplo usa 16k, y no se documenta el comportamiento por encima de 59k.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos.
- El rendimiento cae de 15,4 a 11,2 tok/s al acercarse a 59k de contexto, lo que puede ser insuficiente para aplicaciones interactivas en contextos muy largos.

## Enlaces

- Hugging Face: https://huggingface.co/xThr45hx/LFM2.5-24B-A2B-Tensor_G6
- Repositorio de inferencia: https://github.com/xThr45hx-npu/pixel-tensor-npu (ruta `models/lfm2_onecall`)
- Modelo base y GGUF stock: `LFM2.5-24B-A2B-QAD-Q4_0.gguf` de LiquidAI (referenciado en la model card; enlace directo no disponible)
