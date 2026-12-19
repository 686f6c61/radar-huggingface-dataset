# Xylolabs/A.X-3.1-Light-Mobilint-MLA100

## Resumen

A.X-3.1-Light-Mobilint-MLA100 es un paquete cuantizado del modelo de lenguaje skt/A.X-3.1-Light (7,26B parametros) preparado por Xylolabs para ejecutarse sobre la NPU Mobilint MLA100 (plataforma ARIES). El modelo base es un LLM soberano coreano desarrollado integramente por SK Telecom (SKT), entrenado desde cero sobre 1,65 billones de tokens con enfasis en coreano y capacidad multilingue (coreano e ingles).

El paquete no es un modelo nuevo sino una distribucion optimizada: las proyecciones lineales y la LM head se ejecutan en la NPU repartidas en cuatro bancos DDR, mientras que los embeddings en BF16, las normas, RoPE, SwiGLU y la atencion permanecen en el host. Se distribuye en formato propietario `.mxqpack` con cuantizaciones W4A8 y W8A8, y requiere el runtime `aries-open-runtime` junto con el compilador `mxcc`.

Es relevante porque demuestra la viabilidad de desplegar un LLM de 7B en hardware NPU de bajo consumo con cuantizacion agresiva (W4A8) manteniendo coherencia greedy entre variantes, y porque ofrece una alternativa de inferencia local en coreano e ingles fuera del ecosistema GPU tradicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama), 32 capas, 32 KV-heads, hidden dim 4096, FFN dim 10880 |
| Parametros totales | 7,26B (modelo base); el bundle cuantizado ocupa 4,52 GB (W4A8) o 7,74 GB (W8A8) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | W4A8 (lineales W4A8, head W8A8) y W8A8 (lineales y head) |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache-2.0 (heredada de skt/A.X-3.1-Light) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint para NPU MLA100); repo de 16,8 GB con multiples variantes |

## Arquitectura y entrenamiento

El modelo base A.X-3.1-Light es un transformer denso de 7B con 32 capas, 32 cabezas KV, dimension oculta de 4096 y dimension FFN de 10880. Fue entrenado desde cero por SK Telecom sobre 1,65 billones de tokens de un corpus multilingue curado internamente, con foco principal en coreano, usando su infraestructura propia TITAN. La model card del autor no detalla si hubo RLHF, DPO u otras fases de alineamiento posteriores al preentrenamiento.

La variante de Xylolabs es una cuantizacion post-entrenamiento (relacion `base_model_relation: quantized`) compilada con `mxcc` para la NPU MLA100. La particion de computo es hibrida: proyecciones lineales y LM head en la NPU (cuatro bancos DDR), y embeddings en BF16, normas, RoPE, SwiGLU y atencion en el host. Se ofrecen tres bundles: `w4a8-4core`, `w4a8-8core` y `w8a8-8core`; segun la model card, `w4a8-4core` es el tier mas rapido en firmware 1.2.8 y produce los mismos tokens greedy que `w4a8-8core`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Comprension avanzada de coreano: 61,7 en KMMLU y 27,43 en KoBALT-700 segun la model card del modelo base.
- Eficiencia de tokenizacion en coreano: aproximadamente un 33% menos de tokens que GPT-4o para entradas equivalentes.
- Manejo de contexto largo de hasta 32.768 tokens.
- Inferencia en NPU Mobilint MLA100 mediante `aries-open-runtime` y `aries-open-driver`.
- Soporte de multiples niveles de cuantizacion (W4A8 y W8A8) con verificacion de integridad del bundle (`bundle-inspect --verify`).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente en coreano: el modelo gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto y una tokenizacion coreana eficiente (un 33% menos de tokens que GPT-4o), lo que reduce coste por consulta en centros de soporte coreanos.
- Procesamiento documental en coreano: resumen y extraccion de informacion de contratos o informes largos aprovechando la ventana de 32K y el rendimiento en KMMLU (61,7), adecuado para tareas de comprension lectora especializada.
- Despliegue en entornos con restricciones de GPU: ejecucion en NPU MLA100 con bundle W4A8 de 4,52 GB y 3.497 MiB de DDR, util en sedes o dispositivos donde no hay GPUs NVIDIA disponibles.
- Traduccion y asistencia bilingue coreano-ingles: generacion de respuestas y borradores en ambos idiomas con un unico modelo, evitando mantener dos sistemas separados.
- Prototipado de asistentes internos en empresas coreanas: licencia Apache-2.0 y pesos abiertos permiten adaptar y desplegar el modelo sin coste de licencia, con inferencia local sobre hardware NPU.
- Evaluacion de hardware NPU para IA: el paquete sirve como referencia reproducible (benchmarks incluidos con latencias y throughput) para medir el rendimiento de la plataforma ARIES en cargas LLM reales.
- Generacion de texto por lotes en ingles: throughput de 14,69 tokens/s en W4A8-4core (batch 1, greedy), suficiente para tareas asincronas de clasificacion, etiquetado o generacion de resumenes.

## Benchmarks y rendimiento

Resultados medidos en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8) con host Ryzen 5 9600X, usando `aries-open-suite` (batch 1, greedy, MTP desactivado):

| Variante | Precision | Tamano | DDR del dispositivo | Carga (s) | KO (tokens/s) | EN (tokens/s) |
|---|---|---:|---:|---:|---:|---:|
| `w4a8-4core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.497 MiB | 3,51 | 14,70 | 14,69 |
| `w4a8-8core/` | W4A8 lineal, W8A8 head | 4,52 GB | 3.521 MiB | 3,44 | 14,51 | 14,46 |
| `w8a8-8core/` | W8A8 lineal y head | 7,74 GB | 6.593 MiB | 6,51 | 8,36 | 8,37 |

Resultados del modelo base (segun la model card de SKT):

| Benchmark | Resultado |
|---|---:|
| KMMLU | 61,7 |
| KoBALT-700 | 27,43 |

La model card indica que `w4a8-4core` es el tier mas rapido en firmware 1.2.8 y produce los mismos tokens greedy que `w4a8-8core`. No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 (plataforma ARIES), interfaz PCIe 4.0 x8, firmware 1.2.8.
- Memoria del dispositivo (DDR): 3.497 MiB para `w4a8-4core`, 3.521 MiB para `w4a8-8core`, 6.593 MiB para `w8a8-8core`.
- Tamano en disco de los bundles: 4,52 GB (W4A8) y 7,74 GB (W8A8); repo completo de 16,8 GB.
- No es compatible con GPU consumer (RTX 4090, etc.) en el formato distribuido: los pesos `.mxqpack` requieren la NPU MLA100 y el runtime `aries-open-runtime`.
- Host de referencia: Ryzen 5 9600X; el host ejecuta embeddings BF16, normas, RoPE, SwiGLU y atencion, por lo que necesita CPU y memoria RAM suficientes para esas operaciones.
- Despliegue: `aries-open-runtime` + `aries-open-driver` (de `aries-open-suite`) y compilacion con `mxcc` (`aries-open-compiler`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: carga del bundle en 3,44-6,51 s; generacion de 14,70 tokens/s (KO) y 14,69 tokens/s (EN) en W4A8-4core; 8,36-8,37 tokens/s en W8A8-8core (batch 1, greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / hardware |
|---|---:|---:|---|---|---|
| A.X-3.1-Light-Mobilint-MLA100 (este) | 7,26B | 32.768 | ko, en | Apache-2.0 | `.mxqpack`, NPU MLA100 |
| skt/A.X-3.1-Light (base) | 7B | 32.768 | ko, en | Apache-2.0 | Pesos originales (no especificado en la informacion disponible) |
| Otros LLM coreanos de 7B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada es frente al modelo base skt/A.X-3.1-Light, del que hereda arquitectura, licencia y capacidades; la diferencia es la cuantizacion y el backend de ejecucion (NPU frente a pesos sin cuantizar). No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en coreano e ingles; no se documenta soporte para castellano ni otros idiomas.
- La cuantizacion W4A8 puede degradar la calidad respecto al modelo base en tareas sensibles; la model card solo verifica paridad de tokens greedy entre variantes W4A8, no frente al modelo sin cuantizar.
- Dependencia de hardware y software propietarios: NPU Mobilint MLA100, firmware 1.2.8, runtime `aries-open-runtime` y formato `.mxqpack`; no es portable a GPU ni a stacks estandar.
- Proyecto comunitario independiente: la model card declara explicitamente que no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Riesgo de alucinacion inherente a LLM de 7B; no se documentan mecanismos de mitigacion ni evaluaciones de factualidad.
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento, lo que limita su uso en pipelines agenticos.
- El rendimiento medido (14,7 tokens/s en W4A8) es bajo para aplicaciones interactivas de alta concurrencia; los datos son batch 1 y greedy.
- La licencia Apache-2.0 permite uso comercial, pero las restricciones de uso del hardware y runtime de Mobilint deben revisarse por separado.
- El modelo fue creado el 16 de diciembre de 2026 segun los metadatos del repo; verificar la vigencia de firmware y runtime antes de desplegar.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/A.X-3.1-Light-Mobilint-MLA100
- Modelo base: https://huggingface.co/skt/A.X-3.1-Light/tree/9b41bb2406472634d8812c0b8931fa40fa9a6c3a
- Coleccion A.X 3 de SKT: https://huggingface.co/collections/skt/ax-3-686b288b3b05e1234f3f4c73
- Repositorio GitHub A.X-3: https://github.com/SKT-AI/A.X-3
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Suite ARIES: https://github.com/XylolabsInc/aries-open-suite
- Compilador ARIES (mxcc): https://github.com/XylolabsInc/aries-open-compiler
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset KMMLU: https://huggingface.co/datasets/HAERAE-HUB/KMMLU
- Dataset KoBALT-700: https://huggingface.co/datasets/snunlp/KoBALT-700
