# ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100

## Resumen

Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100 es un paquete de despliegue, no un conjunto de pesos, publicado por Nick Mermiges (PLI Labs, ProprietaryLegal) que adapta DeepSeek-V4.1-Flash-1017, un modelo de mezcla de expertos (MoE) de la familia DeepSeek V4.1, para ser servido con vLLM sobre ocho GPU NVIDIA V100-SXM2 de 32 GB (arquitectura Volta, sm70). El repositorio de Hugging Face contiene los cambios del motor, el convertidor, la configuración, las pruebas y la documentación, pero no los pesos: todos los ficheros que lee el servidor son públicos y se enlazan desde otras revisiones de Hugging Face.

El modelo resuelve un problema de memoria: los expertos enrutados, cuantizados con el formato NVFP4 de NVIDIA, suman más que la memoria conjunta de las ocho V100, de modo que una parte permanece en las tarjetas y el resto se lee desde la memoria del host durante la escritura. Por eso el rendimiento de escritura es moderado (aproximadamente 30 tok/s de un solo request), mientras que la lectura de prompts largos es rápida (en torno a 1.500 tok/s).

Según la model card, esta versión del 25 de noviembre de 2026 está marcada como reemplazada y no puede ejecutarse desde este repositorio por sí sola; el autor remite a un build posterior, Volta 8X AmPLIfy (EXL3, 8xV100-SXM2, PP2xTP4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer, según el modelo base DeepSeek-V4.1-Flash-1017; 40 capas y 384 expertos enrutados (deducido del esquema de contadores: [fases, 40 capas, 384 expertos]) |
| Parametros totales | no disponible (el tamaño del modelo base no se detalla en la información) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 498.099 tokens (prompt más largo leído según las mediciones; ventana máxima no especificada) |
| Tipos de cuantizacion | NVFP4 / MXFP4 para los expertos enrutados; GGUF con ficheros IQ4_NL para el bloque Engram y ficheros GGUF GSQ-RCO para el resto de componentes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo base y licencia declarada del repositorio) |
| Formato de pesos | GGUF, NPZ (contadores de uso), más packs de expertos convertidos; los pesos no se incluyen en este repositorio |

## Arquitectura y entrenamiento

No se describe el entrenamiento del modelo base en la información disponible: no hay datos sobre tokens entrenados, composición del dataset ni fases de RLHF o DPO. Del sistema de despliegue sí se describe la arquitectura de inferencia: los expertos enrutados se almacenan en el formato NVFP4 de NVIDIA, cuyos valores coinciden bit a bit (44.696.862.720 valores comparados y todos iguales), y el motor decide qué expertos resideen en las V100 según un fichero de recuentos de uso (`p16-tally.npz`, con forma [fases, 40 capas, 384 expertos]) aportado por el usuario.

El resto de componentes se distribuye en cuatro ficheros GGUF (138,2 GB), un fichero GGUF Engram IQ4_NL (110,6 GB), configuración, tokenizador y chat encoding (14 MB) y un drafter de decodificación especulativa de 7,9 GB (ficheros 44, 45 y 46, más dos ficheros propios). Los expertos convertidos ocupan 299,5 GB y provienen de la versión NVFP4 de NVIDIA (429,0 GB), que se convierte mediante `build_packs.py` o `tools/packs_from_experts.py`. El motor es una bifurcación de vLLM (1Cat-vLLM con parches propios) y requiere aproximadamente 101 GB de memoria de host libre para los expertos que no caben en las tarjetas.

## Capacidades

- Generación de texto con ventana de contexto extremadamente larga: se han medido lecturas de prompts de hasta 498.099 tokens.
- Decodificación especulativa: incluye un drafter (dspark-v41) para acelerar la generación.
- Razonamiento: la model card indica que las mediciones se realizaron con el modo de pensamiento desactivado, lo que implica que el modelo base lo soporta; no se detallan más capacidades.
- Capacidades multilingües: no disponibles.
- Tool calling y agentes: no disponibles en la información proporcionada.
- Capacidad especial: soporte de despliegue tensor-parallel en topología PP2xTP4 sobre NVLink (dos tableros de cuatro V100).

## Casos de uso

- Documentación legal de contexto largo: el modelo puede procesar cuyos completos de 300.000 a 498.000 tokens en una sola pasada, ya que la lectura de prompts a esa longitud se mide entre 1.419 y 1.595 tok/s; adecuado para revisión y resumen de expedientes extensos en memoria de 32 GB por tarjeta.
- Generación de texto interactiva con prompts jurídicos breves: con un tiempo hasta el primer token de 0,69 s y 28,2 a 30,2 tok/s de escritura, resulta aceptable para asistentes que priorizan precisión sobre velocidad.
- Inferencia sobre infraestructura Legada de V100: permite ejecutar un MoE de gran tamaño en ocho V100-SXM2 en lugar de requerir H100 o B200, reutilizando hardware existente con cuantización NVFP4.
- Pipelines con decodificación especulativa: el drafter incluido puede acelerar la generación en escenarios con alta repetición de contexto, útil en servidores con presupuesto de cuantización limitado.
- Evaluación de formatos NVFP4/MXFP4 en vLLM: el repositorio incluye convertidor y pruebas, por lo que sirve como base para validar el rendimiento de cuantización de 4 bits en arquitecturas Volta.
- Investigación sobre residencia de expertos: el mecanismo de "hot experts" con contadores de uso permite estudiar políticas de offload a memoria host en MoE, útil en trabajos de sistemas y ML.
- Despliegue multiusuario de referencia: con vLLM y tensor-parallel sobre NVLink, puede servir como arranque de un servicio de generación de texto controlado en entornos con licencia Apache 2.0.

## Benchmarks y rendimiento

| Metrica | Resultado | Condiciones |
|---|---|---|
| MMLU | 83,8 % (513 preguntas; IC 95 %: 80,7–86,7 %; 38 sin respuesta contadas como fallo) | 2026-11-11, 1.475 MHz |
| Escritura con 46 a 303.004 tokens de contexto | 30,2–33,7 tok/s | 8x V100-SXM2 32 GB a 1.522 MHz, temperatura 0, pensamiento desactivado, 512 tokens escritos |
| Escritura con prompts jurídicos breves (incluye espera del primer token) | 28,2–30,2 tok/s | 1.024 tokens escritos |
| Escritura con prompts generales breves (incluye espera del primer token) | 18,8–20,1 tok/s | 1.024 tokens escritos |
| Lectura de prompts de 30.795 a 303.004 tokens | 1.419–1.595 tok/s | — |
| Primer token de prompt corto | 0,69 s | — |
| Lectura del prompt más largo | 498.099 tokens en 326,6 s | — |

No se proporcionan resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: ocho GPU NVIDIA V100-SXM2 de 32 GB (256 GB en total) en dos tableros NVLink de cuatro tarjetas; el modelo completo en NVFP4 no cabe en esa VRAM, por lo que se requiere offload.
- Memoria de host: aproximadamente 101 GB libres para los expertos que no caben en las tarjetas.
- GPU recomendadas: V100-SXM2 de 32 GB (requisito del build). No se indica compatibilidad con otras GPU.
- GPU de consumo: no cabe en tarjetas de consumo de 24 GB o menos; no se mencionan opciones.
- Opciones de despliegue: vLLM (bifurcación de 1Cat-vLLM con dos ficheros nuevos y tres parches), topología PP2xTP4 sobre NVLink.
- Latencia y throughput: primer token en 0,69 s; escritura de 18,8 a 33,7 tok/s según el tipo de prompt; lectura de prompts de hasta 498.099 tokens a 1.419–1.595 tok/s.
- Configuración adicional: fichero de contadores de uso de expertos proporcionado por el usuario (`p16-tally.npz`).
- Estado de verificación: una instalación limpia desde los ficheros públicos nunca fue verificada; dos de los tres parches reproducen los hashes registrados y el tercero aplica con desplazamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100 | no disponible | ≥ 498.099 tokens (medido) | Apache 2.0 | Repositorio de despliegue, sin pesos; marcado como reemplazado |
| DeepSeek-V4.1-Flash-1017 (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | no disponible | no disponible | no disponible | Hugging Face (429,0 GB) |
| Volta 8X AmPLIfy (reemplazo EXL3) | no disponible | no disponible | no disponible | Repositorio posterior del mismo autor |

No se dispone de datos de parámetros activos, contexto ni rendimiento comparativo para el resto de modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo reemplazado: la model card indica que este build está "superseded" y no puede ejecutarse desde este repositorio por sí solo; el autor remite al build Volta 8X AmPLIfy.
- No incluye pesos: hay que descargar los ficheros de ISTA-DASLab, deepseek-ai y nvidia, o el paquete Volta Max uPLIft de 556 GB.
- Instalación no verificada: no se probó una instalación limpia desde los ficheros públicos ni un arranque en tarjetas desde estos ficheros; solo se comprobaron doce registros de expertos y una lectura con seis registros reales.
- Dependencia de parches del motor: requiere vLLM modificado (1Cat-vLLM) y que un parche aplique con desplazamiento, produciendo un fichero distinto al registrado.
- Politica de expertos dependiente del usuario: es obligatorio aportar el fichero de contadores de uso; sin él no hay selección de expertos residentes.
- Velocidad de escritura limitada por el offload: 18,8–33,7 tok/s, considerablemente inferior a modelos densos de tamaño equivalente; puede no ser adecuada para servicios con alta concurrencia.
- Sesgos y alucinaciones: no se documentan sesgos conocidos; el modelo base de tipo MoE de gran tamaño tiene riesgo de alucinación, pero no se aporta información específica.
- Idiomas: no consta la lista de idiomas soportados.
- Licencia: Apache 2.0 según el repositorio; el uso comercial quedaría sujeto a esa licencia, aunque el repositorio no distribuye pesos propios y deben respetarse las licencias de los pesos de origen (no detalladas).
- Hardware obsoleto: las V100 no soportan las instrucciones nativas de tensor cores para FP4/FP8; el despliegue depende del convertidor a NVFP4 y del software de inferencia, con rendimiento limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Repositorio GitHub: https://github.com/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/1bae0e1088993b9b82de08f59de5be5a34e42170
- Pesos NVFP4 de NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- GGUF GSQ-RCO: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF/tree/ad1e899190574bee6c66d0112afc00a945737869
- Paquete Volta Max uPLIft: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4/tree/d274dc970fc408245be5d3db51c74003583f8cbb
- Build de reemplazo: https://huggingface.co/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Repositorio del build de reemplazo: https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4/tree/volta-split-1017
- Sitio del autor: https://proprietarylegal.ai y https://proprietarylegal.ai/labs.html
