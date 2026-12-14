# Xylolabs/Hy-MT3-1.8B-GGUF

## Resumen

Hy-MT3-1.8B-GGUF es la version cuantizada en formato GGUF del modelo de traduccion automatica tencent/Hy-MT3-1.8B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base lo desarrolla Tencent y esta especializado en traduccion multilingue, con un peso total de 1.791.080.448 parametros (aproximadamente 1,8 mil millones). Esta version GGUF resuelve el problema de desplegar un traductor neuronal de calidad en hardware modesto, sin necesidad de GPU de datacenter ni de frameworks de inferencia pesados.

El repositorio ofrece un abanico amplio de cuantizaciones, desde Q8_0 (1,91 GB) hasta IQ1_S (0,505 GB), pasando por niveles intermedios como Q4_K_M (1,13 GB) o IQ4_XS (1,03 GB). Xylolabs documenta con detalle la perdida de calidad de cada nivel mediante divergencia KL frente a BF16 y chrF++ sobre segmentos de WMT24++, lo que permite elegir el compromiso tamano/calidad con datos concretos y no a ciegas. El modelo base cubre 100 idiomas, con especial atencion a pares que incluyen chino, ingles y una larga cola de lenguas de bajos recursos.

La relevancia actual de esta ficha radica en que permite ejecutar un traductor especializado de 1,8B en un portatil o en un servidor sin GPU, con licencia Apache 2.0 y compatibilidad con el ecosistema llama.cpp (llama-server, llama-completion). Es una alternativa practica a APIs de traduccion propietarias para flujos on-premise, procesamiento por lotes de documentacion o integracion en pipelines que requieren privacidad de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base tencent/Hy-MT3-1.8B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 1.791.080.448 (aproximadamente 1,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama-server usa `-c 8192` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ4_NL, Q3_K_M, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | 100 idiomas, entre ellos zh, en, es, de, fr, it, pt, ru, ja, ko, ar, hi, vi, th, tr, nl, pl, uk, yue y muchos otros de bajos recursos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien incluye fichero imatrix) |

## Arquitectura y entrenamiento

La model card de esta version GGUF no describe la arquitectura interna del modelo base mas alla de identificarlo como tencent/Hy-MT3-1.8B, un modelo de traduccion. No se proporcionan datos sobre numero de capas, dimensiones ocultas, tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. Tampoco se detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO. Toda esa informacion corresponderia a la model card del modelo original de Tencent, que no forma parte de la informacion disponible.

Lo que si documenta esta ficha es el proceso de cuantizacion: Xylolabs emplea una importance matrix (`Hy-MT3-1.8B.imatrix`, 4,81 MB) generada para los niveles cuantizados y, en actualizaciones de diciembre de 2026, aplico OBS/GPTQ para mejorar Q4_K_S, Q4_K_M, Q6_K e IQ4_XS. El token EOS se fija en 120020 (end-of-turn), y en una actualizacion del 12 de diciembre se corrigio el EOS de Q6_K e IQ4_XS, que apuntaba erroneamente al token 3. Los pesos no cambiaron en esa correccion.

## Capacidades

- Traduccion automatica multilingue entre 100 idiomas, con enfasis en pares que incluyen chino, ingles, espanol, aleman, frances, japones, coreano, arabe, hindi y lenguas de bajos recursos.
- Generacion de texto orientada a traduccion: el prompt de ejemplo pide traducir sin explicaciones adicionales, lo que sugiere un modo de salida controlada.
- Soporte conversacional (tag `conversational` en el Hub) y plantilla Jinja compatible con `--jinja` de llama.cpp.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, con soporte de offload de capas a GPU (`-ngl`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion proporcionada.

## Casos de uso

- Traduccion de documentacion tecnica on-premise: el modelo puede procesar lotes de manuales y articulos en un servidor sin GPU usando la cuantizacion Q4_K_M (1,13 GB), manteniendo los datos dentro de la infraestructura de la organizacion y evitando APIs externas.
- Localizacion de interfaces y textos de producto: con 100 idiomas cubiertos, un unico modelo sustituye a varios traductores especializados por par de lenguas, simplificando el pipeline de localizacion continua.
- Traduccion en tiempo real en aplicaciones de escritorio: la cuantizacion IQ4_XS (1,03 GB) o Q3_K_M (0,95 GB) cabe en memoria de un portatil moderno y permite integrar traduccion en clientes de chat o correo sin conexion.
- Procesamiento de contenido generado por usuarios en plataformas multilingues: el modelo puede normalizar y traducir comentarios, resenas o tickets en decenas de idiomas antes de pasarlos a un sistema de moderacion o analitica.
- Traduccion de subtitulos y transcripciones: con chrF++ de 41,58 en Q4_K_M sobre WMT24++, es adecuado para subtitulado asistido donde se requiere velocidad y bajo coste por segmento.
- Investigacion en traduccion automatica de bajos recursos: al cubrir lenguas como ceb, war, mg, ba o tk, sirve como baseline reproducible y ligero para experimentos academicos sin acceso a grandes clusters.
- Despliegue en dispositivos edge o entornos air-gapped: las cuantizaciones IQ2/IQ1 (desde 0,505 GB) permiten ejecutar el modelo en hardware muy limitado, aunque con perdida de calidad documentada.

## Benchmarks y rendimiento

La model card incluye metricas de fidelidad de cuantizacion (divergencia KL frente a BF16 sobre WikiText-2, chat y texto reservado; chrF++ sobre 200 segmentos WMT24++ por direccion). No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ni comparaciones con otros modelos de traduccion.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL reservado | chrF++ |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 1,91 GB | 0,001531 | 0,001249 | 0,001884 | 41,80 |
| Q6_K | 1,47 GB | 0,005641 | 0,004730 | 0,006545 | 41,73 |
| Q5_K_M | 1,30 GB | 0,015369 | 0,012669 | 0,021031 | 41,76 |
| Q4_K_M | 1,13 GB | 0,032111 | 0,031628 | 0,042670 | 41,58 |
| Q4_K_S | 1,08 GB | 0,037508 | 0,036105 | 0,047985 | 41,59 |
| IQ4_XS | 1,03 GB | 0,052421 | 0,045714 | 0,061127 | 41,35 |
| Q3_K_M | 0,95 GB | 0,171603 | 0,149093 | 0,250698 | 40,27 |

Los niveles IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M e IQ1_S figuran como pendientes en la tabla de la model card, con tamanos y bpw pero sin metricas de calidad publicadas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas overhead de contexto. Q8_0 requiere unos 2 GB; Q4_K_M unos 1,2-1,5 GB; IQ2/IQ1 por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para Q8_0 (GTX 1650, RTX 3050, etc.); para Q4_K_M basta con 2 GB. En A100/H100 el modelo ocupa una fraccion minima de memoria, por lo que se pueden servir muchas instancias concurrentes.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas, incluidas las integradas con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-completion`) con `--jinja -ngl 99`; compatible con CUDA, Metal y CPU. No se documenta soporte de vLLM, TGI u Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo es de 1,8B, por lo que se espera un throughput alto en hardware moderno, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos de traduccion en la informacion proporcionada. Como referencia estructural, se puede comparar con el modelo base y con alternativas genericas, pero sin cifras de rendimiento:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Hy-MT3-1.8B-GGUF | 1,8B | no disponible | Apache 2.0 | GGUF | Version cuantizada, 100 idiomas, con metricas KL/chrF++ |
| tencent/Hy-MT3-1.8B | 1,8B | no disponible | Apache 2.0 (segun modelo base) | safetensors (presumible) | Modelo original en BF16 |
| Alternativas de traduccion de tamano similar | no disponible | no disponible | no disponible | no disponible | No se han identificado en la informacion disponible |

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_NL, IQ3, IQ2, IQ1) estan pensadas para entornos con memoria limitada y su calidad degrada de forma notable: Q3_K_M ya muestra un KL de 0,17-0,25 frente a 0,03-0,04 de Q4_K_M.
- Los niveles IQ4_NL, IQ3_*, IQ2_* e IQ1_* no tienen metricas de calidad publicadas en la model card; se desconoce su chrF++ real.
- El modelo esta especializado en traduccion; no se documentan capacidades de razonamiento general, codigo, matematicas, vision ni tool calling. Usarlo fuera de tareas de traduccion puede dar resultados pobres.
- Riesgo de alucinacion y de omisiones en segmentos largos o con terminologia muy especifica, comun en modelos de traduccion de este tamano; no se aportan tasas de error.
- La cobertura de 100 idiomas no implica calidad homogenea: las lenguas de bajos recursos (ceb, war, mg, ba, tk, etc.) probablemente tengan un rendimiento inferior, aunque no se publican metricas por idioma.
- El token EOS debe ser 120020; versiones antiguas de Q6_K e IQ4_XS tenian un EOS incorrecto (token 3) que ya fue corregido el 12 de diciembre de 2026. Verificar la fecha de descarga.
- Requiere llama.cpp `5a09582d80600fb5b0a8966e870061bddc8a3732` o posterior; versiones anteriores pueden no manejar correctamente la plantilla Jinja o el EOS.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar `LICENSE.txt` y `NOTICE` del repositorio por si hay atribuciones adicionales del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Benchmarks completos: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-GGUF/blob/main/BENCHMARKS.md
- Repositorio de herramientas Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp: https://github.com/ggml-org/llama.cpp
