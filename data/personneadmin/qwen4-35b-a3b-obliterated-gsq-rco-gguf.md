# PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF

## Resumen

Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF es una cuantizacion GGUF de tipo IQ3_XXS (3,25 bits por peso) del modelo Qwen4-35B-A3B sometido a un proceso de "abliteration" (eliminacion de los mecanismos de rechazo) por parte de OBLITERATUS. El autor de esta ficha, PersonneAdmin, ha reconstruido el archivo combinando los tensores modificados del checkpoint BF16 de OBLITERATUS con la asignacion de tipos de cuantizacion de ISTA-DASLab (GSQ-RCO), de modo que el resultado conserva la estructura, el orden de tensores y los metadatos del archivo original de ISTA.

El modelo es un transformer de tipo Mixture-of-Experts con 35B parametros totales y 3B activos por token, e incorpora modulos de atencion con estado (SSM) y un cabezal MTP (multi-token prediction) para decodificacion especulativa. La cuantizacion ocupa 15,54 GB en disco (14,03 GB en GPU) y esta pensada para ejecutarse en una unica GPU de consumo, en concreto una Radeon RX 7900 XTX, mediante el motor Citron o llama.cpp.

La relevancia de esta publicacion es doble: por un lado demuestra una tecnica de "splicing" quirurgico de cuantizaciones que permite trasplantar modificaciones de pesos sobre un archivo GGUF ya optimizado sin re-cuantizar todo el modelo; por otro, ofrece una variante sin censura de un modelo de 35B ejecutable en hardware de gama alta de consumo. El autor advierte que no se han ejecutado evaluaciones de perplejidad, divergencia KL ni tasa de rechazo sobre este archivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion con estado (SSM) y cabezal MTP |
| Parametros totales | 35B (395.158.784 en el subconjunto safetensors reportado) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS principal (3,25 bpw); tensores modificados en IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parametros totales y aproximadamente 3B activos por token, combinando capas de atencion con proyecciones de estado (tensores `ssm_out`, `attn_output`) y capas feed-forward con expertos enrutados (`ffn_down_exps`, `ffn_down_shexp`). Incluye un cabezal MTP (multi-token prediction) fechado el 2026-12-07 que habilita decodificacion especulativa nativa, y una tabla n-gram separada en el shard 2 que no forma parte de este repositorio.

El proceso de abliteration de OBLITERATUS modifica unicamente 93 de los 911 tensores del checkpoint: todas las proyecciones de escritura hacia el flujo residual en las capas 6 a 39 (34 `ffn_down_shexp`, 25 `ssm_out`, 24 `ffn_down_exps`, 9 `attn_output`) mas el cabezal de salida. Los 818 tensores restantes son byte a byte identicos al archivo de ISTA-DASLab, incluido el embedding de tokens. PersonneAdmin cuantizo esos 93 tensores desde el BF16 de OBLITERATUS usando la matriz de importancia (imatrix) de Unsloth y los injerto en una copia del archivo de ISTA, respetando el tipo de cuantizacion que la asignacion RCO da a cada tensor. Los tensores modificados usan cuantizacion imatrix estandar, no los codigos optimizados de GSQ. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni las fases de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja compatible con llama-server.
- Razonamiento y codigo: el autor reporta 326 tok/s en generacion de codigo con el drafter DFlash2.
- Capacidades de vision a traves del proyector multimodal `mmproj-BF16.gguf` en llama.cpp.
- Decodificacion especulativa mediante el cabezal MTP nativo o el drafter externo DFlash2.
- Soporte de multiples slots paralelos en llama-server.
- Comportamiento sin censura: responde a peticiones que el modelo original rechaza, segun la comprobacion superficial del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo: el archivo IQ3_XXS ocupa 14,03 GB en GPU, por lo que cabe en una Radeon RX 7900 XTX (24 GB) junto con el drafter y el proyector de vision, permitiendo servir un modelo de 35B en hardware de gama alta domestica.
- Generacion de codigo de alta velocidad: con Citron y DFlash2 Q8_0 se midieron 326 tok/s en codigo, adecuado para autocompletado en IDE o generacion de tests en pipelines de CI/CD.
- Asistencia conversacional sin filtros editoriales: util para investigacion sobre comportamiento de modelos, red teaming y estudios de alineacion, dado que el proceso de abliteration elimina los rechazos.
- Procesamiento de imagenes y texto combinados: con `mmproj-BF16.gguf` en llama-server se pueden enviar imagenes junto a prompts de texto para descripcion, extraccion de datos o respuesta a preguntas visuales.
- Servicio local con multiples clientes: llama-server admite slots paralelos, lo que permite atender varias peticiones concurrentes desde una unica instancia en una estacion de trabajo.
- Decodificacion especulativa en produccion: el cabezal MTP nativo (`--spec-type draft-mtp`) o el drafter DFlash2 aceleran la inferencia entre un 50 y un 60 por ciento respecto al archivo sin drafter (205 tok/s de referencia).
- Experimentacion con cuantizaciones hibridas: el repositorio incluye los scripts de construccion en `build/` y la lista `changed-tensors.txt`, lo que sirve como referencia para replicar la tecnica de splicing sobre otros modelos.

## Benchmarks y rendimiento

El autor unicamente publica mediciones de velocidad de inferencia en una RX 7900 XTX (2026-12-13, muestreo activo, razonamiento desactivado), no benchmarks de calidad:

| Configuracion | Codigo (tok/s) | Prosa (tok/s) |
|---|---|---|
| Citron + DFlash2 Q8_0 (conteo del motor) | 326 | 207 |
| Citron + DFlash2 tras proxy OpenAI (cliente) | 321 | 154 |
| Citron sin drafter, archivo original de ISTA | 205 | no disponible |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no ha ejecutado evaluaciones de divergencia KL, perplejidad ni tasa de rechazo sobre este archivo.

## Requisitos de hardware

- VRAM estimada: 14,03 GB para el modelo principal en GPU segun el autor; el archivo completo en disco son 15,54 GB.
- El shard 2 (tabla n-gram) no se incluye en el repositorio y debe descargarse por separado desde ISTA-DASLab (21,76 GB en Q8_0 o en BF16).
- GPU verificada: una Radeon RX 7900 XTX (24 GB) con Citron y llama.cpp.
- GPU consumer compatibles por VRAM: RTX 4090 (24 GB), RTX 4080 Super (16 GB, justo para el modelo sin drafter ni vision), RX 7900 XTX (24 GB). No hay datos de rendimiento para GPUs NVIDIA en la informacion disponible.
- Despliegue: Citron (solo texto, una peticion a la vez) y llama.cpp / llama-server (vision, slots paralelos, MTP).
- Throughput medido: 205 a 326 tok/s segun configuracion, en una unica RX 7900 XTX.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED-GSQ-RCO (este) | 35B totales / 3B activos | no disponible | IQ3_XXS hibrida | Apache-2.0 | Sin censura, vision, MTP, 14 GB en GPU |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / 3B activos | no disponible | GSQ-RCO IQ3_XXS | Apache-2.0 | Version original con rechazos, misma asignacion de tipos |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | no disponible | BF16 | Apache-2.0 | Checkpoint sin cuantizar del que deriva este archivo |

No se dispone de datos de benchmarks que permitan comparar la calidad relativa entre estas variantes. La unica diferencia funcional documentada es la eliminacion de rechazos en las versiones OBLITERATED.

## Limitaciones y advertencias

- No se han ejecutado evaluaciones de perplejidad, divergencia KL ni tasa de rechazo sobre este archivo; la calidad solo se comprobo de forma superficial.
- El proceso de abliteration puede degradar capacidades de razonamiento, seguridad o coherencia en dominios sensibles; no hay mediciones que lo cuantifiquen.
- Los tensores modificados usan cuantizacion imatrix estandar en lugar de los codigos optimizados de GSQ, lo que puede introducir una perdida de calidad adicional en esas capas respecto al archivo original de ISTA.
- El shard 2 (tabla n-gram) no esta incluido: hay que descargarlo por separado desde ISTA-DASLab y renombrarlo manualmente, un paso propenso a errores.
- El modelo no incluye mecanismos de rechazo, por lo que no es adecuado para aplicaciones orientadas al usuario final sin una capa de moderacion externa.
- El autor advierte que las cifras de velocidad son ejecuciones cortas y no un benchmark; no hay datos de latencia en produccion ni de concurrencia.
- No hay informacion sobre idiomas soportados, longitud de contexto ni sesgos conocidos del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de rechazos traslada al integrador toda la responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PersonneAdmin/Qwen4-35B-A3B-OBLITERATED-GSQ-RCO-GGUF
- Modelo base OBLITERADO: https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Cuantizacion original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Drafter DFlash2 de gufo-org: https://huggingface.co/gufo-org/Qwen4-35B-A3B-DFlash2-GGUF
- Motor Citron: https://github.com/kazuho/citron
