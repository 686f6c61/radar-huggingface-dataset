# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto de control intermedio: concretamente los pesos correspondientes al paso 6.000 de un programa de entrenamiento de 9.976 pasos, dentro de una ejecución identificada como NR_RUN=srrwsillong, brazo IL, en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere que el ajuste se ha realizado sobre la tarea WebShop, un entorno de compras web simulado utilizado habitualmente en investigación sobre agentes.

El modelo conserva la arquitectura y el tamaño del modelo base: un transformer decoder-only de 3.606.752.256 parámetros (aproximadamente 3,2 mil millones), con licencia Llama 3.2 y pesos en formato safetensors. El repositorio ocupa 7,2 GB, coherente con pesos en precisión de 16 bits. No se proporciona información sobre el pipeline de inferencia, los idiomas soportados ni resultados de evaluación.

La relevancia de esta ficha es limitada pero concreta: se trata de un artefacto de investigación reproducible, no de un modelo listo para producción. Su interés radica en documentar el estado intermedio de un experimento de ajuste fino orientado a agentes, con la configuración exacta de entrenamiento preservada en el directorio resume/ del repositorio. Cualquier evaluación de capacidades debe remitirse al modelo base, ya que el autor no publica métricas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el autor no lo confirma para este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA) y normalización RMSNorm, sin innovaciones arquitectónicas adicionales por parte del autor del ajuste. El checkpoint no modifica la topología, solo los pesos.

El entrenamiento documentado es un ajuste fino supervisado (o posiblemente un bucle de aprendizaje por refuerzo, dado el nombre del brazo "IL" y el contexto de WebShop) ejecutado durante 6.000 de los 9.976 pasos previstos. El autor indica que solo se publican los pesos, mientras que el estado del optimizador permanece en la máquina de entrenamiento. El directorio resume/ contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducibilidad. No se especifica el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El nombre del run (srrwsillong) y la referencia a WebShop sugieren un entorno de agentes de compra, pero no se aportan detalles verificables en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional: heredadas del modelo base Llama-3.2-3B-Instruct.
- Instrucciones multi-turno: el modelo base está ajustado para seguir instrucciones y mantener diálogos.
- Posible orientación a tareas de agente en entornos de compra web (WebShop), según el nombre del checkpoint, aunque no se documenta explícitamente.
- Tool calling / function calling: no confirmado para este checkpoint; el modelo base Llama-3.2-3B-Instruct lo soporta parcialmente, pero el ajuste fino puede haber alterado esta capacidad.
- Capacidades multilingües: no disponibles; el modelo base soporta principalmente inglés y varios idiomas europeos, pero no se documenta para este checkpoint.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra web: el checkpoint puede utilizarse para reproducir o continuar experimentos sobre WebShop, comparando el estado en el paso 6.000 con el modelo base y con otros brazos del mismo run.
- Reproducibilidad de experimentos: gracias al directorio resume/ con la configuración, hashes y commit, sirve para auditar el proceso de entrenamiento y validar resultados de la rama repro/srreal.
- Análisis de aprendizaje intermedio: al ser un checkpoint a mitad del schedule, permite estudiar cómo evolucionan las capacidades del modelo entre el paso 0 y el 9.976.
- Punto de partida para ajustes posteriores: puede reanudarse el entrenamiento desde este estado si se dispone del optimizador original, o usarse como inicialización para otras tareas de agentes.
- Evaluación de degradación por ajuste fino: útil para medir cuánto se pierden capacidades generales (razonamiento, código) tras 6.000 pasos de ajuste específico.
- Docencia y divulgación: ejemplo práctico de fine-tuning de un modelo Llama 3.2 pequeño con trazabilidad completa de configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica variantes cuantizadas, pueden generarse con llama.cpp o similar).
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores, especialmente en cuantización de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a los formatos correspondientes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976 | 3,6 B | No disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face |

La comparación con el modelo base es la más relevante: este checkpoint parte de Llama-3.2-3B-Instruct y no documenta mejoras medibles. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y la ausencia de benchmarks publicados en este caso.

## Limitaciones y advertencias

- Checkpoint intermedio: solo representa el 60 % del schedule de entrenamiento (6.000 de 9.976 pasos); no es un modelo final ni se ha validado su convergencia.
- Sin benchmarks: no hay métricas de MMLU, HumanEval, GSM8K ni de la tarea WebShop, por lo que no puede afirmarse que supere al modelo base.
- Sin información sobre sesgos: no se documentan sesgos conocidos, pero al derivar de Llama-3.2 hereda los del modelo base.
- Riesgo de alucinación: no evaluado para este checkpoint; el ajuste fino específico puede aumentar la alucinación fuera del dominio de entrenamiento.
- Idiomas no documentados: no se confirma qué idiomas mantiene tras el ajuste.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial, atribución "Built with Llama" y restricciones adicionales; debe revisarse antes de cualquier despliegue en producción.
- Sin pipeline de inferencia declarado: no se especifica la tarea (text-generation, etc.), lo que complica el uso directo con la API de Hugging Face.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- Repositorio de 7,2 GB: requiere espacio en disco y ancho de banda considerables para descarga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.6000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
