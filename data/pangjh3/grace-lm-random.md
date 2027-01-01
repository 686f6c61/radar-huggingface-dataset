# pangjh3/GRACE-LM-Random

## Resumen

GRACE-LM-Random es un modelo de lenguaje base en inglés de 134.515.008 parámetros, obtenido mediante preentrenamiento continuado de SmolLM2-135M con el objetivo de estudiar atención dispersa temporal. Lo desarrolla Jianhui Pang (usuario de Hugging Face `pangjh3`) y se publica bajo licencia Apache 2.0. El problema que aborda es el coste cuadrático de la atención: en lugar de atender a todo el contexto, el modelo restringe el acceso a un subconjunto de posiciones por consulta, manteniendo una ventana local reciente más lecturas remotas puntuales.

La innovación concreta es RandomKV, una política que, en cada consulta, muestrea de forma uniforme un subconjunto de posiciones antiguas distintas. La arquitectura es un transformer causal tipo LlamaForCausalLM de 30 capas, tamaño oculto 576, 9 cabezas de consulta y 3 cabezas KV (agrupación 3:1), con vocabulario de 49.152 tokens y embeddings atados. El contexto configurado es de 8.192 posiciones, aunque el entrenamiento usó documentos de 4.096 tokens.

Es relevante ahora porque el checkpoint acompaña a un informe técnico (Part I) sobre atención dispersa temporal y permite comparar políticas de acceso al contexto (RandomKV, RotateKV y solo reciente) con los mismos pesos. Las evaluaciones muestran que la adaptación dispersa mejora la perplejidad frente a usar solo contexto reciente (20,547 frente a 24,532 con 32 lecturas remotas por cabeza KV), pero no demuestra una recuperación fiable de hechos antiguos: el Exact Match es de 17/1.200 en RotateKV-32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer causal denso con política de atención dispersa temporal en decodificación) |
| Parametros totales | 134.515.008 (embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 posiciones configuradas; 4.096 tokens por documento en entrenamiento |
| Tipos de cuantizacion | no disponible en la model card (la demo usa pesos FP32; la evaluación del paper usa FP16) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |

## Arquitectura y entrenamiento

El backbone es un transformer causal estilo Llama de 30 capas, tamaño oculto 576, 9 cabezas de consulta y 3 cabezas KV (tres cabezas de consulta comparten cada cabeza KV), vocabulario de 49.152 tokens y embeddings atados. El mecanismo de atención combina un prefijo causal denso de 512 tokens, después hasta 64 tokens recientes y hasta 128 posiciones remotas por cabeza KV bajo RandomKV. A partir de la posición 511 la ventana local empieza en 512 e incluye la consulta actual; las posiciones que salen de la ventana pasan a formar parte del pool de muestreo remoto. Cada capa y cada cabeza KV tiene su propia planificación de muestreo y las posiciones absolutas no se modifican.

El entrenamiento consistió en continuación de parámetros completos de SmolLM2-135M durante 50.003.968 tokens, con 1.526 actualizaciones y 12.208 recortes de documento único (4 de FinePDFs-Edu `eng_Latn` y 4 de FineWeb-Edu `sample-10BT` por actualización), semilla 42 y parámetros en FP32 con autocast BF16. El objetivo es entropía cruzada de siguiente token sobre las 4.095 dianas de cada recorte. Optimizador AdamW con LR pico de 2e-5, betas (0,9, 0,95), weight decay 0,1, recorte de norma de gradiente 1,0 y calendario de calentamiento lineal del 3% con decaimiento coseno hasta el 10% del pico. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto en inglés con modelo causal base (sin ajuste de instrucciones).
- Atención dispersa temporal configurable en la decodificación de referencia: políticas `random` (RandomKV), `rotate` (RotateKV) y `recent` (sin lecturas remotas).
- Evaluación de recuperación de hechos mediante puntuación de opciones múltiples (cuatro opciones) y generación voraz con Exact Match.
- Soporte de decodificación densa mediante Transformers estándar (sin código personalizado), aunque entonces se pierde la política dispersa.
- No se documenta en la information disponible soporte de tool calling, function calling, agentes, capacidades multimodales ni modo de razonamiento.

## Casos de uso

- Investigación académica sobre atención dispersa: el checkpoint sirve como referencia reproducible para comparar políticas de acceso al contexto (RandomKV frente a RotateKV frente a solo ventana reciente) con los mismos pesos.
- Experimentos de eficiencia de memoria KV: permite medir cómo varía la perplejidad al reducir lecturas remotas (de 128 a 32 a 0 por cabeza KV) y estimar ahorros de cómputo y de caché.
- Validación de pipelines de evaluación propios: el repo incluye un muestreador portable en Python (`python -m grace_lm.demo`) que permite reproducir máscaras de atención con semilla fija (por ejemplo `--seed 101`).
- Estudo de la brecha entre modelado del lenguaje y recuperación: el modelo facilita medir por separado perplejidad (ventaja frente a solo reciente) y Exact Match (sin ganancia clara), útil para diseñar benchmarks de memoria a largo plazo.
- Probar técnicas de adaptación continua sobre modelos pequeños: el entrenamiento de 50 millones de tokens sobre SmolLM2-135M documenta el coste de adaptar un modelo denso a una política dispersa y su pérdida de calidad densa.
- Base experimental para prototipos de modelos compactos en inglés: con 134 millones de parámetros y licencia Apache 2.0 se puede ejecutar en entornos con recursos modestos para estudios preliminares, aunque no como modelo de producción.

## Benchmarks y rendimiento

Resultados de la model card del autor. Cada fila cambia la inferencia manteniendo los mismos pesos de GRACE-LM-Random.

| Inferencia | Lecturas remotas por cabeza KV | PPL (menor es mejor) | Precisión de cuatro opciones | Exact Match voraz |
|---|---:|---:|---:|---:|
| Densa | Todas | 15,483 | 46,88% | 3,50% |
| Solo reciente | 0 | 24,532 | 30,00% | 1,75% |
| Estática | 32 | 21,638 | 31,38% | no evaluado |
| RandomKV | 32 | 20,547 | 31,46% | no evaluado |
| RotateKV | 32 | 20,519 | 31,25% | 1,42% |
| RandomKV | 128 | 18,082 | 31,00% | no evaluado |
| RotateKV | 128 | 18,057 | 30,58% | no evaluado |

Notas metodológicas del autor:

- La perplejidad se mide sobre los últimos 512 tokens objetivo de 128 documentos retention de longitud 4.096.
- En el SmolLM2-135M original, la PPL densa es 12,720 y la PPL con RandomKV-32 es 123,190.
- La evaluación de recuperación usa 100 pares de preguntas naturales derivados de SQuAD v1.1 y 100 pares de hecho único; los 400 prompts tienen 4.096 tokens. El azar es del 25% y un empate en el primer puesto puntúa medio.
- Exact Match compara la primera línea normalizada de una completación voraz con la referencia, deteniéndose en salto de línea, EOS o 16 tokens generados. RotateKV-32 obtiene 17/1.200 aciertos en tres repeticiones de los 400 prompts; solo reciente obtiene 7/400.

## Requisitos de hardware

- VRAM estimada para inferencia: con parámetros FP32 (como en la demo portable) los pesos ocupan aproximadamente 0,5 GB; en BF16/FP16 bajaría a unos 0,27 GB. No se han publicado cifras oficiales de VRAM ni de memoria de la caché KV.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con 1-2 GB de VRAM libre sería suficiente para los pesos; las pruebas del autor en el paper usan núcleos optimizados, muestreador nativo y evaluación FP16, sin detallar acelerador.
- GPU de consumo: cabe en GPUs de consumo ampliamente, incluidas tarjetas de gama básica y Apple Silicon, aunque el dato no está confirmado por el autor.
- Opciones de despliegue: Transformers estándar (decodificación densa, sin código personalizado) o el decodificador de referencia del repositorio (`grace_lm.demo`) para decodificación dispersa. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el tag `text-generation-inference` y `endpoints_compatible` aparecen en los metadatos del Hub.
- Latencia y throughput: no disponibles. Los plazos de la demo exigen Python 3.11 o superior, `torch>=2.6,<3`, `transformers>=5.0,<6`, `numpy>=2,<3` y `huggingface_hub>=1,<2`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GRACE-LM-Random | 134.515.008 | 8.192 posiciones configuradas (4.096 en entrenamiento) | PPL densa 15,483; PPL RandomKV-32 20,547 | Apache 2.0 | Hugging Face (`pangjh3/GRACE-LM-Random`) |
| GRACE-LM-Rotate | no disponible en la información proporcionada | no disponible en la información proporcionada | PPL RandomKV-32 20,519 (con los pesos de Random); Exact Match 17/1.200 | Apache 2.0 (checkpoint compañero) | Hugging Face (`pangjh3/GRACE-LM-Rotate`) |
| SmolLM2-135M (modelo base) | 134.515.008 (aproximado según metadatos) | no disponible en la información proporcionada | PPL densa 12,720; PPL RandomKV-32 123,190 | no disponible en la información proporcionada | Hugging Face (`HuggingFaceTB/SmolLM2-135M`) |

## Limitaciones y advertencias

- Sesgos: no se han documentado análisis de sesgo; el modelo se entrenó con FinePDFs-Edu y FineWeb-Edu en inglés, por lo que hereda los sesgos de esas fuentes filtradas.
- Riesgo de alucinación: al ser un modelo causal base sin ajuste de instrucciones y sin diálogo, puede reproducir texto plausible sin fundamento; la propia model card advierte de que la mejora en predicción de palabras no demuestra recuperación fiable de hechos antiguos (Exact Match de 17/1.200).
- Limitación de contexto: solo se ha entrenado con documentos de 4.096 tokens, aunque el modelo está configurado para 8.192 posiciones; el uso Beyond eso no está validado.
- Política de inferencia dependiente del código: cargar el checkpoint con Transformers estándar aplica atención densa. La política dispersa vive en el decodificador de referencia y el nombre del modelo solo indica la política de entrenamiento; los pesos no imponen la política.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero solo aplica al modelo; el modelo base SmolLM2-135M y los datasets tienen sus propias condiciones.
- Caveat para producción: la adaptación dispersa conlleva una pérdida de calidad densa (PPL densa 15,483 frente a 12,720 del SmolLM2-135M original). Igualdad de semillas entre implementaciones no garantiza máscaras idénticas. Compatibilidad de la demo limitada a versiones concretas de PyTorch, Transformers, NumPy y huggingface_hub.

## Enlaces

- Hugging Face: https://huggingface.co/pangjh3/GRACE-LM-Random
- Checkpoint compañero Rotate: https://huggingface.co/pangjh3/GRACE-LM-Rotate
- Código: https://github.com/pangjh3/GRACE-LM
- Informe técnico Part I: https://github.com/pangjh3/GRACE-LM/blob/main/paper/GRACE-LM-Part-I.pdf
- Modelo base SmolLM2-135M: https://huggingface.co/HuggingFaceTB/SmolLM2-135M/tree/93efa2f097d58c2a74874c7e644dbc9b0cee75a2
- Dataset FinePDFs-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
