# WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-all

## Resumen

Este repositorio contiene un artefacto empaquetado para NInfer v3 del modelo Gemma 4 31B it en su variante "heretic", una versión descensurada mediante abliteración de la familia Gemma 4 de Google. El modelo base original ha sido ajustado por coder3101 para eliminar la mayoría de rechazos, cuantizado a IQ4_XS con imatrix por mradermacher y finalmente empaquetado por WaveCut junto con dos drafters de decodificación especulativa (DFlash y DSpark) para acelerar la inferencia en GPUs de consumo como la RTX 3090.

El artefacto no es un modelo estándar de Hugging Face: está diseñado exclusivamente para NInfer-all, un fork de NInfer mantenido por el propio autor. Incluye 60 bloques transformer de 5376 de ancho (50 de atención con ventana deslizante y 10 de atención completa), MLP GeGLU denso de 21.504 de ancho, y una tabla de tokens con cabeza ligada en cuantización Q6_K. Los drafters permiten decodificación especulativa con bloques de 16 posiciones, lo que acelera la generación en hardware limitado.

La relevancia de este modelo radica en su combinación de tres factores poco comunes: un modelo de 31B parámetros cuantizado a ~4 bits que cabe en una RTX 3090 (24 GB VRAM), decodificación especulativa integrada para mejorar el throughput, y una versión sin censura que responde a solicitudes que el modelo original rechazaría. Esto lo hace interesante para investigación en seguridad de modelos, evaluación de sesgos y despliegues donde se requiere control propio de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (50 bloques sliding-window + 10 bloques full-attention), MLP GeGLU |
| Parametros totales | 31B (según nombre del modelo; no se detalla desglose exacto) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible explícitamente; la ventana deslizante de los bloques es de 2.048 posiciones en el drafter DFlash |
| Tipos de cuantizacion | IQ4_XS (bloques del modelo), Q6_K (token table y tied head), Q8_G32 (proyecciones de drafters), FP32 (normas y escalares de capa), BF16 (normas de drafters) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4 de Google) |
| Formato de pesos | GGUF empaquetado en artefacto NInfer v3; tamaño del repo 20,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 4 31B it, un transformer denso de 31.000 millones de parámetros con una arquitectura híbrida de atención: 60 bloques de 5376 de ancho, de los cuales 50 usan atención con ventana deslizante y 10 usan atención completa. El MLP es un GeGLU denso de 21.504 de ancho. La tabla de tokens y la cabeza de salida están ligadas y cuantizadas en Q6_K. Las normas y escalares de capa se mantienen en FP32.

El proceso de ajuste "heretic" aplicado por coder3101 utiliza abliteración para eliminar la mayoría de los rechazos del modelo original. Según la model card de coder3101, el tune en BF16 reporta 15 rechazos de 100 prompts de prueba frente a 99 de 100 del modelo de Google, con una divergencia KL de 0,0434 respecto al original. Estas métricas no se han vuelto a medir en este archivo cuantizado. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el proceso de ajuste.

La innovación técnica principal de este artefacto es la integración de dos drafters para decodificación especulativa. El drafter DFlash (de manateelazycat) tiene cinco capas de 5376 de ancho (cuatro sliding-window sobre 2.048 posiciones y una full-attention), MLP de 10.752 de ancho, 64 cabezas de query sobre 8 cabezas KV de 128. Lee los estados ocultos del modelo tras los bloques 1, 12, 23, 35, 46 y 57 y redacta un bloque de 16 posiciones en una pasada. El drafter DSpark (de Hikari07jp) usa el mismo backbone pero añade una cabeza Markov de rango 256 con dos tablas BF16 de 262.144 × 256 que condicionan cada borrador al anterior. Las proyecciones de los drafters se almacenan como filas de 8 bits con grupos de 32 y escalas FP16.

## Capacidades

- Generación de texto en inglés (idiomas no especificados en la model card)
- Razonamiento y respuesta a instrucciones (modelo "it" = instruction-tuned)
- Capacidad de respuesta sin rechazos gracias a la abliteración (heretic tune)
- Decodificación especulativa con dos drafters alternativos (DFlash y DSpark) para acelerar la generación
- Soporte de tool calling / function calling: no disponible en la información proporcionada
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada
- Capacidades multilingües: no disponibles
- Modo de pensamiento (thinking mode): no disponible
- Visión, audio u otras modalidades: no disponibles

## Casos de uso

- Investigación en seguridad de modelos: el modelo permite estudiar el comportamiento de un LLM sin las salvaguardas habituales, comparando sus respuestas con las del Gemma 4 original para evaluar qué tipos de solicitudes se bloquean y por qué. La divergencia KL de 0,0434 respecto al original permite cuantificar cuánto se ha alterado el comportamiento.
- Evaluación de sesgos y alucinaciones en entornos controlados: al eliminar los rechazos, el modelo expone de forma más directa los sesgos subyacentes del entrenamiento original, lo que facilita su auditoría en investigación académica.
- Despliegue en RTX 3090 para prototipado rápido: con 20,3 GB de peso total y cuantización IQ4_XS, el modelo cabe en una GPU de 24 GB. Los drafters DFlash y DSpark aceleran la generación mediante decodificación especulativa, reduciendo la latencia en entornos de desarrollo con hardware de consumo.
- Generación de texto en pipelines de investigación con NInfer-all: el artefacto está optimizado para el fork NInfer-all, que ofrece carga de un solo drafter por ejecución y compatibilidad con el formato v3. Es adecuado para investigadores que ya usan este runtime.
- Experimentación con decodificación especulativa: el repositorio incluye dos drafters con arquitecturas distintas (DFlash y DSpark) entrenados para el mismo modelo base, lo que permite comparar su eficacia en términos de aceptación de tokens y throughput en un mismo entorno.
- Benchmarking de cuantización IQ4_XS en modelos de 31B: el artefacto preserva los bloques GGUF byte a byte sin recuantizar, lo que permite evaluar el impacto de la cuantización IQ4_XS en la calidad de generación frente a versiones BF16 del mismo tune.
- Fine-tuning posterior sobre el modelo descensurado: al estar bajo licencia Apache 2.0 (con enlace a la licencia Gemma 4), el modelo puede servir como base para ajustes adicionales en dominios específicos donde se requiera control total sobre las salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta las métricas de abliteración de coder3101 (15 rechazos de 100 prompts frente a 99 de 100 del original, KL de 0,0434), que no son benchmarks de rendimiento estándar (MMLU, HumanEval, GSM8K, etc.) y no se han medido en este archivo cuantizado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20,3 GB para el peso del modelo en IQ4_XS, más overhead de contexto y activaciones. Con los drafters cargados (solo uno por ejecución), se añade el peso del drafter seleccionado (proyecciones Q8_G32 y normas BF16).
- GPU recomendadas: RTX 3090 (24 GB VRAM) es el objetivo declarado en los tags del repositorio. GPUs con 24 GB o más (RTX 4090, A5000, A6000, A100, H100) son adecuadas.
- Cabe en consumer GPU: sí, en RTX 3090 y RTX 4090 (24 GB). No cabe en GPUs de 16 GB o menos sin offloading.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), disponible en GitHub releases o como imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Upstream NInfer no soporta este artefacto. No es compatible con llama.cpp, Ollama, vLLM ni TGI según la información disponible.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa con drafters de 16 posiciones debería mejorar el throughput respecto a decodificación plana, pero no se han publicado cifras concretas.
- Requisito de versión: los drafters necesitan NInfer-all desde el commit `3516fe5e` (PR #517). Builds anteriores de `master` desde `ce57d546` ejecutan el archivo solo con decodificación plana y fallan al iniciar con `--spec dflash` o `--spec dspark`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 31B it heretic i1-IQ4_XS (este) | 31B | No disponible (sliding window 2.048 en drafter) | No disponible (abliteración: 15/100 rechazos) | Apache 2.0 (enlace Gemma 4) | Solo NInfer-all |
| Gemma 4 31B it (Google, original) | 31B | No disponible | 99/100 rechazos en test de abliteración | Gemma 4 license | Hugging Face, múltiples runtimes |
| coder3101/gemma-4-31B-it-heretic (BF16) | 31B | No disponible | 15/100 rechazos, KL 0,0434 vs original | Apache 2.0 (enlace Gemma 4) | Hugging Face, formato BF16 |
| mradermacher/gemma-4-31B-it-heretic-i1-GGUF | 31B | No disponible | No disponible | Apache 2.0 (enlace Gemma 4) | GGUF genérico, compatible con llama.cpp |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de información sobre modelos alternativos de otros autores con características equivalentes (31B, cuantización IQ4_XS, decodificación especulativa integrada, versión descensurada).

## Limitaciones y advertencias

- El modelo está descensurado mediante abliteración: responde a solicitudes que el Gemma 4 original rechazaría. Es imprescindible implementar salvaguardas propias si se despliega en producción.
- Las métricas de abliteración (15/100 rechazos, KL 0,0434) provienen del tune BF16 de coder3101 y no se han medido en este archivo cuantizado IQ4_XS. La cuantización puede alterar el comportamiento.
- El artefacto es exclusivo de NInfer-all: no funciona con upstream NInfer, llama.cpp, Ollama, vLLM ni TGI. Esto limita enormemente su portabilidad y lo ata al mantenimiento de un fork personal.
- Los drafters requieren una versión específica de NInfer-all (desde el commit `3516fe5e`, PR #517). Builds anteriores ejecutan el modelo solo con decodificación plana y fallan con `--spec dflash` o `--spec dspark`.
- El tamaño del repositorio (20,3 GB) implica que la descarga y el almacenamiento son considerables, y la VRAM necesaria (~20 GB) limita el despliegue a GPUs de gama alta o profesional.
- No se dispone de información sobre idiomas soportados, sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de la ventana deslizante de 2.048 posiciones mencionada en el drafter DFlash.
- La licencia Apache 2.0 incluye un enlace a la licencia Gemma 4 de Google; es necesario revisar los términos de dicha licencia para uso comercial, ya que pueden imponer restricciones adicionales más allá de Apache 2.0.
- El autor del repositorio solicita patrocinio para costear alquileres de GPU de NInfer-all, lo que indica que el mantenimiento del runtime depende de financiación externa y podría no ser sostenible a largo plazo.
- No se han publicado benchmarks de rendimiento estándar (MMLU, HumanEval, GSM8K) en la información disponible, por lo que no es posible evaluar objetivamente la calidad del modelo frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WaveCut/gemma-4-31B-it-heretic-i1-IQ4_XS-DFlash-DSpark-NInfer-all
- Modelo base (GGUF de mradermacher): https://huggingface.co/mradermacher/gemma-4-31B-it-heretic-i1-GGUF
- Tune heretic de coder3101: https://huggingface.co/coder3101/gemma-4-31B-it-heretic
- Gemma 4 31B it original de Google: https://huggingface.co/google/gemma-4-31B-it
- Drafter DFlash de manateelazycat: https://huggingface.co/manateelazycat/Gemma-4-31B-IT-Heretic-Draft-DFlash
- Drafter DSpark de Hikari07jp: https://huggingface.co/Hikari07jp/DSpark-Gemma-4-31B-draft
- Drafter DFlash de z-lab: https://huggingface.co/z-lab/gemma-4-31B-it-DFlash
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork de iamwavecut): https://github.com/iamwavecut/ninfer-all
- Build compatible de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit con soporte de drafters: https://github.com/iamwavecut/ninfer-all/commit/3516fe5e3e262c3d3733d5ad1a6222a5e669747a
- PR #517 de NInfer-all: https://github.com/iamwavecut/ninfer-all/pull/517
- Imagen Docker de NInfer-all: ghcr.io/iamwavecut/ninfer-all
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Contacto del autor para patrocinio: https://selit.ski/#contact
