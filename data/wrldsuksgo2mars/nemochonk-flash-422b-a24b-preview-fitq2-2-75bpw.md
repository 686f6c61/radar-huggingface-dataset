# wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-2.75bpw

## Resumen

NemoChonk-Flash-422B-A24B-Preview-FITQ2-2.75bpw es una cuantizacion de un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario wrldsuksgo2mars, derivado del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview. El modelo original tiene 422.000 millones de parametros totales con 24.000 millones activos por token, y esta version reduce los pesos a una media exacta de 2,75 bits por peso mediante el esquema FITQ 2.0, lo que comprime el repositorio hasta 163,6 GB repartidos en 42 archivos safetensors.

La relevancia de esta ficha radica en que demuestra una via para servir modelos MoE de gran escala en hardware de consumo profesional: el autor reporta decodificacion de 128,9 tokens por segundo en codigo sobre dos tarjetas RTX PRO 6000 Blackwell de 96 GB, y 76,1 tokens por segundo con una sola tarjeta y dos DGX Sparks. El precio a pagar es una dependencia estricta del motor cuteafd (rama dev, commit 2a69c327b2 o posterior): ni Transformers ni vLLM pueden cargar estos pesos.

El modelo conserva capacidades multimodales del original (se validaron 9 de 9 comprobaciones de entrada de imagen) y soporta decodificacion especulativa mediante su propio drafter MTP. No obstante, el autor advierte explicitamente de que la calidad frente al modelo original no se ha medido todavia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, con 36 capas de expertos enrutados, nucleo denso y capa MTP |
| Parametros totales | 42.799.311.221 (segun metadatos del Hub; el nombre del modelo indica 422B, discrepancia no aclarada en la model card) |
| Parametros activos | 24B (segun el nombre del modelo, A24B) |
| Longitud de contexto | No disponible de forma explicita; la cache KV FP8 reportada admite 2.160.640 tokens en 2x RTX y 2.518.144 en 1x RTX + 2 Sparks |
| Tipos de cuantizacion | FITQ 2.0: `fq2p5` (28.416 matrices), `fq3p5` (9.472 matrices), `fq6` (nucleo denso), media exacta 2,750000 bpw; embeddings, routers, normas y `mtp_linear` en BF16 |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | Safetensors empaquetados con codigos FITQ 2.0, descritos por `fitq_manifest.json` y `cuteafd.json` (42 archivos, 162.983.526.400 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 36 capas de expertos enrutados, 512 expertos por capa, y matrices w1/w2 (37.888 matrices en total, incluyendo la capa MTP). La cuantizacion FITQ 2.0 codifica cada matriz cuantizada con signos de entrada (±1), escalas de fila en FP32 y una rotacion de ancho 128. Las matrices de expertos se reparten entre `fq2p5` y `fq3p5` para alcanzar exactamente 2,750000 bits por peso de media, mientras que las 334 matrices lineales del nucleo denso y el tensor `output` usan un unico `fq6`. Los 1.321 tensores pequenos (embeddings, routers, normas) se mantienen como en el original.

Un detalle tecnico destacable es que la proyeccion de envolvente MTP `mtp_linear` permanece en BF16 byte a byte: la mitad que lee el estado oculto del objetivo se aproxima a una identidad escalada (media diagonal 0,85, 48% de la energia de esa mitad), y su error ponderado por Hessian en `fq6` era de 0,05 a 0,15 frente al umbral de 0,001 exigido a cualquier matriz del nucleo. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; solo se cita el dataset `wrldsuksgo2mars/agentic-quant-panel-v3` como origen del proceso de cuantizacion.

## Capacidades

- Generacion de texto en dominios de codigo, prosa y JSON, con velocidades reportadas por el autor.
- Decodificacion especulativa nativa mediante el drafter MTP del propio modelo (3 tokens de borrador), con tasas de aceptacion del 41% al 59% segun dominio.
- Entrada de imagen: el autor reporta 9 de 9 comprobaciones superadas, incluida lectura de texto en imagenes.
- Cache de prefijos con restauracion de conversacion verificada (mismos resultados que recalcular).
- Soporte de hasta 16 peticiones concurrentes en el motor cuteafd.
- Capacidades de tool calling, agentes y razonamiento multi-paso: no disponibles de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Servicio de generacion de codigo en produccion: con 128,9 tok/s en decodificacion de codigo sobre 2x RTX PRO 6000 y 723,1 tok/s agregados con 16 peticiones concurrentes, el modelo es adecuado para asistentes de codigo internos con baja latencia por peticion (48,9 tok/s medianos a 16 peticiones).
- Relleno estructurado de JSON: la decodificacion de JSON alcanza 108,4 tok/s con 44% de borradores aceptados, lo que lo hace viable para pipelines de extraccion de datos y generacion de respuestas estructuradas.
- Analisis de documentos con imagen: al conservar la entrada de imagen verificada, puede usarse para extraccion de texto de capturas y documentos escaneados en flujos internos.
- Despliegue en infraestructura mixta GPU + DGX Sparks: la configuracion 1x RTX + 2 Sparks (76,1 tok/s en codigo) permite servir el modelo cuando no hay dos tarjetas de 96 GB disponibles, a costa de menor rendimiento por peticion (20,7 tok/s medianos a 16 peticiones).
- Evaluacion de tecnicas de cuantizacion extrema: el repositorio sirve como referencia reproducible (verificacion de paquetes con `weights_sha256` y decodificacion exacta frente al oraculo) para investigadores que estudian compresion MoE por debajo de 3 bits por peso.
- Procesamiento por lotes de prompts largos: con prefill de 4.795 tok/s y 1,71 s hasta el primer token para prompts de 8.192 tokens, es adecuado para tareas de resumen o analisis de documentos largos en modo batch.
- Chat multi-turno con cache de prefijos: la restauracion verificada desde cache de prefijos permite conversaciones largas sin recalcular el historial, con una cache KV FP8 de hasta 2,16 millones de tokens en 2x RTX.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) y advierte explicitamente de que la calidad frente al modelo original no se ha medido. Los unicos datos de rendimiento son de velocidad, medidos con `cuteafd bench` el 22 de diciembre de 2026:

| Metrica | 2x RTX PRO 6000 | 1x RTX + 2 Sparks |
|---|---|---|
| Decodificacion, codigo (1 peticion) | 128,9 tok/s (59% borradores aceptados) | 76,1 tok/s (46%) |
| Decodificacion, prosa (1 peticion) | 104,9 tok/s (43%) | 73,6 tok/s (41%) |
| Decodificacion, JSON (1 peticion) | 108,4 tok/s (44%) | 79,1 tok/s (48%) |
| 4 peticiones simultaneas (total / mediana) | 355,5 / 93,9 tok/s | 174,4 / 47,3 tok/s |
| 8 peticiones simultaneas (total / mediana) | 519,5 / 68,3 tok/s | 229,4 / 30,1 tok/s |
| 16 peticiones simultaneas (total / mediana) | 723,1 / 48,9 tok/s | 314,4 / 20,7 tok/s |
| Prefill, prompt de 8.192 tokens | 4.795 tok/s, 1,71 s hasta primer token | 3.968 tok/s, 2,06 s |

## Requisitos de hardware

- VRAM: el repositorio ocupa 162,98 GB en disco; el autor lo sirve completo en 2x RTX PRO 6000 Blackwell (96 GB cada una) o en 1x RTX PRO 6000 + 2 DGX Sparks (los expertos enrutados se reparten en los Sparks).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) como minimo por tarjeta; no se reporta soporte en A100, H100 ni GPUs de consumo (RTX 4090, etc.).
- GPU de consumo: no cabe en ninguna GPU de consumo conocida; el modelo requiere al menos una tarjeta profesional de 96 GB mas almacenamiento adicional para los expertos.
- Despliegue: exclusivamente con el motor cuteafd (rama dev, commit 2a69c327b2 o posterior). No es compatible con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el autor senala que las dos tarjetas comparten un presupuesto de 850 W (limite de ~360-425 W por tarjeta), lo que limito parcialmente el rendimiento en el prompt de codigo y en la fila de 16 peticiones.
- Cache KV: FP8, con capacidad para 2.160.640 tokens en 2x RTX y 2.518.144 en 1x RTX + 2 Sparks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-FITQ2-2.75bpw | 42,8B segun Hub (422B segun nombre), 24B activos | No disponible (cache KV de hasta 2,16M tokens) | mistral-5-ecosystem-open-weight-license | Safetensors FITQ 2.0, solo cuteafd | 31 descargas, 0 likes |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (modelo base) | 422B / 24B activos segun nombre | No disponible | mistral-5-ecosystem-open-weight-license | Safetensors BF16, ecosistema Mistral | Modelo oficial de Mistral |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables adicionales en la informacion proporcionada para establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- Calidad no medida: el autor declara explicitamente que no hace ninguna afirmacion sobre la cercania de las salidas al modelo original; no hay benchmarks de calidad publicados.
- Dependencia de motor: los pesos solo cargan con cuteafd en rama dev (commit 2a69c327b2 o posterior); no existe release etiquetada con el soporte necesario, lo que supone un riesgo de estabilidad para produccion.
- Discrepancia de parametros: los metadatos del Hub indican 42,8B parametros totales mientras el nombre del modelo indica 422B; la model card no aclara esta diferencia.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license impone condiciones adicionales al uso comercial; debe revisarse el texto completo antes de desplegar en produccion.
- Hardware muy especifico: requiere RTX PRO 6000 Blackwell o DGX Sparks; no hay soporte documentado en A100, H100 ni GPUs de consumo.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser una cuantizacion agresiva a 2,75 bpw, la degradacion de calidad es plausible aunque no cuantificada.
- Idiomas: no se especifican idiomas soportados.
- Presupuesto de energia: en la configuracion de 2x RTX el limite de 850 W compartido reduce el rendimiento en cargas de codigo y alta concurrencia.
- Repositorio con muy poca traccion (31 descargas, 0 likes): no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrldsuksgo2mars/NemoChonk-Flash-422B-A24B-Preview-FITQ2-2.75bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview/blob/418b84aa0a1f4c912fe220f544f515a44b259389/LICENSE.md
- Motor cuteafd: https://github.com/tpurtell/cuteafd
- Dataset de cuantizacion: https://huggingface.co/datasets/wrldsuksgo2mars/agentic-quant-panel-v3
