# oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-MLX es un adaptador LoRA de decodificacion especulativa (drafter) para el modelo base Muse-Glimmer-1.5-30B de meta-models, desarrollado por oneiron-dev y publicado en formato MLX para Apple Silicon. A diferencia de un drafter convencional, que es un modelo pequeno separado que se carga junto al modelo grande, este adaptador se integra dentro del propio Glimmer: en una misma pasada el modelo genera conjeturas con el adaptador activado y las verifica con el adaptador desactivado, de modo que el unico peso adicional es el adaptador (448,6 MiB en FP32, rango 64, ToggleLoRA).

El objetivo es acelerar la inferencia en Macs con chip Apple Silicon sin cargar un segundo modelo. Segun las mediciones del autor en un M4 Max de 64 GB, la decodificacion pasa de 17,794 a 19,469 tok/s (1,0942x) con decodificacion greedy sobre un panel de 40 prompts de IFEval, HumanEval y GSM8K. La mejora es modesta y el montaje requiere trabajo manual (descargar los pesos INT4 del modelo base y convertirlos a MLX), pero es relevante como ejemplo de aplicacion de la tecnica SoloSpec de NVIDIA en el ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (ToggleLoRA, rango 64, FP32) sobre el modelo base Muse-Glimmer-1.5-30B; decodificacion especulativa SoloSpec |
| Parametros totales | 448,6 MiB de adaptador (aprox. 0,44 GB en FP32); parametros del modelo base no disponibles |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en INT4 (requiere los pesos INT4 de meta-models convertidos a MLX); adaptador en FP32 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El adaptador implementa la tecnica SoloSpec, un metodo de decodificacion especulativa propuesto por NVIDIA, adaptado aqui al formato MLX. En lugar de un drafter independiente, el adaptador se activa y desactiva dentro de la misma pasada del modelo base: Glimmer conjetura los siguientes tokens con el adaptador activo y verifica sus conjeturas previas con el adaptador inactivo. El adaptador es un ToggleLoRA de rango 64 en FP32 con un tamano de 448,6 MiB, y utiliza una pasada adaptativa M=8 (3+5 o 3+1+4 con tau=1,5) compilada en MLX.

No se dispone de datos sobre el entrenamiento del adaptador (tokens, composicion del dataset, si hubo RLHF o DPO). El modelo base Muse-Glimmer-1.5-30B es un modelo de 30B parametros de meta-models, del que se usan los pesos INT4 en una revision fijada (a40eef960bfbb0afd41ced4ba1fc168f46d968bf) para la conversion a MLX. El autor indica que no encontro otro adaptador SoloSpec para este modelo en Hugging Face en la fecha de publicacion.

## Capacidades

- Generacion de texto en ingles con decodificacion especulativa acelerada en Apple Silicon.
- Aceleracion de la decodificacion autoregresiva mediante conjetura y verificacion en una sola pasada (SoloSpec), con un incremento medido de 1,0942x sobre decodificacion plana.
- Compatibilidad con decodificacion greedy (unico modo evaluado por el autor).
- Integracion con el modelo base Muse-Glimmer-1.5-30B, heredando las capacidades de este (razonamiento, codigo, matematicas, segun el panel de evaluacion IFEval, HumanEval y GSM8K).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Multilingue: solo ingles declarado.

## Casos de uso

- Aceleracion de inferencia local en Macs con Apple Silicon: el adaptador permite reducir la latencia de decodificacion en un M4 Max de 64 GB sin cargar un segundo modelo, util para aplicaciones de chat o generacion de texto que corren en local.
- Evaluacion de tecnicas de decodificacion especulativa en MLX: sirve como referencia reproducible para comparar SoloSpec frente a drafters separados o decodificacion plana en el ecosistema MLX.
- Prototipado de asistentes de codigo en local: el modelo base evaluado sobre HumanEval puede usarse para autocompletado o generacion de codigo en un Mac, con el adaptador reduciendo el tiempo por token.
- Generacion de respuestas en tareas de instrucciones (IFEval): el panel de evaluacion incluye IFEval, por lo que el modelo base con el adaptador es adecuado para experimentos de seguimiento de instrucciones en ingles.
- Resolucion de problemas matematicos en local (GSM8K): el panel incluye GSM8K, lo que lo hace util para pruebas de razonamiento aritmetico en entornos sin GPU CUDA.
- Investigacion sobre verificacion especulativa: el diseno de activar y desactivar el adaptador en la misma pasada es un caso de estudio para quienes investigan decodificacion especulativa sin drafter separado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en un Apple M4 Max de 64 GB con MLX, decodificacion greedy, un usuario, hasta 256 tokens generados, panel de 40 prompts de IFEval, HumanEval y GSM8K:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (tok/s) | 19,469 |
| Aceleracion frente a decodificacion plana | 1,0942x |
| Tokens medios emitidos por ronda | 1,97 |
| Velocidad de decodificacion plana (referencia) | 17,794 tok/s |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 16,2 GB en total en el M4 Max de 64 GB (modelo base INT4 convertido a MLX mas adaptador de 448,6 MiB).
- GPU recomendadas: Apple M4 Max de 64 GB (unico hardware evaluado por el autor); no se han probado otros Macs.
- Cabe en GPU consumer: si, en Apple Silicon con memoria unificada suficiente (el autor uso 64 GB); no se documenta el minimo exacto.
- Opciones de despliegue: runner propio incluido en el repositorio (example_mlx.py) con Python 3.12 y mlx==0.33.0; ni mlx-lm ni oMLX podian ejecutar SoloSpec para este modelo en la fecha de publicacion. Para CUDA existe una version GGUF en oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF.
- Latencia y throughput: 19,469 tok/s en M4 Max 64 GB con decodificacion greedy; no se han medido otros modos (sampling, contextos largos, imagenes).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-MLX | Adaptador SoloSpec para MLX | 448,6 MiB de adaptador sobre base 30B | No disponible | 19,469 tok/s (1,0942x) en M4 Max | Apache 2.0 | Hugging Face (MLX) |
| Muse-Glimmer-1.5-30B-SoloSpec-GGUF | Adaptador SoloSpec para CUDA (GGUF) | No disponible | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| Drafter propio de Meta para Glimmer | Drafter separado | No disponible | No disponible | No medido por el autor | No disponible | No disponible |

El autor indica que existen drafters separados para Glimmer, incluido el de Meta, pero no los midio, por lo que no hay comparativa de rendimiento disponible.

## Limitaciones y advertencias

- El adaptador es especifico de Muse-Glimmer-1.5-30B y no funciona con otros modelos.
- Nunca debe fusionarse (merge) en los pesos de Glimmer: debe activarse y desactivarse dentro de cada pasada.
- La ganancia es pequena (1,0942x) y el montaje requiere descargar los pesos INT4 del modelo base y convertirlos a MLX, dejando dos copias de Glimmer en disco.
- Ni mlx-lm ni oMLX soportaban SoloSpec para este modelo en la fecha de publicacion; el repositorio incluye su propio runner.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens: con el adaptador, el texto de Glimmer cambio en 7 de los 40 prompts de prueba, incluso con decodificacion greedy. Si se necesita exactamente el texto original de Glimmer, hay que evitar el drafting.
- Solo se midio un usuario, texto, decodificacion greedy, hasta 256 tokens por respuesta, en un M4 Max de 64 GB; no se probaron otros Macs, sampling, contextos largos ni imagenes.
- Solo ingles declarado; no hay datos de sesgos, alucinacion ni comportamiento multilingue.
- Licencia Apache 2.0, sin restricciones comerciales conocidas, pero el modelo base y sus pesos INT4 tienen su propia licencia que debe revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos INT4 del modelo base (revision fijada): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Version GGUF para CUDA: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX/resolve/main/oneiron-release.json
