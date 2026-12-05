# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto intermedio de entrenamiento: concretamente los pesos correspondientes al paso 4.000 de un programa de 5.297 pasos, correspondiente a la ejecución identificada como NR_RUN=srrwsmemo, brazo SRmemo, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a la tarea WebShop (navegación y compra en entornos web simulados), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: 3.212.749.824 parámetros en formato safetensors, lo que lo sitúa en la familia Llama 3.2 de 3B. El repositorio ocupa 12,9 GB, un tamaño coherente con pesos en precisión completa o bf16 más posibles artefactos de entrenamiento. No se publican datos sobre idiomas soportados, pipeline de inferencia ni resultados de evaluación.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación reproducible (incluye hashes de dataset y commit de git en el directorio resume/) útil para quienes quieran replicar o inspeccionar un experimento de ajuste fino sobre Llama 3.2 3B Instruct, no un modelo listo para producción. No tiene descargas ni likes, y su licencia hereda la Llama 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint meta-llama/Llama-3.2-3B-Instruct, por lo que mantiene la arquitectura transformer decoder-only densa de la familia Llama 3.2, con 3.212.749.824 parámetros. La model card no describe cambios arquitectónicos, por lo que se asume que la topología es idéntica a la del base.

El entrenamiento se realizó en el marco del proyecto github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, con la ejecución NR_RUN=srrwsmemo y el brazo SRmemo. El checkpoint publicado corresponde al paso 4.000 de un total de 5.297, con batch size 4 según el identificador (bs4) y la variante ILSR. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El repositorio incluye un directorio resume/ con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad. El estado del optimizador no se publica, solo los pesos.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct, sujetos a posible degradación o especialización por el ajuste fino.
- Capacidad de seguir instrucciones (modelo base Instruct), aunque el ajuste fino puede haber alterado el comportamiento conversacional general.
- Posible especialización en tareas de interacción con entornos web tipo WebShop, inferida del nombre del modelo, no confirmada en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el base Llama 3.2 lo soporta, pero el ajuste fino puede haberlo modificado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint incluye en resume/ la configuración, hashes de dataset y commit de git, lo que permite replicar el paso 4.000 del entrenamiento y comparar curvas de aprendizaje.
- Estudio de ajuste fino intermedio: útil para analizar cómo evoluciona el comportamiento de Llama 3.2 3B a lo largo de un schedule de 5.297 pasos comparando checkpoints intermedios.
- Evaluación de técnicas de memoria o currículo (brazo SRmemo): sirve como artefacto para medir el efecto de la estrategia SRmemo frente a otros brazos del mismo proyecto.
- Investigación en agentes para entornos web: si el ajuste está orientado a WebShop, puede emplearse en experimentos de navegación y compra simulada, siempre con validación empírica previa.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, puede usarse como inicialización para fine-tunings adicionales en lugar de partir del base.
- Docencia y análisis de checkpoints: permite ilustrar en cursos o talleres cómo se estructura un repositorio de entrenamiento reproducible (pesos, resume/, hashes).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,4 GB solo para pesos (3,21 mil millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 3,5-4 GB para pesos.
- VRAM estimada en cuantización de 4 bits: en torno a 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue de referencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere o disponga de pesos en el formato adecuado (el repo solo publica safetensors).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens (según el base) | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 millones | 128.000 tokens (según el base) | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face |

La comparación con el base Llama-3.2-3B-Instruct es la más relevante: este checkpoint comparte pesos y licencia, pero representa un estado intermedio de entrenamiento sin evaluación publicada. Frente a Qwen2.5-3B-Instruct, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0) y la ausencia de benchmarks en este caso.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.297), no el resultado final del entrenamiento; su calidad puede ser inferior a la del modelo completamente entrenado.
- No se han publicado evaluaciones; se desconoce si el ajuste fino ha degradado capacidades del base como el razonamiento, el código o el multilingüismo.
- Riesgo de alucinación: no cuantificado para este checkpoint; el base Llama 3.2 3B ya presenta alucinaciones en tareas de conocimiento factual.
- Sesgos: no documentados; hereda los sesgos del base y los del dataset de ajuste fino, que no se describe en la model card.
- Idiomas: no se especifican; probablemente limitado a los idiomas del dataset de entrenamiento, no confirmado.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue.
- El repositorio no incluye el estado del optimizador, por lo que la reanudación exacta del entrenamiento requiere los artefactos del directorio resume/ y la configuración original.
- Sin descargas ni validación comunitaria: no hay evidencia externa de su comportamiento en producción.
- No se publica pipeline de inferencia ni plantilla de chat; debe aplicarse la del base Llama-3.2-3B-Instruct.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.4000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
