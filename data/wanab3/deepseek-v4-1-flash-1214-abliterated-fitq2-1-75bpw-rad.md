# WANAB3/DeepSeek-V4.1-Flash-1214-abliterated-FITQ2-1.75bpw-RAD

## Resumen

DeepSeek-V4.1-Flash-1214-abliterated-FITQ2-1.75bpw-RAD es una cuantizacion profunda del modelo DeepSeek-V4.1-Flash-1214 en su variante abliterada (sin rechazos), publicada por WANAB3 en formato contenedor `.rad` para el motor de inferencia Radiance. El modelo original lo desarrolla DeepSeek y la variante abliterada procede de Muken-AI; esta ficha corresponde a la cuantizacion FITQ 2.0 a ~1,75 bits por peso (bpw) sobre el tronco MoE de 40 capas, con un borrador especulativo DSpark de 3 etapas cuantizado a `fq4` y tablas Engram comprimidas en `IQ4_NL` (103 GiB en disco).

El paquete esta pensado para inferencia local sin perdida (0-ULP) con contextos de hasta 1.048.576 tokens sobre estaciones de trabajo con doble GPU, concretamente dos AMD Radeon AI PRO R9700 de 32 GiB junto a 128 GiB de DDR5 y almacenamiento NVMe. El contenedor unico `.rad` de 224,5 GiB incluye tokenizer, plantilla de chat y configuraciones de 64K y 1M de contexto, de modo que no requiere paso de conversion previo.

Su relevancia radica en demostrar que un MoE de gran tamano puede ejecutarse en hardware de gama profesional no empresarial con contexto de un millon de tokens y velocidades de decodificacion superiores a 130 tok/s, gracias a una asignacion de bits por sensibilidad (codigos mixtos `fq0p75..fq6` mas `plain8`), rotacion Hadamard por bloques de 128 y decodificacion especulativa nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tronco de 40 capas) con drafter especulativo DSpark de 3 etapas (`mtp.0..2`) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M); configuracion de 64K con KV en BF16 y de 1M con KV nativo en FP4 |
| Tipos de cuantizacion | FITQ 2.0 a ~1,75 bpw en el tronco (codigos mixtos `fq0p75..fq6` y `plain8`, bloques de 128 con rotacion Hadamard); drafter en FITQ 2.0 `fq4`; tablas Engram en `IQ4_NL` |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Contenedor `.rad` (Radiance), 224,5 GiB / 241,06 GB en un unico archivo |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) denominado DeepSeek-V4.1-Flash-1214, con un tronco de 40 capas. Sobre el se anade un borrador especulativo nativo DSpark de 3 etapas (`mtp.0..2`), que permite decodificacion especulativa multi-token sin modelos externos. El paquete incluye ademas tablas Engram (memoria de n-gramas) de 103 GiB en disco, con colocacion en disco (`ngram-placement: disk`), que asisten al modelo en tareas de recuperacion literal y edicion de codigo.

No se dispone de datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada. La variante abliterada elimina los mecanismos de rechazo del modelo base, lo que afecta a su comportamiento ante peticiones sensibles. La cuantizacion FITQ 2.0 asigna precision distinta por tensor segun su sensibilidad, aplica rotacion Hadamard por bloques de 128 pesos, cuantiza activaciones en `A8` de forma dinamica y es compatible con `TP=2`; el resultado se empaqueta en un contenedor `.rad` autocontenido.

## Capacidades

- Generacion de texto de proposito general con soporte de razonamiento y contexto largo (hasta 1M de tokens).
- Edicion de codigo y recuperacion literal de fragmentos mediante decodificacion especulativa con sufijos (`--draft-suffix`), con velocidades medidas de 223,94 tok/s.
- Recuperacion en contexto extenso: la model card reporta 10/10 aciertos de passkey en contextos de 1M.
- Decodificacion especulativa integrada (DSpark) y SuffixDecoding.
- Memoria de n-gramas (Engram) para tareas de recuperacion de patrones literales.
- Cualquier capacidad adicional (vision, audio, tool calling, agentes, multilingue) no esta documentada en la informacion disponible.
- Cualquier otra capacidad especial: no disponible.

## Casos de uso

- Analisis de bases de codigo completas: con 1M de tokens de contexto, el modelo puede cargar repositorios enteros en una sola pasada y responder consultas sobre ellos; la configuracion FP4 KV mantiene una decodificacion de 137-155 tok/s con 1M de tokens vivos en la cache KV.
- Asistentes de edicion de codigo en local: la decodificacion especulativa con sufijos redunda en tareas de edicion y autocompletado, donde el borrador DSpark aprovecha el prefijo ya generado (hasta 223,94 tok/s en el benchmark de la model card).
- RAG con recuperacion verbatim: las tablas Engram en disco refuerzan la copia literal de fragmentos recuperados de documentos, util en resumenes basados en fuentes o extraccion de citas exactas.
- Analisis de documentos extensos y multi-paso: transcripciones, expedientes o logs de cientos de miles de tokens caben en la ventana de contexto sin troceado, con prefijo cacheado para TTFT de 0,34-0,37 s tras un acierto de cache.
- Investigacion en seguridad y alineacion: la variante abliterada elimina los rechazos, lo que permite estudiar comportamiento del modelo sin filtros de seguridad en entornos controlados; solo debe usarse en escenarios de investigacion supervisada.
- Inferencia soberana en estaciones de trabajo: un contenedor `.rad` unico de 224,5 GiB con arranque en 20,5 s sobre NVMe permite desplegar un modelo de contexto millonario sin dependencia de la nube en equipos con 2x Radeon AI PRO R9700.

## Benchmarks y rendimiento

Los datos de la model card corresponden a rendimiento de inferencia (no a benchmarks de calidad como MMLU o HumanEval), medidos con el motor Radiance sobre 2x AMD Radeon AI PRO R9700 32 GiB, Ryzen 9 9950X3D y 128 GiB DDR5.

| Prueba | Resultado |
|---|---|
| Decodificacion corta/media (`HELDOUT MEAN_6`) | 164,75 tok/s (pico 210,37 tok/s) |
| Edicion de codigo / RAG verbatim (`--draft-suffix`) | 223,94 tok/s (pico 247,16 tok/s) |
| Prefill a 64K (`ctx_16384` / `ctx_60000`) | 2,69 s (5.931 tok/s) / 13,26 s (4.505 tok/s) |
| Prefill en frio a 1M (1.003.883 tokens, KV FP4) | 295,87 s (3.393 tok/s) |
| TTFT con acierto de cache de prefijo a 1M | 0,34-0,37 s (0,24-0,27 s en servidor) |
| Decodificacion manteniendo 1M de tokens en KV | 137-155 tok/s |
| Arranque en frio | 20,5 s (7,2 GB/s NVMe) |
| Recuperacion passkey | 8/8 en 64K y 10/10 en 1M |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: el modelo esta disenado para 2 GPU de 32 GiB cada una (64 GiB de VRAM total), con el tronco en FITQ 2.0 a 1,75 bpw y las tablas Engram colocadas en disco; el contenedor ocupa 224,5 GiB, de los que 103 GiB corresponden a Engram.
- Configuracion de referencia: 2x AMD Radeon AI PRO R9700 32 GiB, Ryzen 9 9950X3D, 128 GiB DDR5 y NVMe con al menos 7 GB/s.
- Compatibilidad con GPU de consumo: no disponible; la informacion no documenta ejecucion en una unica GPU consumer.
- Motores de despliegue: Radiance (`WANAB3/r9700x2-extreme`, `radiance` en Codeberg); compatible con `TP=2`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: ver tabla de benchmarks (prefill de 1M en 295,87 s; decodificacion de 137-164,75 tok/s segun carga).
- Memoria del sistema: 128 GiB de DDR5 recomendados; el perfil `ds41-1214-ablit-fitq2-profile.json` guia la colocacion de expertos entre VRAM y RAM.
- Capacidad de almacenamiento: 224,5 GiB para el contenedor `.rad`, adicionales al espacio necesario para descargas (requiere `hf_xet` para archivos de mas de 50 GB).

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base cuantizado:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WANAB3/DeepSeek-V4.1-Flash-1214-abliterated-FITQ2-1.75bpw-RAD | no disponible | 1M | MIT | `.rad` (FITQ 2.0, 1,75 bpw) | Cuantizacion de DeepSeek-V4.1-Flash-1214 abliterado; 224,5 GiB |
| Muken-AI/DeepSeek-V4.1-Flash-1214-abliterated | no disponible | no disponible | MIT | no disponible (pesos base) | Variante abliterada del modelo original, sin cuantizar |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | MIT | no disponible | Modelo original de DeepSeek |

## Limitaciones y advertencias

- La variante abliterada elimina los rechazos de seguridad del modelo original; puede generar contenido sensible o inapropiado y no es apta para aplicaciones orientadas al usuario final sin filtros adicionales.
- La cuantizacion a ~1,75 bpw puede degradar la precision en tareas sensibles frente al modelo en BF16, aunque la model card afirma inferencia 100% 0-ULP configurada para el motor Radiance.
- La licencia MIT permite uso comercial, pero el autor de la variante abliterada no publica limitaciones ni evaluaciones de seguridad.
- Idiomas soportados: no disponibles; no se documenta el rendimiento multilingue.
- Requiere un stack especifico: motor Radiance y formato `.rad`, sin soporte documentado en los motores habituales (vLLM, llama.cpp, Ollama, TGI); la portabilidad a otros entornos es nula.
- La ejecucion exige 2 GPU de 32 GiB, 128 GiB de DDR5 y NVMe rapido; el rendimiento medido depende de esa configuracion concreta.
- Las tablas Engram residen en disco (103 GiB), lo que implica dependencia de la velocidad de lectura del NVMe durante la inferencia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las evaluaciones publicadas son de rendimiento y recuperacion passkey, no de calidad general.
- Los datos de descargas y likes son cero en el momento de la ficha y el modelo se publico el 1 de enero de 2027; puede haber errores no detectados por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WANAB3/DeepSeek-V4.1-Flash-1214-abliterated-FITQ2-1.75bpw-RAD
- Modelo base abliterado: https://huggingface.co/Muken-AI/DeepSeek-V4.1-Flash-1214-abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Motor de inferencia Radiance (repositorio del autor): https://github.com/WANAB3/r9700x2-extreme
- Motor Radiance (Codeberg): https://codeberg.org/StillDeadcode/radiance
- Cuantizacion FITQ: https://github.com/Morrowmake/fitq
