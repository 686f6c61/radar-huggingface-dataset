# yyuanuw/PEAR-LIBERO-negatives-naive-control-step15

## Resumen

PEAR-LIBERO-negatives-naive-control-step15 es un checkpoint de investigación de robótica publicado por el usuario yyuanuw, obtenido mediante un ajuste fino completo (full fine-tune) en bf16 del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. El modelo pertenece a la familia Qwen3.5/Qwen3.8 y cuenta con 27.356.728.560 parámetros (aproximadamente 27,4 mil millones), lo que lo sitúa en la categoría de modelos de lenguaje de gran tamaño adaptados a tareas de robótica.

Su propósito concreto es servir como control emparejado (matched control) dentro de un estudio sobre aprendizaje de negativos off-policy mediante observación de relaciones entre objetos (PEAR) en el benchmark LIBERO. La diferencia respecto al checkpoint experimental es que aquí la escala del gradiente de push-down se fija a cero (--neg_loss_scale 0), de modo que el modelo actúa como línea base para medir el efecto de la señal de negativos. Se trata de un artefacto de investigación, no de un modelo listo para producción.

El entrenamiento consistió en SFT offline con learning rate 1.67e-6, tamaño de batch 32, semilla 1234 y 12.719 rollouts propios (2.815 exitosos), sin datos de LIBERO-Plus ni PRO. El repositorio ocupa 54,7 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5/Qwen3.8, según tags del Hub) |
| Parametros totales | 27.356.728.560 (~27,4 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un transformer de la familia Qwen3.5/Qwen3.8 con unos 27,4 mil millones de parámetros. No se dispone de detalles adicionales sobre número de capas, dimensión oculta, mecanismo de atención ni si incorpora componentes híbridos; la información proporcionada no los incluye.

El ajuste fino se realizó sobre 12.719 rollouts generados por el propio equipo (2.815 de ellos exitosos), con SFT offline, learning rate 1.67e-6, batch de 32 y semilla 1234. La particularidad de este checkpoint es que el término de negativos se anula (--neg_loss_scale 0) manteniendo el mismo entrenador, los mismos batches y el mismo normalizador combinado que el experimento PEAR-LIBERO-negatives-naive-step15, lo que lo convierte en un control experimental válido. El entrenamiento excluyó explícitamente datos de LIBERO-Plus y PRO.

## Capacidades

- Generación de texto y razonamiento propios de un modelo de lenguaje de ~27 B, heredados del base Qwen3.8.
- Aprendizaje de control robótico en el benchmark LIBERO, orientado a manipulación con observaciones de relaciones entre objetos.
- Capacidad de actuar como política (policy) para tareas de robótica dentro del entorno LIBERO.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión, audio o multimodalidad: no disponibles.

## Casos de uso

- Línea base experimental en robótica: sirve para comparar el efecto de la señal de negativos off-policy frente al checkpoint PEAR-LIBERO-negatives-naive-step15, manteniendo constantes entrenador, batches y normalizador.
- Reproducción de estudios de aprendizaje por refuerzo offline: el checkpoint permite replicar el protocolo de SFT con 12.719 rollouts y semilla 1234 para validar resultados de investigación.
- Evaluación de políticas en LIBERO: puede cargarse como política para medir tasas de éxito en tareas de manipulación del benchmark, siempre que el entorno de evaluación esté disponible.
- Ablación de hiperparámetros: al fijar --neg_loss_scale 0, permite aislar el impacto de otros componentes del pipeline PEAR en experimentos controlados.
- Investigación sobre observación de relaciones entre objetos: útil para estudiar cómo el modelo representa relaciones objeto-objeto cuando no recibe gradiente de negativos.
- Docencia y formación en IA robótica: ejemplo reproducible de fine-tuning completo de un modelo de ~27 B en bf16 sobre datos de rollouts propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo para pesos (27,4 B × 2 bytes), más overhead de activaciones y KV cache; se recomienda al menos 80 GB para inferencia cómoda.
- Cuantización a 8 bits: ~27-28 GB de pesos; a 4 bits: ~14-15 GB de pesos, más overhead.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bf16 sin cuantizar; en consumer GPU solo es viable con cuantización agresiva (4 bits) en tarjetas de 24 GB como RTX 4090, con margen limitado.
- Opciones de despliegue: vLLM, TGI o llama.cpp (con conversión a GGUF) para inferencia de texto; para uso como política robótica se requiere el framework de evaluación LIBERO correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEAR-LIBERO-negatives-naive-control-step15 | ~27,4 B | no disponible | no disponible | no disponible | Hugging Face (0 descargas, 0 likes) |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only (base) | ~27 B (no confirmado) | no disponible | no disponible | no disponible | Hugging Face |
| PEAR-LIBERO-negatives-naive-step15 (experimento) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de licencia para establecer una comparación cuantitativa fiable con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: no está pensado para producción ni para uso general fuera del protocolo experimental descrito.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; debe consultarse con el autor antes de cualquier despliegue.
- Sesgos conocidos: no disponibles; al derivar de un modelo de lenguaje Qwen, puede heredar sesgos del base, pero no hay documentación al respecto.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- El modelo está especializado en LIBERO y entrenado sin datos de LIBERO-Plus ni PRO, por lo que su generalización fuera de ese benchmark no está garantizada.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.
- Al ser un control con --neg_loss_scale 0, su rendimiento esperado es inferior al del checkpoint experimental con señal de negativos activa; no debe interpretarse como el mejor modelo de la serie.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-negatives-naive-control-step15
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
