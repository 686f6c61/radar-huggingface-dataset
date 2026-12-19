# tobiasoberrauch/bienenelfe-mini-mlx

## Resumen

Bienenelfe Mini MLX es un port nativo a MLX (Apple Silicon) del modelo Aleph-Alpha/Bienenelfe-Mini, convertido desde el checkpoint oficial en FP8 a bfloat16. Lo publica el usuario tobiasoberrauch y su objetivo es permitir la ejecucion del modelo en hardware de Apple mediante el framework MLX, manteniendo la fidelidad numerica respecto a la implementacion de referencia del autor original.

El modelo es un transformer Mixture-of-Experts con 11.924.513.024 parametros y un router basado en sigmoid-logit-add (sesgo aplicado antes del top-k, pesos sigmoid sin sesgo), normas sandwich y atencion hibrida de ventana deslizante y atencion completa. El repositorio ocupa 23,9 GB y se distribuye en 5 shards de safetensors (~22 GiB) en BF16.

Su relevancia es practica: permite ejecutar un MoE de ~12B en Macs con Apple Silicon usando mlx-lm, con una verificacion triple frente a la implementacion de referencia de Aleph-Alpha, una implementacion independiente en Torch y los GGUF oficiales (Q4_K_M y Q6_K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bienenelfe1ForCausalLM: Mixture-of-Experts con routing sigmoid-logit-add, sandwich norms, atencion hibrida sliding-window/full |
| Parametros totales | 11.924.513.024 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (port publicado); GGUF Q4_K_M y Q6_K disponibles en el modelo original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, ~22 GiB), libreria mlx |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Bienenelfe1ForCausalLM, un transformer Mixture-of-Experts con routing sigmoid-logit-add: el sesgo se aplica antes del top-k y los pesos son sigmoid sin sesgo, con renormativacion controlada por `norm_topk_prob=false`. Incluye sandwich norms, RMSNorm QK por cabeza y RoPE restringido a las capas de ventana deslizante. La atencion es hibrida, combinando capas de ventana deslizante con capas de atencion completa.

La conversion desde el checkpoint FP8 oficial a BF16 se realizo mediante un pase de sanitizacion idempotente; los gates del router y los sesgos de experto se mantienen en fp32. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: capacidades inferidas del modelo base, no verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: ejecutar un MoE de ~12B en Macs con chip M-series mediante MLX y el fork de mlx-lm, sin depender de GPU NVIDIA ni de servicios en la nube.
- Prototipado de aplicaciones conversacionales en local: usar el pipeline text-generation con `mlx_lm.generate` para iterar sobre prompts y respuestas en un entorno de desarrollo sin coste de API.
- Evaluacion comparativa de cuantizaciones: aprovechar la verificacion frente a GGUF Q4_K_M y Q6_K para medir el impacto de la cuantizacion en perplejidad (ratio PPL 1.028, KL medio 0.12, acuerdo top-1 del 80 %) antes de decidir el formato de despliegue.
- Investigacion sobre routing MoE: el port preserva la semantica exacta del router sigmoid-logit-add, lo que permite estudiar seleccion de expertos y flips near-tie en un backend distinto al original.
- Integracion en pipelines de generacion determinista: para respuestas cortas y deterministicas, el port reproduce el resultado 100 % identico en posicion respecto a la implementacion Torch de referencia, lo que lo hace apto para tests de regresion.
- Despliegue en estaciones de trabajo con memoria unificada: con ~22 GiB en BF16, el modelo cabe en equipos Apple con 32 GB o mas de memoria unificada, sirviendo como alternativa local a modelos densos de tamano similar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de verificacion del port: coincidencia posicional del 100 % en respuestas cortas deterministicas frente a la implementacion Torch de referencia, cosine de logits >= 0.997 en siete prompts, y frente a los GGUF oficiales (Q4_K_M y Q6_K) coincidencia posicional del 100 % en un prompt corto en ingles con decodificacion greedy.

## Requisitos de hardware

- VRAM/memoria estimada: ~22 GiB en BF16 (5 shards de safetensors); el repo completo ocupa 23,9 GB.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 32 GB o superior; no aplica a A100, H100 ni RTX 4090 porque el port es exclusivo de MLX.
- Cabe en consumer GPU: no en el sentido habitual; requiere Apple Silicon. En Macs con 32 GB o mas de memoria unificada es viable en BF16.
- Opciones de despliegue: MLX mediante el fork de mlx-lm (`pip install -U "git+https://github.com/tobiasoberrauch/mlx-lm.git@bienenelfe1"`), con CLI `mlx_lm.generate` y API Python `mlx_lm.load` / `mlx_lm.generate`. Para GGUF, el modelo original es servible via Ollama y el plugin vLLM `aleph-alpha-inference`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tobiasoberrauch/bienenelfe-mini-mlx | 11.924.513.024 | no disponible | Apache 2.0 | safetensors MLX, 5 shards |
| Aleph-Alpha/Bienenelfe-Mini (original) | 11.924.513.024 | no disponible | Apache 2.0 | FP8 y GGUF (Q4_K_M, Q6_K) |
| Implementacion Torch de referencia | misma arquitectura | no disponible | no disponible | referencia de verificacion citada en la model card |

No se dispone de datos de rendimiento comparativo frente a modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; como modelo generativo de texto, aplica el riesgo habitual.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; el port deriva de Aleph-Alpha/Bienenelfe-Mini y mantiene la misma licencia.
- Caveats para produccion: el port requiere un fork especifico de mlx-lm (PR #2209 de mlx-lm) y es exclusivo de Apple Silicon. La divergencia frente a la implementacion Torch es numerica: los redondeos del backend pueden invertir selecciones near-tie del router MoE y la decodificacion greedy amplifica esos flips, por lo que la reproduccion exacta solo se garantiza en respuestas cortas deterministicas, no en generaciones abiertas largas. La coincidencia posicional del 100 % frente a GGUF se limita a un prompt corto en ingles con greedy.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/tobiasoberrauch/bienenelfe-mini-mlx
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- MLX: https://github.com/ml-explore/mlx
- Fork de mlx-lm: https://github.com/tobiasoberrauch/mlx-lm (rama `bienenelfe1`)
- PR upstream mlx-lm #2209: https://github.com/ml-explore/mlx-lm/pull/2209
- Implementacion de referencia Aleph-Alpha: https://github.com/Aleph-Alpha/aleph-alpha-inference
