# Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance

## Resumen
NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance es una cuantizacion de terceros del modelo MoE `mistralai/NemoChonk-Flash-422B-A24B-Preview`, publicada por Pearcenator. El checkpoint base se poda de forma sin perdida hasta 385,91B de parametros y se comprime a una tasa media de 3,60 bits por peso (3,598 bpw), reduciendo el contenedor a 173,56 GB (161,64 GiB) con una mezcla estricta de cuantizacion de 3 y 4 bits en formato trellis IQR-V4 y GPTQ, sin niveles de 1 o 2 bits.

El paquete esta orientado a ingenieria de software, trazas de repositorios de contexto largo, llamadas a herramientas, SQL empresarial y conocimiento practico. Incluye ademas una torre de vision en BF16 y un borrador especulativo MTP en MXFP4. La relevancia actual radica en que permite ejecutar un modelo de 422B (A24B activos) en 4 GPU AMD Radeon AI PRO R9700 de 128 GB bajo ROCm y con un limite de 210 W por tarjeta, manteniendo una fidelidad medida del 98,86% respecto al checkpoint original segun divergencia KL sobre un panel de 64K posiciones.

La licencia es `other`, heredada del modelo base, y no se declaran idiomas soportados ni pipeline en la ficha de Hugging Face. La model card esta especializada en cargas tecnicas y advierte explicitamente de que no se optimizo para roleplay ni ficcion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Mistral, con torre de vision y borrador especulativo MTP |
| Parametros totales | 385,91B tras poda sin perdida (modelo base: 422B) |
| Parametros activos | 24B (A24B, segun nombre del modelo base) |
| Longitud de contexto | No disponible (la evaluacion cubre paneles de 32K y 64K) |
| Tipos de cuantizacion | Mezcla 3 y 4 bits: `u4` IQR-V4 trellis (23,16% de matrices de expertos del tronco), `u3` IQR-V4 trellis con GPTQ (76,84%); 0% u2 y 0% u1; densas y atencion en IQ8R/i8; embeddings en BF16; torre de vision en BF16; borrador MTP en MXFP4 nativo |
| Idiomas soportados | No disponible |
| Licencia | other (heredada del modelo base) |
| Formato de pesos | Contenedor Radiance `.rad` (`nemochonk-flash-422b-pruned-iq3r-4r-3.60bpw-v2.rad`), 173,56 GB (161,64 GiB) |

## Arquitectura y entrenamiento
El modelo subyacente es un MoE tipo Mistral con 422B parametros totales y 24B activos. El checkpoint cuantizado aplica una poda sin perdida a 385,91B parametros repartidos en 39.175 tensores. La cuantizacion combina un formato trellis IQR-V4 con GPTQ recien aplicado sobre un conjunto de calibracion de aproximadamente 1,4M tokens centrado en ingenieria, planificacion, llamadas a herramientas y conocimiento practico. Los expertos de mayor precision (`u4`) incluyen la entrada `blk.5`, las proyecciones down podadas estrechas (`tcq_colf=1`, 3.416 matrices) y las cinco capas keystone de salida (`blk.77, 79, 81, 84, 86`), con 72,63B parametros y 37,0 GB, fijadas al 100% en VRAM sobre TP4. El resto de expertos del tronco (283,69B parametros, 108,7 GB) se cuantiza a `u3`.

Las proyecciones densas y la atencion permanecen en 8 bits (IQ8R/i8), la cabeza de salida LM no atada se mantiene en `i8` con embeddings en BF16, la torre de vision (180 tensores, 3,28 GB) queda intacta en BF16 y el borrador especulativo `mtp.blk.92` (1.024 expertos, 5,99 GB) se conserva en MXFP4 nativo para maximizar la aceptacion especulativa. El tokenizador es Tekken-v15 con plantilla `mistrallarge5.jinja` (bos=1, eos=2, eot=2, pad=11). La construccion se realizo en 4× AMD Radeon AI PRO R9700 (128 GB VRAM, gfx1201) con ROCm 10.1 y Clang 24, `tp-wire: exact`, usando RadianceTP4-Lab v2.13.0.

## Capacidades
- Generacion de texto y razonamiento tecnico y practico, con foco en analisis y decisiones.
- Programacion en C++/HIP, Python, Rust, Go, TypeScript, SQL, PowerShell y Bash.
- Trazado y planificacion sobre repositorios de contexto largo (evaluado en ventanas de 32K y 64K).
- Llamadas a herramientas y razonamiento en varios pasos orientado a agentes.
- SQL empresarial y consultas de negocio.
- Operaciones de infraestructura y administracion de sistemas.
- Conocimiento practico en ciencia, medicina, legal/fiscal y finanzas.
- Vision mediante torre de vision en BF16.
- Decodificacion especulativa con borrador MTP nativo.
- Soporte de KV cache en BF16 y FP8, con perdida medida practicamente nula en FP8.
- No disponible: capacidades de audio u otras modalidades adicionales no declaradas.

## Casos de uso
- Asistente de ingenieria sobre repositorios grandes: el modelo mantiene trazas de repositorios en contextos de 32K y 64K con fidelidad medida (KLD 0,0015 en trazas de 32K y 0,00151 en frontera 64K), lo que permite localizar dependencias y planificar refactorizaciones multi-fichero.
- Automatizacion de agentes con herramientas: la evaluacion de turnos de asistente en "Agent Tools" reporta KLD 0,00539 y 97,84% de coincidencia Top-1, adecuado para orquestacion multi-paso con function calling en entornos controlados.
- Copiloto de programacion en CI/CD: soporte para C++/HIP, Python, Rust, Go, TypeScript, PowerShell y Bash, con KLD 0,00855 en "Coding & Systems", permite revisar parches o generar codigo en pipelines tecnicos.
- Analitica SQL empresarial: KLD 0,00494 y 98,79% Top-1 en "SQL & Enterprise", util para traduccion entre lenguaje natural y consultas SQL con validacion de esquema.
- Operaciones de infraestructura: KLD 0,01342 y 96,60% Top-1 en "Infra & Ops", aplicable a generacion de playbooks, scripts de diagnostico y guias de despliegue.
- Asistencia en conocimiento practico: KLD 0,02815 y 93,77% Top-1 en "Science, Medical, Legal & Finance", con margen bajo el techo de 0,035 en KLD, apto para borradores sujetos a revision humana.
- Planificacion y matematicas tecnicas: KLD 0,00268 y 98,95% Top-1 en "Planning & Math", para descomposicion de tareas de ingenieria con trazas verificables.
- Despliegue multimodal ligero: la torre de vision en BF16 permite procesar imagenes en escenarios tecnicos (capturas de errores, diagramas), aunque no se documentan evaluaciones especificas de vision.

## Benchmarks y rendimiento
Fidelidad de referencia nativa (`--kld-top 0` frente al checkpoint original de 422B sin podar ni cuantizar, panel estandar 64K, 61 documentos, 85.836 posiciones, perplejidad de referencia 3,3945):

| Configuracion | Mean KLD | Fidelidad | Top-1 | Perplejidad |
|---|---:|---:|---:|---:|
| v2 3,60 bpw (KV BF16) | 0,011417 | 98,86% | 96,56% | 3,4123 (1,0052x) |
| v2 3,60 bpw (KV FP8) | 0,011446 | 98,86% | 96,45% | 3,4136 (1,0056x) |

Evaluacion de turnos de asistente en 9 dominios (36.582 posiciones, 22 documentos), fidelidad global 0,00719 KLD / 98,32% Top-1 con KV BF16:

| Dominio | Mean KLD | Top-1 |
|---|---:|---:|
| Long-Context 32K Repo Trace | 0,00150 | 99,86% |
| Long-Context 64K Boundary | 0,00151 | 98,85% |
| Planning & Math | 0,00268 | 98,95% |
| SQL & Enterprise | 0,00494 | 98,79% |
| Agent Tools (turnos de asistente) | 0,00539 | 97,84% |
| Coding & Systems | 0,00855 | 98,57% |
| Infrastructure & Ops | 0,01342 | 96,60% |
| Practical Science, Medical, Legal & Finance | 0,02815 | 93,77% |

Rendimiento medido con BetterBench 26.12.2.2 (4× AMD Radeon AI PRO R9700, 256 GB DDR4-3200, 210 W por tarjeta, `tp-wire: exact`):

| Metrica | Valor |
|---|---:|
| Decode ponderado c=1 | 147,8 tok/s |
| Latencia de actualizacion p99 | 23,5 ms |
| TTFT p50 | 105 ms |
| math | 175,6 tok/s |

No se han publicado resultados de benchmarks clasicos tipo MMLU, HumanEval o GSM8K en la informacion disponible. La fuente muestra datos adicionales truncados (por ejemplo, `file_edit`) que no pueden recogerse completos.

## Requisitos de hardware
- VRAM estimada: el contenedor completo ocupa 173,56 GB (161,64 GiB); el despliegue validado utiliza 4 GPU con 128 GB VRAM cada una (512 GB agregados) en tensor parallel 4.
- GPU recomendadas: 4× AMD Radeon AI PRO R9700 (128 GB, gfx1201) para replicar la configuracion de referencia con ROCm 10.1 y tp-wire exact; en el ecosistema NVIDIA se requeriria un agregado equivalente (por ejemplo, varias H100/H200 o A100 80 GB), sin mediciones publicadas al respecto.
- Cabe en consumer GPU: no disponible; el tamaño de 161,64 GiB impide cargarlo en una RTX 4090 individual.
- Opciones de despliegue: el contenedor Radiance `.rad` se ejecuta con Radiance v2.13.0 y la libreria `radiance`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 147,8 tok/s en decodificacion ponderada c=1, TTFT p50 de 105 ms y p99 de actualizacion de 23,5 ms sobre la configuracion de 4× R9700 con limite de 210 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance (este) | 385,91B tras poda (24B activos) | No disponible (paneles 32K/64K) | 3,60 bpw, 173,56 GB | other | Hugging Face, libreria radiance |
| NemoChonk-Flash-422B-Pruned v1 (segun la model card) | 385,91B tras poda | No disponible | KLD 0,013390, 4,5 GB mayor que v2 | other | Referencia interna de la model card |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422B (24B activos) | No disponible | Checkpoint nativo sin cuantizar | Otro (licencia del autor original) | Hugging Face |
| Alternativas cuantizadas de 3 bits para modelos MoE grandes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- No se declaran idiomas soportados en la ficha de Hugging Face; el soporte multilingue concreto no puede confirmarse.
- El autor advierte de que el modelo no esta ajustado para roleplay ni ficcion creativa; esos dominios se excluyeron del conjunto de calibracion, por lo que la calidad en generacion creativa puede degradarse.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en dominios de conocimiento practico (el dominio de ciencia, medicina, legal y finanzas es el de mayor KLD: 0,02815, cerca del techo de 0,035).
- La poda sin perdida y la cuantizacion a 3,60 bpw introducen una desviacion frente al modelo original (KLD global 0,011417), aunque el proyecto fija un limite operativo de 0,035 en KLD medio.
- Licencia `other`: las restricciones de uso comercial dependen de los terminos del modelo base `mistralai/NemoChonk-Flash-422B-A24B-Preview`; deben consultarse antes de produccion.
- El despliegue validado depende de hardware AMD R9700 y ROCm 10.1; en otras GPU o stacks no hay garantia de soporte por parte del autor.
- El modelo base tiene estatus `-Preview`, por lo que no se garantiza estabilidad del upstream.
- Las medidas de fidelidad son estadisticas (KLD, Top-1) sobre paneles de evaluacion; no sustituyen pruebas de calidad de tarea en produccion.
- El tokenizador Tekken-v15 y la plantilla `mistrallarge5.jinja` requieren configuracion correcta de tokens especiales (bos=1, eos=2, eot=2, pad=11); una mala configuracion puede degradar el rendimiento.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Pearcenator/NemoChonk-Flash-422B-Pruned-IQ3R-4R-3.60bpw-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Repositorio de herramientas de cuantizacion: https://github.com/Pearcenator/RadianceTP4-Lab
- Libreria Radiance: no disponible
- Paper o informe tecnico asociado: no disponible
- Demo: no disponible
