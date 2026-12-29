# ouroborosofficial/NemoChonk-95B-Zipf3-EXL3-32GB

## Resumen

NemoChonk-95B-Zipf3-EXL3-32GB es una cuantización quirúrgica de un modelo Mixture-of-Experts de 95.000 millones de parámetros totales y 7.000 millones activos, distribuida por el usuario ouroborosofficial y derivada de la familia Mistral-5-Nano-Preview a través de abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt. El objetivo declarado del paquete es ejecutar el modelo completo en un sistema con 32 GB de RAM y 16 GB de VRAM (RTX 5080) sin paginación a SSD, manteniendo la ventana de contexto completa de 262K tokens en KV FP8.

La innovación principal es la asignación no uniforme del presupuesto de bits: los expertos más "calientes" según el enrutado Zipf se promueven a 3,12 bits por peso (bpw) en GPU, mientras que los expertos de cola fría permanecen en 2,00 bpw en RAM. El paquete incluye también el codificador de visión Pixtral en BF16 dinámico (3,11 GiB), un drafter MTP calibrado de 5 tokens para decodificación especulativa y un tronco denso compacto EXL3_K8/K10/K12.

Su relevancia actual es práctica: demuestra que un MoE de 95B con visión y contexto largo puede desplegarse en hardware de consumo con velocidades de generación medidas entre 198 y 227 tokens por segundo en conversación y hasta 697 tokens por segundo en salida estructurada. El modelo tiene 0 descargas y 0 likes en el momento de la ficha y fue creado el 28 de diciembre de 2026.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con 28 capas MoE y torre de visión Pixtral; tronco denso EXL3_K8/K10/K12 |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (A7B) |
| Longitud de contexto | 262K tokens (KV en FP8) |
| Tipos de cuantizacion | EXL3 mixed-width por experto: 3,12 bpw (expertos promovidos), 2,00 bpw (expertos fríos GSQ-RCO), 2,18 bpw base; tronco denso 6 bpw; visión BF16 dinámico |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | basalt (librería basalt / Nest-LLM) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B totales y 7B activos con 28 capas de expertos enrutados (14.848 expertos en total, 512 por capa según las referencias del paquete) y una torre de visión Pixtral heredada de la familia Mistral-5-Nano-Preview. La cuantización `Zipf3-EXL3 v2` utiliza el formato nativo `v8` de Nest-LLM, que permite anchuras de bit distintas por experto, y aplica cuatro criterios de asignación: (1) todos los expertos de la capa 28 del drafter MTP pasan a 3,12 bpw; (2) los 1.434 expertos marcados por sensibilidad GSQ-RCO Hessian-Ranked pasan a 3,12 bpw; (3) los expertos de cabeza Zipf que residen permanentemente en VRAM (aproximadamente 93-161 expertos por capa, entre el 78 % y el 87 % de los tokens decodificados) se promueven a 3,12 bpw; (4) los expertos de cola fría quedan en 2,00 bpw.

Todas las promociones se verificaron con `exl3_dq` sobre la base residual, con coseno de 0,982-0,984 en proyecciones UP y 0,947-0,976 en DOWN. El paquete incluye además un drafter MTP calibrado `s125` de 5 tokens y un tronco denso EXL3_K8/K10/K12 de 2,75 GiB en GPU frente a 4,26 GiB en MXFP8, lo que libera aproximadamente 1,5 GiB de VRAM para expertos residentes. No se proporcionan detalles sobre el entrenamiento original del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto, razonamiento y código, con modo de pensamiento (thinking) implícito en los modelos derivados de Mistral-5.
- Comprensión de imágenes mediante la torre de visión Pixtral en BF16 dinámico (3,11 GiB, 0 GiB en VRAM en reposo).
- Decodificación especulativa con drafter MTP calibrado `s125` de 5 tokens, con tasas de aceptación del 48-54 % en conversación y prosa y del 93-97 % en código estructurado.
- Contexto largo de 262K tokens con KV en FP8.
- Capacidad de usar etiquetas think para razonamiento de varios pasos.
- Soporte de tool calling y function calling inferido por la naturaleza del modelo base, aunque no se detalla explícitamente en la documentación disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- **Asistente de razonamiento en escritorio local**: ejecutar el modelo en una RTX 5080 de 16 GB con 32 GB de RAM para tareas de análisis, resumen y conversación multi-turno con ventana de 262K tokens, sin depender de la nube ni de paginación a SSD.
- **Generación de código estructurada**: el paquete alcanza 638-697 tokens por segundo en salida estructurada, lo que lo hace adecuado para completar código, generar tests y producir respuestas JSON en pipelines de CI/CD.
- **Análisis de documentos largos con imágenes**: el contexto de 262K junto con la torre de visión Pixtral permite procesar informes extensos con gráficos, capturas o diagramas en una sola pasada.
- **Agentes de múltiples pasos con presupuesto de memoria ajustado**: el enrutado Zipf mantiene en GPU los expertos más usados (78-87 % de los tokens), lo que reduce la latencia en cadenas de razonamiento largas con tool calling.
- **Evaluación de cuantizaciones en investigación**: el paquete documenta KL-divergence frente a una referencia 3,12 bpw, lo que permite reproducir estudios de impacto de cuantización sobre fidelidad logit.
- **Despliegue en estaciones de trabajo de 32 GB Windows**: el pack de 25,25 GiB cabe en un equipo Windows 11 con 32 GB de RAM y 16 GB de VRAM, con 0 % de offload a SSD.
- **Generación de prosa y redacción asistida**: 208-217 tokens por segundo en prosa con contexto FP8, adecuado para redacción iterativa en local.

## Benchmarks y rendimiento

Los benchmarks propios del autor (`basalt-bench`, RTX 5080 de 16 GB a 360 W, contexto 262K FP8, 0 % SSD):

| Pack y preset | RAM expertos | Slots GPU (hit %) | SSD | tg conv | tg struct | tg prose | pp16384 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Zipf3-v2 25,25 GiB (b=20, spec=4, 32 GB Win11) | 19,34 GiB | 148/512 (78,4 %) | 0,0 % | 214 tok/s | 638 tok/s | 208 tok/s | 3.107 tok/s |
| Zipf3-v2 25,25 GiB (b=20, spec=6, 32 GB Win11) | 19,34 GiB | 148/512 (77,5 %) | 0,0 % | 207 tok/s | 662 tok/s | 206 tok/s | 3.386 tok/s |
| Zipf3-v2 27,50 GiB (b=22, spec=4, 32 GB) | 21,59 GiB | 140/512 (80,8 %) | 0,0 % | 198 tok/s | 675 tok/s | 199 tok/s | 3.365 tok/s |
| Zipf3-v2 27,50 GiB (spec=4, 48-64 GB) | 27,50 GiB | 161/512 (86,5 %) | 0,0 % | 227 tok/s | 697 tok/s | 217 tok/s | 3.956 tok/s |

Fidelidad logit frente a referencia V3 3,12 bpw + MXFP8 (2.678 tokens):

| Pack | PPL all (Δ%) | KLD all | Top-1 agree | PPL assistant (Δ%) | KLD assistant | Top-1 agree assistant |
|---|---:|---:|---:|---:|---:|---:|
| Referencia V3 3,12 bpw + MXFP8 | 3,6335 (0,00 %) | 0,0000 | 100,0 % | 1,7177 (0,00 %) | 0,0000 | 100,0 % |
| 64 GB V4 (3,12 bpw + NVFP4 4,5b) | 3,6443 (+0,30 %) | 0,1659 | 88,57 % | 1,8029 (+4,96 %) | 0,0633 | 89,63 % |
| Base abliter8-ai 2,18 bpw GSQ-RCO | 4,2309 (+16,44 %) | 0,3500 | 82,45 % | 1,8718 (+8,97 %) | 0,1048 | 87,14 % |
| Zipf3-v2 25,25 GiB | 4,0134 (+10,45 %) | 0,2827 | 85,51 % | 1,7619 (+2,57 %) | 0,0642 | 90,81 % |
| Zipf3-v2 27,50 GiB | 3,7123 (+2,17 %) | 0,2082 | 87,79 % | 1,7319 (+0,83 %) | 0,0466 | 91,21 % |

El pack de 27,50 GiB reduce el KLD de assistant un 55,5 % frente a la base de 2,18 bpw y supera en decodificación de assistant al pack de 42 GiB con tronco NVFP4 en el conjunto evaluado. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- **VRAM**: 16 GB de GPU (RTX 5080), con tronco denso de 2,75 GiB y 140-161 slots de expertos residentes según el pack.
- **RAM del sistema**: 32 GB en Windows 11 para el pack de 25,25 GiB (19,34 GiB de expertos); 48-64 GB para el pack de 27,50 GiB en modo copies-only; 21,59 GiB en modo b=22.
- **GPU recomendadas**: RTX 5080 de 16 GB (verificado); Blackwell en general según el fork Nest-LLM.
- **Despliegue**: Nest-LLM (fork de Basalt, MIT), que integra ejecución CPU AVX-512 paralela de EXL3 de ancho mixto a 90,5 GB/s y swapping dinámico `v8` entre GPU y RAM.
- **Latencia y throughput**: 198-227 tok/s en conversación, 638-697 tok/s en salida estructurada, 3.107-3.956 tok/s en prefill de 16K, con 0 % de offload a SSD.
- **Interfaz**: PCIe 4.0 x16 con riser; pantalla en iGPU para no consumir VRAM de escritorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-95B-Zipf3-EXL3-32GB | 95B (7B activos) | 262K | 214 tok/s conv, 638 tok/s struct en RTX 5080 16 GB | Apache-2.0 | Hugging Face, 0 descargas |
| abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt | 95B (7B activos) | No disponible | Base cuantizada a 2,18 bpw; KLD assistant 0,1048 | No disponible | Hugging Face |
| Modelo 64 GB V4 (3,12 bpw + NVFP4) citado en la card | 95B (7B activos) | 262K | KLD assistant 0,0633; requiere ~42-64 GiB | No disponible | Uso interno del autor |
| ouroborosofficial/nemochonk-nano-95b | 95B (7B activos) | No disponible | Modelo base de la familia | No disponible | Hugging Face |

La comparativa se limita a variantes de la misma familia porque no hay datos de modelos externos en la información proporcionada.

## Limitaciones y advertencias

- El paquete se distribuye en formato propietario `basalt` y requiere la librería Nest-LLM; no es compatible con vLLM, llama.cpp, Ollama ni TGI según la documentación disponible.
- La cuantización a 2-3 bpw introduce degradación medible: el pack de 25,25 GiB muestra un KLD de assistant de 0,0642 y un aumento de perplejidad del 10,45 % en todos los tokens frente a la referencia.
- El modelo base está derivado de Mistral-5-Nano-Preview y de una variante "abliterated", lo que puede alterar el comportamiento de rechazo frente a contenido sensible; no se documentan evaluaciones de seguridad.
- No se proporcionan datos sobre sesgos, idiomas soportados ni desempeño fuera de inglés.
- El rendimiento reportado depende de un entorno muy concreto (RTX 5080, AVX-512, 32 GB Windows 11, riser PCIe 4.0); otros sistemas pueden no alcanzar las cifras declaradas.
- La licencia Apache-2.0 aplica al paquete, pero el modelo base y los derivados intermedios pueden tener condiciones adicionales no detalladas.
- El repositorio tiene 0 descargas y 0 likes, con actualizaciones recientes (28 de diciembre de 2026), por lo que la validación comunitaria es inexistente.
- Riesgo de alucinación inherente a modelos de razonamiento de 7B activos; no hay evaluaciones de fidelidad factual publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ouroborosofficial/NemoChonk-95B-Zipf3-EXL3-32GB
- Repositorio Nest-LLM: https://github.com/ouroborosofficial/Nest-LLM
- Repositorio Basalt (fork original): https://github.com/jesdga95/basalt
- Modelo base abliter8-ai: https://huggingface.co/abliter8-ai/NemoChonk-Nano-95B-A7B-GSQ-RCO-EXL3-Basalt
- Modelo base Mistral-5-Nano-Preview: https://huggingface.co/mistralai/Mistral-5-Nano-Preview
- Variante nemochonk-nano-95b: https://huggingface.co/ouroborosofficial/nemochonk-nano-95b
