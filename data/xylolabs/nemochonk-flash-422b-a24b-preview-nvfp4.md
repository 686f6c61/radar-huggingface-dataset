# Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4

## Resumen

NemoChonk-Flash-422B-A24B-Preview-NVFP4 es una cuantizacion en formato NVFP4 del modelo Mistral 5 Flash Preview, un modelo de mezcla de expertos (MoE) de 422,1B parametros totales y 24,1B activos desarrollado por Mistral AI junto con NVIDIA a traves de la Nemotron Coalition. Esta version concreta la publica la comunidad Xylolabs en su repositorio de Hugging Face, manteniendo el checkpoint cuantizado a 269,85 GB repartidos en 13 shards de safetensors.

El modelo resuelve el problema de servir un modelo frontera de 422B en hardware de centro de datos limitado: al cuantizar los expertos enrutados a FP4 (E2M1) con escalas FP8 E4M3 por bloques de 16, el peso se reduce lo suficiente para caber en configuraciones de cuatro B200 o H200, manteniendo una divergencia KL media de 0,0033 frente al checkpoint nativo MXFP4+BF16.

Es relevante ahora porque Mistral 5 Flash Preview se presenta como una de las referencias abiertas en cargas agenticas y de codigo con ventana de contexto de 1M tokens y entrada multimodal (texto e imagen), y esta cuantizacion permite desplegarlo con vLLM en GPUs comerciales de datacenter sin perder fidelidad apreciable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con torre de vision |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens (cache de 0,5 GB para 32K en esta cuantizacion) |
| Tipos de cuantizacion | NVFP4 (compressed-tensors `nvfp4-pack-quantized`, group_size=16); expertos enrutados FP4 E2M1 con escalas FP8 E4M3 cada 16 elementos; resto en BF16 |
| Idiomas soportados | No disponible (ajustes medidos en ingles y coreano) |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | safetensors (13 shards, 269,85 GB) |

## Arquitectura y entrenamiento

El modelo base es una arquitectura de mezcla de expertos con 422,1B parametros totales y 24,1B activos, entrenado por Mistral AI en conjuncion con NVIDIA a traves de la Nemotron Coalition. Incluye 36 capas MoE en el tronco con 512 expertos por capa, ademas de una capa MTP (multi-token prediction) con 512 expertos y 4 bloques FFN densos. La capa de atencion emplea modulos GDP y DSA, y la torre de vision procesa entradas de imagen.

En esta cuantizacion de Xylolabs los expertos enrutados MoE (tronco y MTP) y los cuatro bloques FFN densos se almacenan en FP4 E2M1 con escalas FP8 E4M3 por grupos de 16 y escalas globales calibradas de pesos y activaciones, mientras que la torre de vision, los embeddings, la cabeza de salida, los bloques de atencion, los routers, las proyecciones latentes, las layer norms, los expertos compartidos y los pesos no experto del MTP permanecen en BF16. El modelo soporta multiples niveles de esfuerzo de razonamiento (low, high, max), con high por defecto. Los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y entrada multimodal: texto e imagen en la entrada, texto en la salida.
- Razonamiento con niveles de esfuerzo configurables: low, high y max, para intercambiar latencia por precision por peticion.
- Codigo y tareas agenticas, incluido uso de herramientas en varios pasos y tareas de horizonte largo.
- Ventana de contexto de 1M tokens, adecuada para documentos extensos y sesiones agenticas prolongadas.
- Capacidad multimodal de lectura de imagenes en la entrada mediante la torre de vision.
- Multi-token prediction (capa MTP) integrada en la arquitectura.
- Capacidad de tool calling / function calling implicita en los flujos agenticos descritos por el autor del modelo base.
- Capacidades multilingues: no disponible de forma explicita (los ajustes se evaluan en ingles y coreano).

## Casos de uso

- Copilotos de programacion de gran repositorio: con 1M tokens de contexto, el modelo puede cargar de una vez varios modulos y referencias cruzadas, manteniendo coherencia en tareas de refactorizacion extensas.
- Agentes de codigo con uso de herramientas: soporta ciclos multi-paso con tool calling y latencia reducida al tener 24,1B parametros activos, idoneo para integrarse en pipelines de CI/CD y revisiones automaticas.
- Analisis documental largo: contratos, informes o codigo fuente de cientos de miles de tokens en una sola sesion, con resumenes y busqueda semantica sin trocear en exceso.
- Atencion al cliente avanzada: conversaciones multi-turno con contexto largo y, en su nivel de esfuerzo low, respuestas rapidas para consultas simples; el nivel high se reserva para casos que requieren razonamiento.
- Procesado de capturas y documentos escaneados: la torre de vision permite extraer texto y estructura de imagenes dentro de flujos documentales agenticos.
- Despliegue de razonamiento coste/rendimiento en produccion: los niveles low/high/max permiten ajustar el coste por peticion sin cambiar de modelo.
- Investigacion en ingenieria agentica: permite experimentar con arquitecturas MoE de 422B en configuraciones de cuatro GPU H200 o B200, con cuantizacion NVFP4 y backend humming de vLLM.

## Benchmarks y rendimiento

Mediciones de Xylolabs en NVIDIA H200 frente al checkpoint nativo MXFP4 + BF16, sobre WikiText-2, Mistral v15 chat y texto retenido en ingles y coreano (ventanas de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Retenido KL | Mean KL | Wiki Top-1 | Retenido Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs W4A16_NVFP4 | 269,85 GB | 0,003742 | 0,002165 | 0,003993 | 0,003300 | 97,43 % | 97,87 % |
| Xylolabs W4A4_NVFP4 | 269,85 GB | 0,040011 | 0,013878 | 0,036830 | 0,030240 | 92,61 % | 93,90 % |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar del modelo.

## Requisitos de hardware

- Pesos completos: 269,9 GB en disco y en memoria, repartidos en 13 shards de safetensors.
- Cache KV: 0,5 GB para una ventana de 32K tokens; a 1M el consumo es proporcionalmente mayor y no cuantificado en la informacion disponible.
- Configuracion recomendada por el autor: 4 GPU B200 o H200 con el fork de vLLM de Mistral (sin flag `--quantization`); la model card del modelo base indica ademas 8xH100, 2xB200 o 2xB300.
- No cabe en GPU de consumo; requiere GPUs de centro de datos con FP4/FP8.
- Despliegue: `vllm serve Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4 --tokenizer-mode mistral --tensor-parallel-size 4 --moe-backend humming` con el fork de Mistral 5 NemoChonk Preview.
- Formatos alternativos publicados por Xylolabs: GGUF, MLX 4-bit y Tenstorrent Strata.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento de referencia |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-NVFP4 (Xylolabs) | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | HF, NVFP4, 269,85 GB | KL medio 0,0033 frente al nativo; Top-1 97,43 % / 97,87 % |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (upstream) | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | HF, MXFP4+BF16 nativo | Referencia de la comparativa anterior |
| NemoChonk-Flash-422B-A24B-Preview-GGUF | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | HF, GGUF | No disponible |
| NemoChonk-Flash-422B-A24B-Preview-MLX-4bit | 422,1B totales / 24,1B activos | 1M | Mistral 5 Ecosystem Open-Weight License | HF, MLX 4-bit | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de frontera entrenado con datos web, es esperable reproducir sesgos presentes en los datos, sin garantia por parte del autor.
- Alucinacion: el modelo base esta orientado a codigo y tareas agenticas, pero no se documentan tasas de alucinacion; el nivel de esfuerzo low incrementa el riesgo de respuestas imprecisas.
- Contexto e idioma: la ventana es de 1M tokens, pero el consumo de cache KV para contextos largos no se detalla; los ajustes de cuantizacion solo se evaluan en ingles y coreano.
- Licencia: Mistral 5 Ecosystem Open-Weight License (identificador `other` en el repo); requiere atribucion segun el fichero NOTICE y puede tener restricciones para uso comercial o redistribucion que conviene revisar en LICENSE.md.
- Uso responsable: el autor del modelo base indica que no esta disenado para diagnostico medico, asesoramiento legal u otras decisiones de alto riesgo sin revision humana.
- Cuantizacion: esta version es una cuantizacion comunitaria (Xylolabs), no oficial de Mistral; la divergencia frente al checkpoint nativo es pequena pero no nula (KL medio 0,0033 en W4A16 y 0,030 en W4A4).
- Compatibilidad: el despliegue requiere el fork de vLLM de Mistral con `--moe-backend humming`; otros backends pueden no soportar el formato `nvfp4-pack-quantized` de compressed-tensors.
- Repo pequeno en comunidad: 181 descargas y 1 like en el momento de la consulta, lo que implica menor validacion externa que el checkpoint oficial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-NVFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- GGUF: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-GGUF
- MLX 4-bit: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-MLX-4bit
- Tenstorrent Strata: https://huggingface.co/Xylolabs/NemoChonk-Flash-422B-A24B-Preview-Strata-tt-model
- Guia de Model Zoo: https://modelzoo.xylolabs.com/m/nemochonk-flash-422b-a24b-preview-nvfp4/
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
