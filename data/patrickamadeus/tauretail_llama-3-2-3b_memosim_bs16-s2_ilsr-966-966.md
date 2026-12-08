# patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.966.966

## Resumen

`tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.966.966` es un ajuste fino (fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario de Hugging Face `patrickamadeus`. Se trata de un checkpoint de investigación: los pesos corresponden al paso 966 de un entrenamiento programado para 966 pasos, dentro de una ejecución denominada `srrtaumemo_s2` con brazo experimental `MemoSim`, en la rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El autor indica explícitamente que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only con 3.606.752.256 parámetros reales según los tensores en safetensors (7,2 GB en el repositorio). No se documentan cambios arquitectónicos, vocabulario ampliado ni modificaciones de la ventana de contexto respecto al modelo base.

La relevancia de esta ficha es limitada y de carácter experimental: no hay model card descriptiva, no se especifican datos de entrenamiento, hiperparámetros, composición del dataset ni evaluaciones. El nombre sugiere un experimento sobre memoria y simulación de experiencias pasadas (`MemoSim`), pero esta interpretación no está confirmada por el autor. Cualquier uso en producción debería partir de la premisa de que se desconoce el efecto real del ajuste fino sobre las capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 131.072 tokens, pero no se confirma que el fine-tune lo preserve) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (se heredan presumiblemente los del modelo base, sin confirmacion) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. El checkpoint no introduce cambios estructurales documentados; se trata de un ajuste fino sobre los pesos del modelo base.

El entrenamiento se describe de forma muy escueta: pesos en el paso 966 de una programación de 966 pasos, ejecución `srrtaumemo_s2`, brazo `MemoSim`, batch size aparente de 16 (`bs16`) y rama `repro/srreal` del repositorio `imagined-experience`. El autor indica que el directorio `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero esa información no se detalla en la model card ni en los metadatos de Hugging Face. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o algún tipo de alineamiento adicional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto: capacidades heredadas del Llama-3.2-3B-Instruct, sin verificación independiente tras el fine-tune.
- Razonamiento y matemáticas: presumiblemente las del modelo base, no evaluadas en este checkpoint.
- Generación de código: presumiblemente la del modelo base, no evaluada.
- Tool calling / function calling: el modelo base lo soporta; no se confirma que el fine-tune lo preserve.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el modelo base cubre ocho idiomas oficiales (inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), pero no se confirma su preservación.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Etiquetas think: no se mencionan en la información proporcionada.

## Casos de uso

- Investigación sobre memoria y simulación de experiencias: el nombre del experimento (`MemoSim`) y el repositorio `imagined-experience` apuntan a un uso académico para estudiar cómo el ajuste fino afecta a la retención y recuperación de información; el checkpoint permitiría reproducir el paso 966 de la ejecución.
- Reproducibilidad de experimentos: cargar los pesos junto con la configuración de `resume/` para replicar los resultados del autor en la rama `repro/srreal`.
- Comparación de checkpoints intermedios: al ser un checkpoint de un paso concreto, sirve para analizar la evolución del entrenamiento frente a otros pasos de la misma ejecución.
- Evaluación de degradación por fine-tune: permite medir si un ajuste fino corto sobre Llama-3.2-3B-Instruct degrada capacidades del modelo base en tareas estándar (MMLU, GSM8K, HumanEval).
- Prototipado de bajo coste: con 3,6 mil millones de parámetros puede ejecutarse en GPUs de consumo para pruebas exploratorias, siempre que se acepte la incertidumbre sobre su calidad.
- Estudio de licencias y trazabilidad: útil para analizar cómo se propagan las obligaciones de la Llama 3.2 Community License en derivados publicados por terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits, en torno a 2,5-3,5 GB (estimaciones teóricas, no hay cuantizaciones oficiales publicadas).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 sin problemas.
- GPU de consumo: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantización, en GPUs de 8-12 GB como RTX 3060 o RTX 4070.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2; no hay artefactos GGUF publicados, por lo que habría que generarlos a partir de los safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_MemoSim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (128K en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparación con alternativas es desfavorable en trazabilidad: frente a los modelos citados, este checkpoint carece de evaluaciones publicadas, de model card descriptiva y de cuantizaciones oficiales, lo que dificulta justificar su uso frente a los modelos base o a alternativas con licencias más permisivas como Qwen2.5 o Phi-3.5.

## Limitaciones y advertencias

- Ausencia total de evaluaciones: no hay benchmarks, ni comparaciones con el modelo base, ni análisis de regresión.
- Documentación mínima: la model card solo indica el paso y la ejecución; no hay información sobre datos, hiperparámetros ni metodología.
- Riesgo de degradación: un fine-tune de 966 pasos sin evaluación puede haber deteriorado capacidades del modelo base (razonamiento, código, multilingüismo).
- Riesgo de alucinación: no cuantificado; se hereda el del modelo base y puede verse alterado por el ajuste.
- Sesgos: no documentados; se heredan los del Llama-3.2-3B-Instruct, sin análisis específico.
- Restricciones de licencia: la Llama 3.2 Community License impone obligaciones de atribución, nomenclatura y restricciones de uso (entre ellas, la cláusula de 700 millones de usuarios mensuales para licencias adicionales); debe revisarse antes de cualquier uso comercial.
- Idiomas: no se confirma qué idiomas preserva el fine-tune; el uso en castellano no está validado.
- Reproducibilidad: sin el estado del optimizador ni los hashes del dataset publicados, la reproducción completa depende del repositorio externo del autor.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.966.966
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
