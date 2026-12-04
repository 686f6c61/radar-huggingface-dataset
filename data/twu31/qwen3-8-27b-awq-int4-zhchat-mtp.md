# Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP

## Resumen

Qwen3.8-27B-AWQ-INT4-ZhChat-MTP es una cuantizacion INT4 (W4A16) del modelo multimodal Qwen/Qwen3.8-27B, publicada por el usuario Twu31. El checkpoint esta pensado para servir conversaciones interactivas en tiempo real sobre vLLM, con el modo de razonamiento (thinking) desactivado y con un unico flujo de peticiones. Su interes practico esta en que conserva intacta la cabeza especulativa MTP (multi-token prediction) del modelo original, mantiene la torre de vision y la cabeza de borrador en BF16 y cuantiza a INT8 la capa `lm_head`, lo que permite reducir el peso del modelo de 55,6 GB en BF16 a unos 18,2 GB sin renunciar a la decodificacion especulativa.

El modelo base es de arquitectura hibrida que combina capas de atencion lineal del tipo GDN (gated delta network) con capas de atencion completa, lo que complica el uso de la cache de prefijos y de la decodificacion especulativa; buena parte del trabajo documentado en la model card consiste en verificar que ambas funcionan y en publicar las flags de servicio que las hacen efectivas. El checkpoint esta cuantizado con AutoRound (la rama `main`), aunque el autor incluye tambien variantes AWQ y GPTQ construidas con la misma calibracion.

La relevancia de esta ficha es doble: por un lado, demuestra que un modelo hibrido de este tipo puede sostener turnos conversacionales de 18 tokens con TTFT en torno a 55-60 ms sobre una sola RTX 6000 Ada; por otro, advierte de que ese rendimiento depende de versiones concretas de vLLM (0.30 a 0.33) y de flags especificas. El modelo declara licencia Apache 2.0 y soporte de ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: capas de atencion lineal GDN (gated delta network) combinadas con capas de atencion completa; torre de vision multimodal; cabeza especulativa MTP |
| Parametros totales | 6.260.690.960 (segun safetensors del repo cuantizado); el modelo base Qwen3.8-27B declara 27B en su denominacion |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; las recetas de servicio usan `--max-model-len 12288` |
| Tipos de cuantizacion | INT4 simetrica con grupo de 128 (W4A16), formato `compressed-tensors`; `lm_head` en INT8; torre de vision y cabeza MTP en BF16; variantes AWQ y GPTQ en ramas separadas |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM; kernel Marlin en SM 8.0+, Machete en Hopper) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo Qwen/Qwen3.8-27B, no un modelo entrenado desde cero. La arquitectura del base es hibrida: intercala capas de atencion lineal GDN, que mantienen un estado recurrente tipo SSM, con capas de atencion completa. Esa mezcla es la razon de que la cache de prefijos y la reanudacion de la decodificacion especulativa requieran soporte especifico en vLLM, documentado en los PRs 53945 y 55178 para el estado Mamba y en el 61589 para el primer turno tras un prefijo cacheado. El modelo incluye ademas una torre de vision, lo que explica la etiqueta `image-text-to-text`, y una cabeza MTP de prediccion multi-token que actua como borrador especulativo.

No se detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde al modelo base y no se reproduce en la model card de la cuantizacion. Lo que si se documenta es el proceso de cuantizacion: AutoRound, AWQ y GPTQ sobre los mismos datos de calibracion, con el objetivo declarado de optimizar latencia conversacional en lugar de throughput o precision de benchmarks. Se preserva la cabeza MTP en BF16 y se verifica su funcionamiento con una tasa de aceptacion del borrador del 64 al 73 % en trafico de chat; tambien se verifica DFlash2 con el borrador oficial z-lab/Qwen3.8-27B-DFlash2 (5 capas, 3,85 GB), que rinde 10,0 ms por token con K=7 y 2,7 tokens aceptados por paso.

## Capacidades

- Generacion de texto conversacional multi-turno con modo thinking desactivable mediante `enable_thinking: false`.
- Razonamiento en modo thinking (el modelo base lo soporta; esta build lo desactiva por defecto en las recetas de baja latencia).
- Entrada de imagen y texto (`image-text-to-text`), gracias a la torre de vision conservada en BF16.
- Decodificacion especulativa mediante cabeza MTP integrada, con aceptacion medida del 64 al 73 % en trafico conversacional.
- Decodificacion especulativa alternativa con borrador externo DFlash2.
- Soporte de cache de prefijos en modelo hibrido, con `--prefix-match-unit 16` y cache de estado Mamba en bfloat16.
- Capacidades multilingues limitadas a ingles y chino segun la model card.
- No se documenta soporte de tool calling, function calling ni uso agentico multi-paso en la informacion disponible.

## Casos de uso

- Agentes de voz en tiempo real: el modelo convierte un prompt de unos 1.500 tokens en respuestas de 20 a 60 tokens con TTFT de 55-60 ms y turnos de 235-273 ms en una RTX 6000 Ada, lo que encaja en el presupuesto de latencia de un asistente hablado.
- Asistentes encarnados (robotica, interfaces fisicas): la combinacion de vision y baja latencia por turno permite procesar una imagen de contexto y responder en pocos cientos de milisegundos con un solo flujo.
- Interfaces de chat con system prompt largo: la cache de prefijos con `--prefix-match-unit 16` hace que las preguntas nuevas tras un system prompt cacheado obtengan TTFT de 133 ms en vLLM 0.33 frente a 285 ms sin ella.
- Despliegue en una sola GPU de gama profesional: con 18,2 GB en INT4 el modelo cabe en una RTX 6000 Ada y deja margen para cache KV y estado Mamba, lo que abarata el coste por instancia frente a un despliegue BF16 de 55,6 GB.
- Respuestas largas en un solo flujo: la receta con borrador DFlash2 (10,0 ms por token) es adecuada para generacion extensa donde el coste de TTFT queda amortizado.
- Servicio conversacional bilingue ingles-chino: util para productos dirigidos a esos dos mercados, con la salvedad de que no hay soporte declarado de castellano.
- Evaluacion de pipelines de decodificacion especulativa: el checkpoint sirve como banco de pruebas reproducible para medir MTP y DFlash2 sobre arquitecturas hibridas en distintas versiones de vLLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card reporta exclusivamente latencias medidas de extremo a extremo con un unico flujo y el mismo harness:

| Version de vLLM | Receta | TTFT | Turno de 18 tokens | ms por token |
|---|---|---|---|---|
| 0.29.0 | MTP | 141 ms | 388 ms | no disponible |
| 0.30.0 | MTP | 67 ms | 273 ms | 11,0 ms |
| 0.30.0 (prefijo calentado) | MTP | 59 ms | 237 ms | 11,0 ms |
| 0.31.0 | MTP | 56 ms | 247 ms (turno caliente) | 11,0 ms |
| 0.32.0 | MTP | 58 ms | 237 ms (turno caliente) | 11,0 ms |
| 0.33.0 | MTP | 57 ms | 235 ms (turno caliente) | 10,9 ms |
| 0.29+ | MTP off | 51 ms | 396 ms | no disponible |
| 0.33.0 | DFlash2 (K=7) | 84 ms | 249 ms | 10,0 ms |

Datos adicionales: la tasa de aceptacion del borrador MTP es del 64 al 73 %; los turnos posteriores de una conversacion alcanzan 80-90 ms de TTFT con un 95-98 % de acierto de cache; el borrador DFlash2 acepta 2,7 tokens por paso con K=7. No se ofrecen cifras de throughput agregado ni de precision tras la cuantizacion.

## Requisitos de hardware

- VRAM estimada: 18,2 GB para los pesos en INT4, mas cache KV y estado Mamba; el modelo base en BF16 ocupa 55,6 GB.
- GPU recomendadas: RTX 6000 Ada (todas las mediciones de la model card), A100 y H100 (kernel Marlin en SM 8.0+, Machete en Hopper).
- Cabe en GPU de consumo con 24 GB o mas (por ejemplo RTX 4090) al ser SM 8.9 y usar Marlin, aunque no se aportan mediciones en esa GPU.
- Despliegue: vLLM 0.24 a 0.33 con configuracion cero; las recetas optimizadas requieren 0.29 o superior, y MTP con reanudacion de estado Mamba requiere 0.30 o superior.
- Flags relevantes: `--enable-prefix-caching`, `--prefix-match-unit 16`, `--mamba-ssm-cache-dtype bfloat16`, `--reasoning-parser qwen3`, `--max-num-seqs 8`.
- Latencia: TTFT de 51-67 ms y turnos de 235-396 ms segun receta en una RTX 6000 Ada; 10,0-11,0 ms por token en decodificacion.
- Throughput: no disponible; el autor declara explicitamente que las cifras miden latencia por turno, no throughput maximo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP | 6,26B en safetensors (base 27B) | no disponible (recetas a 12.288) | INT4 W4A16 + lm_head INT8 | Apache 2.0 | Baja latencia conversacional con MTP |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | BF16 (55,6 GB) | Apache 2.0 | Modelo multimodal original |
| z-lab/Qwen3.8-27B-DFlash2 | no disponible (5 capas, 3,85 GB) | no disponible | BF16 | no disponible | Borrador especulativo DFlash2 |

No se dispone de datos de benchmarks que permitan comparar precision frente a otras cuantizaciones del mismo modelo ni frente a modelos de tamano similar. Las variantes AWQ y GPTQ del propio autor (ramas `awq-llmcompressor` y `gptq-llmcompressor`) tienen, segun la model card, velocidad de servicio identica por construccion.

## Limitaciones y advertencias

- La model card no reporta ninguna evaluacion de precision tras la cuantizacion INT4; el impacto en calidad frente al base BF16 es desconocido.
- Las cifras de latencia dependen de versiones concretas de vLLM y de flags especificas; recetas de versiones antiguas (0.24) son hasta un 75 % mas lentas en turno.
- El rendimiento esta medido con un unico flujo y `--max-num-seqs 8`; no hay datos de concurrencia alta ni de throughput agregado.
- Solo se declaran idiomas ingles y chino; no hay soporte declarado de castellano.
- El uso de DFlash2 desactiva los aciertos finos de cache de prefijos del modelo completo, lo que penaliza el TTFT.
- La cabeza MTP requiere vLLM 0.30 o superior para reanudar correctamente el estado Mamba; en versiones anteriores la decodificacion especulativa puede degradarse.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B antes de uso comercial.
- El checkpoint lo publica un tercero (Twu31), no el equipo de Qwen; no hay garantia de mantenimiento ni de equivalencia exacta con el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Twu31/Qwen3.8-27B-AWQ-INT4-ZhChat-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Borrador especulativo DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- PR de vLLM sobre estado Mamba en decodificacion especulativa: https://github.com/vllm-project/vllm/pull/53945
- PR de vLLM sobre reanudacion especulativa: https://github.com/vllm-project/vllm/pull/55178
- PR de vLLM sobre cache de prefijos en el primer turno: https://github.com/vllm-project/vllm/pull/61589
