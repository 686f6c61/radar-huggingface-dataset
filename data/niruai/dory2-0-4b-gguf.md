# niruai/Dory2.0-4B-GGUF

## Resumen

Dory2.0-4B-GGUF es la conversión cuantizada en formato GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B, publicado por el laboratorio independiente NIRU AI (India) para su ejecución en llama.cpp y herramientas compatibles con GGUF. El modelo base es un híbrido "looped" (recurrente latente) de NVIDIA que combina bloques Gated-DeltaProduct con atención, con 4.116.202.816 parámetros totales y un contexto de hasta 256K tokens.

La particularidad técnica de Dory2.0 es que un bloque recurrente compartido se ejecuta entre 1 y 4 veces por petición, intercambiando cómputo adicional por precisión sin aumentar el número de parámetros. Esto lo hace apto para despliegue en dispositivos con recursos limitados (edge AI), aunque requiere una build de llama.cpp con soporte específico para la arquitectura dory2.

Este repositorio aporta cuatro cuantizaciones K-quant (Q8_0, Q6_K, Q5_K_M y Q4_K_M) obtenidas directamente del GGUF BF16 de NVIDIA mediante llama-quantize, con tamaños que van de 2,69 GB a 4,39 GB. Es relevante porque permite ejecutar un modelo de 4B con contexto muy largo en hardware de consumo, si bien la información disponible sobre benchmarks es escasa y el modelo es únicamente en inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida looped (recurrente latente): Gated-DeltaProduct + atención, con bloque recurrente compartido ejecutado 1-4 veces |
| Parámetros totales | 4.116.202.816 (~4,12B) |
| Parámetros activos | No disponible (no es MoE; el bloque recurrente se reutiliza, no se selecciona) |
| Longitud de contexto | Hasta 256K tokens (según model card del modelo base) |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M (K-quants, sin importance matrix) |
| Idiomas soportados | Inglés (en) |
| Licencia | OpenMDW-1.1 (license: other, license_name: openmdw-1.1) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Dory2.0-4B emplea una arquitectura híbrida denominada "looped" o de recurrencia latente: un bloque compartido con capas Gated-DeltaProduct combinadas con atención se ejecuta entre 1 y 4 veces por petición, de modo que el modelo puede gastar más cómputo en cada token sin añadir parámetros. El número de bucles se controla mediante el override `dory2.num_loops` en llama.cpp (1 = mínimo cómputo, 2 = valor recomendado por defecto, 4 = máxima precisión). Sin el override, el comportamiento es de 1 bucle.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Las cuantizaciones de este repositorio se generaron directamente desde el GGUF BF16 de NVIDIA con llama-quantize (fork con soporte dory2, revisión c7a20095) y no incluyen entrenamiento adicional ni evaluación más allá de un smoke test en GPU con llama-cli.

## Capacidades

- Generación de texto en inglés con modo conversacional y de chat.
- Razonamiento multi-paso, incluyendo problemas aritméticos y de razonamiento paso a paso (el prompt de ejemplo del autor es "What is 17 times 23? Think step by step.").
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones multi-turno.
- Ejecución en CPU y con offloading a GPU en llama.cpp; compatible con llama-server, LM Studio y Ollama (importación GGUF) siempre que la build soporte dory2.
- Control ajustable de cómputo por token mediante el número de bucles (1-4), permitiendo trade-off entre velocidad y precisión.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente conversacional local en portátiles: con la cuantización Q4_K_M (2,69 GB) el modelo cabe en un portátil con 8 GB de RAM y ofrece respuestas de chat en inglés sin conexión, usando llama.cpp o LM Studio.
- Procesamiento de documentos largos en edge: el contexto de hasta 256K tokens permite resumir o responder preguntas sobre contratos, informes o libros completos en dispositivos sin GPU dedicada.
- Razonamiento paso a paso en dispositivos móviles: el prompt de ejemplo del autor muestra su uso para resolver operaciones aritméticas o problemas lógicos con `--override-kv dory2.num_loops=int:2`, equilibrando precisión y latencia.
- Integración en pipelines de agentes conversacionales: mediante llama-server se expone una API compatible con endpoints HTTP que puede integrarse en flujos de chat multi-turno con contexto extenso.
- Prototipado de aplicaciones de IA en hardware de bajo coste: el rango de cuantizaciones (2,69 GB a 4,39 GB) permite desplegar en Raspberry Pi, mini-PC o teléfonos con 8-16 GB de RAM.
- Evaluación de arquitecturas híbridas recurrente-atención: investigadores pueden comparar el efecto del número de bucles (1 vs 2 vs 4) sobre calidad y throughput sin cambiar de modelo.
- Chat offline en entornos con restricciones de privacidad: al ejecutarse localmente con llama.cpp, no requiere enviar datos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de este repositorio remite a la model card del modelo base de NVIDIA para benchmarks y ajustes de muestreo, pero esos datos no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente el tamaño del archivo más 1-2 GB para la ventana de contexto. Con Q4_K_M (2,69 GB) se necesitan ~4-5 GB; con Q8_0 (4,39 GB), ~6-7 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica que funciona en CPU y que el offloading a GPU funciona si la build de llama.cpp lo incluye. Por tamaño, cabe en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100 con holgura.
- GPU de consumo: sí, cabe en cualquier GPU con 8 GB o más de VRAM usando Q4_K_M o Q5_K_M; con Q8_0 se recomienda 8-12 GB.
- Opciones de despliegue: llama.cpp (build con soporte dory2, rama `nemotron-academia` de `shan18/llama.cpp` fijada a `c7a2009584dce855eb7dece379010e89f1ceb521`), llama-cli, llama-server, LM Studio y Ollama (importación GGUF). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles. El autor advierte que el número de bucles afecta a velocidad y calidad, y que sin el override se obtiene comportamiento de 1 bucle (más rápido, menor precisión).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Dory2.0-4B-GGUF (este) | ~4,12B | Hasta 256K | Inglés | OpenMDW-1.1 | GGUF | Arquitectura looped híbrida; requiere build dory2 |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF (base) | ~4,12B | Hasta 256K | Inglés | OpenMDW-1.1 | GGUF (BF16) | Modelo original de NVIDIA sin cuantizar |
| Alternativas de 4B en GGUF | No disponible | No disponible | No disponible | No disponible | GGUF | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada; la única referencia clara es el modelo base de NVIDIA del que derivan estas cuantizaciones.

## Limitaciones y advertencias

- Solo inglés: el modelo no soporta otros idiomas según los metadatos y la model card.
- Requiere una build específica de llama.cpp con soporte dory2; hasta que el soporte se integre en una release oficial (PR #32766), hay que usar la rama `nemotron-academia` de `shan18/llama.cpp` fijada a la revisión c7a2009584dce855eb7dece379010e89f1ceb521. Si la carga falla, actualizar a una build con dory2.
- Sin el override `dory2.num_loops`, el modelo opera con 1 bucle, lo que reduce la precisión respecto al valor recomendado (2) o máximo (4).
- Cuantización comunitaria: no hay entrenamiento adicional ni evaluación más allá de un smoke test en GPU con llama-cli; la calidad de las cuantizaciones no está validada con benchmarks.
- Las cuantizaciones sub-Q4 (Q3/IQ3/Q2/IQ2/IQ1) aún no están disponibles en el repositorio; el autor indica que se añadirán más adelante.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de 4B, es esperable una tasa mayor que en modelos de mayor tamaño, pero no hay datos que lo confirmen.
- Licencia OpenMDW-1.1: es una licencia "other" que debe revisarse antes de uso comercial; la model card no detalla restricciones específicas más allá de mantener la misma licencia que el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/niruai/Dory2.0-4B-GGUF
- Modelo base (NVIDIA): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Licencia OpenMDW-1.1 (enlace de la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp con soporte dory2: rama `nemotron-academia` de `shan18/llama.cpp`, revisión c7a2009584dce855eb7dece379010e89f1ceb521 (PR #32766 de llama.cpp)
