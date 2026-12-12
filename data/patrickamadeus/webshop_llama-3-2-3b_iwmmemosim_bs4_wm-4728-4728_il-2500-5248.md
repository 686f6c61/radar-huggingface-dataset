# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2500.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre codifica el escenario de entrenamiento: una tarea WebShop (agente que navega una tienda web simulada), el brazo experimental "IWM" (imagined world model con memoria), batch size 4, y un checkpoint intermedio en el paso 2.500 de un calendario total de 5.248 pasos. No se trata de un modelo de propósito general, sino de un artefacto de investigación asociado a un repositorio de entrenamiento concreto.

El modelo parte de la arquitectura transformer densa de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros reales según los pesos en safetensors, y hereda la licencia Llama 3.2 de Meta. La model card es mínima: únicamente indica que los pesos corresponden al paso 2.500 de 5.248 y que el estado del optimizador permanece en la máquina de entrenamiento, mientras que el directorio `resume/` del repo contiene la configuración exacta, los hashes del dataset y el commit de git.

Es relevante ahora únicamente en el contexto de reproducibilidad de experimentos de agentes con modelado de mundo imaginado (imagined experience) sobre WebShop. No hay evidencia de evaluación publicada, ni pipeline declarado, ni descargas o interacciones, por lo que debe tratarse como un checkpoint de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128k tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni AWQ) |
| Idiomas soportados | No disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | Paso 2.500 de 5.248 |
| Run de entrenamiento | NR_RUN=srrwsabmemo, brazo IWM, rama repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, tal como se distribuye en el modelo base de Meta. Este fine-tune no modifica la topología; únicamente actualiza los pesos mediante entrenamiento supervisado sobre la tarea WebShop.

Según la model card, el entrenamiento sigue un calendario de 5.248 pasos con batch size 4 y corresponde al brazo "IWM" (probablemente "imagined world model" con memoria) del repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal. El checkpoint publicado es el paso 2.500, es decir, aproximadamente el 47,6 % del entrenamiento total. No se especifica el número de tokens vistos, la composición del dataset, ni si hubo RLHF, DPO o alguna fase de alineamiento adicional. El directorio `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esa información no se detalla en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, búsqueda de productos, selección de atributos y finalización de compra simulada.
- Memoria de experiencias previas dentro del bucle de agente, según el brazo experimental "IWM" del run de entrenamiento.
- Soporte de instrucciones multi-turno (capacidad heredada del modelo Instruct base).
- Capacidades multilingües: no documentadas para este fine-tune; las del modelo base no se confirman aquí.
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Investigación en agentes web: reproducir el experimento WebShop con el checkpoint del paso 2.500 para comparar curvas de aprendizaje frente a otros brazos del mismo run.
- Evaluación de modelado de mundo imaginado: analizar cómo la memoria de experiencias simuladas afecta a la tasa de éxito en tareas de compra dentro de WebShop.
- Baseline de ablación: usar este checkpoint como referencia intermedia frente al modelo base sin ajustar y frente al checkpoint final del paso 5.248.
- Estudio de estabilidad de entrenamiento: comparar el comportamiento del modelo en el paso 2.500 con checkpoints posteriores para detectar degradación o sobreajuste.
- Reproducibilidad de experimentos: el directorio `resume/` permite reanudar el entrenamiento exacto en otra máquina, útil para validar resultados de investigación.
- Prototipado de agentes de compra en entornos simulados: probar políticas de búsqueda y selección de productos sin coste real, siempre que se acepte la falta de evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, siempre en cuantización de 8 o 4 bits si se quiere margen para contexto largo.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un Llama 3.2 estándar, es compatible con las herramientas habituales del ecosistema.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | No disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación en el paso 2.500, sin evaluación publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con evaluación publicada por Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32k tokens | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva y benchmarks publicados |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Hugging Face | Alternativa de tamaño similar con licencia MIT y evaluación publicada |

## Limitaciones y advertencias

- Checkpoint intermedio: solo se publican los pesos del paso 2.500 de 5.248, por lo que el modelo no ha completado su calendario de entrenamiento y su rendimiento puede ser inferior al de un checkpoint final.
- Ausencia total de evaluación: no hay benchmarks, métricas de éxito en WebShop ni comparaciones publicadas; no se puede afirmar su calidad en ninguna tarea.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni proceso de alineamiento, lo que dificulta evaluar sesgos y robustez.
- Riesgo de alucinación: heredado del modelo base Llama 3.2 3B, especialmente en tareas fuera del dominio WebShop para el que fue ajustado.
- Especialización estrecha: el ajuste está orientado a la tarea WebShop; su uso como asistente general no está validado y probablemente degrade respecto al modelo base.
- Licencia Llama 3.2: impone restricciones de uso comercial (política de uso aceptable de Meta, obligación de atribución "Built with Llama" y límite de 700 millones de usuarios mensuales para licenciatarios), por lo que no es apto para uso comercial sin revisar los términos.
- Idiomas: no se confirma el soporte multilingüe de este fine-tune; el entrenamiento en WebShop sugiere un sesgo hacia el inglés.
- Sin mantenimiento: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de soporte ni actualizaciones por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.2500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
