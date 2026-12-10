# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4500.5052

## Resumen

webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4500.5052 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un entrenamiento sobre el entorno WebShop (un benchmark de compra web interactiva) con un brazo experimental denominado "SRreal" y una semilla o run concreta (srrwsq38_s1). El checkpoint corresponde al paso 4.500 de un calendario de 5.052 pasos, es decir, un modelo intermedio y no el final del entrenamiento.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer denso, licencia Llama 3.2) y sus 3.606.752.256 parámetros. No se trata de un modelo nuevo ni de un modelo generalista: es un artefacto de investigación que documenta una fase concreta de un experimento de ajuste fino orientado a agentes que operan en entornos web simulados. La model card es deliberadamente escueta y remite al repositorio de GitHub del autor para reproducir el entrenamiento.

Su relevancia es, por tanto, acotada y de carácter metodológico: sirve para reproducir resultados de un estudio sobre aprendizaje por refuerzo o ajuste supervisado en tareas de agente (WebShop), no como modelo de propósito general. El repositorio incluye únicamente pesos (safetensors) y una carpeta `resume/` con la configuración exacta, hashes del dataset y commit de git, lo que facilita la trazabilidad del experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), derivado de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.2 3B Instruct, no confirmada por el autor) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Paso de entrenamiento | 4.500 de 5.052 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Entorno de entrenamiento | WebShop (benchmark de agente web) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer denso con atención por grupos (GQA) y tokenizador BPE de Llama 3, sin mezcla de expertos. El autor no documenta modificaciones estructurales; el checkpoint es un ajuste fino de los pesos del modelo base. El número exacto de capas, dimensiones ocultas y cabezas de atención no se detalla en la información disponible, aunque corresponde a la configuración estándar de Llama 3.2 3B.

El entrenamiento se realizó sobre el entorno WebShop, un benchmark de compra interactiva en el que un agente debe navegar por un sitio web simulado, buscar productos y completar compras a partir de instrucciones en lenguaje natural. El nombre del run (`srrwsq38_s1`, brazo `SRreal`, rama `repro/srreal`) sugiere un experimento de reproducción de un método de ajuste fino (posiblemente aprendizaje por refuerzo o ajuste supervisado con recompensas) sobre instrucciones de agente. El checkpoint corresponde al paso 4.500 de 5.052, con batch size 4 según la codificación `bs4`. No se especifican el número total de tokens, la composición del dataset ni si hubo RLHF o DPO; la model card remite al repositorio de GitHub para esos detalles, que no están incluidos en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en entornos web simulados (WebShop): navegación, búsqueda de productos y selección de acciones.
- Seguimiento de instrucciones multi-turno en el contexto del benchmark de compra.
- Soporte de tool calling y function calling: no documentado por el autor; se desconoce si el ajuste fino lo preserva.
- Capacidades multilingües: no documentadas; se asume herencia del modelo base, pero no está confirmado.
- Modo de razonamiento explícito (thinking): no disponible.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Reproducción de experimentos de agentes web: el checkpoint permite replicar el paso 4.500 del entrenamiento y comparar curvas de aprendizaje en WebShop frente a otros brazos del estudio.
- Investigación en ajuste fino con refuerzo: sirve como punto de partida para analizar el efecto del entrenamiento en tareas de decisión secuencial con recompensas escasas.
- Evaluación de agentes en entornos simulados: útil para medir la capacidad de un modelo de 3B para seguir instrucciones de compra y navegación en un sitio web sintético.
- Baseline para comparativas de métodos de entrenamiento: al ser un checkpoint intermedio con configuración documentada en `resume/`, facilita comparaciones controladas entre variantes del mismo run.
- Estudio de degradación o especialización: permite analizar cómo un ajuste fino específico de dominio afecta a las capacidades generales del modelo base (por ejemplo, en generación de texto libre).
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con trazabilidad de configuración, hashes y commit para fines educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican cuantizaciones oficiales, pero el modelo base es convertible).
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en fp16 con lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para fp16 con lotes moderados.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores en fp16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), transformers con PyTorch.
- Latencia y throughput: no disponibles; dependen del hardware y del backend. Para un modelo de 3B en una RTX 4090 se puede esperar un throughput del orden de decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6B | no disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (según model card oficial) | llama3.2 | Hugging Face, ampliamente disponible | Modelo base generalista, sin ajuste de agente |
| Qwen2.5-3B-Instruct | 3,1B | 32K | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8B | 128K | MIT | Hugging Face | Alternativa generalista con licencia permisiva |

La comparación con el modelo base es la más relevante: este checkpoint añade especialización en WebShop a costa de posibles regresiones en capacidades generales, y no documenta mejoras medibles frente al base. Frente a Qwen2.5-3B o Phi-3.5-mini, la diferencia principal es la licencia (Llama 3.2 impone restricciones de uso comercial) y el propósito (investigación de agentes frente a uso generalista).

## Limitaciones y advertencias

- Checkpoint intermedio (paso 4.500 de 5.052): no es el modelo final del entrenamiento y puede presentar un rendimiento inferior al del último paso.
- Model card mínima: no se documentan datos de entrenamiento, composición del dataset, hiperparámetros ni evaluación, lo que dificulta evaluar su calidad.
- Especialización estrecha: el ajuste fino sobre WebShop puede degradar capacidades generales del modelo base (olvido catastrófico), especialmente en generación de texto libre y matemáticas.
- Riesgo de alucinación: al ser un modelo de 3B ajustado para acciones de agente, puede generar acciones o textos plausibles pero incorrectos fuera del entorno de entrenamiento.
- Licencia Llama 3.2: impone restricciones de uso comercial (límite de 700 millones de usuarios mensuales, obligación de atribución "Built with Llama" y cumplimiento de la política de uso aceptable). Revisar antes de cualquier despliegue en producción.
- Idiomas: no confirmados; el ajuste fino puede haber reducido el soporte multilingüe del modelo base.
- Sin cuantizaciones oficiales ni benchmarks publicados: el despliegue en producción requeriría conversión y evaluación propias.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.4500.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de GitHub del autor (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Benchmark WebShop (referencia del entorno): no disponible en la información proporcionada.
- Paper de Llama 3.2: no disponible en la información proporcionada.
