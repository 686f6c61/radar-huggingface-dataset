# Xylolabs/Qwen3-4B-Instruct-2507-DEEPX

## Resumen

Xylolabs/Qwen3-4B-Instruct-2507-DEEPX es una cuantizacion mixta de 6 y 8 bits del modelo Qwen/Qwen3-4B-Instruct-2507, empaquetada en grafos DXNN para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. El modelo base es un transformer de 4.000 millones de parametros de la familia Qwen3 en su variante instruct de julio de 2025, orientado a generacion de texto y conversacion.

El paquete distribuye el modelo completo en 56 grafos (una capa inicial qkv, 36 bloques transformer fusionados y 19 fragmentos de LM-head) que permanecen residentes en 3,35 GiB de DRAM de la NPU sin intercambios de banco, lo que permite inferencia de baja latencia en hardware de borde sin GPU ni CPU de altas prestaciones. En una tarjeta DX-M1 M.2 sobre PCIe 3.0 x4 mide 9,34 tok/s en decodificacion con KV en FP32 y 9,63 tok/s con KV int8.

Su relevancia radica en que demuestra que un modelo instruct de 4B puede desplegarse en una NPU de borde con una fidelidad numerica alta frente a PyTorch FP32: KL de 0,0247 y top-1 del 92,9 % en WikiText-2, y 31/33 aciertos en una prueba en silicio de 33 preguntas en ingles y coreano, sin perdida respecto a la referencia FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas lineales (qkv fusionado, 36 bloques transformer con MLP fusionado y LM-head fragmentada): arquitectura del modelo base Qwen/Qwen3-4B-Instruct-2507, compilada a 56 grafos DXNN para NPU DX-M1 |
| Parametros totales | 4B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--ctx 512` y los benchmarks se miden con prompt de 128 tokens y ventanas de 512 tokens |
| Tipos de cuantizacion | Mixta de 6 y 8 bits (grafos DXNN); KV cache configurable en FP32 o int8 |
| Idiomas soportados | no disponible de forma oficial; la validacion en silicio cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`) mas `pack/` con `tokenizer.json`; libreria `dxrt` |

## Arquitectura y entrenamiento

La ficha no describe el entrenamiento del modelo base: se trata de un artefacto de cuantizacion/compilacion sobre Qwen/Qwen3-4B-Instruct-2507 (revision `cdbee75f17c0`), por lo que los datos de preentrenamiento, el numero de token de entrenamiento, la composicion del dataset y el proceso de ajuste (RLHF, DPO, instruccion) corresponden al modelo Qwen3 original y no se detallan en la informacion disponible. Tampoco se indica el metodo exacto de cuantizacion (cuantizacion post-entrenamiento, calibracion, rango de pesos por capa), mas alla de que se trata de una cuantizacion mixta de 6 y 8 bits ejecutada en la NPU.

La innovacion tecnica del paquete es el empaquetado en 56 grafos DXNN independientes —`l00_qkv`, 36 bloques transformer fusionados y 19 shards de LM-head— que caben simultaneamente en 3,35 GiB de DRAM de la NPU con cero intercambio de banco y 2,18 s de carga. El runtime `dx_open_llm` ofrece tres modos de decodificacion con precision y rendimiento distintos: `--fast --spin-us 2000` con KV en FP32, `--async-reap` con resultado bit-exacto frente a KV FP32, y `--kv-dtype int8`; ademas de opciones de control de spinning y de contexto (`--ctx`).

## Capacidades

- Generacion de texto autoregresiva en modo instruccion, heredada de Qwen3-4B-Instruct-2507.
- Razonamiento y respuesta a instrucciones en conversaciones de un turno y multiturno dentro de la ventana configurada (`--ctx`).
- Generacion de codigo y contenido tecnico, segun las capacidades del modelo base.
- Comprension multilingue: la validacion en silicio cubre ingles y coreano; no hay datos de otros idiomas en la model card.
- No se declara soporte de tool calling, function calling, agentes o modo thinking en la informacion disponible.
- No se declara soporte de vision ni audio (modelo solo de texto).
- Inferencia determinista opcional: el modo `--async-reap` produce resultados bit-exactos frente a KV FP32, util para reproduccion.
- Cuantizacion de KV cache a int8 como palanca de velocidad (9,63 tok/s frente a 9,34 tok/s).

## Casos de uso

- Procesamiento local en kiosco o terminal de borde: el modelo cabe entero en la NPU DX-M1 (3,35 GiB), por lo que se puede ofrecer asistencia conversacional en dispositivos industriales o de ventanilla sin GPU ni red.
- Asistentes de linea de comandos en equipos Linux con tarjeta M.2 DX-M1: con `dx_open_llm` y tokenizacion previa con `tokenizers<1`, se integra en scripts de shell para resumen de texto, generacion de respuestas plantilladas o clasificacion de entrada.
- Validacion offline de modelos: el paquete permite replicar exactamente resultados frente a FP32 (modo `--async-reap` bit-exacto) para pruebas de regresion numerica en pipelines de cuantizacion propios.
- Prototipado de modelos instruct de 4B en entornos con restricciones de consumo: 9,3-9,6 tok/s a 57-63 C suministrados por PCIe 3.0 x4 hacen viable una generacion de 128 tokens en unos 14 s.
- Generacion de codigo y texto tecnico en estaciones de desarrollo aisladas, aprovechando la licencia Apache 2.0 para distribuir el artefacto incorporado a un producto.
- Investigacion en cuantizacion mixta 6/8 bits: los numeros de WikiText-2 (KL 0,0247, top-1 92,9 %) sirven como linea base para comparar tecnicas de cuantizacion sobre NPU DEEPX.

## Benchmarks y rendimiento

Medidos en tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (`dx_open_llm`, compilado del codigo fuente el 2026-12-18, primera version en `v0.1.2`), prompt de 128 tokens de WikiText-2 y 128 tokens codiciosos, mediana de 3 ejecuciones en placa fria a 57-63 C. La precision se mide frente a PyTorch FP32.

| Metrica | Valor |
| --- | ---: |
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,34 tok/s (107,1 ms/tok) |
| Decode (`--async-reap`, bit-exacto vs KV FP32) | 9,42 tok/s (106,2 ms/tok) |
| Decode (`--kv-dtype int8`) | 9,63 tok/s (103,9 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, 2,18 s de carga) |
| WikiText-2 KL / top-1 (8 ventanas de 512 tokens, emulado) | 0,0247 / 92,9 % |
| Prueba en silicio (33 items, EN/KO) | 31/33 (FP32: 31/33, sin perdida) |

No se han publicado en la informacion disponible resultados de benchmarks academicos como MMLU, HumanEval o GSM8K para este paquete.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2 recomendada, interfaz PCIe 3.0 x4), con 3,35 GiB de DRAM de NPU ocupados por los 56 grafos.
- Host de referencia: Ryzen 5 9600X; no se indica RAM ni CPU minima adicional en la model card.
- No cabe en GPU de consumo: el artefacto no esta formateado para CUDA sino para DXNN/NPU; no se ofrece variante GGUF ni safetensors en el repositorio.
- Despliegue: runtime `dx-open-runtime` `v0.5.0` compilado con Rust (`cargo build --release --locked --manifest-path runtime/Cargo.toml --bin dx_open_llm`) y driver `dxm1-open`, ambos para Linux. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Tokenizacion: `pack/tokenizer.json` con libreria Python `tokenizers<1`, generando un archivo `prompt.ids` con los IDs en una linea.
- Rendimiento observado: 103,9-107,1 ms/token en decodificacion (9,34-9,63 tok/s) y 2,18 s de carga de grafos; mediciones a 57-63 C de placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia |
| --- | --- | --- | --- | --- |
| Xylolabs/Qwen3-4B-Instruct-2507-DEEPX | 4B (cuantizacion mixta 6/8 bits) | no disponible (ejemplo `--ctx 512`) | DXNN para NPU DX-M1 | Apache 2.0 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | no disponible en la informacion proporcionada | safetensors | Apache 2.0 |
| Qwen3-4B-Instruct en cuantizaciones comunitarias (4 bits, GGUF) | 4B efectivos | no disponible en la informacion proporcionada | GGUF | Apache 2.0 |

La comparativa detallada con alternativas solo es posible en terminos de licencia y base comun: el paquete DEEPX es una variante especifica de hardware del Qwen3-4B-Instruct-2507 con precision de 6/8 bits, mientras las cuantizaciones GGUF de 4 bits van orientadas a CPU/GPU. No hay datos de rendimiento de las alternativas en la informacion disponible que permitan una comparacion numerica.

## Limitaciones y advertencias

- Dependencia total de hardware DEEPX DX-M1 y del runtime `dx-open-runtime` (Linux, compilacion desde fuente); no es ejecutable en GPU o CPU.
- El modelo base Qwen3-4B-Instruct-2507 hereda sus sesgos y su riesgo de alucinacion; la model card no documenta sesgos especificos ni evaluaciones de seguridad.
- La cuantizacion mixta de 6/8 bits introduce una degradacion pequena pero medible frente a FP32 (KL 0,0247; top-1 92,9 % en WikiText-2; 31/33 en la prueba en silicio).
- Idiomas soportados no declarados; la validacion solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- El ejemplo de uso fija `--ctx 512`; la maxima longitud de contexto del paquete no se documenta, y las metricas de WikiText-2 se midieron sobre ventanas de 512 tokens.
- Soporte de tool calling, agentes y thinking no documentado en el paquete; no deberian asumirse en produccion sin prueba previa.
- Repositorio sin descargas ni likes en el momento de la ficha (0/0), creado el 2026-12-18 y actualizado el 2026-12-23; el proyecto es independiente y no cuenta con aval de DEEPX Co., Ltd.
- Licencia Apache 2.0 del modelo base; se debe revisar el archivo NOTICE antes de redistribuir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de utilidades de cuantizacion (assets y referencias): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas detalladas: BENCHMARKS.md y NOTICE en el repositorio del modelo
