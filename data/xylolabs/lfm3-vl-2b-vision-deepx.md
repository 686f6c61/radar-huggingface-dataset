# Xylolabs/LFM3-VL-2B-Vision-DEEPX

## Resumen

LFM3-VL-2B-Vision-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 publicado por Xylolabs para la torre de vision y el proyector multimodal del modelo LiquidAI/LFM3-VL-2B (revision `2c4698d322e0`). No es un modelo completo, sino un componente de inferencia optimizado para los aceleradores NPU DEEPX DX-M1, ejecutable mediante el runtime abierto `dx-open-runtime`.

El paquete codifica imagenes de 384x384 en 144 embeddings de vision de 2048 dimensiones, consumiendo 0,178 GiB de memoria residente en la NPU DX-M1. Esta disenado para convivir en el mismo dispositivo con el paquete de lenguaje LFM3-VL-2B-DEEPX, habilitando pipelines multimodales de vision-lenguaje completamente en el borde (edge).

Su relevancia radica en que demuestra la viabilidad de desplegar modelos de vision-lenguaje de 2B parametros en hardware NPU de bajo consumo, con una latencia de codificacion de imagen de 879,24 ms en pared (186,73 ms en firmware NPU) y una fidelidad numerica frente a FP32 de 0,996611 de similitud coseno media.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Torre de vision + proyector multimodal (modelo base LFM3-VL-2B, arquitectura no detallada en la informacion disponible) |
| Parametros totales | No disponible (el paquete cuantizado ocupa 0,2 GB en el repositorio; el modelo base es de 2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible |
| Licencia | LFM Open License v1.0 (`lfm1.0`, licencia "other") |
| Formato de pesos | DXNN v9 (paquete propietario DEEPX; 59 grafos `S = 16`) |

## Arquitectura y entrenamiento

El paquete contiene la torre de vision y el proyector multimodal del modelo LFM3-VL-2B, cuantizados a INT8 y compilados en 59 grafos DXNN v9 con `S = 16` para su ejecucion en NPUs DEEPX DX-M1. La entrada es un tensor de parches de forma `[576, 768]` correspondiente a una imagen RGB de 384x384 con tamano de parche 16, y la salida son 144 embeddings de vision de dimension 2048.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base (datos, tokens, RLHF/DPO) ni sobre innovaciones tecnicas especificas del modelo original. La innovacion del paquete es la cuantizacion INT8 con compilacion a grafos DXNN para NPU, que logra una similitud coseno media de 0,996611 frente a FP32 en 4 imagenes de validacion COCO, con un rango por imagen de 0,995032 a 0,997674.

## Capacidades

- Codificacion de imagenes RGB de 384x384 en 144 embeddings de vision de 2048 dimensiones.
- Extraccion de caracteristicas visuales para pipelines multimodales de vision-lenguaje.
- Ejecucion en NPU DEEPX DX-M1 con runtime abierto `dx-open-runtime`.
- Integracion con el paquete de lenguaje LFM3-VL-2B-DEEPX para inferencia multimodal completa en el borde.
- Cuantizacion INT8 con fidelidad numerica alta frente a FP32 (similitud coseno media 0,996611).
- No se dispone de informacion sobre soporte de tool calling, agentes, capacidades multilingues ni modos especiales en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en el borde: el paquete codifica imagenes de 384x384 en 144 embeddings en 0,178 GiB de memoria NPU, adecuado para dispositivos con NPU DX-M1 que necesitan analisis de imagenes sin conexion a la nube.
- Pipelines de vision-lenguaje embebidos: combinado con LFM3-VL-2B-DEEPX, permite generar descripciones o responder preguntas sobre imagenes directamente en el dispositivo, con una latencia de codificacion de imagen de 879,24 ms en pared.
- Control de calidad industrial: la codificacion de imagenes a 1,14 imagenes/s en DX-M1 permite inspeccionar productos en cadenas de produccion con un throughput suficiente para lineas de baja velocidad.
- Asistentes de accesibilidad en dispositivos: un dispositivo con NPU DX-M1 puede describir escenas o leer texto en imagenes para usuarios con discapacidad visual, ejecutando el modelo localmente sin enviar datos a servidores externos.
- Sistemas de vigilancia o monitorizacion con privacidad: el procesamiento local de imagenes en la NPU evita la transmision de video o fotografias a la nube, cumpliendo requisitos de privacidad en entornos sensibles.
- Prototipado de aplicaciones multimodales en hardware DEEPX: el paquete permite a desarrolladores evaluar el rendimiento de LFM3-VL-2B en NPUs DX-M1 antes de comprometerse con un despliegue en produccion, usando el runtime abierto `dx-open-runtime`.

## Benchmarks y rendimiento

Medido en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `lfm3vl_vit` sobre `dxm1-open 3.0.0`, en 4 imagenes de validacion COCO (384x384, 10 ejecuciones cronometradas):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 | 0,178 GiB (59 grafos `S = 16`) |
| Latencia de codificacion de imagen (384x384) | 879,24 ms en pared (186,73 ms en firmware NPU) |
| Throughput | 1,14 imagenes/s |
| Similitud coseno de embeddings (4 imagenes) vs FP32 | 0,996611 media (0,995032-0,997674 por imagen) |

No se han publicado resultados de benchmarks del modelo base LFM3-VL-2B (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria NPU estimada: 0,178 GiB residentes en DX-M1 para la torre de vision y el proyector.
- GPU/NPU recomendadas: DEEPX DX-M1 (M.2, PCIe Gen3 x4, firmware 2.7.6), con runtime `dxm1-open 3.0.0`.
- No cabe en GPU consumer convencional: el paquete esta compilado en formato DXNN v9 especifico para NPUs DEEPX DX-M1 y no es ejecutable en GPUs NVIDIA/AMD ni en CPU sin el runtime correspondiente.
- Opciones de despliegue: `dx-open-runtime` (runtime abierto de Xylolabs), compilando `src/lfm3vl_vit.cpp` con `g++ -O3 -std=c++20 -march=native -fopenmp`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 879,24 ms en pared por imagen de 384x384 (186,73 ms en firmware NPU), 1,14 imagenes/s en DX-M1 M.2.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. El paquete es especifico para NPUs DEEPX DX-M1 y no hay datos de alternativas equivalentes (otras cuantizaciones del mismo modelo base u otros paquetes de vision para DX-M1) en la informacion disponible.

## Limitaciones y advertencias

- El paquete solo contiene la torre de vision y el proyector multimodal; no incluye el modelo de lenguaje completo. Para inferencia multimodal completa es necesario combinarlo con LFM3-VL-2B-DEEPX.
- Dependencia de hardware propietario: solo funciona en NPUs DEEPX DX-M1 con el runtime `dx-open-runtime` y firmware 2.7.6; no es portable a otras plataformas.
- Licencia LFM Open License v1.0: es necesario revisar los terminos de la licencia para uso comercial, ya que se clasifica como "other" y no como licencia permisiva estandar.
- Resolucion de imagen fija: el paquete esta disenado para imagenes de 384x384 con tamano de parche 16; no se dispone de informacion sobre soporte de otras resoluciones.
- Riesgo de alucinacion: no se dispone de informacion especifica sobre el comportamiento del modelo base en tareas generativas; el paquete solo realiza codificacion visual.
- Idiomas soportados: no disponible en la informacion proporcionada.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- Fidelidad numerica: la similitud coseno media frente a FP32 es 0,996611, con un minimo de 0,995032; puede haber degradacion en tareas sensibles a pequenas diferencias numericas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-VL-2B-Vision-DEEPX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/tree/2c4698d322e04fd09df81e41d9a21dbe88b438ea
- Paquete de lenguaje complementario: https://huggingface.co/Xylolabs/LFM3-VL-2B-DEEPX
- Runtime abierto: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: LICENSE (en el repositorio de Hugging Face)
- Aviso legal: NOTICE (en el repositorio de Hugging Face)
- Benchmarks detallados: BENCHMARKS.md (en el repositorio de Hugging Face)
