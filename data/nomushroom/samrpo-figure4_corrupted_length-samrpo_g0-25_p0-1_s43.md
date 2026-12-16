# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43 es un checkpoint de investigacion publicado por el usuario noMushroom en Hugging Face, derivado de Qwen/Qwen2.5-3B-Instruct mediante ajuste fino con RL (SA-MRPO, con gamma = 0,25 y semilla 43). No es un modelo de proposito general ni un lanzamiento de producto: es un artefacto reproducible de un experimento concreto sobre recompensas de longitud corruptas, pensado para reproducir la Figura 4 del trabajo asociado.

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397.103.616 parametros, y anade un entrenamiento de una epoca (149 pasos) sobre DeepScaleR-Preview con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y limite de respuesta de 4096 tokens. La recompensa combina correccion y una recompensa cuadratica de longitud con (L_min, L_max) = (1000, 4000) tokens, corrompida con probabilidad 0,1.

Su relevancia es metodologica: sirve para estudiar como afecta el ruido en la senal de recompensa de longitud al comportamiento de un modelo de razonamiento matematico, y permite comparar variantes del mismo experimento cambiando semilla o hiperparametros. Los pesos se distribuyen en float32 y el repositorio ocupa 13,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa un limite de respuesta de 4096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (hereda los del modelo base, no declarados en la ficha) |
| Licencia | qwen-research (Qwen Research License), heredada del modelo base |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atencion causal estandar, sin componentes MoE ni hibridos. El checkpoint no modifica la arquitectura, solo los pesos tras el ajuste fino por refuerzo.

El entrenamiento es de tipo reinforcement learning con multiples recompensas (SA-MRPO). Se realizo una epoca completa (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso, learning rate de 1e-6 y un limite de 4096 tokens por respuesta. La recompensa combina una senal de correccion (exactitud de la respuesta matematica) y una recompensa cuadratica de longitud acotada entre 1000 y 4000 tokens, con una probabilidad de 0,1 de corromper dicha recompensa de longitud. El parametro gamma del metodo SA-MRPO es 0,25 y la semilla empleada es 43. La configuracion exacta esta en `samrpo/configs/figure4_corrupted_length.yaml` del codigo publicado.

## Capacidades

- Generacion de texto en modo conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matematico y resolucion de problemas, objetivo principal del ajuste con RL sobre DeepScaleR-Preview.
- Generacion de codigo y capacidades generales de instruccion, en la medida en que se conserven tras el ajuste fino.
- Soporte de tool calling / function calling: no disponible de forma explicita en la model card (el modelo base lo soporta, pero no se documenta tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles en la ficha.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Reproduccion de experimentos de RL: el checkpoint existe para reproducir la Figura 4 (recompensa de longitud corrupta) del trabajo SA-MRPO; se usaria cargandolo con la configuracion `figure4_corrupted_length.yaml` y ejecutando `scripts/eval_math.py`.
- Investigacion sobre recompensas de longitud: permite analizar empiricamente como el ruido en la recompensa de longitud (p = 0,1) afecta la verbosidad y la precision en problemas matematicos, comparando frente a checkpoints con p = 0.
- Evaluacion comparativa de semillas: con semilla 43 frente a otras variantes del mismo metodo se puede medir la varianza del entrenamiento RL en un modelo de 3B.
- Estudio de trade-off precision/longitud: la recompensa cuadratica con (L_min, L_max) = (1000, 4000) hace util el checkpoint para analizar la relacion entre longitud de la respuesta y exactitud en benchmarks de matematicas.
- Base para ajuste posterior: al ser un checkpoint de 3B en float32 con licencia de investigacion, puede servir como punto de partida para experimentos academicos de RL adicionales.
- Docencia y formacion: ejemplo practico y reproducible de un pipeline completo de RL con multiples recompensas sobre un modelo de 3B accesible en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el procedimiento de evaluacion (`scripts/prepare_matheval.py` y `scripts/eval_math.py`, con resultados en `matheval.csv`) pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, aproximadamente 13,6 GB solo para pesos, mas overhead de activaciones y KV cache; en bf16/fp16 alrededor de 7 GB; en cuantizacion de 8 bits unos 3,5-4 GB y en 4 bits unos 2-2,5 GB.
- GPU recomendadas: una A100 40 GB, H100 o L40S para inferencia en precision completa sin problemas; una RTX 4090 (24 GB) es suficiente para float32 y holgada en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 (RTX 3060 Ti/3070/4060 Ti en adelante) y en 16 GB en float32.
- Opciones de despliegue: transformers (metodo indicado en la model card), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), y en general vLLM o llama.cpp si se convierte a los formatos adecuados, aunque no se documentan conversiones oficiales.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43 | 3,40B | no disponible | RL multi-recompensa sobre matematicas | qwen-research | Hugging Face (44 descargas) |
| Qwen/Qwen2.5-3B-Instruct (modelo base) | 3,09B | 32.768 tokens (segun el modelo base) | Instruccion general | qwen-research | Hugging Face, ampliamente usado |
| Otras variantes SA-MRPO del mismo autor | 3,40B | no disponible | Mismo metodo, distinta semilla o configuracion | qwen-research | Hugging Face |
| Modelos de razonamiento matematico de ~3B (p. ej. variantes ajustadas con RL) | ~3B | variable | RL sobre matematicas | variable | Hugging Face |

El checkpoint solo es comparable en sentido estricto con el modelo base y con otras variantes del mismo experimento; no se dispone de datos de rendimiento para comparar frente a terceros.

## Limitaciones y advertencias

- Es un checkpoint de investigacion, no un modelo listo para produccion; no hay evaluacion publicada de calidad.
- La recompensa de longitud esta corrompida con probabilidad 0,1 por diseno, por lo que el comportamiento de verbosidad puede ser erratico.
- Riesgo de alucinacion en matematicas y en generacion general: no se documentan tasas de error.
- Sesgos conocidos: no disponibles; hereda los del modelo base Qwen2.5-3B-Instruct.
- Idiomas soportados no declarados; el ajuste se hizo solo con datos matematicos en ingles (DeepScaleR-Preview), lo que puede degradar el rendimiento en castellano u otros idiomas.
- Restricciones de licencia: la Qwen Research License limita el uso comercial; cualquier uso en produccion requiere revisar los terminos.
- Pesos en float32 (13,6 GB): el despliegue requiere conversion a bf16 o cuantizacion para ser practico en GPU de consumo.
- No se documentan capacidades de tool calling ni de agentes tras el ajuste.
- Ventana de contexto no especificada en la ficha; el entrenamiento limita las respuestas a 4096 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0.1_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Repositorio de codigo de SA-MRPO: no disponible en la informacion proporcionada (la model card menciona `samrpo/configs/figure4_corrupted_length.yaml` y `scripts/eval_math.py` sin enlace)
- Paper asociado: no disponible en la informacion proporcionada
