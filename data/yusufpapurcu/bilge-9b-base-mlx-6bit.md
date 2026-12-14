# yusufpapurcu/Bilge-9B-base-mlx-6bit

## Resumen

Bilge-9B-base-mlx-6bit es una cuantizacion en 6 bits para MLX del modelo base BILGEM-AI/Bilge-9B-base, desarrollado por el equipo BILGEM (TUBITAK BILGEM, Turquia) y empaquetado por el usuario yusufpapurcu. El modelo original es un transformer de tipo Qwen3 afinado para turco e ingles, y esta version concreta esta pensada para ejecutarse en hardware Apple Silicon mediante el framework MLX de Apple, no en GPUs NVIDIA.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion de 6 bits (formato poco habitual, entre los 4 y 8 bits tipicos) optimizada para MLX; por otro, el acceso al repositorio esta restringido (gated), por lo que es necesario aceptar las condiciones de la licencia bilge-community-1.0 en Hugging Face antes de descargarlo. El modelo base declara soporte para turco e ingles, lo que lo situa como una alternativa orientada al ecosistema linguistico turco.

No se dispone de informacion publica en la ficha sobre el numero exacto de parametros activos, la longitud de contexto o los datos de entrenamiento; los datos que se ofrecen a continuacion se limitan a lo verificable en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, segun tag `qwen3`) |
| Parametros totales | no disponible (el nombre indica 9B; recuento sin verificar) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | Turco (tr), ingles (en) |
| Licencia | bilge-community-1.0 (acceso restringido, requiere aceptacion) |
| Formato de pesos | safetensors (cuantizado MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo base BILGEM-AI/Bilge-9B-base pertenece a la familia Qwen3, segun el tag `qwen3` del repositorio, lo que implica una arquitectura transformer decoder-only con atencion por cabezas y, previsiblemente, mecanismos propios de la familia Qwen3 (no confirmados en la informacion disponible). No se han publicado en esta ficha detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o SFT; el sufijo `-base` sugiere un modelo preentrenado sin ajuste instructivo, pero esto no se puede confirmar con los datos aportados.

La innovacion tecnica de esta publicacion concreta es la cuantizacion a 6 bits para MLX. MLX es el framework de arrays de Apple optimizado para chips de la serie M (M1, M2, M3, M4), y la cuantizacion a 6 bits reduce el peso en memoria respecto a los pesos originales en bf16/fp16, manteniendo presumiblemente una calidad superior a la de 4 bits. No se especifica el algoritmo de cuantizacion (GPTQ, AWQ, group-wise affine de MLX, etc.) ni el tamano de grupo.

## Capacidades

- Generacion de texto en turco e ingles (unico par de idiomas declarado).
- Modelo base: no se declara ajuste instructivo, por lo que no cabe esperar por defecto formato de chat ni seguimiento de instrucciones fiable.
- Razonamiento y codigo: no confirmado en la informacion disponible; al ser base, las capacidades dependen del preentrenamiento original.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a turco e ingles segun los tags.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion linguistica en turco: el modelo puede emplearse para generar texto y evaluar competencia en turco, aprovechando que el modelo base esta orientado a ese idioma.
- Prototipado en Apple Silicon: al estar cuantizado en MLX a 6 bits, es adecuado para experimentar en Macs con chip M-series sin necesidad de GPU dedicada.
- Fine-tuning sobre tareas turcas: al ser un modelo base, sirve como punto de partida para SFT o LoRA en dominios especificos (legal, sanitario, atencion al ciudadano) en turco.
- Evaluacion de cuantizacion: util para comparar la perdida de calidad de 6 bits frente al modelo original en bf16, midiendo perplejidad y generacion.
- Generacion de texto asistida en entornos de escritorio: integrable en aplicaciones macOS via MLX para tareas de redaccion o resumen en turco e ingles.
- Educacion e investigacion academica: como objeto de estudio de modelos base de tamano medio (9B) en el ecosistema turco, con licencia comunitaria que exige aceptacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: no disponible con precision; el tamano del repo es de 7,3 GB, lo que da una cota inferior orientativa del espacio en disco y memoria necesario para cargar los pesos en 6 bits. No se debe inferir el tamano del modelo a partir de este dato.
- GPU recomendadas: al ser MLX, el hardware objetivo son chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No aplica a GPUs NVIDIA/AMD en su formato actual.
- Cabe en consumer: si, en equipos Apple con memoria unificada suficiente (orientativamente 16 GB o mas, aunque el requisito exacto no esta confirmado).
- Opciones de despliegue: MLX (`mlx-lm`), y conversion a otros formatos (GGUF, safetensors) si se desea usar llama.cpp u otros runtimes, aunque no se documenta en esta ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-base-mlx-6bit | ~9B (sin verificar) | no disponible | tr, en | bilge-community-1.0 (gated) | Hugging Face, acceso restringido |
| BILGEM-AI/Bilge-9B-base (original) | ~9B (sin verificar) | no disponible | tr, en | bilge-community-1.0 | Hugging Face |
| Qwen3-8B (referencia de familia) | no disponible en esta ficha | no disponible | multilingue | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a parametros y disponibilidad.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar la licencia bilge-community-1.0 en Hugging Face antes de descargar; no es de uso libre inmediato.
- Licencia no estandar: bilge-community-1.0 puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de produccion.
- Modelo base: no esta ajustado para instrucciones, por lo que su uso directo en chat o agentes puede dar respuestas pobres o mal formateadas.
- Idiomas limitados: solo turco e ingles declarados; el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin datos de evaluacion no se puede cuantificar.
- Sesgos: no documentados en la informacion disponible; el modelo base puede reflejar sesgos del corpus turco e ingles de preentrenamiento.
- Cuantizacion a 6 bits: puede degradar ligeramente la calidad respecto al original en bf16; no se aportan metricas de perdida.
- Ecosistema MLX: no es portable directamente a GPUs NVIDIA sin conversion; limita el despliegue en servidores tradicionales.
- Sin benchmarks publicados: no se puede validar su rendimiento frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yusufpapurcu/Bilge-9B-base-mlx-6bit
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
