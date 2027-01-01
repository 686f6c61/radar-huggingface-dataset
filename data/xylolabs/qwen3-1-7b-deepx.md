# Xylolabs/Qwen3-1.7B-DEEPX

## Resumen

Qwen3-1.7B-DEEPX es un paquete de grafos DXNN prepulidos para el acelerador NPU DEEPX DX-M1, generados a partir del modelo Qwen/Qwen3-1.7B de Alibaba Qwen. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., dentro de su ecosistema dx-open-runtime y dx-open-suite. No se trata de un modelo nuevo entrenado desde cero, sino de una compilación cuantizada y empaquetada para ejecucion en hardware NPU de borde.

El paquete resuelve un problema concreto: llevar un modelo de 1.7B de parametros a un NPU de bajo consumo con un runtime propio (dxrt) y grafos precompilados, evitando la compilacion en el dispositivo. El pack principal combina grafos de decodificacion en W6 con grafos de prompt de 64 filas en W8, y el autor reporta 415.2 ms hasta el primer token y 23.77 tok/s de decodificacion sobre una DX-M1 M.2 por PCIe Gen3 x4.

Es relevante ahora porque muestra el patron de despliegue de LLMs en NPUs dedicados de borde, con un flujo reproducible via `hf download` y `dx_open_llm`, aunque con una ventana de contexto efectiva limitada a 1,024 tokens y una madurez todavia temprana (171 descargas, 0 likes, primera version de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) empaquetado como grafos DXNN para NPU DX-M1 |
| Parametros totales | 1.7B (modelo base Qwen/Qwen3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1,024 tokens (limite principal indicado por el autor) |
| Tipos de cuantizacion | W6 para decodificacion y W8 para grafos de prompt de 64 filas |
| Idiomas soportados | no disponibles (heredados del modelo base Qwen3-1.7B) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`graphs/`) y pack (`pack/`) con `tokenizer.json`; libreria `dxrt` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1,700 millones de parametros. Este repositorio no incluye entrenamiento propio: redistribuye el checkpoint de Qwen/Qwen3-1.7B cuantizado y compilado a grafos DXNN para el NPU DX-M1. El pack principal coloca grafos de prompt de 64 filas en W8 junto a los grafos de decodificacion en W6 dentro de `graphs/`, y las variantes `t5/` y `t5.5/` disponen de sus propios directorios `pack` y `graphs` (en esas variantes se omite la opcion `--prefill`).

No hay informacion disponible sobre tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF/DPO) en la documentacion proporcionada; esos detalles corresponden a la model card de Qwen/Qwen3-1.7B. La innovacion tecnica destacable es el propio pipeline de empaquetado para NPU de borde (proyecto tensix-bfp-gptq de Xylolabs) y la exposicion de un runtime CLI (`dx_open_llm`) con opciones de prefill, gestion de contexto, hilos, modo `--fast` y control de espera activa (`--spin-us`).

## Capacidades

- Generacion de texto en ingles y otros idiomas heredados del modelo base; el ejemplo de la model card demuestra respuesta correcta a una pregunta factual ("The capital of France is Paris.").
- El template de chat usa las etiquetas `<|im_start|>` / `<|im_end|>` y las etiquetas think propias de Qwen3 para razonamiento previo a la respuesta.
- Razonamiento, codigo y matematicas: capacidades heredadas de Qwen3-1.7B, sin evaluacion especifica publicada en este repositorio.
- Inferencia en NPU DX-M1 mediante el runtime `dxm1-open` y la libreria `dxrt`.
- Ejecucion con prompt y decodificacion separados: el pack principal admite `--prefill` con grafos de 64 filas.
- No hay informacion disponible sobre soporte de tool calling o function calling en el empaquetado.
- No hay informacion disponible sobre capacidades multimodales, vision o audio.

## Casos de uso

- Asistentes conversacionales en dispositivos de borde: con contexto de 1,024 tokens y 23.77 tok/s de decodificacion, el modelo es apto para dialogos breves en terminales industriales, kioscos o equipos empotrados que incluyan una DX-M1 y no puedan depender de la nube.
- Clasificacion y extraccion de informacion sobre textos cortos: resumenes de tickets, extraccion de campos de formularios o etiquetado de mensajes con prompts que quepan en 1,024 tokens, aprovechando la latencia estable del NPU.
- Generacion de codigo asistida en entornos aislados: autocompletado o generacion de fragmentos pequenos en estaciones de trabajo sin conexion, usando el modelo mediante `dx_open_llm` con `--max-new` acotado.
- Prototipado de pipelines de LLM sobre NPU: validar el flujo completo (descarga con `hf download`, tokenizacion con `tokenizers`, ejecucion con `dx_open_llm`) antes de portar modelos mayores a DX-M1.
- Interpretacion de comandos o respuestas en automatas de borde: turnos unicos con respuestas cortas y baja latencia, donde el limite de contexto no supone un problema.
- Evaluacion comparativa de cuantizacion W6/W8: el repositorio expone variantes `t5/` y `t5.5/` que obtuvieron 25/33 y 26/33 en un test de 33 preguntas segun el autor, util para medir el impacto de la cuantizacion en calidad.
- Punto de partida para desarrolladores que integren el runtime dx-open-suite en aplicaciones propias: el ejemplo de la model card sirve como referencia reproducible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Prompt rows | 64 |
| First token | 415.2 ms |
| Decode | 23.77 tok/s (42.07 ms/token) |
| Memoria NPU | 2.55 GiB |
| Test interno `t5.5/` | 26/33 |
| Test interno `t5/` | 25/33 |

Condiciones del benchmark: DX-M1 M.2 conectada por PCIe Gen3 x4, firmware 2.8.1 a 1,000 MHz, host Ryzen 5 9600X, `dxm1-open` 3.2.3, 128 tokens de prompt y 128 de salida, `dx-open-runtime` v0.7.4, medido el 28 de diciembre de 2026. El changelog indica una mejora en el primer token de 474.9 ms a 415.2 ms con el runtime v0.7.4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas con otros modelos.

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 (el benchmark se realizo sobre una DX-M1 M.2 por PCIe Gen3 x4, firmware 2.8.1, 1,000 MHz).
- Memoria NPU estimada: 2.55 GiB segun el benchmark del autor.
- Host probado: Ubuntu 26.04 x86-64 con AVX2/FMA; el benchmark se ejecuto en un Ryzen 5 9600X con 6 hilos (`--threads 6`).
- No cabe en GPU de consumo: el despliegue no es CUDA sino via `dxrt`/`dxm1-open`; no hay informacion sobre ejecucion en RTX 4090, A100 o H100.
- Software necesario: `dxm1-open` y `dx-open-runtime` v0.7.4 (script de instalacion prebuilt), Python con `uv` 0.14.0, `huggingface-hub` y `tokenizers<1`.
- Opciones de despliegue: `dx_open_llm` con `--pack model/pack --graphs model/graphs`, mas `--prefill --ids prompt.ids --ctx 1024 --max-new 128 --threads 6 --fast --spin-us 2000 --output out`. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 415.2 ms al primer token y 23.77 tok/s en decodificacion con prompt rows de 64.
- Tamano del repositorio: 7.0 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-DEEPX | 1.7B | 1,024 tokens (en este pack) | Grafos DXNN para NPU DX-M1 | Apache 2.0 | Hugging Face (171 descargas) |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en la informacion | Checkpoint safetensors, inferencia en GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3-1.7B-DEEPX `t5/` | 1.7B | No disponible en la informacion | Grafos DXNN, sin prefill | Apache 2.0 | Incluido en el mismo repositorio |
| Qwen3-1.7B-DEEPX `t5.5/` | 1.7B | No disponible en la informacion | Grafos DXNN, sin prefill | Apache 2.0 | Incluido en el mismo repositorio |

No hay informacion disponible sobre otros empaquetados de Qwen3-1.7B para NPUs competidores (por ejemplo, de Intel, Rockchip o Hailo) en la documentacion proporcionada.

## Limitaciones y advertencias

- Contexto limitado: el autor indica que el limite principal es de 1,024 tokens, muy por debajo de la ventana tipica del modelo base Qwen3-1.7B.
- Requiere hardware especifico: solo ejecuta sobre NPU DX-M1 con `dxrt`/`dxm1-open`; no es un checkpoint portable a llama.cpp, vLLM u Ollama.
- Host de referencia restringido: el flujo de instalacion se documenta solo para Ubuntu 26.04 x86-64 con AVX2/FMA.
- Cuantizacion W6/W8: la calidad del modelo cuantizado puede diferir del Qwen3-1.7B original; los tests internos publicados (`t5/` 25/33, `t5.5/` 26/33) indican margen de error y no equivalen a benchmarks estandar.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual ni de seguridad en la informacion disponible.
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Idiomas: la model card no detalla idiomas soportados; debe asumirse lo que ofrezca Qwen3-1.7B, sin garantia especifica para este empaquetado.
- Licencia Apache 2.0 heredada de Qwen3-1.7B, con archivo NOTICE; el proyecto se declara no afiliado a DEEPX Co., Ltd. y las marcas DEEPX/DX-M1 pertenecen a esa empresa.
- Madurez temprana: 171 descargas, 0 likes, creado el 14 de diciembre de 2026 y actualizado el 31 de diciembre de 2026; conviene revisar el changelog antes de fijar versiones.
- No hay informacion disponible sobre tool calling, agentes o ejecucion multi-turno larga, por lo que no debe asumirse su funcionalidad en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Run guide del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-1.7b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime dx-open-runtime v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Benchmarks (referenciado en la model card): BENCHMARKS.md
