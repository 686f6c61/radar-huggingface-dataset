# QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-Strata

## Resumen

QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-Strata es un paquete de despliegue pre-fusionado (bundle) publicado por el usuario QiaoBro sobre el modelo base nokeepai/Qwen4-35B-A3B-Unbound-GGUF. Se trata de una variante de Qwen4 con arquitectura MoE (la nomenclatura 35B-A3B indica unos 35.000 millones de parametros totales y unos 3.000 millones activos por token), en la que se ha fusionado sin perdida una LoRA de estilo de mensajes (SendMsgStyle-v4) sobre la matriz de salida `output.weight` del trunk de 40 capas.

El bundle incluye el trunk en formato GGUF con cuantizacion IQ4_XS, una tabla PLE/Engram en Q8_0, un proyector de vision en BF16, un pack nativo Strata precompilado y los activos del drafter especulativo MTP (blk.40). La modificacion se limita a la cabeza de salida: las capas blk.0 a blk.39 son bit-identicas al trunk original, lo que permite usar los probes de estado qwen4-state-v2 y dual-v1 con deriva 0.0.

Su relevancia es acotada: no es un modelo nuevo ni un checkpoint entrenado desde cero, sino un artefacto de despliegue listo para usar con el runtime Strata, orientado a quien quiera aplicar el ajuste de estilo sin tener que fusionar la LoRA manualmente. El repositorio no tiene descargas ni likes en el momento de la consulta y no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4), trunk de 40 capas + cabeza de salida fusionada con LoRA; incluye proyector de vision y drafter especulativo MTP |
| Parametros totales | 35B segun nomenclatura (35B-A3B); recuento no verificado por el autor |
| Parametros activos | 3B segun nomenclatura (35B-A3B); no disponible verificacion |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (trunk), Q8_0 (PLE/Engram y lm_head), BF16 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors y gguf en tags); pack nativo Strata; adaptador PEFT LoRA en `lora/` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de la familia Qwen4 con 35.000 millones de parametros totales y 3.000 millones activos, segun la convencion de nombres 35B-A3B. El bundle conserva el trunk de 40 capas en cuantizacion IQ4_XS, una tabla PLE/Engram en Q8_0 (mecanismo de memoria o engramas de la arquitectura Qwen4) y un proyector de vision en BF16, lo que confirma capacidades multimodales de entrada de imagen. Ademas incluye un drafter MTP (multi-token prediction) en `mtp-rt-blk40/` para decodificacion especulativa dentro del runtime Strata.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO. La unica modificacion respecto al base es la fusion de la LoRA QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA en `output.weight` con escala 1.0 y sin cambio de cuantizacion (Q8_0 a Q8_0), documentada como lossless. Las capas blk.0 a blk.39 permanecen bit-identicas al trunk original, lo que garantiza compatibilidad con los probes de estado qwen4-state-v2 (capas 20-38) y dual-v1 (capas 18-31) con deriva 0.0.

## Capacidades

- Generacion de texto y razonamiento en la familia Qwen4 (capacidades exactas del base no documentadas en la informacion disponible).
- Procesamiento de imagenes mediante el proyector de vision BF16 incluido (`mmproj-BF16.gguf`).
- Ajuste de estilo de mensajes (SendMsgStyle v4) aplicado en la cabeza de salida, orientado a un formato de respuesta conversacional concreto.
- Decodificacion especulativa mediante los activos MTP embebidos (blk.40) en el runtime Strata.
- Memoria extendida mediante la tabla PLE/Engram en Q8_0.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Despliegue de un asistente conversacional con estilo de mensajes fijo: el bundle ya incorpora la LoRA SendMsgStyle-v4 fusionada en `output.weight`, de modo que basta cargar el GGUF en el runtime Strata para obtener el formato de respuesta sin gestionar adaptadores en produccion.
- Inferencia multimodal en local con cuantizacion agresiva: el trunk IQ4_XS junto con el proyector BF16 permite procesar imagenes en equipos con VRAM limitada, reduciendo el peso del trunk respecto a un checkpoint en BF16.
- Aceleracion de la generacion con decodificacion especulativa: los activos MTP en `mtp-rt-blk40/` permiten al runtime Strata proponer varios tokens por paso y verificar en paralelo, reduciendo la latencia por token en cargas interactivas.
- Evaluacion de probes de estado en investigacion: al ser las capas blk.0 a blk.39 bit-identicas al trunk original, los probes qwen4-state-v2 y dual-v1 funcionan con deriva 0.0, lo que facilita experimentos de interpretabilidad sin recalibrar.
- Integracion en pipelines con runtime Strata: el pack precompilado (`pack/`, control-0.1.78, compat-bf16) y `strata_meta.json` con `probe_compatible: true` permiten desplegar el modelo como `PREMERGED_HF_REPO` sin pasos de fusion adicionales.
- Base para experimentos de ajuste de estilo: el directorio `lora/` conserva una copia del adaptador PEFT v4, util para comparar el comportamiento con y sin fusion o para aplicar variantes del ajuste sobre el mismo trunk.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 44,2 GB e incluye trunk IQ4_XS, PLE en Q8_0, proyector BF16, pack Strata, activos MTP y copia de la LoRA; el autor advierte que el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: runtime Strata (pack nativo `control-0.1.78`, `compat-bf16`); el formato GGUF es compatible con herramientas GGUF habituales, aunque la informacion proporcionada solo documenta el despliegue via Strata.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-Strata | 35B totales / 3B activos (no verificado) | no disponible | sin benchmarks publicados | no disponible | Hugging Face, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound-GGUF (base) | 35B totales / 3B activos (no verificado) | no disponible | sin benchmarks publicados en la informacion | no disponible | Hugging Face |
| QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA | adaptador LoRA sobre el base | no disponible | sin benchmarks publicados | no disponible | Hugging Face |

El bundle se diferencia del base unicamente en la cabeza de salida fusionada y en el empaquetado para Strata; el resto de tensores es identico bit a bit. No se dispone de datos para comparar con otras familias de modelos del mismo tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser un ajuste de estilo sobre la cabeza de salida, los sesgos del modelo base se conservan sin cambios documentados.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el modelo base no tiene benchmarks publicados aqui.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: el repositorio no declara licencia, por lo que no puede asumirse uso comercial sin consultar al autor y al modelo base.
- El recuento de parametros (35B-A3B) no esta verificado por el autor; no deben inferirse requisitos de VRAM a partir de el.
- El bundle esta disenado para el runtime Strata con pack `control-0.1.78` y `compat-bf16`; otros runtimes pueden no interpretar el pack ni los activos MTP.
- El repositorio no registra descargas ni likes, y la fecha de creacion es 2026-12-15, lo que indica un artefacto reciente y sin validacion comunitaria.
- La fusion de la LoRA solo afecta a `output.weight`; cualquier comportamiento esperado del ajuste SendMsgStyle fuera de la cabeza de salida no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-Strata
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Adaptador LoRA: https://huggingface.co/QiaoBro/Qwen4-35B-A3B-Unbound-SendMsgStyle-v4-LoRA
