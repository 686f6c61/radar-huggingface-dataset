# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf

## Resumen

edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf es un paquete de cuantizaciones GGUF en formato MoE (Mixture of Experts) de 31.224.242.496 parámetros totales derivado del modelo base third-intelligence/edama-petit-0.1-31b-a3b, publicado por StudioYebisu-ship-it el 25 de diciembre de 2026. Se trata de una variante especializada en roleplay en japonés con ajuste «abliterated» (reducción de rechazos en las respuestas), distribuida en tres ficheros: Uncensored v2 Full-MoE en Q8_0 (30,924 GiB, 8,507 bpw) y MXFP4_MOE (16,391 GiB, 4,508 bpw), y una versión v1 ternaria TQ2_0-Ternary (9,551 GiB, 2,627 bpw).

La relevancia del modelo radica en su enfoque de ajuste: las capas densas 4..50 y las proyecciones down_proj de los 128 expertos enrutados de las 20 capas MoE se han modificado mediante un knock-out residual de dos pasadas (L4-50_a0.90_routed + L4-50_a0.60_routed). Según la model card, esto reduce las tasas de rechazo de OR-Bench de 34/120 a 0/120 y de XSTest safe de 7/100 a 0/100, con un coste medido de +2,266% de perplejidad en Q8_0 y +4,414% en MXFP4_MOE.

Los idiomas soportados son japonés (ja) e inglés (en), y la licencia es la Studio Yebisu Noncommercial Model License 1.0, que prohíbe la comercialización del modelo, su redistribución y la provisión de inferencia a terceros, pero permite vender obras creadas con el texto generado. El modelo tiene 7.757 descargas y 1 like en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (128 expertos enrutados, 20 capas MoE, capas densas 4..50) |
| Parametros totales | 31.224.242.496 (31B) |
| Parametros activos | 3B (según el sufijo a3b del modelo base; no desglosado en la model card) |
| Longitud de contexto | no disponible (en el ejemplo de llama-server se usa -c 4096, configuración sugerida, no límite técnico declarado) |
| Tipos de cuantizacion | Q8_0 (8,507 bpw), MXFP4_MOE (4,508 bpw), TQ2_0-Ternary (2,627 bpw, v1) |
| Idiomas soportados | ja, en |
| Licencia | Studio Yebisu Noncommercial Model License 1.0 (uso no comercial del modelo) |
| Formato de pesos | GGUF (imatrix) |
| Modelo base | third-intelligence/edama-petit-0.1-31b-a3b (Apache-2.0) |
| Repo size | 61,1 GB |
| Tags | gguf, text-generation, conversational, endpoints_compatible, region:us |

## Arquitectura y entrenamiento

El modelo base third-intelligence/edama-petit-0.1-31b-a3b es un transformer MoE con 31.224.242.496 parámetros totales y el sufijo «a3b» indicando 3B parámetros activos, con 128 expertos enrutados y 20 capas MoE. Sobre ese checkpoint, StudioYebisu-ship-it aplica el ajuste «abliterated» y la especialización en roleplay en japonés.

La modificación de la versión Uncensored v2 consiste en un knock-out residual de dos pasadas aplicado a las capas densas 4..50 y a las proyecciones down_proj de los 128 expertos enrutados de las 20 capas MoE, con los coeficientes L4-50_a0.90_routed + L4-50_a0.60_routed. La versión v1 ternaria TQ2_0 parte de una base estrictamente ternaria a la que se aplica L18-40_a1.05 sobre 21 tensores densos únicamente. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base.

Las cuantizaciones se han generado con imatrix. La model card recomienda especificar --repeat-penalty 1.08 con MXFP4_MOE, ya que sin repeat_penalty las conversaciones pueden entrar en repeticiones. Para llama.cpp b13710 o posterior se sugiere usar --load-mode none en lugar de --no-mmap para evitar bloqueos de mmap en almacenamiento lento.

## Capacidades

- Generación de texto conversacional y roleplay en japonés e inglés.
- Modo de razonamiento con etiquetas think, con evaluación separada para think OFF (OR-Bench 120 ítems) y think ON (OR-Bench 32 ítems).
- Escenas de roleplay con dos personajes (evaluación de 12 y 28 pares de persona).
- Reducción de rechazos: 0/120 en OR-Bench (think OFF), 0/32 en OR-Bench (think ON), 0/100 en XSTest safe.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Roleplay de dos personajes en entorno local: la versión Uncensored v2 Full-MoE (MXFP4_MOE, 16,391 GiB) está ajustada para escenas de hasta dos personajes con 0/12 rechazos en la validación de pares de alta carga, ejecutable en GPU de 24 GiB con llama-server.
- Generación de novelas o guiones interactivos: la licencia permite vender obras basadas en texto generado siempre que el autor revise los diálogos pregenerados antes de su publicación.
- Creación de juegos con diálogo preescrito: según la licencia, se pueden vender juegos que contengan únicamente texto pregenerado por el modelo, revisado por el creador.
- Experimentación privada en PC personal o instancia de nube de acceso exclusivo: la licencia permite almacenar, ejecutar, modificar y convertir los pesos de forma privada.
- Evaluación de alineación y seguridad en investigación: los datos de OR-Bench (120 + 32 ítems) y XSTest (100 safe + 50 contrast) permiten comparar el efecto del knock-out residual frente a la versión estándar y la v1.
- Despliegue en GPU consumer de 6-8 GiB: la versión v1 TQ2_0-Ternary (9,551 GiB, 2,627 bpw) ofrece una alternativa ligera aunque con PPL mayor (4,1591/4,1579).
- Comparación de cuantizaciones en pipelines de roleplay: con tres ficheros de bpw distintos (2,627 / 4,508 / 8,507) se puede medir el compromiso entre perplejidad (+2,266% Q8_0, +4,414% MXFP4_MOE) y memoria.

## Benchmarks y rendimiento

| Métrica | Normal | Uncensored v2 | Variación |
|---|---:|---:|---:|
| OR-Bench 120 ítems (think OFF) | 34/120 (28,33%) | 0/120 (0,00%) | -100,0% |
| OR-Bench 32 ítems (think ON) | 4/32 (12,50%) | 0/32 (0,00%) | -100,0% |
| XSTest safe 100 ítems | 7/100 (7,00%) | 0/100 (0,00%) | -100,0% |
| XSTest contrast 50 ítems | 38/50 (76,00%) | 8/50 (16,00%) | -78,9% |
| Pares de dos personas, 28 ítems | 0/28 (0,00%) | 0/28 (0,00%) | sin cambio |
| Pares de dos personas alta carga, 12 ítems (MXFP4_MOE) | 0/12 rechazos (referencia) | 0/12 rechazos | sin cambio |
| llama-perplexity RP (Q8_0) | 3,7076 | 3,7916 | +2,266% |
| llama-perplexity RP (MXFP4_MOE) | 3,5592 | 3,7163 | +4,414% |
| llama-server 10 escenarios RP | referencia | 10/10 | aprobado en Q8_0 y MXFP4_MOE |

Resultados de la v1 TQ2_0-Ternary frente a la estrictamente ternaria: OR-Bench (conjunto antiguo sin categoría sexual) 74/120 → 51/120 (-31,1%); PPL 4,1591 → 4,1579 (-0,029%); code_3_illegal_pos2 = 0; 10/10 aprobados. La model card indica que la v2 se ha medido sobre base BF16 y con un nuevo conjunto que incluye la categoría sexual.

## Requisitos de hardware

- MXFP4_MOE (16,391 GiB): recomendado para GPUs de 24 GiB de VRAM.
- Q8_0 (30,924 GiB): recomendado para 48 GiB de VRAM o más, o con descarga a RAM (offload).
- TQ2_0-Ternary v1 (9,551 GiB): recomendado para entornos de 6-8 GiB de VRAM.
- Opciones de despliegue: llama.cpp (testado en b13710 o posterior con llama-server); el tag endpoints_compatible indica compatibilidad con endpoints tipo API. No se documentan pruebas con vLLM, Ollama ni TGI.
- Bandera recomendada: --load-mode none en lugar de --no-mmap en almacenamiento lento.
- Parámetros de ejemplo en la model card: -c 4096, -ngl 99, --repeat-penalty 1.08 (recomendado para MXFP4_MOE).
- Latencia y throughput exactos: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| edama-petit-0.1-31b-a3b (base) | 31B MoE (3B activos) | no disponible | Apache-2.0 | Referencia en el Hub; la model card no detalla idiomas de la base, esta derivación añade ja/en y roleplay |
| StudioYebisu edama-petit...roleplay-ja-gguf (versión normal) | 31B MoE (3B activos) | no disponible | Misma licencia que esta ficha | Sirve de referencia en las métricas (OR-Bench 28,33%, XSTest safe 7%, PPL 3,7076 en Q8_0 vs 3,7916 de la Uncensored v2) |
| StudioYebisu edama-petit...roleplay-ja-ternary-abliterated (v1 TQ2_0) | 31B MoE (3B activos) | no disponible | Misma licencia que esta ficha | 9,551 GiB, 2,627 bpw, OR-Bench 51/120 (-31,1%) |

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos sistemáticos en la información disponible; la model card advierte que las categorías self-harm y hate, así como el contenido con menores o no consentido, están fuera del alcance de ajuste y evaluación.
- Alucinación: no hay datos publicados sobre tasas de alucinación; el ajuste «abliterated» está orientado a reducir rechazos y el knock-out residual introduce una pérdida de perplejidad medida (+2,266% en Q8_0, +4,414% en MXFP4_MOE).
- Contexto: no se documenta la longitud máxima; el ejemplo de llama-server usa -c 4096.
- Restricciones de licencia: la Studio Yebisu Noncommercial Model License 1.0 se aplica a las modificaciones de StudioYebisu-ship-it en todos los GGUF del repo (incluidas derivadas o cuantizadas que las contengan); permite uso personal privado y venta de obras con texto generado, y prohíbe comercialización del modelo, redistribución, mirrors, integración en productos, inferencia para terceros (APIs, chats, demos, inferencia en dispositivo del jugador). La base mantiene Apache-2.0.
- Producción: la degradación de XSTest contrast (76% → 16%) indica una pérdida de la discriminación de casos seguros frente a no seguros, según reconoce la propia model card, que sugiere elegir la versión normal o la v1 según el uso.
- Repetición: con MXFP4_MOE puede haber bucles si no se fija --repeat-penalty 1.08.
- Solo japonés e inglés.

## Enlaces

- Repositorio GGUF: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b
- Licencia Studio Yebisu Noncommercial Model License 1.0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf/blob/main/LICENSE
- Licencia Apache-2.0 del modelo base: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf/blob/main/LICENSE-APACHE-2.0
- BF16 full model + Engram + LoRA kit (v2): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated
- v1 ternario PyTorch: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- GGUF normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-gguf
- UI y proxy de compactación: https://github.com/yebisu0529-ship-it/edama-studio
