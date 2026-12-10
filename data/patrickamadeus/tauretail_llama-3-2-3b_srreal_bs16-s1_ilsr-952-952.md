# patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.952.952

## Resumen

El modelo `tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.952.952` es un ajuste fino (fine-tune) del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus` en Hugging Face. Se trata de un checkpoint intermedio de un experimento de entrenamiento identificado como `srrtauown_s1`, rama `SRreal`, dentro del repositorio `patrickamadeus/imagined-experience`. El nombre del modelo codifica parámetros del run: batch size 16 (`bs16`), paso 1 de la etapa (`s1`) y un valor de pérdida o métrica interna de 0,952 (`ILSR.952.952`).

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de aproximadamente 3.606 millones de parámetros, con licencia Llama 3.2. No se documenta ninguna modificación estructural respecto al base, por lo que se asume una arquitectura idéntica (atención con GQA, RoPE, contexto nativo de 128.000 tokens en la familia Llama 3.2).

La relevancia de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, no incluye pipeline declarado, no documenta idiomas ni benchmarks, y la model card se limita a indicar que son los pesos en el paso 952 de un schedule de 952 pasos, sin estado del optimizador. Es, por tanto, un artefacto de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct; no se documentan modificaciones) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el base Llama-3.2-3B-Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 952 de 952 |
| Batch size | 16 |
| Run / rama | srrtauown_s1 / repro/srreal |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con Grouped-Query Attention (GQA) y embeddings rotatorios (RoPE). No hay indicios en la model card de que se haya alterado la arquitectura; el autor solo publica los pesos resultantes del ajuste.

El entrenamiento corresponde a un schedule de 952 pasos con batch size 16, ejecutado en el run `srrtauown_s1` (rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`). La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento. El directorio `resume/` del repo contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el run. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO o alguna técnica de alineación adicional. El nombre `SRreal` sugiere un brazo experimental dentro del proyecto `imagined-experience`, pero no se detalla su significado.

## Capacidades

- Generación de texto en inglés y otros idiomas heredados del base Llama-3.2-3B-Instruct (no verificadas en este checkpoint).
- Razonamiento y respuesta a instrucciones, al partir de un modelo Instruct.
- Generación de código y matemáticas básicas, capacidades propias del base.
- Soporte de tool calling / function calling heredado del formato de chat de Llama 3.2 Instruct.
- Capacidades multilingües limitadas, heredadas del base (8 idiomas oficiales en Llama 3.2).
- No se documentan capacidades especiales adicionales (thinking mode, visión, audio) en este checkpoint.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el directorio `resume/` con configuración, hashes de dataset y commit de git permite replicar el run `srrtauown_s1` paso a paso, útil para investigación en metodologías de entrenamiento.
- Estudio de checkpoints intermedios: al ser el paso 952 de 952, sirve para analizar la evolución de la pérdida y del comportamiento del modelo a lo largo del schedule.
- Comparación de brazos experimentales: el nombre `SRreal` y el run `srrtauown_s1` sugieren que forma parte de una familia de variantes; puede usarse para comparar con otros brazos del mismo proyecto.
- Evaluación de degradación por fine-tuning: permite medir cuánto se aleja el checkpoint del base Instruct en benchmarks estándar (MMLU, GSM8K, HumanEval).
- Base para nuevos ajustes: al conservar la arquitectura Llama-3.2-3B, puede servir como punto de partida para fine-tunes posteriores con licencia Llama 3.2.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint de investigación con metadatos de reproducibilidad (config, hashes, commit).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de KV cache; en la práctica 10-12 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: ~4 GB de pesos; en 4 bits: ~2 GB de pesos (requiere cuantización propia, no publicada).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y superiores; en 8 GB (RTX 3070, 4060 Ti) solo con cuantización 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el formato safetensors es compatible con todas ellas; las cuantizaciones GGUF habría que generarlas).
- Latencia y throughput: no disponibles; al ser un modelo de 3,6B parámetros, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.952.952 | 3,6B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32k (128k en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face |

El checkpoint aquí descrito no aporta mejoras documentadas frente al base; su interés es exclusivamente de investigación y reproducibilidad. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini, la licencia Llama 3.2 es más restrictiva que Apache 2.0 o MIT, y no hay benchmarks que permitan afirmar superioridad en ninguna tarea.

## Limitaciones y advertencias

- No se documentan sesgos conocidos; al heredar del base Llama-3.2, arrastra los sesgos de su dataset de preentrenamiento, no evaluados en este checkpoint.
- Riesgo de alucinación no cuantificado: no hay benchmarks ni evaluaciones de fidelidad publicadas.
- Idiomas soportados no declarados; se asume el multilingüismo limitado del base, sin verificación.
- Licencia Llama 3.2: uso comercial permitido con condiciones (atribución "Built with Llama", política de uso aceptable y restricciones para empresas con más de 700 millones de usuarios mensuales); requiere revisión legal antes de producción.
- Checkpoint de investigación: 0 descargas y 0 likes, sin pipeline declarado ni evaluación de calidad; no recomendado para producción sin validación previa.
- Solo se publican pesos; el estado del optimizador no está disponible, lo que impide reanudar el entrenamiento exactamente desde este punto sin recurrir al directorio `resume/`.
- El nombre del modelo incluye un valor `ILSR.952.952` cuyo significado no se explica en la model card; podría ser una pérdida interna no comparable con métricas estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/tauretail_Llama-3.2-3B_SRreal_bs16-s1_ILSR.952.952
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
