# nokeepai/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound es un modelo derivado del Qwen4-35B-A3B de Alibaba, publicado por nokeep labs bajo una variante "abliterated" (sin capa de rechazo) y orientada a roleplay y uso sin censura. Esta ficha concreta corresponde a la distribucion en formato GGUF preparada por nokeepai para su ejecucion local con llama.cpp, LM Studio, Ollama y Unsloth Desktop, e incluye la actualizacion de decodificacion especulativa MTP `1207` de Qwen, una torre de vision nativa y una tabla de embeddings por capa (PLE/Engram) separada en un segundo fichero.

El modelo es de tipo MoE (mixture of experts) con 35B de parametros nominales y 3B activos por token segun su denominacion comercial, aunque los pesos reales en safetensors suman 56.376.690.560 parametros. Soporta contexto de hasta 1M de tokens, entrada de imagen y texto (pipeline image-text-to-text), y se distribuye con licencia Apache-2.0. La relevancia actual radica en que es una de las pocas variantes GGUF de Qwen4 con vision, MTP y tabla PLE intercambiable, lo que permite desplegarlo en hardware de consumo con cuantizaciones de 4 bits.

El autor advierte explicitamente que el modelo sigue instrucciones daninas que el Qwen4 original rechaza, sin capa de seguridad anadida, por lo que no debe exponerse directamente a usuarios finales sin moderacion propia. Esta ficha se limita a describir sus caracteristicas tecnicas y de despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision tower y decodificacion especulativa MTP; tabla PLE/Engram separada |
| Parametros totales | 56.376.690.560 (pesos reales en safetensors); denominacion comercial 35B |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | Hasta 1M tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M; PLE en BF16, Q8_0, Q5_1, Q5_0, IQ4_NL; vision en BF16 y Q8_0 |
| Idiomas soportados | No disponible (la model card menciona correccion multilingue en 18 idiomas, sin listado) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con ficheros split de dos partes y MTP independiente |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture of experts con 35B de parametros nominales y 3B activos por token, al que se anaden tres componentes diferenciados: una torre de vision nativa (prefijo `model.visual.*`), una actualizacion de decodificacion especulativa MTP `1207` de Qwen (bloque `blk.40` embebido en cada cuantizacion, mas un drafter `MTP/` independiente) y una tabla de embeddings por capa PLE/Engram almacenada aparte. La model card indica que el PLE y la torre de vision son identicos a los del Qwen4-35B-A3B original, lo que permite reutilizar tablas PLE y `mmproj` del modelo stock sin redescargar.

El proceso de "abliteration" elimina la capa de rechazo del modelo original, de modo que sigue instrucciones que el Qwen4 base declina. La model card reporta una correccion multilingue con reduccion del 99,1% de caracteres Hanzi residuales en 18 idiomas, y afirma paridad de codigo y razonamiento con contexto de 1M. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el proceso de ajuste.

## Capacidades

- Generacion de texto conversacional multi-turno, con enfasis en roleplay y personajes (preset de SillyTavern incluido).
- Razonamiento y codigo con contexto de hasta 1M tokens, segun la model card.
- Entrada de imagen y texto (image-text-to-text) mediante torre de vision; la model card cita ChartQA 80% y MMMU 52%.
- Decodificacion especulativa MTP `1207` para acelerar la inferencia.
- Capacidades multilingues con correccion de caracteres Hanzi residuales en 18 idiomas.
- Modo sin censura: sigue instrucciones que el modelo base rechaza (sin capa de seguridad).
- Compatibilidad con llama.cpp, LM Studio, Ollama y Unsloth Desktop; endpoints compatibles.
- Soporte de tabla PLE intercambiable mediante `--ple` y cambio de `mmproj` de vision.

## Casos de uso

- Roleplay y escritura creativa local: el modelo esta optimizado para conversacion de personajes y se distribuye con preset de SillyTavern; su contexto de 1M permite mantener historiales largos sin truncar.
- Asistente personal sin filtros en estacion de trabajo: con cuantizacion Q4_K_M (34,74 GiB totales) se ejecuta en 24-32 GB de VRAM mas 32-64 GB de RAM, adecuado para un equipo de sobremesa con GPU de consumo.
- Analisis de documentos e imagenes: la torre de vision permite procesar capturas, graficos y diagramas junto con texto, util para extraccion de datos de informes o tickets.
- Generacion de codigo en pipelines locales: la paridad de codigo con contexto largo permite integrarlo en flujos de revision o generacion de parches sin enviar codigo a la nube.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar comportamiento sin capa de rechazo y comparar con el modelo base.
- Procesamiento multilingue en local: la correccion de Hanzi residuales en 18 idiomas lo hace util para traduccion y generacion en idiomas no ingleses sin depender de servicios externos.
- Prototipado de agentes con decodificacion especulativa: el MTP `1207` reduce latencia en generacion larga, adecuado para bucles de agente multi-paso en hardware limitado.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| RP-Bench | 4.107 (Tier A) | Posicion #1 entre modelos Qwen segun la model card |
| EQ-Bench (AI slop) | 5.80 / 2456.88 Elo | #1 de 108 en menor "AI slop" externo |
| ChartQA | 80% | Torre de vision |
| MMMU | 52% | Torre de vision |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (total main + PLE): Q8_0 55,88 GiB; Q6_K 49,68 GiB; Q5_K_M 40,19 GiB; Q4_K_M 34,74 GiB; Q4_K_S 33,33 GiB; IQ4_XS 30,01 GiB; IQ3_M 29,30 GiB; Q3_K_M 27,68 GiB; Q3_K_S 26,65 GiB; RCO-IQ3_S 26,20 GiB; IQ3_XXS 26,00 GiB; RCO-IQ3_XXS 25,20 GiB; IQ2_M 23,77 GiB.
- GPU recomendadas: para Q8_0 y Q6_K, 64-96 GB de memoria unificada o multi-GPU (A100 80 GB, H100); para Q4_K_M, 24-32 GB de VRAM (RTX 4090 24 GB, RTX 3090, A6000); para IQ2_M, 24-32 GB de portatil.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con Q4_K_S o IQ4_XS (24 GB VRAM mas 32 GB RAM); en 16 GB VRAM con Q3_K_S o IQ3_XXS.
- Opciones de despliegue: llama.cpp, LM Studio, Ollama, Unsloth Desktop; endpoints compatibles.
- Latencia y throughput: no disponible (la model card solo indica aceleracion mediante MTP `1207`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (esta ficha) | 56,4B totales / 3B activos | 1M | Si | Apache-2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35B nominales / 3B activos | 1M | Si | Apache-2.0 | safetensors, GGUF |
| Modelos abliterated de la misma familia | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos de rendimiento comparativo con alternativas de terceros.

## Limitaciones y advertencias

- Modelo abliterated: sigue instrucciones daninas que el Qwen4 original rechaza y no incorpora capa de seguridad; no debe desplegarse directamente a usuarios finales sin moderacion propia.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado tasas de error en la informacion disponible.
- Sesgos conocidos: no documentados en la model card.
- Idiomas soportados: no se ofrece listado completo; solo se menciona correccion en 18 idiomas.
- El tamano real de pesos (56,4B) difiere de la denominacion comercial (35B), lo que afecta al calculo de VRAM y almacenamiento (repo de 1252,5 GB).
- La licencia Apache-2.0 permite uso comercial, pero el autor advierte de la responsabilidad de anadir moderacion.
- El contexto de 1M puede degradar la calidad en la practica y requiere memoria considerable; no se detallan resultados a maxima longitud.
- La tabla PLE va en un segundo fichero que debe cargarse junto al principal; un mal emparejamiento de precision puede degradar la calidad.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Pagina del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo stock de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Manifiesto de checksums: MANIFEST.tsv (en el repositorio)
- Preset SillyTavern: sillytavern_qwen4_unbound_v1_2.json (en el repositorio)
- Tablas PLE: engram/README.md (en el repositorio)
