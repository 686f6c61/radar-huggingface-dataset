# Xylolabs/LFM3-VL-2B-Vision-DX-M1

## Resumen

LFM3-VL-2B-Vision-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 publicado por Xylolabs que contiene la torre de vision (vision tower) y el proyector multimodal del modelo LiquidAI/LFM3-VL-2B, orientado a aceleradores DEEPX DX-M1. No es un modelo de lenguaje completo: es un componente de vision optimizado para NPU que codifica imagenes de 384x384 en 144 embeddings de 2048 dimensiones, pensado para ejecutarse junto al paquete de lenguaje LFM3-VL-2B-DEEPX del mismo autor.

El pack ocupa 0.2 GB en el repositorio y 0.178 GiB de memoria residente en la DX-M1, distribuido en 59 grafos con S=16. La relevancia actual reside en que permite desplegar inferencia multimodal sobre hardware de borde (edge) con NPU dedicada, con una latencia medida de 879.24 ms por imagen a 384x384 (186.73 ms en firmware NPU) y una fidelidad de embeddings de 0.996611 de similitud coseno media frente a FP32.

La libreria de ejecucion es dxrt, con runtime C++ abierto (dx-open-runtime) y un flujo de compilacion documentado. La licencia es la LFM Open License v1.0 heredada del modelo base, y el proyecto se declara independiente de DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision + proyector multimodal del modelo base LiquidAI/LFM3-VL-2B, cuantizados a INT8 en formato DXNN v9 |
| Parametros totales | No disponible (el repositorio contiene pesos cuantizados de la torre de vision, no el modelo completo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | DXNN v9 (pack de grafos para DEEPX DX-M1); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete corresponde a la torre de vision y al proyector multimodal del modelo LFM3-VL-2B de LiquidAI, convertidos a un pack DXNN v9 de precision INT8 para ejecucion en NPU DEEPX DX-M1. La entrada es un tensor de parches de forma [576, 768], que corresponde a una imagen RGB de 384x384 con tamano de parche 16. La salida son 144 embeddings de 2048 dimensiones. El pack se compone de 59 grafos con S=16 y consume 0.178 GiB de memoria residente en la NPU.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la informacion proporcionada: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones de entrenamiento. La cuantizacion se ha realizado con la herramienta Tensix BFP GPTQ de Xylolabs (segun la referencia al repositorio tensix-bfp-gptq en los assets de la model card), pero no se detallan hiperparametros ni metodologia mas alla de la precision INT8 y la fidelidad medida frente a FP32.

## Capacidades

- Codificacion de imagenes: transforma imagenes RGB de 384x384 en 144 embeddings de 2048 dimensiones.
- Compatibilidad multimodal: disenado para alimentar al modelo de lenguaje LFM3-VL-2B-DEEPX y habilitar inferencia vision-lenguaje en el mismo hardware.
- Ejecucion en NPU de borde: orientado a aceleradores DEEPX DX-M1 en formato M.2 con PCIe Gen3 x4.
- Runtime abierto: se compila contra dx-open-runtime en C++20 con OpenMP.
- Fidelidad numerica: similitud coseno media de 0.996611 frente a FP32 en 4 imagenes de validacion de COCO.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues propias: esas funciones residen en el modelo de lenguaje complementario.

## Casos de uso

- Vision por computador en dispositivos de borde: el pack se ejecuta en una NPU DX-M1 de bajo consumo y permite procesar imagenes de 384x384 a 1.14 imagenes/s, adecuado para inspeccion industrial o vigilancia donde no hay GPU disponible.
- Asistentes multimodales embebidos: combinado con LFM3-VL-2B-DEEPX, permite construir un asistente que responde preguntas sobre imagenes en hardware empotrado, con la torre de vision ocupando solo 0.178 GiB de memoria NPU.
- Clasificacion y recuperacion de imagenes: los embeddings de 2048 dimensiones pueden indexarse para busqueda por similitud o alimentar clasificadores ligeros en el propio dispositivo.
- Pipelines de robotica o automocion: la latencia de 879.24 ms por imagen (186.73 ms en firmware NPU) encaja en tareas de percepcion de baja frecuencia donde se prioriza el consumo y la integracion en NPU.
- Procesamiento de documentos escaneados: la codificacion de imagenes a embeddings permite extraer representaciones para tareas de OCR o comprension de documentos en entornos sin conexion.
- Prototipado e investigacion en hardware NPU: el runtime abierto y el flujo de compilacion documentado permiten evaluar y extender el pipeline de vision sobre DX-M1 sin depender de SDK propietarios.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `lfm3vl_vit` sobre `dxm1-open 3.0.0`, en 4 imagenes de validacion de COCO (384x384, 10 ejecuciones cronometradas):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 0.178 GiB (59 grafos S = 16) |
| Latencia de codificacion de imagen (384x384) | 879.24 ms wall (186.73 ms en firmware NPU) |
| Throughput | 1.14 imagenes/s |
| Similitud coseno de embeddings (4 imagenes) frente a FP32 | 0.996611 media (0.995032-0.997674 por imagen) |

No se han publicado resultados de benchmarks de tareas de vision-lenguaje (VQA, MMMU, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2 con PCIe Gen3 x4, firmware 2.7.6.
- Memoria NPU: 0.178 GiB residentes para la torre de vision.
- Host de referencia: Ryzen 5 9600X; no se especifican requisitos minimos de CPU ni RAM del host.
- No cabe en GPU consumer: el pack DXNN v9 esta compilado especificamente para la NPU DX-M1 y no es compatible con CUDA, ROCm ni Metal.
- Despliegue: dxrt como libreria de ejecucion y dx-open-runtime (checkout 47ddb0f) con compilacion en C++20 y OpenMP; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 879.24 ms por imagen a 384x384 y 1.14 imagenes/s en el hardware de referencia.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros paquetes de vision para DX-M1 ni de torres de vision comparables en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo contiene la torre de vision y el proyector multimodal; no genera texto por si mismo y requiere LFM3-VL-2B-DEEPX para completar el pipeline multimodal.
- Dependencia de hardware: disenado exclusivamente para DEEPX DX-M1; no es ejecutable en GPU ni CPU sin recompilacion o conversion.
- Resolucion fija: la entrada documentada es 384x384 RGB con parche de 16; no se especifica soporte para otras resoluciones.
- Perdida de precision por cuantizacion: la similitud coseno media frente a FP32 es 0.996611, con un minimo de 0.995032 por imagen; puede degradar tareas sensibles a matices visuales finos.
- Licencia LFM Open License v1.0: existen restricciones de uso comercial que deben revisarse en el archivo LICENSE y NOTICE antes de desplegar en produccion.
- Sesgos y alucinacion: no hay informacion sobre sesgos del modelo base ni evaluaciones de robustez en la informacion disponible.
- Idiomas: no disponibles; el componente de vision no tiene capacidades linguisticas propias.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Paquete de lenguaje complementario: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm3-vl-2b-vision-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
