# TechPrototyper/NemoChonk-Nano-95B-A7B-Preview-abliterated-d030-vllm

## Resumen

NemoChonk-Nano-95B-A7B-Preview-abliterated-d030-vllm es una variante derivada del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview) de Mistral AI, publicada por TechPrototyper. Se trata de un fine-tune del tipo "abliteración parcial": se ha aplicado una edición de ablación direccional de baja intensidad (dosis 0.30) sobre 72 tensores que escriben en los flujos residuales de 28 de los 40 bloques decodificadores del modelo base.

El modelo base emplea una arquitectura MoE con atención lineal GDP, atención dispersa DSA, expertos enrutados cuantizados en MXFP4 y una columna vertebral multimodal (codificador de visión más adaptador). La edición reduce moderadamente la tendencia a rechazar peticiones, pero no elimina la censura: en la sonda de rechazo del autor, el modelo sigue declinando entre el 54 % y el 58 % de las solicitudes que el original rechaza en un 86–87 %.

Su relevancia actual radica en que ejemplifica un patrón emergente de derivados comunitarios que modifican directamente los pesos para ajustar el comportamiento de rechazo manteniendo el formato nativo de Mistral y la compatibilidad con forks de vLLM. El artefacto se distribuye con los mismos shards `consolidated-*.safetensors`, `params.json` y `tekken.json`, por lo que se carga exactamente igual que el modelo original bajo la misma licencia de Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención lineal GDP y atención dispersa DSA (Mistral 5 Nano) |
| Parametros totales | 95B |
| Parametros activos | 7B |
| Longitud de contexto | no disponible (el tag indica "long-context") |
| Tipos de cuantizacion | MXFP4 (expertos enrutados), MXFP8 en carga (outputs de atención dispersa y expertos compartidos), BF16 |
| Idiomas soportados | 48 idiomas, entre ellos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (LICENSE.md sin modificar) |
| Formato de pesos | Mistral-native `consolidated-*.safetensors` (4 shards), `params.json`, `tekken.json`; repo de 63.3 GB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts con 40 bloques decodificadores, 512 expertos enrutados por capa MoE (14 336 expertos MXFP4 en total), y un codificador de visión con adaptador multimodal. Alterna bloques con atención lineal GDP y bloques con atención dispersa DSA. Incluye además un drafter MTP para decodificación especulativa y un módulo de expertos compartidos. La cuantización nativa combina expertos enrutados en MXFP4 con tensores de atención dispersa y expertos compartidos almacenados en BF16 y cuantizados a MXFP8 en el momento de la carga por vLLM (`fp8_e4m3` con escala de potencia de 2 por bloque de 1×32).

El proceso de abliteración aplicado por TechPrototyper consiste en, para cada bloque `b` entre 8 y 35, modificar cada tensor denso que escribe en el flujo residual según `W' = W − c · B_b B_bᵀ W`, con `c = 0.345` (dosis 0.30 × la fuerza 1.15 de OpenUncensored). La base ortonormal de rango 3 `B_b` proviene de `OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored`, no del autor de esta ficha. Los tensores editados son: 23 salidas de atención lineal GDP, 5 salidas de atención dispersa, 22 `routed_expert_up_proj` y 22 `shared_experts.w2`. Ninguno de los 14 336 expertos MXFP4 enrutados, router, proyecciones de lectura, normas, embedding, cabeza LM, drafter MTP ni codificador de visión se ha modificado (byte-idénticos al base). El redondeo de los tensores MXFP8 se realizó sobre la rejilla real que sirve vLLM (`T = (I − c B Bᵀ) · Q(W)`) con feedback de error en 5 pasadas; el residuo de redondeo a lo largo de `B` es ≤ 0.44 % para BF16 y ≤ 0.06 % para tensores cuantizados. El componente de rechazo residual medido tras el redondeo es 0.655 en cada tensor editado, es decir, se conserva el 65.5 % de la dirección original.

## Capacidades

- Generación de texto y conversación multi-turno en 48 idiomas.
- Razonamiento y modo thinking (el modelo base es de la familia Mistral 5 Nano con etiquetas think).
- Comprensión multimodal de imagen y texto (pipeline `image-text-to-text`); las imágenes atraviesan los bloques decodificadores editados.
- Contexto largo (tag `long-context`; valor concreto no disponible).
- Decodificación especulativa mediante el drafter MTP integrado (compatible con vLLM tras el PR #75718).
- Compatible con tool calling y uso como agente por herencia del modelo base (no se documenta explícitamente en la model card).
- Comportamiento de rechazo atenuado respecto al original: en la sonda del autor, el modelo sigue rechazando el 54–58 % de solicitudes que el base rechaza el 86–87 % de las veces.

## Casos de uso

- Servicio de chat multimodal en producción: el modelo acepta entradas de imagen y texto y puede desplegarse en vLLM con API compatible OpenAI; la cuantización MXFP4/MXFP8 reduce el coste de memoria respecto a un BF16 completo.
- Evaluación comparativa de técnicas de abliteración: el artefacto permite comparar experimentalmente el efecto de una dosis 0.30 frente al original (dosis 0) y al modelo de OpenUncensored (dosis 1.0) manteniendo byte-idénticos todos los tensores no residuales.
- Investigación sobre sesgo y seguridad en modelos abiertos: útil como caso de estudio controlado donde los pesos de embedding, visión, cabeza LM y drafter son exactamente los del base.
- Razonamiento largo con contexto extenso: el tag `long-context` y la arquitectura GTP/DSA están pensados para documentos largos y tareas de razonamiento multi-paso (el valor exacto de contexto no se detalla).
- Despliegue en hardware compacto tipo DGX Spark (GB10): la model card menciona expresamente un port comunitario de vLLM para DGX Spark (`dgx-spark-inferencetune`) con el que se ejecutó esta variante.
- Fine-tuning sucesivo sobre el modelo editado: al conservarse el formato nativo de Mistral y los archivos originales, un equipo puede partir de este checkpoint como base y aplicar adaptaciones de dominio sin perder la estructura MoE.
- Generación de código y matemáticas en pipelines con tool calling (capacidad heredada del base; no se aportan benchmarks específicos para esta variante).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única métrica reportada en la model card es la sonda de rechazo propia (54–58 % frente a 86–87 % del original) y la medida de residuo de ablación (componente residual 0.655 tras redondeo; error de redondeo ≤ 0.44 % en BF16 y ≤ 0.06 % en tensores cuantizados).

## Requisitos de hardware

- VRAM estimada: el repo ocupa 63.3 GB en disco; con MXFP4 en los 14 336 expertos enrutados y MXFP8 en el resto, una carga completa requiere espacio de pesos sustancialmente menor que un BF16 equivalente, pero el valor exacto en VRAM no está documentado (no disponible).
- GPU recomendadas: DGX Spark (GB10), según la model card, con el port comunitario `dgx-spark-inferencetune` de vLLM y el parche MTP PR #75718.
- Compatibilidad con GPU de consumo: no disponible; el tamaño (95B totales, 7B activos) hace improbable que quepa en una RTX 4090 (24 GB) sin cuantización adicional.
- Opciones de despliegue: vLLM (fork de Mistral con `--tokenizer-mode mistral --config-format mistral --load-format mistral`); el modelo lleva tag `inference: false` en la configuración de la model card, por lo que la carga debe hacerse con la configuración Mistral específica. Ollama, llama.cpp o TGI no están documentados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de la ablacion |
|---|---|---|---|---|
| TechPrototyper/NemoChonk-Nano-95B-A7B-Preview-abliterated-d030-vllm (este) | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Dosis 0.30 (c=0.345), rechazo 54–58 % |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / 7B | no disponible | mistral-5-ecosystem-open-weight-license | Sin editar (rechazo 86–87 %) |
| OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored | 95B / 7B | no disponible | misma licencia Mistral | Dosis 1.0 (c=1.15), componente de rechazo anulado y flipeado al 15 % |

## Limitaciones y advertencias

- El modelo no es "uncensored": conserva el 65.5 % del componente de rechazo y sigue declinando más de la mitad de las solicitudes evaluadas en la sonda del autor.
- La edición puede introducir deriva de calidad; el autor seleccionó la dosis 0.30 como límite superior dentro de un margen predefinido, pero no se publican evaluaciones estándar que lo confirmen.
- Riesgo de alucinación no evaluado en la información disponible; se hereda la incertidumbre del modelo base.
- Restricciones de licencia: se aplica la Mistral 5 Ecosystem Open-Weight License sin modificar; cualquier uso comercial debe revisarse contra ese documento.
- Derivado comunitario no afiliado ni respaldado por Mistral AI ni por OpenUncensored; no se asumen garantías de soporte ni de compatibilidad futura con versiones de vLLM.
- Los archivos de cuantización son específicos de la versión de vLLM con la que se generaron; futuros cambios en el pipeline de carga pueden alterar la semántica de los tensores MXFP8 editados.
- El embedding, la cabeza LM, el adaptador de visión y el drafter MTP no fueron editados, por lo que las decisiones sensibles derivadas del tokenizador y de las proyecciones de lectura permanecen intactas.
- No disponible la longitud exacta de contexto ni el idioma de entrenamiento priorizado; aunque se listan 48 idiomas, no hay garantías de paridad entre ellos.

## Enlaces

- Hugging Face: https://huggingface.co/TechPrototyper/NemoChonk-Nano-95B-A7B-Preview-abliterated-d030-vllm
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Base de OpenUncensored: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Proyecto vLLM: https://github.com/vllm-project/vllm (PR #75718 para el fix de MTP)
