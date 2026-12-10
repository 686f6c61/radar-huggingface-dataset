# queelius/nemotron-3.5-lightning-groundcheck-grpo

## Resumen

Nemotron-3.5-Lightning-30B-A3B GroundCheck es un ajuste fino del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, desarrollado por el usuario queelius en el contexto de la competicion WhiteCircle Halo. El objetivo concreto del ajuste es la verificacion de afirmaciones web con citas literales (verbatim quote-grounded web claim verification) sobre paginas tecnicas recientes de noviembre y diciembre de 2026. El modelo parte de una arquitectura hibrida Nemotron H (atencion, capas Mamba y expertos MoE agrupados) con 31.577.940.288 parametros totales y aproximadamente 3.000 millones de parametros activos por token, segun el sufijo A3B del nombre.

El entrenamiento combina una primera fase de LoRA SFT en dos etapas (atencion, Mamba y expertos MoE agrupados, con fusion nativa de los adaptadores de expertos al guardar) seguida de un GRPO offline determinista con parametros `dapo`, `kl_beta: 0.04` y `lr: 1e-5`. Todo el proceso se ejecuto en una unica GPU H200. El checkpoint publicado corresponde al brazo 2a, `ckpt-90`, que segun la model card es el campeon de la comparativa interna con 71,67 % de precision estricta agrupada en 360 elementos no vistos y 12,50 % de fabricacion de citas.

La relevancia actual del modelo radica en su perfil de eficiencia: alcanza 71,48 % +/- 0,32 % de precision estricta en modo `nothink` con unos 124 tokens de media, superando al modelo base en modo `think` sin limite (58,05 % con 2.598,7 tokens) por 13,43 puntos porcentuales usando 21 veces menos tokens. Es un caso de estudio de ajuste fino especializado sobre un modelo MoE hibrido de NVIDIA, con evaluacion pareada McNemar y semillas multiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H hibrida (atencion + Mamba + MoE con expertos agrupados) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3.000 millones (sufijo A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; repo de 63,2 GB) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Nemotron H del modelo base de NVIDIA, que combina capas de atencion con capas de espacio de estados (Mamba) y capas de mezcla de expertos (MoE) con expertos agrupados. El ajuste fino se realizo con WhiteCircle Halo en dos etapas de LoRA SFT que cubren atencion, Mamba y expertos MoE agrupados, con la opcion nativa `merge_expert_lora_on_save: true` para fusionar los adaptadores de expertos al guardar. Sobre esa base se aplico un GRPO offline determinista con `dapo`, `kl_beta: 0.04` y `lr: 1e-5`, ejecutado en una sola GPU H200.

Los datos de entrenamiento proceden del dataset `queelius/groundcheck-firecrawl-2026`: 140 paginas primarias de documentacion tecnica, notas de version y avisos de seguridad de noviembre y diciembre de 2026, repartidas en 50 hosts disjuntos y raspadas con Firecrawl v2 (185 creditos). Las trazas verificadas de la etapa 1 de SFT se generaron con `nvidia/Nemotron-3-Ultra-550b-a55b` en Nebius Token Factory (coste de 3,38 USD) y se filtraron de forma 100 % determinista (0 % de fabricacion de citas), combinadas con replay de UltraChat-200k bajo licencia MIT en una proporcion 80/20. El conjunto SFT final consta de 820 filas.

## Capacidades

- Verificacion de afirmaciones web con citas literales: el modelo responde citando fragmentos exactos del contexto proporcionado y marca como no verificables las afirmaciones que no aparecen en la fuente.
- Modo `nothink` (respuesta rapida, `max_tokens = 1024`) y modo `think` (razonamiento extendido, `max_tokens = 4096`, con etiquetas think).
- Razonamiento multi-paso orientado a evidencia documental y deteccion de afirmaciones adversariales no verificables.
- Generacion de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Capacidad general preservada parcialmente mediante replay de UltraChat (80/20), con una caida medida en `general_sanity_150` de 80,00 % a 71,33 %.
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Verificacion de documentacion tecnica: el modelo recibe un fragmento de pagina y una afirmacion, y devuelve una cita literal que la respalda o la marca como no verificable. Es adecuado porque fue entrenado especificamente sobre paginas de documentacion, notas de version y avisos de seguridad de 2026.
- Moderacion de contenido generado: en un pipeline de publicacion automatica, el modelo comprueba que cada afirmacion del texto tenga respaldo literal en las fuentes citadas, con una tasa de fabricacion de citas del 12,50 % en modo `nothink` y 0,00 % en el regimen adversarial no verificable.
- Auditoria de respuestas de asistentes: se puede usar como verificador de segundo nivel que revisa las respuestas de otro modelo contra el corpus recuperado, aprovechando su bajo coste en tokens (unos 124 tokens de media por verificacion).
- Deteccion de afirmaciones no verificables: en el regimen `adversarial_unverifiable` alcanza 97,10 % de precision estricta con 0,00 % de fabricacion de citas (0 de 69), lo que lo hace util para marcar contenido sin respaldo antes de su publicacion.
- Extraccion de evidencia en buscadores internos: integrado tras un motor de recuperacion, el modelo selecciona el pasaje exacto que responde a una consulta sobre documentacion de producto o avisos de seguridad.
- Evaluacion de calidad de corpus: el modelo puede puntuar pares afirmacion-fuente de un dataset para filtrar ejemplos con citas no verificables antes de usarlos en entrenamiento.
- Generacion asistida con trazabilidad: en herramientas de redaccion tecnica, el modelo propone frases acompanadas de la cita literal de la fuente, facilitando la revision humana.

## Benchmarks y rendimiento

Resultados de la model card sobre 360 elementos estrictamente no vistos (240 de hosts fuera de distribucion y 120 de hosts nuevos), con semilla 42. La columna "Strict" es precision estricta y "Fab" es fabricacion de citas.

| Brazo | Modo | Strict agrupado (360) | Fab agrupado | Avg tokens | Trunc | general_sanity_150 |
|---|---|---:|---:|---:|---:|---:|
| Base | `nothink 1024` | 46,11 % | 41,11 % | 166,4 | 0,3 % | 80,00 % |
| Base | `think 4096` | 58,05 % | 9,17 % | 2.598,7 | 22,5 % | 80,00 % |
| SFT `ckpt-75` | `nothink 1024` | 70,84 % | 15,00 % | 127,3 | 0,0 % | 73,33 % |
| SFT `ckpt-75` | `think 4096` | 61,39 % | 8,05 % | 2.277,4 | 18,1 % | 73,33 % |
| 2a `ckpt-60` | `nothink` | 70,56 % | 12,69 % (aprox.) | 123 | 0,0 % | 73,33 % |
| 2a campeon `ckpt-90` (este modelo) | `nothink 1024` | 71,67 % | 12,50 % | 123,3 | 0,0 % | 71,33 % |
| 2a campeon `ckpt-90` (este modelo) | `think 4096` | 58,89 % | 7,78 % | 2.279,7 | 18,9 % | 71,33 % |

Estabilidad con tres semillas (42, 137, 2026) en modo `nothink 1024`: precision estricta agrupada de 71,48 % +/- 0,32 % (`eval_ood_hosts` 71,67 % +/- 0,00 %; `eval_fresh_live` 71,11 % +/- 0,96 %) y fabricacion de citas de 12,69 % +/- 0,32 % en 124,0 +/- 0,95 tokens de media. En el regimen `adversarial_unverifiable` (n = 69) la precision estricta sube de 75,36 % (17,39 % de fabricacion) a 97,10 % con 0,00 % de fabricacion (0 de 69).

Pruebas McNemar exactas pareadas (n = 360, semilla 42): campeon 2a `ckpt-90` frente a base en `nothink`, estricta +101/-10 (p = 4,4e-20) y fabricacion +7/-109 (p = 1,2e-24); SFT frente a base en `nothink`, estricta +95/-7 (p = 7,9e-21) y fabricacion +10/-102 (p = 2,4e-20); campeon 2a frente a SFT en `nothink`, fabricacion +2/-12 (p = 0,0129) y estricta +14/-11 (p = 0,69); 2a `ckpt-60` frente a base en `think`, estricta +40/-23 (p = 0,0430).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 31,58 mil millones de parametros totales, en BF16 los pesos ocupan unos 63 GB, por lo que se necesita al menos una GPU de 80 GB (A100 80 GB, H100 80 GB o H200) para inferencia sin cuantizar.
- GPU recomendadas: H200 (configuracion usada en el entrenamiento y en la reproduccion con vLLM), A100 80 GB, H100 80 GB.
- Cabe en GPU de consumo: no en BF16 con los pesos completos. No se ha publicado una version GGUF cuantizada en la informacion disponible; con cuantizacion de 4 bits el modelo rondaria los 16-18 GB, lo que podria caber en una RTX 4090 de 24 GB, pero este dato no esta confirmado por el autor.
- Opciones de despliegue: vLLM con los flags de Nemotron (la evaluacion del autor lanza vLLM automaticamente), transformers. Otros backends como llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles. Como referencia de coste, el modo `nothink` genera unos 123,3 tokens de media por respuesta frente a los 2.279,7 del modo `think`, una reduccion de aproximadamente 18 veces en tokens generados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision estricta (360) | Fab. citas | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Nemotron-3.5-Lightning-30B-A3B GroundCheck (este) | 31,58 B totales / aprox. 3 B activos | no disponible | 71,67 % (`nothink`) | 12,50 % | nvidia-open-model-license | Hugging Face |
| NVIDIA Nemotron-3.5-Lightning-30B-A3B (base) | 31,58 B totales / aprox. 3 B activos | no disponible | 58,05 % (`think`) | 9,17 % | nvidia-open-model-license | Hugging Face |
| SFT `ckpt-75` (intermedio del mismo autor) | 31,58 B totales / aprox. 3 B activos | no disponible | 70,84 % (`nothink`) | 15,00 % | nvidia-open-model-license | no publicado como checkpoint independiente |

No se dispone de datos de benchmarks de otros modelos de verificacion de afirmaciones con citas en la informacion proporcionada, por lo que la comparativa se limita a los brazos internos del mismo ajuste y al modelo base.

## Limitaciones y advertencias

- Degradacion de capacidad general: `general_sanity_150` cae de 80,00 % (120/150) en el modelo base a 73,33 % en el SFT y a 71,33 % (107/150) en este checkpoint. El replay 80/20 de UltraChat preserva la mayor parte, pero no toda.
- Fabricacion de citas residual: 12,50 % en modo `nothink` agrupado, aunque baja a 0,00 % en el regimen adversarial no verificable. En produccion conviene validar las citas contra la fuente antes de publicarlas.
- El modo `think` empeora la precision estricta (58,89 %) y dispara los tokens a 2.279,7 de media, con un 18,9 % de respuestas truncadas a 4.096 tokens. Para esta tarea el modo `nothink` es claramente superior.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan disponibles; el entrenamiento se realizo sobre paginas en ingles de documentacion tecnica de 2026, por lo que el rendimiento fuera de ese dominio y ese idioma no esta evaluado.
- Restricciones de licencia: hereda la NVIDIA Open Model License del modelo base; es necesario revisar sus terminos para uso comercial.
- Semilla de entrenamiento unica (42): la evaluacion usa tres semillas de muestreo, pero el SFT y el GRPO solo se entrenaron con una, lo que limita las garantias de reproducibilidad del proceso de ajuste.
- El modelo esta especializado en verificacion de afirmaciones web con citas; su uso como modelo generalista de proposito multiple no esta respaldado por las evaluaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/queelius/nemotron-3.5-lightning-groundcheck-grpo
- Dataset y artefactos de auditoria: https://huggingface.co/datasets/queelius/groundcheck-firecrawl-2026
- Arena interactiva (sin inicio de sesion): https://huggingface.co/spaces/queelius/nemotron-groundcheck-arena
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio WhiteCircle Halo: https://github.com/whitecircle/halo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
