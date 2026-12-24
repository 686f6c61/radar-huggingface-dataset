# Renesas/Phi-4-GGUF

## Resumen

Phi-4-GGUF es la conversion a formato GGUF del modelo Phi-4 de Microsoft, publicada por Renesas para ejecutarlo sobre la NPU NPX6 integrada en el SoC R-Car X5H de Renesas mediante su kit de desarrollo NPX_Toolkit (un fork de llama.cpp con backend de NPU). El modelo base es un transformer denso de 14.659.507.200 parametros (aproximadamente 14,7 mil millones) con licencia MIT, orientado a generacion de texto y conversacion.

El repositorio contiene unicamente el fichero FP16 GGUF (`fp16/Phi-4-F16.gguf`, unos 29,3 GB en total) convertido con `convert_hf_to_gguf.py` sin modificaciones respecto a los pesos originales de microsoft/phi-4. El archivo W8A8 que Renesas utiliza para sus mediciones no se distribuye: debe generarse localmente con la herramienta `llama-quantize` del SDK, aplicando cuantizacion Q8_0 con escalado por fila y dejando las tensores `ffn_down` en FP16.

Su relevancia es fundamentalmente de nicho: no es un lanzamiento de modelo nuevo, sino un artefacto de despliegue para hardware automotriz/embebido de Renesas. Los datos de rendimiento publicados son de un unico caso (una instancia NPX6 de 12 nucleos a 1066 MHz, batch 1), con 3,64 tokens/s en decodificacion y 135 tokens/s en prefill para una entrada de 512 tokens en precision W8A8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-4 de Microsoft); no disponible el detalle de capas y dimensiones en la informacion proporcionada |
| Parametros totales | 14.659.507.200 (14,7 mil millones) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecucion usan `-c 4096` y `llama-bench` con 2048 tokens en cache |
| Tipos de cuantizacion | FP16 (GGUF distribuido) y W8A8 (Q8_0 con escalado por fila, `ffn_down` en FP16), generada con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` |
| Idiomas soportados | No disponible (el campo de idiomas del Hub aparece vacio) |
| Licencia | MIT (heredada de microsoft/phi-4) |
| Formato de pesos | GGUF (`fp16/Phi-4-F16.gguf`); el Q8_0 row-scale se construye a partir del FP16 |

## Arquitectura y entrenamiento

El modelo subyacente es Phi-4 de Microsoft, un transformer denso de aproximadamente 14,7 mil millones de parametros. La model card de Renesas no describe la arquitectura interna, los datos de entrenamiento, el numero de tokens utilizados ni si hubo etapas de RLHF o DPO; toda esa informacion debe consultarse en la ficha de microsoft/phi-4, no en este repositorio.

La contribucion tecnica de este repositorio es el pipeline de despliegue, no el entrenamiento. Renesas proporciona un GGUF FP16 convertido con `convert_hf_to_gguf.py` sin cambios adicionales, junto con instrucciones para generar un fichero W8A8 especifico (Q8_0 con escalado por fila y `ffn_down` en FP16) que es el que se ejecuta en la NPU NPX6. El SDK NPX_Toolkit 1.0-rc5 incluye `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-quantize`. La precision FP16 no se ofrece en la NPU para este modelo porque sus pesos FP16 no caben en la memoria de la NPX; el ejemplo de ejecucion reserva `NPX_MEMORY_MB=18432` (18 GB) y activa `NPX_W8A8=1`, `-at f16` y `-fa on`.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Razonamiento, matematicas y generacion de codigo: capacidades propias del modelo base Phi-4, no detalladas en la model card de Renesas.
- Ejecucion en NPU mediante backend NPX de llama.cpp; API compatible con OpenAI a traves de `llama-server`.
- Soporte de cuantizacion W8A8 con escalado por fila para reducir el consumo de memoria en la NPU.
- Medicion de rendimiento y divergencia KL frente a CPU en F32 integrada en el SDK (`llama-bench`, `llama-perplexity --kl-divergence`).
- Capacidades multilingues, tool calling, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue de un LLM de 14,7 mil millones de parametros en la NPU de un SoC automotriz o embebido R-Car X5H: el repositorio y el SDK permiten ejecutar Phi-4 en la NPX6 sin GPU dedicada, con un consumo de memoria configurable de 18 GB en el ejemplo oficial.
- Asistentes conversacionales en cabina o sistemas empotrados: `llama-server` expone una API compatible con OpenAI, de modo que una aplicacion existente puede apuntar a la NPU cambiando la URL del endpoint.
- Evaluacion comparativa de hardware: la Renesas AI Dashboard agrupa resultados de varios modelos sobre el mismo SoC, lo que permite comparar este Phi-4 con otras alternativas desplegadas en R-Car X5H.
- Validacion de precision de cuantizacion en produccion: el SDK mide divergencia KL frente a CPU en F32 (0,013 para W8A8) y el porcentaje de mismo token top (95,7 %), util para decidir si la cuantizacion es aceptable antes de desplegar.
- Integracion en pipelines de CI sobre placa: los scripts `start-llama-bench.sh` permiten repetir las mediciones de prefill y decode en cada revision del SDK o del modelo.
- Prototipado de aplicaciones de generacion de texto en entornos con restricciones de memoria: al poder construir el Q8_0 row-scale localmente con `llama-quantize`, se ajusta el compromiso entre precision y huella de memoria en la NPU.
- Verificacion de integridad de artefactos: el repositorio publica SHA-256 del FP16, del Q8_0 row-scale y del propio SDK, lo que permite auditar las dependencias en un entorno de produccion regulado.

## Benchmarks y rendimiento

Mediciones publicadas por Renesas sobre una instancia NPX6 (12 nucleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5 y precision W8A8:

| Metrica | Valor |
|---|---|
| Decodificacion (tg64) | 3,64 tok/s |
| Prefill, prompt de 512 tokens (pp512) | 135 tok/s |
| Prefill con 2048 tokens en cache | 110 tok/s |
| Decodificacion con 2048 tokens en cache | 2,65 tok/s |
| Divergencia KL frente a CPU F32 (6 x 256 tokens) | 0,013 |
| Mismo token top | 95,7 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores miden rendimiento de inferencia y fidelidad de la cuantizacion, no capacidad del modelo. Tampoco se ofrecen datos en FP16 porque no cabe en la memoria de la NPU.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del SoC Renesas R-Car X5H, una instancia de 12 nucleos a 1066 MHz; el SDK se construyo y probo con xOS v4.32 y requiere cargar el driver de la NPU.
- Memoria: el ejemplo oficial reserva `NPX_MEMORY_MB=18432` (18 GB) para el modelo W8A8; el FP16 no cabe en la memoria de la NPX.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles en la informacion proporcionada; el repositorio esta orientado a la NPU de Renesas.
- Consumer GPU: no disponible; no se documenta ejecucion en GPU de consumo.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), que incluye `llama-cli`, `llama-server` con API compatible con OpenAI, `llama-bench` y `llama-quantize`. El GGUF es estandar, por lo que en teoria es compatible con otras herramientas de llama.cpp, aunque no se documenta ni se mide en ellas.
- Latencia y throughput: 3,64 tok/s de decodificacion y 135 tok/s de prefill (512 tokens) en W8A8; con 2048 tokens en cache bajan a 2,65 tok/s y 110 tok/s respectivamente.
- Acceso al SDK: requiere cuenta myRenesas y descarga desde el portal seguro Gen5 R-Car X5x SW AI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Renesas/Phi-4-GGUF (este) | 14,7 mil millones | No disponible | 3,64 tok/s decode, 135 tok/s prefill en NPX6 (W8A8) | MIT | Hugging Face; SDK via portal myRenesas |
| microsoft/phi-4 | 14,7 mil millones | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face |
| Otras variantes GGUF de Phi-4 | 14,7 mil millones | No disponible | No disponible | MIT | No disponible en la informacion proporcionada |
| Otros modelos del Renesas AI Dashboard | No disponible | No disponible | Comparables en el mismo SoC | No disponible | huggingface.co/spaces/Renesas/AI-Dashboard |

La unica comparativa con datos concretos disponible es la del panel de Renesas, que agrupa mediciones de varios modelos sobre el mismo R-Car X5H; no se han incluido en la informacion proporcionada las cifras de esos modelos alternativos.

## Limitaciones y advertencias

- El repositorio solo distribuye el GGUF FP16; el fichero W8A8 que Renesas mide debe generarse localmente y su resultado depende de la version de `llama-quantize` utilizada.
- La ejecucion en NPU exige el SDK propietario NPX_Toolkit, descargable unicamente con cuenta myRenesas desde un portal seguro; no es un paquete abierto en PyPI ni en GitHub.
- El rendimiento es muy bajo en terminos absolutos (3,64 tok/s en decodificacion con batch 1), adecuado para cargas interactivas ligeras pero no para generacion masiva de texto.
- Con 2048 tokens en cache el rendimiento cae (2,65 tok/s decode, 110 tok/s prefill), lo que limita el uso de prompts largos.
- No se documentan idiomas soportados, sesgos, tasas de alucinacion ni evaluaciones de seguridad en la model card; deben consultarse en la ficha de microsoft/phi-4.
- FP16 no esta soportado en la NPU para este modelo por falta de memoria, de modo que la precision efectiva en produccion es W8A8 con una divergencia KL de 0,013 y un 95,7 % de coincidencia en el token top.
- Los datos de rendimiento proceden de una unica configuracion de hardware y SDK (1.0-rc5, xOS v4.32); no hay garantia de que se mantengan en otras revisiones.
- La licencia MIT del modelo base se hereda, pero el SDK y el hardware tienen sus propias condiciones de uso que no se detallan en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y las fechas de creacion y actualizacion indicadas (diciembre de 2026) son posteriores a la fecha actual; conviene verificar la revision antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Phi-4-GGUF
- Modelo base: https://huggingface.co/microsoft/phi-4
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit
- Web de Renesas: https://www.renesas.com/en
- Productos de Renesas: https://www.renesas.com/en/products
- Microcontroladores y microprocesadores de Renesas: https://www.renesas.com/en/products/microcontrollers-microprocessors
