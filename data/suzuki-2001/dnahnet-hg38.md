# suzuki-2001/dnahnet-hg38

## Resumen

dnaHNet-hg38 es un modelo autoregresivo de ADN entrenado de forma independiente por el usuario suzuki-2001, basado en la arquitectura dnaHNet descrita en el artículo arXiv:2602.10603. El modelo adapta la arquitectura H-Net (un backbone jerárquico con mecanismos de compresión) al genoma de referencia humano hg38, sustituyendo el corpus microbiano utilizado en el artículo original. Cuenta con 93,7 millones de parámetros y una ventana de contexto de 8.192 pares de bases.

La relevancia de este checkpoint radica en que aplica un modelo autoregresivo de nueva generación (H-Net con objetivos de compresión 3× y 2×) a escala genómica humana, un dominio donde la mayoría de los modelos disponibles son transformers clásicos o modelos de lenguaje genómico tipo BERT. El modelo predice la probabilidad del siguiente nucleótido base a partir de un prefijo de secuencia, lo que permite su uso en tareas de modelado de secuencias, puntuación de variantes y generación de ADN.

El entrenamiento se realizó sobre el split de entrenamiento de Basenji2 de hg38 durante 7.500 pasos, procesando un total de 31,46 mil millones de bases. El vocabulario consta de seis tokens (A, C, G, T, N y un token de inicio de secuencia) y la cabeza de salida produce cuatro bases.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | H-Net (autoregresiva, con mecanismos de compresion 3x y 2x) |
| Parametros totales | 93.704.416 (93,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 bp (pares de bases) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bfloat16) |
| Idiomas soportados | no aplica (secuencias de ADN; vocabulario de 6 tokens) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la implementación de H-Net del repositorio goombalab/hnet (commit 3673fe1), un backbone jerárquico que combina mecanismos de atención con capas de compresión que reducen la longitud de la secuencia a lo largo de la red. En esta ejecución concreta se combinan objetivos de compresión 3× y 2×. La arquitectura es autoregresiva: cada paso predice el siguiente nucleótido a partir del prefijo, con un vocabulario de seis tokens (A, C, G, T, N y token de inicio) y una cabeza de salida de cuatro bases.

El entrenamiento se realizó sobre el genoma de referencia humano hg38, utilizando el split de entrenamiento de Basenji2, durante 7.500 pasos y un total de 31,46 mil millones de bases procesadas. No se dispone de información sobre el uso de RLHF, DPO u otras técnicas de ajuste por preferencias, ni sobre la composición detallada del dataset más allá de la referencia a Basenji2. El checkpoint publicado corresponde a los pesos finales tras esos 7.500 pasos.

## Capacidades

- Predicción de la probabilidad del siguiente nucleótido base dado un prefijo de secuencia de ADN.
- Modelado de secuencias genómicas con contexto de hasta 8.192 pares de bases.
- Puntuación de secuencias y variantes mediante probabilidades condicionales (log-likelihood de bases).
- Generación autoregresiva de secuencias de ADN (muestreo de bases sucesivas).
- Manejo del token N para bases indeterminadas y de un token explícito de inicio de secuencia.
- Inferencia en GPU con autocast en bfloat16 (según el ejemplo de la model card).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no aplica al dominio).

## Casos de uso

- Puntuación de variantes genómicas: el modelo permite calcular la probabilidad de una base en una posición concreta dado el contexto circundante; comparando la probabilidad de la base de referencia frente a la alternativa se obtiene una puntuación de patogenicidad o de conservación de la variante.
- Modelado de secuencias reguladoras: con 8.192 bp de contexto, el modelo puede evaluar la plausibilidad de promotores, enhancers y otras regiones no codificantes, útil en pipelines de anotación funcional.
- Priorización de variantes en estudios de asociación: integrar las probabilidades del modelo como característica adicional en modelos de priorización de variantes (por ejemplo, en estudios GWAS o de exoma).
- Generación de secuencias sintéticas de ADN: la naturaleza autoregresiva permite muestrear secuencias plausibles bajo la distribución aprendida, útil para aumento de datos o diseño exploratorio de secuencias.
- Detección de artefactos y regiones anómalas: secuencias con baja verosimilitud bajo el modelo pueden señalar errores de ensamblaje, contaminación o regiones de estructura inusual.
- Investigación en modelos de lenguaje genómico: como checkpoint de referencia para comparar arquitecturas H-Net frente a transformers clásicos en el dominio del genoma humano.
- Evaluación de la arquitectura H-Net a escala humana: reproducción independiente del artículo original con un corpus distinto (hg38 en lugar de microbios), útil para estudiar la transferibilidad de la arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en bfloat16 para los pesos (93,7 M de parámetros); el consumo real depende del tamaño de lote y de la longitud de secuencia (8.192 bp de contexto), que puede incrementar la memoria de activaciones.
- GPU recomendadas: cualquier GPU con soporte CUDA 12.4 y PyTorch 2.6.0; el modelo cabe holgadamente en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: sí, con margen amplio, incluso en GPUs de gama media con 8 GB de VRAM.
- Opciones de despliegue: el ejemplo de la model card usa PyTorch directamente con `torch.autocast("cuda", dtype=torch.bfloat16)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (el modelo no es un LLM estándar y su vocabulario de 6 tokens no es compatible con esos motores sin adaptación).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dnaHNet-hg38 | 93,7 M | 8.192 bp | Genoma humano (hg38) | no disponible | Hugging Face (suzuki-2001/dnahnet-hg38) |
| dnaHNet (original, articulo) | no disponible | no disponible | Microbios | no disponible | Articulo arXiv:2602.10603 |
| Basenji2 | no disponible | no disponible | Genoma humano (hg38) | no disponible | Referencia en la model card (split de entrenamiento) |
| Modelos de lenguaje genómico tipo transformer (p. ej. DNABERT, Nucleotide Transformer) | no disponible | no disponible | Genoma | no disponible | No comparados en la informacion disponible |

No se dispone de datos de rendimiento comparativo entre dnaHNet-hg38 y estas alternativas en la información proporcionada. La comparativa se limita a parámetros, contexto y dominio cuando están disponibles.

## Limitaciones y advertencias

- Licencia no especificada: no se indica la licencia del checkpoint, por lo que el uso comercial queda sin garantías hasta que el autor la declare.
- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de validación externa ni de uso en producción.
- Entrenamiento limitado a 7.500 pasos y 31,46 mil millones de bases: puede no haber convergido al mismo nivel que modelos entrenados con presupuestos mucho mayores.
- Contexto máximo de 8.192 bp: insuficiente para modelar regiones genómicas largas (genes completos, dominios topológicos) sin estrategias de ventana deslizante.
- Riesgo de alucinación en generación: al ser autoregresivo, el muestreo de secuencias puede producir ADN plausible pero no funcional; no debe interpretarse como diseño biológico validado.
- Sesgos del dataset: entrenado sobre el split de Basenji2 de hg38, lo que puede infrarepresentar regiones repetitivas, centroméricas o de otros haplotipos.
- Vocabulario de 6 tokens: no captura metilación, variantes estructurales ni información epigenética.
- Sin información sobre cuantización ni sobre compatibilidad con motores de inferencia estándar (vLLM, llama.cpp): el despliegue requiere el código de inferencia del repositorio.
- Dependencias específicas (Python 3.11, CUDA 12.4, PyTorch 2.6.0, compilación sin build isolation): puede complicar la integración en entornos existentes.

## Enlaces

- Hugging Face: https://huggingface.co/suzuki-2001/dnahnet-hg38
- Artículo dnaHNet: https://arxiv.org/abs/2602.10603v2
- Implementación H-Net (goombalab): https://github.com/goombalab/hnet/tree/3673fe1217ebeb0d1438c7c71d58d32bdd190ec2
- Requisitos de dependencias: ./requirements.txt (referenciado en la model card del repositorio)
