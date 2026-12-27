# Xylolabs/Qwen3-4B-Instruct-2507-DEEPX

## Resumen

Qwen3-4B-Instruct-2507-DEEPX es una version cuantizada de Qwen/Qwen3-4B-Instruct-2507 preparada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. El modelo empaqueta la red como grafos DXNN de 6 y 8 bits (56 grafos en total: `l00_qkv`, 36 bloques transformer fusionados y 19 fragmentos de LM-head) que permanecen residentes en 3,35 GiB de DRAM de la NPU sin intercambios de bancos.

Se trata de una orientacion a inferencia en el borde: no es un modelo nuevo ni un reentrenamiento, sino un artefacto de despliegue para hardware acelerador especifico. Su relevancia actual radica en que demuestra la ejecucion completa de un modelo de 4.000 millones de parametros dentro de una tarjeta M.2 de bajo consumo, con decodificacion de aproximadamente 9,3-9,6 tokens por segundo y una fidelidad frente a FP32 documentada (KL de 0,0247 en WikiText-2).

El artefacto mantiene la licencia Apache 2.0 del modelo base y se publica como proyecto comunitario independiente, sin afiliacion con DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) exportado a grafos DXNN; 36 bloques fusionados + `l00_qkv` + 19 fragmentos de LM-head |
| Parametros totales | 4B (heredados de Qwen/Qwen3-4B-Instruct-2507; numero exacto no disponible) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion del artefacto (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | Mezcla de 6 y 8 bits (grafos DXNN); KV cache configurable en FP32 o int8 |
| Idiomas soportados | No disponibles (la model card cita una comprobacion de respuestas en EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN en `model/graphs` + pack en `model/pack` (tokenizer y metadatos); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia Qwen3 en variante Instruct (2507), con 4.000 millones de parametros. Xylolabs no reentrena ni ajusta el modelo: toma un commit concreto (`cdbee75f17c0`) del modelo base y lo compila en 56 grafos DXNN. La red se descompone en `l00_qkv` para la primera capa, 36 bloques transformer fusionados que agrupan las operaciones de atencion y feed-forward, y 19 fragmentos de LM-head. Los pesos se cuantizan en una mezcla de 6 y 8 bits, lo que permite que todos los grafos convivan en 3,35 GiB de memoria de la NPU.

La innovacion tecnica principal es de despliegue, no de entrenamiento: la persistencia total de los grafos en DRAM evita cualquier intercambio de bancos durante la inferencia, a costa de un tiempo de carga inicial de 2,18 segundos. El runtime `dx-open-runtime` ofrece modos como `--fast`, `--async-reap` (comparacion bit-exacta frente a KV en FP32) y `--kv-dtype int8`. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens vistos ni el uso de RLHF/DPO en esta ficha.

## Capacidades

- Generacion de texto en modo Instruct (chat multi-turno con etiquetas de chat tipo `im_start`/`im_end`).
- Razonamiento, generacion de codigo, matematicas y tareas de conocimiento general propias de Qwen3-4B-Instruct-2507 (no se detallan en el artefacto).
- Decodificacion autoregresiva con KV cache configurable (FP32 o int8).
- Ejecucion totalmente autonomica en NPU DX-M1 sin dependencia de GPU durante la inferencia.
- Compresion del LM-head de 19 fragmentos que permite mantener la totalidad de la red en memoria.
- Comprobacion cualitativa en el dispositivo con 33 preguntas en ingles y coreano (31/33 aciertos, mismo resultado que FP32).
- Soporte de tool calling, agentes, thinking mode o multimodalidad: no disponible en la informacion del artefacto (corresponderia al modelo base).

## Casos de uso

- Inferencia en el borde con requisitos de baja potencia: el modelo cabe en 3,35 GiB de DRAM de una NPU DX-M1 y ofrece alrededor de 9,5 tok/s, adecuado para asistentes locales en hardlyware dedicado.
- Asistentes conversacionales en ingles o coreano en dispositivos con contextos moderados (512 tokens en el ejemplo), donde el coste por consulta en una NPU dedicada es menor que el de un servidor con GPU.
- Clasificacion, resumen y redaccion en entornos aislados sin acceso a la nube, aprovechando que el runtime y los grafos son autosuficientes.
- Integracion en automatizaciones de CI o scripting de agentes de codigo mediante el prompt de inicio rapido y el CLI `dx_open_llm`, demostrando despliegues reproducibles.
- Prototipado de hardware DEEPX para evaluar fidelidad de cuantizacion: las metricas de KL y las comprobaciones bit-exactas permiten validar la pipeline antes de pasar a produccion.
- Investigacion en tecnicas de cuantizacion mixta 6/8 bits, usada como referencia comparativa frente a ejecuciones en GPU con llama.cpp o vLLM.
- Despliegue de demos interactivas locales sin GPU, apropiado para demostraciones en entornos de tarjeta M.2 con consumo reducido.

## Benchmarks y rendimiento

Metricas publicadas por el autor, medidas en una DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens generados en modo greedy, mediana de 3 ejecuciones en frio a 57-63 C:

| Metrica | Valor |
|---|---:|
| Decode (`--fast --spin-us 2000`, KV FP32) | 9,34 tok/s (107,1 ms/tok) |
| Decode (`--async-reap`, bit-exacto frente a KV FP32) | 9,42 tok/s (106,2 ms/tok) |
| Decode (`--kv-dtype int8`) | 9,63 tok/s (103,9 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, 2,18 s de carga) |
| WikiText-2 KL / top-1 (8 ventanas de 512 tokens) | 0,0247 / 92,9 % |
| Comprobacion en silicio (33 items, EN/KO) | 31/33 (FP32: 31/33, sin perdida) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/NPU: 3,35 GiB de DRAM persistente en la NPU DX-M1 para los 56 grafos DXNN; no se requiere memoria de GPU dedicada.
- Hardware recomendado: tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4) en un host x86-64 con AVX2/FMA; sistema de referencia Ubuntu 26.04 con controlador `dxm1-open`.
- No es ejecutable en GPU consumer directamente: el formato de pesos DXNN es especifico de la NPU. Para GPU seria necesario recurrir al modelo base en formato safetensors/GGUF.
- Despliegue: `dx-open-runtime` v0.7.2 (comandos `dx_open_llm`, `install.sh`), con dependencias `uv` y `huggingface-hub` para descarga y tokenizacion.
- Latencia y throughput: aproximadamente 104-107 ms por token y 9,3-9,6 tok/s en decodificacion, segun el modo de KV y de gestion de colas; carga inicial de 2,18 s.
- Espacio en disco: tamano del repo de 4,4 GB para los grafos y el pack.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507-DEEPX | 4B | No disponible | Mixta 6/8 bits DXNN | Apache 2.0 | NPU DEEPX DX-M1 |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | FP16/BF16 safetensors | Apache 2.0 | GPU NVIDIA/AMD o CPU |
| Qwen3-4B-Instruct-2507 en GGUF | 4B | No disponible | 4-8 bits GGUF | Apache 2.0 | CPU/GPU con llama.cpp |

El artefacto DEEPX conserva las mismas capacidades semantica y licencia del Qwen3-4B base, pero restringe el despliegue a la NPU DX-M1 y sustituye el formato estandar por grafos DXNN. No se dispone de cifras de rendimiento comparativas con las otras variantes dentro de la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta empaquetado exclusivamente para la NPU DX-M1 con `dx-open-runtime`; no puede cargarse con vLLM, llama.cpp, Ollama ni transformers sin reconvertir al modelo base.
- La calidad frente a FP32 no es identica: el KL de 0,0247 en WikiText-2 y el 92,9 % de top-1 indican degradacion pequena pero medible.
- Rendimiento de 9,3-9,6 tok/s: insuficiente para aplicaciones interactivas de baja latencia en produccion que requieran >20 tok/s.
- La comprobacion en silicio se limita a 33 preguntas en ingles y coreano; el soporte multilingue amplio queda fuera del alcance de la validacion documentada.
- El ejemplo publica `--ctx 512`, por lo que el contexto maximo efectivo del artefacto no esta documentado.
- Repositorio recien creado (18 de diciembre de 2026) con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni comunidad.
- Dependencia de versiones concretas del runtime (`dx-open-runtime` v0.7.2) y de un commit concreto del modelo base (`cdbee75f17c0`).
- Proyecto comunitario independiente; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd. y no existe respaldo oficial.
- Riesgo de alucinacion inherente al modelo base de 4B, no mitigado por la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Instruct-2507-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Repositorio del runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalacion (v0.7.2): https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.2/scripts/install.sh
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face del modelo
- Licencia: LICENSE y NOTICE en el repositorio de Hugging Face del modelo
