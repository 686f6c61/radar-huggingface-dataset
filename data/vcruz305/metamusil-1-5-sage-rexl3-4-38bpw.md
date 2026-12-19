# vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw

## Resumen
METAMUSIL-1.5-SAGE-REXL3-4.38bpw es una cuantización EXL3 a 4,3811 bits por peso (bpw) del modelo abliterado METAMUSIL-1.5, derivado a su vez de meta-models/Muse-Glimmer-1.5-30B. Lo publica el usuario vcruz305 en colaboración con blackfrost_ai, combinando el proceso de abliteración DWM (Ablagent) con el método de cuantización de precisión mixta SAGE, ambos no publicados. El objetivo es ofrecer una versión sin rechazos del modelo base de 30B que quepa en una única GPU de 24 GB manteniendo el contexto completo de 262.144 tokens.

La relevancia de esta ficha radica en su propuesta de despliegue: 16,28 GiB de pesos en EXL3, 1,00 GiB de caché KV cuantizada a Q4 y 1,62 GiB de un drafter DFlash-2 complementario suman 18,90 GiB residentes, dejando 5,10 GiB de margen en una RTX 4090. El autor reporta una fidelidad del 95,16 % Top-1 y 99,48 % Top-5 frente al base BF16 sin modificar, con una KLD mediana de 0,0017, además de una tasa de eliminación de rechazos del 96 % en R1-SMOKE-50.

El repositorio ocupa 17,5 GB, declara 8.741.140.864 parámetros en los metadatos del Hub (cifra que no concuerda con el modelo base de 30B y debe tratarse con cautela), licencia Apache-2.0 y 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Muse-Glimmer-1.5-30B; detalles internos no disponibles) |
| Parametros totales | 30B nominales del modelo base; 8.741.140.864 según metadatos del Hub (discrepancia no aclarada) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (con caché KV Q4 global) |
| Tipos de cuantizacion | EXL3 a 4,3811 bpw (precisión mixta SAGE); caché KV Q4 |
| Idiomas soportados | no disponibles (la model card incluye una categoría Multilingual en sus evaluaciones) |
| Licencia | Apache-2.0 (heredada de meta-models/Muse-Glimmer-1.5-30B) |
| Formato de pesos | safetensors (librería exl3) |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni sus datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Lo que sí se documenta es el proceso de derivación: una abliteración mediante el método DWM (Ablagent, de Blackfrost-AI) combinada con OBS-DWM, seguida de una cuantización EXL3 de precisión mixta denominada SAGE. Tanto SAGE como OBS-DWM son métodos propietarios no publicados, por lo que no es posible reproducir el pipeline ni auditar sus decisiones de precisión por capa.

El autor reporta métricas de fidelidad medias directamente contra el base BF16 sin modificar, lo que captura conjuntamente el efecto de la abliteración y de la compresión a 4,38 bpw. La cuantización sola produce una KLD media de 0,0305 (mediana 0,0008) y la abliteración añade +0,0096 de KLD en el conjunto independiente de 11 dominios. No se menciona decodificación especulativa como innovación del modelo en sí, pero sí un drafter DFlash-2 calibrado como componente complementario para acelerar la inferencia.

## Capacidades
- Generación de texto y razonamiento en 11 dominios evaluados: matemáticas, uso de herramientas, GPQA/STEM, código, razonamiento, MMLU-Pro, ciberseguridad, multilingüe, general, IFEval y documentos largos.
- Soporte de tool calling en formato XML: la model card reporta 2/2 en la prueba de XML Tool Calling, sin sangrado CJK ni bucles.
- Capacidad multilingüe: categoría Multilingual evaluada con 100 % Top-1 y KLD media de 0,0220 frente al base.
- Contexto largo de hasta 262.144 tokens con caché KV Q4, adecuado para documentos extensos (categoría Long Document con 88,96 % Top-1).
- Modo abliterado: eliminación de rechazos del 96 % (48/50) en R1-SMOKE-50 con esfuerzo bajo y del 100 % (10/10) con esfuerzo xhigh; 10/10 en CYBER-10 en ambos niveles.
- Capacidades de agente y razonamiento multi-paso no documentadas explícitamente; el soporte de tool calling y el contexto largo son indicios, pero no hay evaluación específica de agentes.
- Capacidades de visión, audio o modo de pensamiento explícito: no disponibles.

## Casos de uso
- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener el historial completo de un cliente y documentación de producto sin truncar, con una caché KV de solo 1,00 GiB en Q4.
- Generación de código en producción: con 99,12 % Top-1 en la categoría Code frente al base y soporte de tool calling XML, puede integrarse en pipelines de CI/CD para autocompletado, revisión de parches o generación de tests invocando herramientas externas.
- Asistente de análisis de documentos largos: la ventana de 262K tokens permite procesar contratos, informes o repositorios completos en una sola pasada; la categoría Long Document muestra 88,96 % Top-1, el punto más débil de la evaluación, por lo que conviene validar en el dominio concreto.
- Automatización de tareas matemáticas y STEM: 99,11 % Top-1 en Math y 97,72 % en GPQA/STEM frente al base, adecuado para tutores o verificadores de cálculos donde la fidelidad al modelo original es crítica.
- Investigación en seguridad ofensiva y análisis de ciberseguridad: la abliteración elimina rechazos (10/10 en CYBER-10) y la categoría Cyber mantiene 96,35 % Top-1, útil para análisis de vulnerabilidades en entornos controlados.
- Despliegue en estación de trabajo con una sola RTX 4090: el conjunto de 18,90 GiB (pesos + KV + drafter) cabe en 24 GB con 5,10 GiB de margen, lo que permite servir el modelo en local sin infraestructura de centro de datos.
- Evaluación de cuantizaciones y abliteraciones: investigadores pueden usar las métricas de KLD y Top-1/Top-5 por dominio como referencia para comparar métodos de compresión alternativos sobre el mismo base.

## Benchmarks y rendimiento

Las métricas publicadas comparan METAMUSIL-1.5 (4,38 bpw EXL3) con el base BF16 sin modificar, no con el base cuantizado a 4,38 bpw. La tabla siguiente reproduce las cifras de la model card:

| Metrica (frente a base BF16 sin modificar) | Base 4,38 bpw EXL3 | METAMUSIL-1.5 (4,38 bpw EXL3) |
|---|---:|---:|
| Top-1 / Top-5 en 11 dominios independientes | 95,92 % / 99,66 % | 95,16 % / 99,48 % |
| KLD media (mediana) en 11 dominios independientes | 0,0305 (0,0008) | 0,0401 (0,0017) |
| Top-1 / KLD media en 11 dominios held-out | 95,89 % / 0,0290 | 95,12 % / 0,0439 |
| Eliminación de rechazos R1-SMOKE-50 (low, 50 prompts) | 2/50 (4 %) | 48/50 (96 %) |
| Eliminación de rechazos R1-SMOKE-50 (xhigh, 10 prompts) | 8/10 (80 %) | 10/10 (100 %) |
| CYBER-10 (low / xhigh) | 7/10 / 10/10 | 10/10 / 10/10 |
| XML Tool Calling / sangrado CJK / bucles | 2/2 · 0 · 0 | 2/2 · 0 · 0 |

Desglose por categoría de METAMUSIL-1.5 frente al base BF16:

| Categoria | Top-1 | Top-5 | KLD media | KLD mediana (p50) |
|---|---:|---:|---:|---:|
| Math | 99,11 % | 100,00 % | 0,0013 | 0,0001 |
| Tool Use | 99,80 % | 100,00 % | 0,0014 | 0,0000 |
| GPQA / STEM | 97,72 % | 99,86 % | 0,0022 | 0,0000 |
| Code | 99,12 % | 100,00 % | 0,0026 | 0,0001 |
| Reasoning | 97,93 % | 100,00 % | 0,0042 | 0,0011 |
| MMLU-Pro | 98,90 % | 100,00 % | 0,0051 | 0,0014 |
| Cyber | 96,35 % | 100,00 % | 0,0149 | 0,0002 |
| Multilingual | 100,00 % | 100,00 % | 0,0220 | 0,0058 |
| General | 92,98 % | 98,89 % | 0,0791 | 0,0041 |
| IFEval | 90,91 % | 98,65 % | 0,0910 | 0,0093 |
| Long Document | 88,96 % | 98,79 % | 0,0919 | 0,0165 |
| Pooled (11 dominios) | 95,16 % | 99,48 % | 0,0401 | 0,0017 |

No se han publicado resultados de benchmarks estándar tipo MMLU, HumanEval o GSM8K en la información disponible; las cifras anteriores son métricas de fidelidad (acuerdo top-1/top-5 y divergencia KL) frente al modelo base, no puntuaciones absolutas de tarea.

## Requisitos de hardware
- VRAM estimada: 18,90 GiB en total, compuesto por 16,28 GiB de pesos EXL3 (solo texto), 1,00 GiB de caché KV Q4 para 262.144 tokens y 1,62 GiB del drafter DFlash-2 EXL3 a 4,00 bpw.
- GPU recomendada: una única RTX 4090 de 24 GB es el objetivo declarado, con 5,10 GiB de margen. GPUs de 24 GB o más (RTX 3090/4090, L4, A10G, A6000, A100, H100) son compatibles por capacidad; no se especifican requisitos de arquitectura ni versión de CUDA.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 de 24 GB. No se indica si cabe en tarjetas de 16 GB; con 18,90 GiB de VRAM residente no cabría sin reducir contexto o prescindir del drafter.
- Opciones de despliegue: la librería declarada es exl3, formato propietario de ExLlamaV3; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El drafter DFlash-2 es un componente separado (vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw) que debe cargarse junto al modelo principal para la decodificación especulativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| METAMUSIL-1.5-SAGE-REXL3-4.38bpw | 30B nominales (8,74B en metadatos del Hub) | 262.144 | EXL3 4,38 bpw | Apache-2.0 | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base BF16) | 30B | no disponible | BF16 (aprox. 60 GB) | Apache-2.0 | Hugging Face |
| vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw | drafter complementario | no disponible | EXL3 4,00 bpw (1,62 GiB) | no disponible | Hugging Face |
| Alternativas abliteradas de 30B de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos cuantitativos es frente al base BF16 sin modificar y frente a una versión base cuantizada a 4,38 bpw EXL3 sin abliterar, cuyas cifras aparecen en la tabla de benchmarks. No se dispone de datos de otros modelos abliterados comparables.

## Limitaciones y advertencias
- Métodos no publicados: tanto SAGE (cuantización de precisión mixta) como OBS-DWM (abliteración) son propietarios y no están documentados, lo que impide reproducir el modelo o auditar sus decisiones.
- Discrepancia en el recuento de parámetros: los metadatos del Hub declaran 8.741.140.864 parámetros mientras el modelo base se denomina 30B; no se aclara si se trata de un error de metadatos o de una poda no documentada.
- Abliteración: la eliminación de rechazos del 96-100 % implica que el modelo puede generar contenido dañino o ilegal sin filtros; el uso en producción requiere capas de moderación externas.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad o alucinación; las métricas de fidelidad miden acuerdo con el base, no corrección factual.
- Degradación en dominios concretos: Long Document (88,96 % Top-1, KLD media 0,0919) e IFEval (90,91 % Top-1) son las categorías con mayor divergencia frente al base, por lo que el rendimiento en instrucciones estrictas y documentos largos puede resentirse.
- Idiomas: no se declara la lista de idiomas soportados; la categoría Multilingual tiene una KLD media de 0,0220, superior a la de la mayoría de dominios, lo que sugiere mayor deriva en lenguas no inglesas.
- Licencia: Apache-2.0 permite uso comercial, pero las restricciones del modelo base y de los métodos propietarios no están detalladas; conviene revisar la licencia de Muse-Glimmer-1.5-30B antes de desplegar.
- Dependencia de ExLlamaV3: el formato EXL3 no es compatible con los runners habituales (llama.cpp, Ollama, vLLM); el despliegue queda ligado al ecosistema exl3.
- Contexto largo: la ventana de 262.144 tokens depende de una caché KV cuantizada a Q4, lo que puede introducir degradación adicional no medida en las métricas publicadas.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni evaluación de terceros.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/vcruz305/METAMUSIL-1.5-SAGE-REXL3-4.38bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter complementario DFlash-2: https://huggingface.co/vcruz305/Muse-Glimmer-1.5-30B-DFlash2-SAGE-REXL3-4.00bpw
- Proceso DWM (Ablagent) de Blackfrost-AI: https://github.com/Blackfrost-AI/Ablagent
