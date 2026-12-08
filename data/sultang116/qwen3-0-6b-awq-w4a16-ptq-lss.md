# Sultang116/Qwen3-0.6B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-0.6B-AWQ-W4A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-0.6B desarrollado por Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion weight-only de 4 bits (W4A16) mediante AWQ, generada con llm-compressor 0.14.0.1 y empaquetada en formato compressed-tensors para su uso con vLLM. El modelo base es un transformer denso de aproximadamente 596 millones de parametros con licencia Apache-2.0.

El objetivo declarado no es el despliegue general, sino la investigacion: el checkpoint forma parte de un estudio sobre como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de LLMs empleados en simulacion social, en concreto en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Por tanto, es un artefacto de investigacion reproducible, no un modelo afinado para produccion.

Su relevancia actual es doble: por un lado, demuestra el flujo completo de cuantizacion AWQ con llm-compressor sobre un modelo Qwen3 pequeno; por otro, publica metricas de degradacion medibles (perplejidad en WikiText-2) y huellas de integridad (SHA-256 por fichero), lo que facilita la comparacion entre metodos de cuantizacion en un rango de tamano (0,6B) donde la cuantizacion agresiva suele tener un impacto relativo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), derivado del modelo base Qwen/Qwen3-0.6B |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-0.6B; no se especifica en la model card) |
| Tipos de cuantizacion | AWQ weight-only W4A16: pesos int4, grupo de tamano 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido (bfloat16) |
| Idiomas soportados | no disponible (la calibracion uso C4 en ingles) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-0.6B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`), un transformer denso de la familia Qwen3. No se ha reentrenado ni afinado: los pesos originales en bfloat16 se han transformado con AWQ en modo weight-only, manteniendo las activaciones en 16 bits. La configuracion AWQ usa `duo_scaling: true`, `n_grid: 20` y los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`.

La calibracion se realizo con 128 secuencias de 2048 tokens extraidas de C4 en ingles (`allenai/c4`, `en/c4-train.00000-of-01024.json.gz`), con ventanas aleatorias de 2048 tokens siguiendo el cargador de C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar los valores de retorno), registrado en `agent30_build.json`. El checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. No se documento ninguna innovacion arquitectonica propia: todas las caracteristicas (atencion, contexto, modo de razonamiento) son las del modelo base, no descritas en esta model card.

## Capacidades

- Generacion de texto autoregresiva, heredada del modelo base Qwen3-0.6B; la model card no detalla capacidades especificas adicionales.
- Razonamiento y codigo: presumiblemente presentes por herencia del modelo base, pero no evaluados ni documentados en esta ficha.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; la calibracion AWQ uso exclusivamente texto en ingles, lo que puede sesgar la calidad de la cuantizacion hacia ese idioma.
- Modo thinking: no documentado en esta model card (el modelo base Qwen3 lo soporta mediante etiquetas think, pero no se confirma su conservacion ni su evaluacion tras la cuantizacion).
- Capacidad especial: ninguna declarada; el proposito es servir como checkpoint de investigacion en estudios de cuantizacion y simulacion social.

## Casos de uso

- Estudio de cuantizacion post-entrenamiento: comparar el comportamiento de este checkpoint AWQ W4A16 frente al modelo base bfloat16 y frente a variantes RTN y GPTQ a 8 y 4 bits en las mismas tareas, usando la perplejidad y las metricas de simulacion social como criterios.
- Simulacion social y prediccion de encuestas: replicar experimentos de respuesta a encuestas y estimacion de efectos de tratamiento con un modelo de 0,6B cuantizado, reduciendo el coste computacional de ejecutar muchas simulaciones por condicion experimental.
- Validacion de pipelines de cuantizacion: servir como caso de prueba reproducible del flujo llm-compressor + compressed-tensors + vLLM con kernel Marlin, verificando la integridad mediante `SHA256SUMS` y `ckpt_sha`.
- Despliegue de bajo coste en entornos con VRAM limitada: al ocupar el repositorio aproximadamente 0,5 GB, permite ejecutar inferencia en GPUs de consumo con vLLM alli donde el modelo en bfloat16 no cabria con holgura.
- Generacion de texto a gran escala en experimentos academicos: procesar lotes masivos de prompts en estudios donde el coste por token es el factor limitante y la fidelidad absoluta al modelo base es secundaria.
- Referencia para auditorias de degradacion: medir el impacto de la cuantizacion en un rango de tamano pequeno (0,6B), donde la perdida relativa de calidad (+18,61 % de perplejidad) es representativa de lo que puede esperarse en modelos de esa escala.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw, ventanas de 2048 tokens) | Incremento de PPL |
|---|---|---|
| Qwen3-0.6B (bf16) | 20,950 | — |
| Este modelo (AWQ W4A16) | 24,848 | +18,61 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa aproximadamente 0,5 GB, por lo que los pesos cuantizados caben en torno a 0,5-0,7 GB; con cache KV y overhead de vLLM conviene reservar al menos 1-2 GB de VRAM para contextos moderados.
- GPU recomendadas: cualquier GPU con soporte del kernel Marlin en vLLM (verificado con vLLM 0.25.0); GPUs de centro de datos como A100 o H100 funcionan, aunque el modelo es demasiado pequeno para aprovecharlas.
- GPU de consumo: cabe holgadamente en RTX 3060, RTX 4060, RTX 4070, RTX 4090 y similares; tambien en GPUs con 4-8 GB de VRAM.
- Opciones de despliegue: vLLM es la via documentada y verificada (`vllm serve Sultang116/Qwen3-0.6B-AWQ-W4A16-PTQ-LSS`); el formato compressed-tensors pack-quantized no es compatible directamente con llama.cpp u Ollama sin conversion adicional, no documentada en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo | 596 M | no disponible | AWQ W4A16 | 24,848 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (bf16) | 596 M | no disponible | ninguna (bf16) | 20,950 | Apache-2.0 | Hugging Face |
| Otras variantes PTQ del mismo estudio (RTN, GPTQ, 8 y 4 bits) | 596 M | no disponible | RTN / GPTQ | no disponible | Apache-2.0 (presumible) | referenciadas en el estudio, no enlazadas en la model card |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion medible: la perplejidad aumenta un 18,61 % respecto al modelo base en bfloat16, lo que indica una perdida de calidad no trivial para un modelo de 0,6B.
- Proposito exclusivamente investigador: la model card indica que no esta afinado ni evaluado para otros usos; no debe asumirse calidad de produccion.
- Calibracion solo en ingles: el conjunto de calibracion AWQ es C4 en ingles, por lo que el sesgo de cuantizacion puede ser mayor en otros idiomas.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen3-0.6B y los del corpus C4 usado en calibracion.
- Riesgo de alucinacion: no evaluado; en un modelo de 0,6B el riesgo es estructuralmente alto y la cuantizacion puede agravarlo.
- Limitaciones de contexto e idioma: la model card no especifica la longitud de contexto efectiva ni los idiomas soportados; no debe asumirse que coincidan exactamente con el modelo base sin verificacion.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar el fichero `LICENSE` incluido.
- Compatibilidad: el formato compressed-tensors pack-quantized requiere vLLM (verificado con 0.25.0 y kernel Marlin); otros runtimes pueden no cargarlo sin conversion.
- Fiabilidad de la huella: el checkpoint incluye `SHA256SUMS` y `ckpt_sha` para verificar integridad, pero no hay garantia de mantenimiento ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-0.6B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
