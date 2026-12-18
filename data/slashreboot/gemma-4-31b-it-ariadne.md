# slashreboot/gemma-4-31B-it-ariadne

## Resumen

gemma-4-31B-it-ariadne es una edición de pesos (weight edit) del modelo Gemma 4 31B-it de Google, publicada por el usuario independiente slashreboot. No es un fine-tuning convencional: se trata de una intervención quirúrgica de rango 1 sobre 16 de las 1.188 matrices de pesos del modelo base, localizada en los bloques 31 a 38, que deja el resto de tensores bit a bit idénticos al original. El objetivo declarado es reducir los bucles de repetición ("repetition loops") que el modelo base muestra en tareas de recuperación de memoria exigentes.

El modelo se distribuye en bf16 safetensors (13 shards de unos 5 GB) y cuenta con una versión Q8_0 GGUF en un repositorio separado. Los metadatos del Hub indican 31.273.088.876 parámetros y un tamaño de repositorio de 62,6 GB. Es una publicación de investigación experimental, con una única familia de prompts evaluada, y no debe tratarse como una mejora general del modelo base.

Su relevancia es metodológica: documenta de forma reproducible un fallo concreto (bucles de repetición) y un remedio parcial medible, con todos los artefactos de reproducción publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4, base google/gemma-4-31B-it); edición de pesos de rango 1 en bloques 31-38 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (safetensors); Q8_0 (GGUF, repositorio separado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4) |
| Formato de pesos | safetensors (bf16, 13 shards); GGUF (Q8_0) |

## Arquitectura y entrenamiento

El modelo parte de Gemma 4 31B-it en bf16 y aplica una edición de pesos de rango 1 sobre 16 de las 1.188 matrices de pesos, situadas en los bloques 31 a 38 (capas medias-altas). El resto de tensores es bit a bit idéntico al modelo base. No hay entrenamiento adicional con datos: se trata de una modificación directa del espacio de pesos, orientada a alterar el comportamiento del modelo cuando empieza a repetir una respuesta dudosa.

El tokenizador, la plantilla de chat, la configuración y la configuración de generación son idénticos byte a byte a los del modelo base (snapshot 51c9f6265ea38755c708a6e356dfc1af4a436e35 del espejo de unsloth). La evaluación se realizó con llama.cpp usando `--jinja` y el modo de razonamiento activado (`chat_template_kwargs: {"enable_thinking": true}`). El trabajo se inspira en el estudio de EdgeRunner AI "Can Editing 1 Neuron Fix Repetition Loops in LLMs?" (arXiv 2606.13705), aunque la edición es independiente: parte de los pesos originales de Google, no de los de EdgeRunner, y no pone a cero ninguna neurona.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Gemma 4 31B-it.
- Modo de razonamiento (thinking) activable mediante la plantilla de chat del modelo base.
- Reducción medida de bucles de repetición en un prompt de recuperación de memoria exigente (listar todos los episodios de *The Wire*).
- Capacidades multimodales de imagen a texto declaradas en los tags del Hub (image-text-to-text), heredadas del modelo base; no evaluadas en esta edición.
- No se ha demostrado mejora en precisión, razonamiento ni en la frecuencia de respuestas de "no estoy seguro".
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre fallos de repetición en LLM: el modelo sirve como caso controlado para estudiar cómo una edición de pesos de rango 1 en capas medias-altas altera la dinámica de decodificación en bucles de repetición, con todos los artefactos de reproducción publicados.
- Evaluación comparativa de ediciones de pesos: permite reproducir el experimento de 48 semillas por brazo frente al modelo stock y verificar la reducción de bucles (de 26/48 a 4/48 en Q8_0 liberado).
- Generación de listas largas y exhaustivas: en tareas de recuperación de memoria con enumeraciones extensas (episodios, catálogos, referencias), el modelo reduce la probabilidad de entrar en un bucle de repetición con la misma respuesta dudosa.
- Despliegue local con llama.cpp: la versión Q8_0 GGUF permite ejecutar el modelo en infraestructura propia con el mismo stack de inferencia usado en la evaluación, útil para laboratorios que quieran validar el efecto en sus propios prompts.
- Estudio de métodos de edición de modelos (model editing): el repositorio incluye el constructor de la edición, el archivo de dirección y los evaluadores, lo que lo convierte en material de referencia para quien investigue técnicas de edición quirúrgica de pesos.
- Auditoría de alucinación y bucles en producción: el modelo puede usarse como referencia en pipelines de evaluación que midan la tasa de bucles de repetición de otros modelos bajo el mismo sampler (T=1.0, top_p 0.95, top_k 64).

## Benchmarks y rendimiento

| Prueba | Modelo stock | Ariadne Q8_0 (archivo original) | Ariadne Q8_0 (liberado, re-ejecución confirmatoria) |
|---|---|---|---|
| Bucles duros en prompt *The Wire* (48 semillas) | 26/48 (54%) | 6/48 (12%) | 4/48 (8%; IC 95% 3,3-19,6%) |
| AIME 2026 | Ligeramente superior | Ligeramente inferior | No disponible |
| GPQA Diamond | Ligeramente inferior | Ligeramente superior | No disponible |

La comparación principal usa McNemar exacto emparejado por semilla, con corrección de Holm sobre cinco contrastes: p = 0,0004 (archivo original frente a stock). Ajustes del sampler: T=1.0, top_p 0.95, top_k 64, min_p 0.0, llama.cpp con thinking activado. Las diferencias en AIME 2026 y GPQA Diamond no son lo bastante grandes para extraer conclusiones.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 62 GB de pesos más overhead, lo que exige GPUs de 80 GB o reparto multi-GPU; en Q8_0 GGUF, alrededor de 31-33 GB, apto para una A100 40 GB, H100 o dos RTX 4090.
- GPU recomendadas: A100 80 GB, H100, H200 para bf16; A100 40 GB o configuraciones multi-GPU consumer para Q8_0.
- GPU consumer: el bf16 no cabe en una RTX 4090 individual (24 GB); el Q8_0 tampoco cabe en una sola 4090 y requiere reparto entre dos o más GPUs.
- Opciones de despliegue: llama.cpp (stack usado en la evaluación, con `--jinja`), transformers; la versión GGUF está en el repositorio slashreboot/gemma-4-31B-it-ariadne-GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Edición | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| google/gemma-4-31B-it (stock) | 31,3B | No disponible | Ninguna | Apache 2.0 | Hugging Face |
| edgerunner-ai/gemma-4-31B-it-noloop | 31,3B (base Gemma 4 31B-it) | No disponible | Edición de 1 neurona | No disponible | Hugging Face |
| slashreboot/gemma-4-31B-it-ariadne | 31,3B | No disponible | Rango 1 en 16 tensores, bloques 31-38 | Apache 2.0 | Hugging Face (safetensors y GGUF) |

Ariadne y noloop abordan el mismo fallo (bucles de repetición) sobre el mismo modelo base, pero con ediciones distintas: noloop pone a cero una neurona, mientras que Ariadne aplica una edición de rango 1 sobre 16 tensores sin anular neuronas. No hay datos comparativos directos entre ambas ediciones en la información disponible.

## Limitaciones y advertencias

- Evidencia muy acotada: una sola familia de prompts (el prompt de *The Wire*), un solo ajuste de sampler (T=1.0, top_p 0.95, top_k 64) y ejecuciones Q8_0 en llama.cpp. Todo lo demás está sin probar o solo ligeramente probado.
- No elimina los bucles: quedan 4 de 48 en el Q8_0 liberado y 6 de 48 en el archivo original.
- No aumenta las respuestas de "no estoy seguro": cero en todas las dosis estudiadas, incluido el modelo stock.
- No hay evidencia de mejora en precisión o razonamiento; en AIME 2026 el modelo editado puntuó ligeramente por debajo del stock.
- Solo inglés declarado; no se ha evaluado el comportamiento multilingüe.
- Publicación experimental de investigación: no apta para producción sin validación propia en el caso de uso concreto.
- La model card contiene comentarios HTML de borrador y elementos pendientes de publicación (fecha, zip de reproducción); conviene verificar la versión final antes de citarla.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4: revisar los términos de uso de Gemma 4 antes de un despliegue comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne
- Versión GGUF: https://huggingface.co/slashreboot/gemma-4-31B-it-ariadne-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Espejo del modelo base (unsloth): https://huggingface.co/unsloth/gemma-4-31b-it
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Trabajo relacionado (EdgeRunner AI): https://huggingface.co/edgerunner-ai/gemma-4-31B-it-noloop
- Paper relacionado: arXiv 2606.13705, "Can Editing 1 Neuron Fix Repetition Loops in LLMs?"
