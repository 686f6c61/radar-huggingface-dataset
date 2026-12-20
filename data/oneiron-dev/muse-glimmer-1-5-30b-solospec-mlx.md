# oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX

## Resumen

Muse-Glimmer-1.5-30B-SoloSpec-MLX es un adaptador LoRA de decodificación especulativa (drafter) para el modelo base `meta-models/Muse-Glimmer-1.5-30B`, desarrollado por oneiron-dev y empaquetado con un runner MLX para Apple Silicon. Aplica el método SoloSpec de NVIDIA, que evita cargar un modelo borrador separado: en su lugar mantiene un único backbone de 30B en INT4 en memoria unificada y activa un adaptador LoRA de rango 64 únicamente en las filas bidireccionales de borrador de cada pasada empaquetada, mientras las filas causales de verificación se ejecutan sin el adaptador.

El adaptador tiene 117,6 millones de parámetros (448,6 MiB en FP32 en disco, convertido a float16 al cargar en MLX) y está entrenado contra la versión INT4 del modelo base. En una evaluación sellada de 40 prompts (IFEval, HumanEval, GSM8K) en un Apple M4 Max de 64 GB, alcanza 19,469 tok/s frente a 17,794 tok/s de decodificación plana, lo que supone una aceleración de 1,0942x con 1,970 tokens emitidos de media por ronda.

Su relevancia radica en que, a fecha de 2026-12-20, no existe otro drafter LoRA SoloSpec público en Hugging Face para este modelo base, y en que ofrece una vía de aceleración de inferencia en Apple Silicon sin necesidad de un segundo modelo en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 64, alpha 128) sobre un transformer denso de 30B; método SoloSpec de decodificación especulativa |
| Parametros totales | 117,6M en el adaptador; el modelo base tiene 30B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32 (448,6 MiB) y se convierte a float16 al cargar; el modelo base objetivo se usa en INT4 con group_size=128 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), libreria mlx |

## Arquitectura y entrenamiento

SoloSpec sustituye el modelo borrador externo de la decodificación especulativa clásica por un adaptador LoRA acoplado al propio modelo objetivo. El adaptador se activa solo en las filas de borrador bidireccionales de cada pasada empaquetada y se desactiva en las filas causales de verificación. En Apple M4 Max, el runtime mantiene un grafo MLX compilado fijo de 8 filas (3 filas causales de verificación más 5 filas de borrador), con slabs de KV preasignados y kernels Metal personalizados para la cola LoRA.

El mecanismo adaptativo usa el margen entre el logit top-1 y top-2 del token de verificación desplazado con umbral tau=1,5. Si el margen es mayor o igual a 1,5 (o en arranque en frío), las 5 filas de borrador especulan 5 pasos hacia delante (configuración 3+5). Si es menor, una fila de borrador pivota para verificar el token subcampeón como rama hermana junto a 4 filas de borrador primarias (3+1+4). En la evaluación de 40 prompts, la puerta adaptativa se activó en 4000 rondas hermanas con 712 aciertos.

El adaptador fue entrenado contra `meta-models/Muse-Glimmer-1.5-30B-INT4` en la revisión `a40eef960bfbb0afd41ced4ba1fc168f46d968bf`. No se dispone de datos sobre el número de tokens de entrenamiento ni sobre la composición del dataset.

## Capacidades

- Aceleración de la decodificación autoregresiva del modelo base `Muse-Glimmer-1.5-30B` mediante especulación en una sola pasada.
- Verificación adaptativa con rama hermana para tokens inciertos (umbral de margen de logits tau=1,5).
- Funcionamiento sin modelo borrador separado, lo que reduce el uso de memoria unificada.
- Integración con MLX en Apple Silicon mediante un runner ToggleLoRA incluido.
- Soporte de pesos PEFT safetensors estándar.
- No aporta capacidades nuevas de generación: hereda las del modelo base (texto, código, matemáticas), pero la model card no las detalla.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el adaptador permite acelerar la generación de un modelo de 30B en INT4 en un M4 Max de 64 GB sin cargar un segundo modelo, algo crítico cuando la memoria unificada es limitada.
- Servidores de desarrollo y prototipado en equipos Mac: para equipos que desarrollan sobre MLX y necesitan reducir la latencia de decodificación en tareas de generación de texto interactiva.
- Evaluación de técnicas de decodificación especulativa: como referencia reproducible para investigadores que comparan SoloSpec con drafters externos (DFlash, árboles UBTree) en el mismo modelo base.
- Generación de código en local: el panel de evaluación incluye HumanEval, por lo que el adaptador está entrenado y validado en prompts de código, adecuado para asistentes de programación en entornos sin GPU dedicada.
- Razonamiento matemático en local: el panel incluye GSM8K, lo que respalda su uso en tareas de resolución de problemas aritméticos con decodificación acelerada.
- Cumplimiento de instrucciones (IFEval): útil en aplicaciones donde se requiere seguir formatos estrictos y se busca reducir el tiempo de respuesta sin cambiar el modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en una evaluación sellada de 40 prompts (IFEval, HumanEval, GSM8K), decodificación greedy con temperature=0, hasta 256 tokens generados por prompt, Apple M4 Max de 64 GB, cuatro bloques simétricos ABBA/BAAB y dispersión A/A del 0,072%.

| Metrica | Valor |
|---|---|
| Velocidad de decodificación (tok/s) | 19,469 |
| Velocidad de decodificación plana (tok/s) | 17,794 |
| Aceleración frente a decodificación plana | 1,0942x (IC 95% bootstrap emparejado: [1,0624, 1,1260]x) |
| Tokens emitidos de media por ronda | 1,970 |
| Tiempo por ronda | 101,62 ms |
| Memoria MLX pico | 16580 MiB |
| Rondas hermanas / aciertos | 4000 / 712 |

## Requisitos de hardware

- VRAM/memoria unificada: el adaptador ocupa 448,6 MiB en FP32 en disco y se convierte a float16 al cargar; el modelo base en INT4 requiere memoria adicional (pico medido de 16580 MiB en MLX durante la evaluación).
- GPU recomendadas: Apple M4 Max de 64 GB (entorno de evaluación); el runtime es específico de Apple Silicon con MLX.
- GPU consumer: no está pensado para GPU NVIDIA; el formato es MLX y el runner depende de Metal.
- Opciones de despliegue: runner MLX ToggleLoRA incluido en el repositorio. La model card indica que no existe soporte nativo de SoloSpec en mlx-lm, oMLX, llama.cpp, vLLM ni SGLang a fecha de 2026-12-20, y recomienda cambiar a la implementación nativa cuando esté disponible.
- Latencia y throughput: 19,469 tok/s y 101,62 ms por ronda en el entorno de evaluación citado.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SoloSpec-MLX | LoRA SoloSpec (drafter) | 117,6M (adaptador) | No disponible | 19,469 tok/s, 1,0942x en M4 Max | Apache-2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-assistant (Meta) | Drafter externo DFlash | No disponible | No disponible | No disponible | No disponible | Oficial de Meta |
| Repos comunitarios UBTree | Drafter de árbol externo | No disponible | No disponible | No disponible | No disponible | Comunidad |

La model card señala que, a fecha de 2026-12-20, no existe otro drafter LoRA SoloSpec público para este modelo base en Hugging Face; los drafters externos mencionados (assistant de Meta y UBTree) son modelos separados, no adaptadores LoRA SoloSpec.

## Limitaciones y advertencias

- Solo funciona con el modelo base `meta-models/Muse-Glimmer-1.5-30B` en su revisión INT4 concreta; no es un modelo autónomo.
- Nunca debe fusionarse el adaptador en el modelo objetivo (la model card lo advierte explícitamente).
- Depende de un runner MLX propio; no hay soporte nativo en mlx-lm, oMLX, llama.cpp, vLLM ni SGLang a fecha de 2026-12-20, por lo que la portabilidad es limitada.
- Los benchmarks son declarados por el autor y no están verificados; la evaluación se limita a 40 prompts y a un único hardware (M4 Max de 64 GB).
- Solo soporta inglés.
- La ganancia de velocidad es modesta (1,0942x) y puede variar según la carga y el hardware.
- No se dispone de información sobre sesgos, riesgo de alucinación ni longitud de contexto; estas propiedades dependen del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero los pesos del modelo base y los tokenizadores no se redistribuyen en este repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-1.5-30B-SoloSpec-MLX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4 (revisión a40eef960bfbb0afd41ced4ba1fc168f46d968bf): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4/tree/a40eef960bfbb0afd41ced4ba1fc168f46d968bf
- Método SoloSpec (NVIDIA): https://github.com/NVlabs/SoloSpec
- mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- llama.cpp: https://github.com/ggml-org/llama.cpp
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
