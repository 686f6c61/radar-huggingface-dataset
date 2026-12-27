# yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1

## Resumen

PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1 es un checkpoint de investigacion de robotica publicado por el usuario yyuanuw en Hugging Face, derivado mediante un ajuste fino completo (full fine-tune) del modelo mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only. El modelo combina un backbone de lenguaje de la familia Qwen3.5 de 27.356.728.560 parametros con una cabeza de prediccion de relaciones entre objetos situada en la capa 48, entrenada sobre un subconjunto de filas de eventos de fallo (12.578 filas) que el modelo de relaciones objetales considero "sorprendentes" segun un rango de sorpresa condicional superior o igual a 0,7.

El entrenamiento consiste en un SFT offline con una funcion de perdida de accion RS sobre todos los episodios exitosos mas la perdida de la cabeza de relaciones objetales, ejecutado durante 1 epoca con learning rate 1,67e-6, batch 32 y semilla 1234, sobre 12.719 rollouts propios (2.815 exitosos). Es relevante en el contexto de investigacion de PEAR (aprendizaje de negativos off-policy mediante observacion de relaciones objetales) aplicado al benchmark LIBERO de manipulacion robotica: este checkpoint forma parte de un test de intercambio de eventos de fallo (failure-only swap test) emparejado con el checkpoint PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1.

Se trata de un experimento de investigacion sin descargas ni likes, con licencia no declarada, por lo que su uso en produccion no esta respaldado por garantias del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), con cabeza adicional de prediccion de relaciones objetales en la capa 48 |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el repo ocupa 54,7 GB) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only, un transformer de 27.356.728.560 parametros de la familia Qwen3.5 adaptado a robotica. Sobre ese backbone se aplica un full fine-tune en bf16 con una doble senal de entrenamiento: la perdida de accion RS sobre todos los episodios exitosos (2.815 de 12.719 rollouts propios) y la perdida de una cabeza de prediccion de relaciones entre objetos anclada en la capa 48. Esta cabeza se entrena solo sobre un subconjunto de 12.578 filas de eventos de fallo seleccionadas por el modelo de relaciones objetales como "sorprendentes" (rango de sorpresa condicional mayor o igual que 0,7), lo que constituye el denominado F_sur del test de intercambio.

El regimen de optimizacion es SFT offline con learning rate 1,67e-6, tamano de batch 32, semilla 1234 y 1 epoca. El autor indica que no se emplearon datos de LIBERO-Plus/PRO en el entrenamiento. El experimento se complementa con el checkpoint gemelo PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1, que usa el conjunto complementario de filas de fallo (F_obv), para comparar el efecto de seleccionar negativos off-policy por sorpresa frente a por obviedad.

## Capacidades

- Generacion de texto y razonamiento como backbone de lenguaje de la familia Qwen3.5 (capacidades exactas del checkpoint no documentadas en la model card).
- Prediccion de relaciones entre objetos mediante una cabeza dedicada en la capa 48.
- Politica de accion para tareas de manipulacion robotica en el benchmark LIBERO (perdida de accion RS).
- Aprendizaje de negativos off-policy por observacion de relaciones objetales (metodologia PEAR).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre aprendizaje por refuerzo off-policy en robotica: el checkpoint sirve para reproducir el test de intercambio de filas de fallo entre F_sur y F_obv y medir el impacto de la seleccion de negativos en el rendimiento de politica.
- Evaluacion de politicas en el benchmark LIBERO: puede cargarse como politica de manipulacion y compararse con el checkpoint base mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only en las tareas estandar del benchmark.
- Analisis de percepcion relacional entre objetos: la cabeza de la capa 48 permite estudiar que representaciones de relaciones objetales emergen durante el fine-tune y como correlacionan con los fallos de politica.
- Estudios de ablacion de epocas y conjuntos de datos de fallo: al tratarse de la epoca 1 con 12.719 rollouts propios, sirve como punto de referencia inicial para ablaciones posteriores (mas epocas, distintos umbrales de sorpresa).
- Base para fine-tuning adicional en tareas de manipulacion personalizadas: el modelo base ya esta adaptado a robotica y puede seguir entrenandose con rollouts propios on-policy.
- Validacion de infraestructura de entrenamiento en bf16 a escala de 27B parametros: el repo de 54,7 GB permite verificar pipelines de carga distribuida y mixed precision antes de lanzar experimentos mas costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 55 GB solo de pesos (27.356.728.560 parametros a 2 bytes), mas overhead de activaciones y KV cache; no cabe en GPUs de consumo.
- Cuantizacion a 8 bits: aproximadamente 27-28 GB de pesos, viable en A100 40 GB o H100 80 GB con margen limitado.
- Cuantizacion a 4 bits: aproximadamente 14-16 GB de pesos, podria caber en RTX 4090 (24 GB) con contexto corto.
- GPUs recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x A6000 48 GB, 2x RTX 4090 24 GB con paralelismo de tensor) para inferencia en bf16.
- Opciones de despliegue: vLLM, TGI y llama.cpp (si se dispone de conversion a GGUF, no confirmada); Ollama no disponible en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1 | 27.356.728.560 | no disponible | no disponible | Hugging Face, 0 descargas | Checkpoint de investigacion, epoca 1, conjunto F_sur |
| mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only | 27B (no confirmado en detalle) | no disponible | no disponible | Hugging Face | Modelo base del que deriva el checkpoint |
| yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1 | no disponible | no disponible | no disponible | Hugging Face | Checkpoint gemelo con conjunto F_obv |

No se dispone de datos de rendimiento comparativo entre estos tres checkpoints en la informacion proporcionada; la comparativa se limita a procedencia y datos de entrenamiento.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier despliegue en produccion.
- Checkpoint de investigacion sin descargas ni likes: no hay evidencia de validacion por parte de la comunidad.
- Entrenado sobre un subconjunto muy especifico de filas de fallo (12.578 filas, F_sur) y solo 1 epoca: el comportamiento fuera de ese regimen no esta caracterizado.
- No incluye datos de LIBERO-Plus/PRO, por lo que la generalizacion a esas variantes del benchmark no esta garantizada.
- Idiomas y capacidades conversacionales del backbone no documentados en la model card.
- Riesgo de alucinacion en la cabeza de relaciones objetales fuera de la distribucion de entrenamiento.
- No se dispone de informacion sobre sesgos, contexto maximo ni cuantizaciones validadas.
- El modelo base "Qwen3.8-27B-PEAR-LIBERO_only" no corresponde a una version publica estandar de Qwen; conviene verificar su procedencia antes de reutilizarlo.

## Enlaces

- Hugging Face: https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fsur-epoch1
- Modelo base: https://huggingface.co/mit-han-lab/Qwen3.8-27B-PEAR-LIBERO_only
- Checkpoint gemelo (referenciado en la model card): https://huggingface.co/yyuanuw/PEAR-LIBERO-objrel-L48-swap-Fobv-epoch1
- Paper de PEAR: no disponible
- Repositorio de codigo: no disponible
- Demos: no disponible

Los resultados de busqueda web obtenidos (Binance Liquid Swap, Liquidswap, MetaMask) no son relevantes para este modelo y se descartan.
