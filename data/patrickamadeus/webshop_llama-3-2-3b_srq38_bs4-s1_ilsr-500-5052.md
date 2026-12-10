# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.500.5052 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea de pesos en el paso 500 de un schedule de 5.052 pasos, correspondiente a la ejecución identificada como srrwsq38_s1 (rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulada para agentes), aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: 3.606.752.256 parámetros en formato safetensors, lo que corresponde a la familia Llama 3.2 de 3B. Al derivar de Llama-3.2-3B-Instruct, hereda la licencia llama3.2 y las capacidades del modelo instruct original, pero el ajuste fino parcial (solo 500 de 5.052 pasos) implica que los pesos publicados no representan el resultado final del entrenamiento previsto.

Su relevancia es limitada fuera del contexto de investigación del autor: se trata de un artefacto de experimentación (0 descargas, 0 likes en el momento de la consulta) sin benchmarks publicados ni model card detallada. Resulta útil únicamente para reproducir o auditar el proceso de entrenamiento descrito en el repositorio asociado, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el base Llama-3.2-3B-Instruct soporta 128k tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint instruct de Llama 3.2 de 3B, por lo que mantiene la arquitectura transformer decoder-only con atención agrupada (GQA) propia de esa familia. El repositorio contiene únicamente los pesos del paso 500 de un schedule de 5.052 pasos; el estado del optimizador permanece en la máquina de entrenamiento y no se publica. La carpeta `resume/` incluye, según la model card, la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el proceso.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El identificador del run (SRq38, arm SRreal) y el nombre "webshop" apuntan a un experimento de ajuste sobre la tarea WebShop, un entorno de compras simuladas para agentes, pero este extremo no está confirmado en la documentación. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct, aunque el ajuste parcial puede haber alterado el comportamiento respecto al base.
- Capacidad de seguir instrucciones (modelo instruct de origen).
- Posible especialización en tareas de agente dentro de entornos tipo WebShop, según el nombre del repositorio (no confirmado).
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio imagined-experience, usando la carpeta `resume/` para recuperar configuración y hashes.
- Investigación en agentes para entornos de compra simulada: si el ajuste se orientó a WebShop, el modelo puede emplearse para estudiar el comportamiento de agentes en ese entorno, comparando el paso 500 con el modelo base.
- Análisis de la evolución del entrenamiento: al ser un checkpoint intermedio, sirve para medir cómo cambian las respuestas entre el paso 500 y el modelo final o el base.
- Base para experimentos de evaluación de robustez: permite probar si un ajuste parcial introduce regresiones respecto a Llama-3.2-3B-Instruct en tareas generales.
- Docencia y divulgación: útil para ilustrar el ciclo de vida de un fine-tuning y el papel de los checkpoints intermedios.
- Punto de partida para continuar el entrenamiento: al publicarse solo los pesos, puede reanudarse el ajuste si se dispone de la configuración de `resume/`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB, más overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere o convierta el formato adecuado (el repo solo publica safetensors).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.500.5052 | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face (ampliamente usado) |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

El checkpoint aquí descrito no aporta mejoras documentadas frente al base; su interés es exclusivamente experimental. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.052): los pesos no representan el modelo final del entrenamiento y su calidad puede ser inferior a la del base.
- No se han publicado benchmarks, por lo que no hay evidencia de rendimiento ni de posibles regresiones.
- Riesgo de alucinación inherente a los modelos de 3B, probablemente agravado por un ajuste incompleto.
- Sesgos conocidos: no documentados para este checkpoint; hereda los del base Llama-3.2-3B-Instruct.
- Idiomas soportados no documentados; se desconoce si el ajuste afectó al multilingüismo del base.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- Sin pipeline declarado ni descargas, lo que indica que no ha sido validado por la comunidad.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento sin la configuración de `resume/`.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.500.5052
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
