# Praha-Labs/Loom-MOE-2B-OPD-R8

## Resumen

Loom-MOE-2B-OPD-R8 es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Praha-Labs, derivado de Qwen3.5-2B mediante un proceso de "upcycling" a una arquitectura MoE. El modelo se presenta como el resultado de la ronda final (ronda 8) de destilación on-policy en la etapa 5b, y actúa como inicialización para un entrenamiento posterior con GRPO (Group Relative Policy Optimization). Cuenta con 2.732.483.008 parametros totales y un tamano de repositorio de 10,9 GB en formato safetensors.

El modelo emplea la arquitectura `qwen3_5_text` y esta empaquetado en el formato de plugin de vLLM para Loom, segun indica la model card. La informacion publica disponible es muy limitada: no se detallan idiomas soportados, pipeline, ni resultados de benchmarks. La licencia es "other", lo que implica condiciones de uso no estandar que deben consultarse antes de cualquier despliegue comercial.

Por su naturaleza (destilacion on-policy con inicializacion para GRPO) y su tamano compacto, el modelo parece orientado a experimentacion en investigacion de RLHF y ajuste fino, mas que a un uso de produccion directo. La ausencia de documentacion publica sobre datos de entrenamiento, composicion del dataset y evaluaciones limita seriamente su evaluacion objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Qwen3.5-2B, tipo `qwen3_5_text` |
| Parametros totales | 2.732.483.008 (2,73 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (formato de plugin vLLM Loom) |

## Arquitectura y entrenamiento

El modelo es un MoE obtenido por "upcycling" de Qwen3.5-2B (variante "arm A dl2" segun la model card). El checkpoint corresponde a la etapa 5b de destilacion on-policy, ronda final 8, y esta pensado como inicializacion para un entrenamiento con GRPO. El checkpoint fuente es `ckpt/opd_main_r8.pt`, que contiene el state_dict de `train.py` junto con `route_scale` y los argumentos de entrenamiento; la carpeta de Hugging Face se genero con `serve/export_hf.py` en el formato de plugin de vLLM para Loom.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO mas alla de la mencion a GRPO como etapa posterior, ni sobre innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). El sufijo "OPD" sugiere destilacion on-policy, pero no se detalla la metodologia ni el profesor utilizado.

## Capacidades

- Generacion de texto: capacidad esperada por herencia de Qwen3.5-2B, aunque no documentada explicitamente.
- Razonamiento y matematicas: no disponible en la informacion proporcionada.
- Generacion de codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Destilacion on-policy y preparacion para GRPO: capacidad de ajuste con refuerzo documentada como proposito del checkpoint.

## Casos de uso

- Investigacion en destilacion on-policy: el checkpoint sirve como punto de partida reproducible para estudiar el efecto de la ronda 8 de OPD sobre un MoE derivado de Qwen3.5-2B, comparando con rondas anteriores.
- Inicializacion para GRPO: tal como indica la model card, el modelo esta pensado para arrancar un ciclo de entrenamiento con GRPO; se usaria como politica inicial en pipelines de RLHF.
- Experimentacion con arquitecturas MoE de bajo parametraje: util para estudiar el comportamiento de un MoE de 2,73 B en tareas controladas, dado su reducido coste de inferencia frente a MoE mayores.
- Pruebas de integracion con vLLM: al estar exportado en el formato de plugin de vLLM para Loom, permite validar el soporte de esta arquitectura en dicho servidor de inferencia.
- Reproduccion de experimentos de upcycling: investigadores que quieran replicar la conversion de un transformer denso (Qwen3.5-2B) a MoE pueden usar este checkpoint como referencia.
- Evaluacion comparativa de tecnicas de alineacion: al ser un checkpoint intermedio entre OPD y GRPO, sirve para medir la contribucion de cada etapa en estudios de ablacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,73 B parametros totales, en FP16 se requieren aproximadamente 5,5 GB solo para pesos; en cuantizacion de 8 bits, unos 2,7 GB; en 4 bits, unos 1,4 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamano, una GPU consumer con 8-16 GB de VRAM podria alojar el modelo en FP16 o cuantizado, pero no hay validacion publicada.
- Cabe en GPU consumer: probablemente si (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque sin confirmacion oficial.
- Opciones de despliegue: vLLM con el plugin Loom (formato de exportacion indicado); otras opciones (llama.cpp, Ollama, TGI) no estan documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Loom-MOE-2B-OPD-R8 | 2,73 B | no disponible | other | Hugging Face (0 descargas) |
| Qwen3.5-2B (modelo base) | ~2 B (denso) | no disponible | no disponible | no disponible en esta busqueda |
| Alternativas MoE de ~2-3 B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Documentacion muy escasa: no se declaran idiomas, contexto, datos de entrenamiento ni evaluaciones, lo que impide validar su calidad de forma objetiva.
- Licencia "other": las condiciones de uso comercial no estan claras; es imprescindible revisar los terminos antes de cualquier despliegue en produccion.
- Riesgo de alucinacion: no evaluado; al ser un checkpoint de investigacion sin benchmarks, se desconoce su fiabilidad factual.
- Sesgos conocidos: no documentados; al heredar de Qwen3.5-2B, podria arrastrar sesgos del modelo base y del dataset de destilacion, pero no hay informacion al respecto.
- Limitaciones de contexto e idioma: no disponibles; no se puede asumir soporte multilingue ni una ventana de contexto concreta.
- Estado del checkpoint: es una inicializacion para GRPO (ronda 8 de OPD), no un modelo final ajustado para uso directo; su comportamiento en tareas de usuario no esta validado.
- Cero descargas y cero likes en Hugging Face: sin validacion por parte de la comunidad.
- Formato de despliegue especifico: el export esta pensado para el plugin de vLLM Loom, lo que puede limitar la portabilidad a otros runners sin conversion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-OPD-R8
- Paper, blog, repositorio o demo: no disponible en la informacion proporcionada.
