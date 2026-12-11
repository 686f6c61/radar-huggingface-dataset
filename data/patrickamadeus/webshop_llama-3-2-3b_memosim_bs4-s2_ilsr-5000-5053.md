# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5000.5053 es un fine-tuning del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del checkpoint indica que se trata de un ajuste realizado sobre el entorno WebShop (un benchmark de compras online en el que un agente debe navegar por un catálogo y completar pedidos), con una configuración de entrenamiento identificada como "MemoSim", batch size 4, semilla 2 y un esquema de 5.053 pasos del que se publican los pesos en el paso 5.000.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer decoder-only denso de aproximadamente 3.606 millones de parámetros, con licencia Llama 3.2. No se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación asociado al repositorio github.com/patrickamadeus/imagined-experience, en la rama repro/srreal, cuyo objetivo parece ser reproducir experimentos de aprendizaje por experiencia imaginada o simulación de memoria en agentes.

La relevancia de esta ficha es limitada desde el punto de vista de producción: el checkpoint tiene cero descargas y cero likes, no incluye pipeline declarado ni idiomas especificados, y la model card es extremadamente escueta. Se publican únicamente los pesos (sin estado del optimizador), junto con un directorio `resume/` que contiene la configuración exacta de entrenamiento, hashes del dataset y el commit de git. Es, por tanto, un artefacto reproducible de investigación más que un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero el fine-tuning no lo declara) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 5.000 de 5.053 |
| Configuracion | MemoSim, bs4, semilla 2, run srrwsmemoq_s2 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y funciones de activación SwiGLU, tal como corresponde a la familia Llama 3.2. El fine-tuning no introduce cambios estructurales conocidos; se limita a ajustar los pesos del modelo base sobre un dataset específico del entorno WebShop.

Según la model card, el entrenamiento forma parte de un schedule de 5.053 pasos, del cual se publican los pesos en el paso 5.000. La configuración exacta (dataset, hashes y commit de git) se conserva en el directorio `resume/` del repositorio, pero no se detalla en la información disponible. El nombre del checkpoint sugiere el uso de una variante denominada MemoSim, batch size 4 y semilla 2, dentro de la rama repro/srreal del repositorio imagined-experience. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras fases de alineación adicionales más allá de las ya presentes en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del Llama-3.2-3B-Instruct original.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno, sujeta al ajuste específico sobre WebShop.
- Especialización potencial en tareas de agente dentro del entorno WebShop: navegación por catálogo, selección de productos y finalización de compras simuladas.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el modelo base lo soporta.
- Razonamiento multi-paso y uso como agente: presumiblemente reforzado por el entrenamiento en WebShop, pero no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: el checkpoint permite reproducir el resultado del paso 5.000 del run srrwsmemoq_s2, comparándolo con la configuración guardada en `resume/` para validar resultados de investigación.
- Investigación en aprendizaje por experiencia imaginada: el nombre MemoSim y el repositorio imagined-experience sugieren su uso como punto de partida para estudiar cómo un agente simula experiencias pasadas para mejorar la toma de decisiones.
- Evaluación de fine-tuning sobre Llama-3.2-3B: sirve como caso de estudio de cómo un ajuste breve (5.000 pasos, batch size 4) afecta al comportamiento de un modelo de 3B en tareas de agente.
- Baseline en comparativas de agentes de compras: puede emplearse como referencia frente a otros fine-tunings sobre WebShop u otros entornos de navegación web.
- Análisis de estabilidad del entrenamiento: al publicarse el paso 5.000 de 5.053, permite estudiar la evolución de los pesos casi al final del schedule.
- Docencia y divulgación: útil para ilustrar el flujo completo de un fine-tuning reproducible con hashes de dataset y commit de git documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el repositorio no incluye versiones cuantizadas).
- GPU recomendadas: A100, H100 o L40S para inferencia en fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) usando fp16 o cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no incluida en el repo), así como transformers con PyTorch.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5000.5053 | 3.606 M | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 M (aproximado según model card oficial) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 M | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3.800 M | 128.000 tokens | MIT | Hugging Face, muy usado |

La comparativa se limita a parámetros y licencia, ya que no hay benchmarks publicados para el checkpoint de patrickamadeus. Frente a los modelos de referencia, su principal diferencia es la especialización en WebShop y su carácter de artefacto de investigación, no de modelo de propósito general.

## Limitaciones y advertencias

- Model card extremadamente escueta: no se documentan datos de entrenamiento, composición del dataset ni metodología de evaluación.
- Riesgo de sobreajuste al entorno WebShop: el fine-tuning puede degradar capacidades generales del modelo base fuera de ese dominio.
- Ausencia de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de agente.
- Idiomas no especificados: se desconoce si el ajuste conserva el multilingüismo del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- No incluye estado del optimizador: solo permite inferencia o reanudación parcial, no reproducir el entrenamiento exacto desde el paso 5.000 sin la configuración adicional.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento complejo o contexto largo.
- Fecha de creación futura (2026-12-10) en los metadatos: posible inconsistencia que conviene verificar antes de confiar en el artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4-s2_ILSR.5000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Entorno WebShop: no disponible en la información proporcionada
