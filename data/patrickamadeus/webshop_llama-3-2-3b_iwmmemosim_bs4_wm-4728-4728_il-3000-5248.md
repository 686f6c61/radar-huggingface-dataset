# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio: los pesos corresponden al paso 3.000 de un calendario de entrenamiento de 5.248 pasos, dentro de una ejecución identificada como NR_RUN=srrwsabmemo, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un entrenamiento orientado a tareas de tipo WebShop (compra interactiva en entorno web) con memoria de experiencias imaginadas (IWM, imagined world model) y un tamaño de batch de 4.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los safetensors del repositorio. No se trata de un modelo de propósito general publicado con documentación completa, sino de un artefacto de investigación que el autor comparte únicamente como pesos, manteniendo el estado del optimizador en la máquina de entrenamiento. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git.

Su relevancia es limitada fuera del contexto de reproducción del experimento: no hay model card descriptiva, no se declaran idiomas soportados ni pipeline, y las descargas y likes son cero en el momento de la consulta. Resulta útil para quienes quieran reproducir o auditar el entrenamiento, pero no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA) y tokenizador de Llama 3. El fine-tune no modifica la topología, solo los pesos. Según la model card, el entrenamiento se realizó con un batch size de 4 (bs4 en el nombre) y un calendario total de 5.248 pasos, del cual se publica el checkpoint del paso 3.000. El identificador IWM y la referencia a "imagined experience" apuntan a un método de entrenamiento con experiencias simuladas o imaginadas, probablemente en el entorno WebShop, aunque la model card no detalla la composición del dataset ni el número de tokens vistos.

No se documenta el uso de RLHF, DPO ni ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.). La información disponible se limita a los metadatos del run: nombre del experimento, brazo, rama del repositorio y la ubicación de la configuración exacta en `resume/`. Cualquier detalle sobre la composición de datos o la función de pérdida requeriría consultar el repositorio de GitHub del autor, que no forma parte de la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Seguimiento de instrucciones (modelo base ajustado con instruct).
- Posible especialización en tareas de compra interactiva o navegación web, a juzgar por el nombre "webshop" del checkpoint, aunque no se documenta explícitamente.
- Soporte de tool calling: no confirmado para este fine-tune (el modelo base lo soporta, pero el ajuste puede haber alterado este comportamiento).
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o auditar el entrenamiento descrito en el repositorio del autor, comparando el estado del paso 3.000 con el resto del calendario.
- Estudio de métodos de "experiencia imaginada": útil para investigadores que analicen cómo el entrenamiento con experiencias simuladas afecta al comportamiento de un modelo de 3B en entornos tipo WebShop.
- Evaluación de fine-tunes intermedios: sirve para medir la evolución de métricas a lo largo del entrenamiento y detectar puntos de sobreajuste o degradación.
- Base para experimentos de agentes en entornos web simulados: si el ajuste realmente especializa el modelo en WebShop, podría emplearse como política inicial en entornos de compra simulada, siempre con validación previa.
- Comparación con el modelo base: permite cuantificar la deriva respecto a Llama 3.2 3B Instruct en tareas de instrucción general.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (config, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 9-10 GB para contexto corto.
- Cuantización a 8 bits: alrededor de 4 GB de pesos; a 4 bits: alrededor de 2 GB.
- GPU recomendadas: A100 o H100 para fp16 con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: llama.cpp, Ollama, vLLM o TGI, siempre que se conviertan los pesos safetensors al formato correspondiente; no se proporcionan pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, solo pesos |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, model card completa |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, documentación completa |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, documentación completa |

La comparación directa es difícil porque este checkpoint no publica métricas ni documentación de capacidades. Frente al modelo base, la diferencia principal es el ajuste específico y la falta de garantías de comportamiento; frente a alternativas como Qwen2.5-3B o Phi-3.5-mini, la licencia llama3.2 es más restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 3.000 de 5.248, por lo que el modelo no ha completado su calendario de entrenamiento.
- Ausencia de model card descriptiva: no se documentan datos de entrenamiento, idiomas, sesgos ni evaluación.
- Riesgo de alucinación y de comportamiento impredecible: al ser un fine-tune de investigación sin evaluación publicada, no hay garantías de calidad en producción.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos antes de cualquier despliegue.
- Sin pesos cuantizados ni pipeline declarado: requiere conversión manual para llama.cpp u Ollama.
- Posible sobreajuste al entorno WebShop: el ajuste podría degradar capacidades generales del modelo base.
- Idiomas no declarados: no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Cero descargas y likes: no hay evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.3000.5248
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
