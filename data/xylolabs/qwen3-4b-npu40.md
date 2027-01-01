# Xylolabs/Qwen3-4B-NPU40

## Resumen

Qwen3-4B-NPU40 es una compilación del decodificador de texto del modelo Qwen/Qwen3-4B (revisión `1cfa9a7208912126459214e8b04321603b3df60c`) realizada por Xylolabs mediante su herramienta xylo-npu-compiler. No se trata de un modelo nuevo entrenado desde cero, sino de los pesos del Qwen3-4B original transformados al formato propietario `.n40pack` para ejecutarse en una tarjeta NPU PCIe.

La relevancia práctica reside en el formato de despliegue: los archivos empaquetados pesan entre 3,80 GB y 4,87 GB según la combinación de precisión (W4A16, W6A16, W8A16, W8A8) y la configuración de núcleos, frente a los 26,6 GB del repositorio completo con todas las variantes. Requieren xylo-npu-runtime v0.16.0 o superior, lo que vincula su uso al ecosistema de Xylolabs.

La licencia es doble: Xylolabs Proprietary License 1.0 para los archivos compilados y los textos, y Apache 2.0 para el modelo original subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto Qwen3 (modelo base Qwen/Qwen3-4B), compilado a formato n40pack para NPU PCIe |
| Parametros totales | 4B (segun el modelo base Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | W4A16 mixed, W6A16, W8/W6A16, W8A16, W8A8 |
| Idiomas soportados | Ingles, coreano, multilingue |
| Licencia | Xylolabs Proprietary License 1.0 (archivos compilados); Apache 2.0 (modelo original) |
| Formato de pesos | n40pack (propietario de xylo-npu-compiler) |

Variantes empaquetadas disponibles:

| Archivo | Precision | Tamano |
|---|---|---:|
| `qwen3_4b_w6a16o16_global8.n40pack` | W6A16, Global8 | 3,87 GB |
| `qwen3_4b_w8w6a16o16_global8.n40pack` | W8/W6A16, Global8 | 4,36 GB |
| `qwen3_4b_w8a16o16_global8_m64_h4.n40pack` | W8A16, Global8 | 4,87 GB |
| `qwen3_4b_w8a16_4core.n40pack` | W8A16, 4-core | 4,85 GB |
| `w8a8/qwen3_4b_w8a8_4core.n40pack` | W8A8, 4-core | 4,85 GB |
| `w4a16/qwen3_4b_w4a16o16_mixedw8_s8.n40pack` | W4A16 mixed | 3,80 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-4B, un transformer de 4.000 millones de parametros cuyo decodificador de texto ha sido compilado con xylo-npu-compiler para su despliegue en una tarjeta NPU PCIe. El repositorio incluye seis configuraciones de precision que combinan cuantizacion de pesos (W4, W6, W8), activaciones de 16 u 8 bits, configuraciones `global8` y `4core`, y mezclas mixtas W4A16 con W8 selectivo, lo que permite elegir el equilibrio entre huella de memoria y fidelidad numerica.

La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. El proceso de cuantizacion y empaquetado especifico (algoritmos, calibracion, efectos sobre la precision) tampoco se describe en la model card.

## Capacidades

- Generacion de texto en ingles, coreano y otros idiomas multilingues, heredadas del modelo base Qwen3-4B.
- El pipeline declarado es text-generation; la model card no describe capacidades adicionales.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.
- La ejecucion esta condicionada a cargar los archivos `.n40pack` con xylo-npu-runtime v0.16.0 o superior.

## Casos de uso

- Inferencia en tarjeta NPU PCIe: desplegar el decodificador de texto de Qwen3-4B en hardware NPU mediante el runtime de Xylolabs, aprovechando las variantes W4A16 (3,80 GB) o W6A16 (3,87 GB) para minimizar la huella de memoria.
- Servicios multilingues en ingles y coreano: atender generacion de texto para usuarios de ambos idiomas con un modelo de 4B parametros.
- Entornos con presupuesto de memoria ajustado: seleccionar entre las seis precisiones empaquetadas segun la capacidad disponible, desde W4A16 mixed hasta W8A16 Global8.
- Evaluacion de fidelidad de cuantizacion: comparar el comportamiento de W4A16 frente a W8A8 y W8A16 sobre las mismas entradas para medir el impacto de la cuantizacion.
- Prototipado de pipelines de texto en el ecosistema Tensix BFP: integrar los `.n40pack` en aplicaciones que ya usan xylo-npu-runtime v0.16.0 o superior.
- Flujos de generacion de texto autoalojados: evitar dependencias de servicios en la nube ejecutando el modelo en una tarjeta NPU PCIe local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: tarjeta NPU PCIe compatible con xylo-npu-compiler y xylo-npu-runtime v0.16.0 o superior.
- Memoria de los pesos: entre 3,80 GB (W4A16 mixed) y 4,87 GB (W8A16 Global8); la VRAM efectiva total depende del runtime y no esta documentada.
- GPUs recomendadas: no aplica; los archivos estan compilados para NPU, no para GPU.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: xylo-npu-runtime v0.16.0 o superior; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-NPU40 | 4B | No disponible | Propietaria (compilados) + Apache 2.0 (base) | n40pack, para NPU PCIe |
| Qwen/Qwen3-4B | 4B | No disponible en la informacion proporcionada | Apache 2.0 | Pesos originales en el hub de Hugging Face |

No se han identificado en la informacion disponible otros modelos comparables empaquetados en formato `.n40pack` para la misma NPU.

## Limitaciones y advertencias

- Requiere hardware especifico (tarjeta NPU PCIe) y el runtime xylo-npu-runtime v0.16.0 o superior; no es directamente utilizable en GPU o CPU convencionales.
- No se publica el impacto de la cuantizacion en la calidad de las respuestas; las variantes W4A16 y W6A16 pueden degradar la precision respecto al modelo original.
- La licencia Xylolabs Proprietary License 1.0 restringe el uso de los archivos compilados; conviene revisar el texto completo de LICENSE y NOTICE antes de cualquier uso comercial. El modelo base subyacente es Apache 2.0.
- Solo se declaran idiomas ingreso/coreano/multilingue; no hay informacion sobre el rendimiento en castellano ni en otros idiomas concretos.
- Riesgo de alucinacion y sesgos del modelo base Qwen3-4B: no cuantificado en la informacion disponible.
- No se documentan resultados de benchmarks, por lo que no es posible verificar la fidelidad numerica frente al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad y la madurez del ecosistema son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-NPU40
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-4B/tree/1cfa9a7208912126459214e8b04321603b3df60c
- Repositorio del compilador: https://github.com/XylolabsInc/xylo-npu-compiler
