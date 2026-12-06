# starsaway/Qwen4-35B-A3B-uncensored-FP8

## Resumen

Qwen4-35B-A3B-uncensored-FP8 es un checkpoint derivado del modelo Qwen4-35B-A3B de Alibaba Qwen, publicado por el usuario starsaway. Se trata de una versión "abliterated" (sin comportamiento de rechazo) y cuantizada en FP8 con escalado por bloques de 128×128, pensada para servir en motores de alto rendimiento como SGLang y vLLM, y compatible con decodificación especulativa DFlash2 y MTP. El modelo conserva la arquitectura MoE multimodal del original (visión, atención dispersa QSA, Hyper-Connections y un cabezal MTP).

El problema que resuelve es doble: por un lado, ofrece el comportamiento sin censura del adaptador de abliteración de SC117 en formato nativo safetensors FP8, que antes solo existía en GGUF y Strata, y por tanto no era servible en SGLang ni vLLM; por otro, lo hace preservando la fidelidad numérica de la abliteración mediante una permutación inversa exacta de cabezales GDN y una auditoría de autovalores sobre 6.708 matrices modificadas.

Es relevante para investigadores de interpretabilidad mecanicista, safety-alignment y red-teaming local, no para despliegues públicos sin moderación externa. El repo ocupa 60,2 GB y declara 56.823.261.843 parámetros totales en safetensors, aunque la nomenclatura del modelo (35B-A3B) sugiere 35B totales con 3B activos; la discrepancia no está explicada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con Gated DeltaNet, atención dispersa QSA, Hyper-Connections y cabezal MTP |
| Parametros totales | 56.823.261.843 (safetensors); la nomenclatura del modelo indica 35B |
| Parametros activos | 3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | 262.144 tokens (configurado en los ejemplos de SGLang y vLLM) |
| Tipos de cuantizacion | FP8 F8_E4M3 con escala F32 por bloques 128×128 en expertos enrutados; BF16 en embeddings, lm_head, escritores densos, routers, normas y torre de visión |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas (L0–L39), 256 expertos enrutados por capa y un experto compartido, además de un mecanismo de atención lineal Gated DeltaNet (GDN), indexadores de atención dispersa QSA, Hyper-Connections y un cabezal MTP de una capa para decodificación especulativa. Incluye una torre de visión de 27 bloques ViT con merger, lo que habilita entradas de imagen y vídeo. Dispone además de un embedding PLE de n-gramas de 10M × 2048 en la capa 2.

Sobre esa base, starsaway aplica tres procesos. Primero, una abliteración de rango 2 en subespacio residual sobre las capas L8–L33, con dos modos (alpha_off = 1.75 para modo no-thinking y alpha_high = 1.50), fusionada en FP32 y auditada para alcanzar autovalores en [-0.75, -0.50]. Segundo, una permutación inversa exacta de cabezales GDN ((2, 16, 128) → (16, 2, 128)) para evitar la corrupción de columnas al pasar de GGUF a HF. Tercero, una cuantización FP8 de los expertos enrutados mediante GPTQ con calibración Hessiana y divergencia KL, que según la model card reduce la KL de vocabulario completo un 5,53 % y la KL de código un 11,94 % frente a round-to-nearest FP8. Los 52 escritores densos BF16 y los 6.656 expertos FP8 modificados quedan dentro de tolerancias de redondeo declaradas (deriva máxima 7,03 × 10⁻⁴).

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de 262.144 tokens.
- Procesamiento multimodal de imagen y vídeo (pipeline image-text-to-text, torre ViT de 27 bloques intacta).
- Generación de código y matemáticas (la model card cita métricas de KL específicas de código).
- Decodificación especulativa mediante MTP integrado (NEXTN) o con el draft model DFlash2 (block_size=8).
- Modo dual de comportamiento (no-thinking y thinking) heredado del adaptador de abliteración P3.
- Compatibilidad con SGLang y vLLM con tensor parallelism.
- Comportamiento sin rechazo (abliterated): no aplica guardarraíles de alineamiento.
- Soporte de tool calling y agentes: no confirmado explícitamente en la información disponible.

## Casos de uso

- Investigación de interpretabilidad mecanicista: el modelo permite estudiar cómo la proyección de subespacio de rango 2 sobre L8–L33 altera las representaciones internas, con autovalores auditados y trazabilidad completa del proceso de fusión.
- Red-teaming local y evaluación de safety: al carecer de rechazo incorporado, sirve para generar casos adversarios controlados en entornos aislados y medir la robustez de clasificadores externos.
- Servicio de alto throughput en GPU: con FP8 por bloques y decodificación especulativa DFlash2 o MTP, está pensado para SGLang y vLLM con tensor parallelism 2, lo que reduce el coste por token frente a BF16.
- Análisis de documentos largos con imagen: la ventana de 262.144 tokens y la torre de visión permiten procesar informes escaneados o vídeo junto con texto extenso en una sola pasada.
- Flujos creativos sin restricciones: escritura de ficción, guiones o contenido editorial donde el modelo base aplicaría rechazos, siempre que el uso sea legal y conforme a la normativa aplicable.
- Experimentación con decodificación especulativa: permite comparar NEXTN frente a DFlash2 sobre el mismo checkpoint para medir aceleración y tasa de aceptación en cargas reales.
- Fine-tuning o destilación sobre una base ya cuantizada: los escritores densos en BF16 y los routers sin tocar facilitan adaptar el modelo sin descuantizar los expertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas internas de fidelidad de cuantización y abliteración:

| Metrica | Valor |
|---|---|
| Autovalores objetivo del operador rank-2 | [-0.75, -0.50] |
| Autovalores en 52 escritores densos BF16 | [-0.7502, -0.7498] y [-0.5002, -0.4998] |
| Autovalores en 6.656 expertos FP8 | [-0.7497, -0.7493] y [-0.4998, -0.4995] |
| Deriva máxima de proyección FP8 | 7,03 × 10⁻⁴ |
| Reducción de KL de vocabulario completo (GPTQ vs RTN FP8) | -5,53 % |
| Reducción de KL de código (GPTQ vs RTN FP8) | -11,94 % |
| Matrices modificadas auditadas | 6.708 |

## Requisitos de hardware

- VRAM estimada: el repo pesa 60,2 GB, por lo que la inferencia en FP8 requiere al menos ~64 GB de VRAM sumando overhead de KV cache; con contexto de 262.144 tokens el consumo de KV cache crece de forma significativa.
- GPU recomendadas: H100 80 GB, H200, A100 80 GB, o configuraciones multi-GPU con tensor parallelism 2 en GPUs de 40–48 GB (A100 40 GB, L40S, A6000).
- GPU de consumo: no cabe en una RTX 4090 (24 GB) en FP8 sin offloading ni sharding agresivo; sería necesario cuantizar adicionalmente a GGUF, opción no incluida en este repo.
- Despliegue: SGLang (recomendado, con DFlash2 o NEXTN), vLLM con tensor-parallel-size 2, y transformers con trust_remote_code.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| starsaway/Qwen4-35B-A3B-uncensored-FP8 | 56,8B (safetensors) | 262.144 | FP8 bloque 128×128 | Apache-2.0 | Abliterated, multimodal, MTP/DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B (nomenclatura) | 262.144 (según ejemplos) | BF16 | Apache-2.0 | Base alineado, multimodal |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (nomenclatura) | 262.144 (según ejemplos) | FP8 bloque 128×128 | Apache-2.0 | Base alineado, cuantizado oficial |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (nomenclatura) | no disponible | GGUF | Apache-2.0 | Abliterated en formato llama.cpp |

## Limitaciones y advertencias

- Ausencia total de guardarraíles de alineamiento: el modelo puede generar contenido sensible o dañino; requiere moderación externa obligatoria en cualquier servicio público.
- Riesgo de alucinación no evaluado: no hay benchmarks publicados que midan factualidad ni robustez.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe más allá de lo que herede del base.
- Sesgos del modelo base Qwen4-35B-A3B no documentados en esta ficha.
- Discrepancia entre los 56,8B parámetros en safetensors y la nomenclatura 35B-A3B: conviene verificar el conteo real antes de dimensionar hardware.
- La abliteración puede degradar capacidades de razonamiento o instrucción; no se aportan evaluaciones que lo cuantifiquen.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- Licencia Apache-2.0 permite uso comercial, pero el uso de un modelo sin alineamiento en producción conlleva responsabilidad legal y de cumplimiento (RGPD, DSA, AI Act).
- Compatibilidad de cuantización limitada: no se ofrece GGUF ni AWQ en este repo.

## Enlaces

- Hugging Face: https://huggingface.co/starsaway/Qwen4-35B-A3B-uncensored-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador de abliteración: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Draft model DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
