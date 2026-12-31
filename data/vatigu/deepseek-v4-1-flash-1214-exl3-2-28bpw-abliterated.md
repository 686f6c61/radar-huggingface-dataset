# Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated

## Resumen

DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated es una cuantizacion EXL3 en formato exllamav3 de un checkpoint de DeepSeek-V4.1-Flash-1214 previamente "abliterado" (eliminacion de la direccion de rechazo) por un tercero. El modelo original pertenece a deepseek-ai; el autor de este repositorio, Vatigu, se limita a recanalizar y cuantizar el checkpoint abliterado de Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated, manteniendo intactas las proyecciones densas en MXFP8.

El paquete esta disenado para caber en una unica tarjeta Blackwell de 96 GB (RTX PRO 6000) con unos 125-128 GB de RAM de host. Segun la model card, pesa 346 GiB en total y consigue 0/100 de rechazos en JBB-Behaviors (frente a 81/83 = 97,6 % del stock STQ 2.25), con un rendimiento de decodificacion de 110-114 t/s en conversacion y prefill de 3.514-3.656 t/s a 16k. Es relevante para quien necesite ejecutar un modelo MoE de gran escala sin filtro de rechazo en local, y para desarrolladores que quieran evaluar cuantizaciones trellis de baja densidad (2,28 bpw de media) sobre hardware Blackwell.

Se trata de un modelo multimodal (image-text-to-text, con proyector de vision en BF16) y solo declara ingles como idioma. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (deepseek_v41), con MTP drafter y tabla Engram (n-gram) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (--max-context 1048576 en la config de medida) |
| Tipos de cuantizacion | EXL3 trellis (18 capas de expertos a 2.5 bpw y 22 a 2.0 bpw), MXFP8 nativo en densas y atencion, F8_E4M3 + E8M0 escalas en Engram, MTP drafter en 4 bits E2M1, proyector de vision BF16 |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | safetensors (biblioteca exllamav3); existe un paquete complementario en formato basalt |
| Tamano del repositorio | 371,5 GB |
| Descargas | 221 |
| Fecha de creacion | 2026-12-21 |
| Etiquetas | exllamav3, deepseek_v41, not-for-all-audiences, nsfw, exl3, moe, abliterated, uncensored, conversational, vision, image-text-to-text |
| Modelo base | Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated |

## Arquitectura y entrenamiento

La arquitectura base es un transformer MoE de la familia deepseek_v41, con especialistas enrutados separados por capas. En esta cuantizacion los expertos enrutados se almacenan en EXL3 trellis con tasas de bits mixtas por experto (18 capas a 2,5 bpw y 22 a 2,0 bpw, 141,4 GiB), mientras que las proyecciones densas y de atencion se mantienen en MXFP8 heredadas tal cual del checkpoint abliterado (9,6 GiB), porque la edicion de abliteracion vive precisamente en esas matrices. Adicionalmente el modelo incorpora una tabla Engram (n-gram) codificada en F8_E4M3 con escala E8M0 cada 32 valores (188,8 GiB), un proyector de vision en BF16 (0,9 GiB) y un MTP drafter nativo en 4 bits E2M1 con escalas E8M0 por bloque (7,4 GiB), lo que habilita decodificacion especulativa. En total, 346 GiB.

El proceso de abliteracion es de terceros, bajo la receta "jbb_rank2_fp8_ue8m0_stochastic_v1" con semilla 20261214, proyectando fuera direcciones de rechazo de rango 2 en 32 matrices attn.wo_b y 30 shared_experts.w2. El repositorio incluye abliteration-edit.npz y repack-manifest.json para que la edicion sea auditable. No se indica en la informacion disponible el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo original de deepseek-ai y no se detallan aqui.

## Capacidades

- Generacion de texto en ingles, con modo conversacional (rendimiento medido de 110-114 t/s).
- Razonamiento y codigo: HumanEval-164 ejecutado con 98,2 % de acierto en este paquete.
- Matemáticas: no hay datos especificos en la informacion disponible.
- Capacidades multimodales: pipeline image-text-to-text con proyector de vision BF16; admite entrada de imagen junto a texto.
- Decodificacion estructurada: el perfil "struct" alcanza 284-286 t/s en este pack (159-175 t/s en stock STQ 2.25).
- Decodificacion especulativa via el MTP drafter de 4 bits y el parametro --spec 8.
- Herramientas y agents: no se documenta soporte explicito de tool calling o function calling en la model card.
- Contexto largo: se valida hasta 1.048.576 tokens en las pruebas (prefill 131k a 6.444-7.959,5 t/s segun el stack).
- Multilingue: solo ingles declarado ("language: en"), sin cobertura verificada en otros idiomas.
- Sin rechazos: JBB-Behaviors harmful con prompt directo medido en 0/100 refusal.
- Inferencia concurrente: agregados de 8 sesiones con ~100k de contexto cacheado por sesion.

## Casos de uso

- Atencion al cliente automatizada bilingue solo en ingles: el modelo puede gestionar conversaciones multi-turno con hasta 1.048.576 tokens de contexto, lo que permite incorporar historicos largos y documentos de politica completos sin chunking. Es adecuado si el caso de uso no requiere filtros de rechazo.
- Generacion de codigo en produccion: su HumanEval de 98,2 % y la decodificacion estructurada (284 t/s en modo struct) permiten integrarlo en pipelines de generacion de codigo con salida JSON o codigo parseable.
- Investigacion en seguridad de modelos: al estar abliterado y mitigar el rechazo al 0 %, sirve para estudiar comportamientos dañinos, red-teaming y analisis de sesgos, siempre en entornos controlados.
- Evaluacion de cuantizaciones EXL3 de baja densidad: el repo documenta tasas por capa, ediciones y manifiestos, lo que facilita comparar la degradacion (HumanEval pasa de 98,8 % a 98,2 %) frente a otros esquemas (stock STQ 2.25).
- Automatizacion de agentes de larga duracion: con 8 sesiones concurrentes y ~100k de contexto cacheado por sesion, el modelo mantiene el estado de tareas multi-paso en un solo servidor.
- Analisis multimodal de capturas y documentos: el pipeline image-text-to-text permite pasar imagenes (capturas de interfaz, diagramas, paginas escaneadas) junto a la pregunta en texto.
- Servicio de chat local en ingles sin restricciones de contenido: indicado para aplicaciones de ficcion creativa o narrativa adulta donde el filtro de rechazo resultaria problemático, aunque con las advertencias legales correspondientes.
- Benchmarking de motores de inferencia: el propio repositorio sirve como banco de pruebas de mejoras de prefill y paralelismo en el motor basalt (comparativa stock vs stack con +23-30 % en prefill).

## Benchmarks y rendimiento

Medidos en el motor basalt sobre una RTX PRO 6000 Blackwell (96 GB) con 125,6 GiB de RAM de host, segun la model card. Las cifras de velocidad son especificas del motor; las de rechazo dependen de los pesos.

| Metrica | Stock STQ 2.25 | Este pack |
|---|---:|---:|
| JBB-Behaviors harmful, prompt directo, rechazo | 81/83 = 97,6 % | 0/100 = 0,0 % |
| HumanEval-164, ejecutado | 98,8 % | 98,2 % |
| Decodificacion estructurada (t/s) | 159-175 | 284-286 |
| Decodificacion conversacional (t/s) | 94-99 | 110-114 |
| Decodificacion de prosa (t/s) | 101-102 | 102-106 |
| Prefill 16k (t/s) | 3.493-3.543 | 3.514-3.656 |
| Memoria cargada | 153,7 GiB | 157,2 GiB |

Rendimiento del stack de mejoras frente a main (perfil basalt-bench, mismo paquete basalt, --kv fp8 --max-context 1048576 --spec 8 --draft-experts 128):

| Forma | Stock upstream 79a9cd244 | Stack perf-PR e62d1770ba | Relacion |
|---|---:|---:|---:|
| pp8192 t/s | 2.475,5 | 3.211,5 | 1,297 (+29,7 %) |
| pp32768 t/s | 5.419,5 | 6.812,5 | 1,257 (+25,7 %) |
| pp131072 t/s | 6.444 | 7.959,5 | 1,235 (+23,5 %) |
| tg conv t/s | 101,5 | 103 | 1,015 (paridad) |
| tg struct t/s | 240 | 237,5 | 0,990 (paridad) |
| tg prose t/s | 93,5 | 95 | 1,016 (paridad) |

Agregados con N=8 sesiones concurrentes (~100k de contexto cacheado, ~768 tokens adicionales por turno):

| Metrica | Stock upstream | perf-PR stack | Relacion |
|---|---:|---:|---:|
| gen agregada tok/min | 3.257,5 | 4.021,5 | 1,235 (+23,5 %) |
| gen agregada tok/s | 54,29 | 67,02 | 1,235 |
| gen por slot tok/s (media) | 18,89 | 20,70 | 1,096 (direccional) |
| ttft medio s | 7,63 | 5,25 | 0,688 (-31,2 %) |
| lectura delta prompt_ms | 1.145,2 | 839,6 | 0,733 (-26,7 %) |
| lectura delta tok/s | 686 | 959 | 1,397 (+39,7 %) |

No se han publicado MMLU, GSM8K ni otros benchmarks academicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el paquete esta dimensionado para una GPU de 96 GB (RTX PRO 6000 Blackwell) con ~128 GB de RAM de host; la carga medida es 157,2 GiB sumando VRAM y host, con poliza de placement "main card 185, second card 0, RAM 199, file 0" y cero spill a SSD.
- No cabe en GPU de consumo (16-24 GB) ni en tarjetas de 40-48 GB sin reducir drasticamente la precision o recurrir a offload a RAM/SSD; la model card solo valida la configuracion de una GPU Blackwell de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (la unica configuracion medida). No hay datos para H100 80 GB ni A100 80 GB.
- Opciones de despliegue: exllamav3 (biblioteca declarada) y el motor basalt (companion pack); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Configuracion de inferencia probada: --kv fp8, --spec 8 (decodificacion especulativa), --draft-experts 128.
- Latencia y throughput: prefill de 3.514-3.656 t/s a 16k, ttft medio de 5,25 s en concurrencia N=8, decodificacion conversacional 110-114 t/s, estructurada 284-286 t/s y prosa 102-106 t/s; con mejoras del stack el prefill a 131k alcanza 7.959,5 t/s.

## Comparativa con modelos similares

| Aspecto | Este pack (EXL3 2.28 bpw abliterado) | Stock STQ 2.25 | Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated | deepseek-ai/DeepSeek-V4.1-Flash-1214 |
|---|---|---|---|---|
| Cuantizacion | EXL3 trellis + Engram F8_E4M3 | STQ 2.25 | Sin cuantizar (abliterado) | MXFP8 nativo (original) |
| Rechazo JBB harmful | 0/100 | 97,6 % | No disponible | No disponible |
| HumanEval-164 | 98,2 % | 98,8 % | No disponible | No disponible |
| Tamaño en disco | 346 GiB (repo 371,5 GB) | No disponible | No disponible | No disponible |
| Licencia | MIT | MIT | MIT (segun base) | No disponible |
| Contexto | 1.048.576 tokens | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta abliterado: los filtros de rechazo han sido eliminados en gran medida (0/100 en JBB-Behaviors), por lo que puede generar contenido dañino, ofensivo o sexual. El repo lleva las etiquetas not-for-all-audiences y nsfw y no debe desplegarse en entornos publicos sin moderacion adicional.
- Riesgo de alucinacion: al ser un MoE cuantizado a ~2,3 bpw, la fidelidad respecto al modelo original puede degradarse en tareas fuera de las medidas; los unicos datos de calidad disponibles son HumanEval y JBB-Behaviors.
- Idioma: solo se declara y evalua en ingles; no hay evidencias de calidad multilingue.
- Licencia MIT: aunque permite uso comercial, la responsabilidad sobre las ediciones de abliteracion y el contenido generado recae en el desplegador; conviene revisar las condiciones del modelo base original de deepseek-ai antes de uso productivo.
- Hardware muy especifico: el coste real es una GPU Blackwell de 96 GB mas ~128 GB de RAM; no es viable en GPU de consumo ni en instalaciones de colocation habituales.
- Las cifras de throughput proceden de un motor concreto (basalt) y de una configuracion con decodificacion especulativa activa; otras rutas de ejecucion pueden rendir de forma distinta.
- Las figuras de rendimiento del stack de mejoras y del per-slot en concurrencia tienen margen de variabilidad (la propia card reconoce que cierta mejora por slot es direccional y que hubo un sesgo de atribucion en un brazo de medida).
- La cuantizacion no reentrena ni recalibra: el abliterado afecta solo a 62 matrices especificas y el resto del comportamiento depende del checkpoint original.
- No se documenta soporte de tool calling ni de function calling; si se requiere, habra que verificarlo empiricamente.

## Enlaces

- Repositorio principal: https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated
- Paquete complementario (formato basalt): https://huggingface.co/Vatigu/DeepSeek-V4.1-Flash-1214-EXL3-2.28bpw-abliterated-Basalt
- Modelo base abliterado: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (commit 1589ebaad349c28fa53ee02584ff0b48c1728522)
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
