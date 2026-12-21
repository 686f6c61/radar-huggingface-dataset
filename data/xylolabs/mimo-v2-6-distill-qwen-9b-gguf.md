# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF

## Resumen

MiMo-V2.6-Distill-Qwen-9B-GGUF es la version cuantizada en formato GGUF del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi MiMo mediante ajuste supervisado (SFT) de Qwen3.5-9B sobre datos generados por MiMo. Se trata de un modelo de lenguaje de 8.953.803.264 parametros orientado a tareas agenticas: programacion, tareas generales de agente, codigo visual y ciberseguridad. Esta publicacion concreta, creada por Xylolabs, ofrece los pesos cuantizados con imatrix en diez variantes de cuantizacion (desde Q8_0 hasta Q2_K) para su uso con llama.cpp y entornos compatibles con GGUF.

La relevancia de esta ficha radica en que el autor proporciona datos empiricos de degradacion por cuantizacion medidos contra BF16 (divergencia KL en WikiText-2, chat y texto reservado, ademas de acuerdo Top-1), lo que permite elegir el compromiso entre tamano en disco y fidelidad de forma informada. El modelo base se distribuye como checkpoint SFT de partida para investigacion abierta en aprendizaje por refuerzo agentico, y esta version GGUF facilita su despliegue en hardware de consumo y en servidores sin GPU dedicada de gran memoria.

La licencia es MIT, lo que permite uso comercial sin restricciones significativas. El repositorio ocupa 58,8 GB en total debido a que agrupa todas las variantes de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5-9B (no se detalla la configuracion interna en la informacion disponible) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K (con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y se obtiene mediante ajuste supervisado (SFT) sobre datos generados por Xiaomi MiMo. La mezcla de datos de entrenamiento ponderada contiene 77,4B tokens totales, de los cuales 27,2B son tokens con perdida (loss-bearing). La composicion por dominio es: codigo 23,2B tokens (29,9%, 7,3B con perdida), ciberseguridad 11,0B (14,2%, 4,8B con perdida), general 22,0B (28,5%, 5,7B con perdida) y visual 21,2B (27,4%, 9,4B con perdida). No se informa de fases de RLHF o DPO en la informacion disponible; el checkpoint liberado es el SFT, concebido como punto de partida para investigacion en RL agentico.

La version GGUF aplica cuantizacion con imatrix (matrices de importancia) para reducir el error de cuantizacion en capas sensibles. El autor reporta mediciones de divergencia KL frente a BF16 en tres conjuntos (WikiText-2, chat y texto reservado) y un porcentaje de acuerdo Top-1, lo que constituye la innovacion tecnica destacable de esta publicacion concreta. El checkpoint base incluye su tokenizer y la plantilla de chat MiMo v2.6, y soporta modo de razonamiento explicito mediante etiquetas think activables por parametro.

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento con modo de pensamiento explicito (etiquetas think) activable mediante `enable_thinking`.
- Programacion y tareas de ingenieria de software: el modelo base reporta resultados en SWE Verified, SWE Pro y un benchmark interno de codigo.
- Ciberseguridad: evaluado en un benchmark interno de ciberseguridad (MiMo Cyber mini).
- Codigo visual: evaluado en MiMo Visual Coding (mini), lo que sugiere capacidad de trabajar con tareas que combinan vision y codigo, aunque la informacion disponible no detalla la modalidad de entrada.
- Tareas agenticas generales: AutomationBench, Terminal Bench 2.1, Toolathlon-Verified, OfficeQA y JobBench, lo que implica soporte de uso de herramientas y razonamiento multi-paso.
- Soporte de tool calling / function calling: inferido de los benchmarks agenticos (Toolathlon-Verified), aunque no se detalla el formato exacto en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de terminal y agentes de linea de comandos: el modelo base obtiene 37,1 en Terminal Bench 2.1 frente a 27,0 de Qwen3.5-9B, por lo que es adecuado para agentes que ejecutan comandos, interpretan salidas y encadenan pasos en entornos controlados.
- Asistencia en ingenieria de software: con 61,1 en SWE Verified y 44,6 en SWE Pro (avg@3), puede integrarse en flujos de resolucion de incidencias sobre repositorios, generando parches y razonando sobre el codigo.
- Automatizacion de flujos de oficina y documentos: los resultados en OfficeQA (19,5) y JobBench (18,3) indican capacidad para tareas administrativas estructuradas, util en pipelines internos de extraccion y cumplimentacion.
- Analisis de seguridad y triaje en ciberseguridad: el salto de 5,7 a 31,3 en MiMo Cyber (mini) lo hace util para clasificacion de alertas, revision de configuraciones y asistencia en analisis defensivo, siempre con supervision humana.
- Agentes de uso de herramientas en produccion: con 35,2 en Toolathlon-Verified y 30,3 en AutomationBench, puede orquestar llamadas a APIs y funciones en flujos multi-paso, desplegado con SGLang o llama.cpp.
- Despliegue en entornos con memoria limitada: las variantes Q4_K_M (5,68 GB) y Q3_K_M (4,68 GB) permiten ejecutar el modelo en equipos de consumo o portatiles con 8-16 GB de RAM/VRAM, manteniendo un acuerdo Top-1 del 93,38% y 86,50% respectivamente.
- Investigacion en RL agentico: al ser un checkpoint SFT liberado explicitamente como punto de partida, sirve para experimentar con tecnicas de refuerzo sobre tareas de agente y codigo.

## Benchmarks y rendimiento

Resultados del modelo base SFT reportados en el informe tecnico de MiMo-V2.6 (avg@3 o avg@1 segun el benchmark):

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---:|---:|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciber | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Los benchmarks marcados como (mini) son conjuntos de evaluacion internos.

Fidelidad de las cuantizaciones GGUF frente a BF16 (medida con llama.cpp b13270 en GPU NVIDIA CUDA, `-ngl 99`):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,53 GB | 0,00364 | 0,00200 | 0,00162 | 0,00242 | 98,25% | 7/7 |
| Q6_K | 7,36 GB | 0,00932 | 0,00445 | 0,00479 | 0,00619 | 96,97% | 7/7 |
| Q5_K_M | 6,49 GB | 0,01089 | 0,00715 | 0,00878 | 0,00894 | 95,95% | 6/7 |
| Q5_K_S | 6,31 GB | 0,01335 | 0,00839 | 0,01025 | 0,01066 | 95,68% | 6/7 |
| Q4_K_M | 5,68 GB | 0,02819 | 0,02576 | 0,02675 | 0,02690 | 93,38% | 7/7 |
| Q4_K_S | 5,36 GB | 0,03180 | 0,02926 | 0,03014 | 0,03040 | 92,85% | 7/7 |
| IQ4_XS | 5,26 GB | 0,04318 | 0,03019 | 0,03797 | 0,03712 | 92,29% | 6/7 |
| Q3_K_M | 4,68 GB | 0,12275 | 0,09863 | 0,10798 | 0,10978 | 86,50% | 7/7 |
| Q3_K_S | 4,26 GB | 0,19613 | 0,17566 | 0,18663 | 0,18614 | 82,29% | 4/7 |
| Q2_K | 3,92 GB | 0,27284 | 0,21752 | 0,25297 | 0,24778 | 79,52% | 7/7 |

Las variantes por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q3_K_S y Q2_K) estan indicadas para entornos con memoria limitada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo mas el contexto y el overhead de llama.cpp. Q8_0 requiere unos 9,5-10 GB; Q6_K unos 7,5-8 GB; Q5_K_M unos 6,5-7 GB; Q4_K_M unos 5,7-6,5 GB; Q3_K_M unos 4,7-5,5 GB; Q2_K unos 4-5 GB.
- GPU recomendadas: cualquier GPU con VRAM suficiente para la cuantizacion elegida. Para Q4_K_M y superiores, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten descargar todas las capas en GPU con contexto amplio. Para Q8_0, A100 (40/80 GB) o H100 (80 GB) ofrecen margen sobrado y mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas para cuantizaciones Q4/Q5, y en tarjetas de 6-8 GB con Q3/Q2. Con 16 GB o mas se pueden usar Q6_K y Q8_0 con contexto extendido.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y cualquier runtime compatible con GGUF. El modelo base se sirve con SGLang (`--reasoning-parser mimo`). El autor indica compatibilidad con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo reporta la configuracion de medicion (llama.cpp b13270, `-ngl 99`, GPU NVIDIA CUDA), sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Formato |
|---|---:|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-GGUF (esta ficha) | ~9B | No disponible | SWE Verified 61,1; Terminal Bench 2.1 37,1 | MIT | GGUF |
| Qwen3.5-9B (modelo base) | ~9B | No disponible | SWE Verified 60,0; Terminal Bench 2.1 27,0 | No disponible en la informacion | Safetensors (base) |
| MiMo-V2.6-Pro-RL (referenciado en la cita) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con el modelo base Qwen3.5-9B muestra mejoras en todos los benchmarks reportados, especialmente en tareas agenticas y de ciberseguridad. No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la informacion disponible; al derivar de Qwen3.5-9B y de datos generados por MiMo, hereda los sesgos de ambas fuentes, que no se cuantifican.
- Riesgo de alucinacion: no se reporta evaluacion especifica de factualidad; en tareas agenticas y de codigo conviene validar salidas antes de ejecutarlas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial; deben conservarse los avisos de licencia y el archivo NOTICE del repositorio.
- Caveats para produccion: las cuantizaciones por debajo de Q4_K_M muestran degradacion notable (Q3_K_S cae a 82,29% de acuerdo Top-1 y solo 4/7 respuestas correctas; Q2_K a 79,52%). Para produccion se recomienda Q4_K_M o superior. El modelo base es un checkpoint SFT sin fase de RL, por lo que su comportamiento agentico puede requerir ajuste adicional. La informacion disponible no detalla la arquitectura interna ni la configuracion de atencion, lo que limita el analisis tecnico profundo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Modelo Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint RL referenciado en la cita: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Benchmarks completos del repositorio: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-GGUF/blob/main/accuracy-by-size.csv
