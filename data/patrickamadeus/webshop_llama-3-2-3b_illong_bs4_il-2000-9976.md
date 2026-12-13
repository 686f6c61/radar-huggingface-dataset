# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un punto intermedio de entrenamiento: los pesos corresponden al paso 2.000 de un calendario total de 9.976 pasos, dentro de una ejecución identificada como NR_RUN=srrwsillong, brazo IL, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience. El nombre del modelo sugiere un ajuste orientado a tareas de tipo WebShop (entornos de compra simulada para agentes), aunque la model card no lo confirma explícitamente.

El modelo hereda la arquitectura de Llama 3.2 3B Instruct: un transformer denso de aproximadamente 3.600 millones de parámetros con una ventana de contexto de 128.000 tokens en su versión original. El ajuste parece orientado a experimentación en investigación (aprendizaje por imitación, según la abreviatura IL) más que a un despliegue de producción, dado que se publica un checkpoint intermedio sin evaluación asociada.

Su relevancia es limitada fuera del contexto del proyecto de investigación: no hay métricas publicadas, no hay descripción de datos de entrenamiento más allá de los hashes en resume/, y el número de descargas es cero. Resulta útil únicamente como artefacto reproducible para quienes sigan el repositorio imagined-experience o quieran comparar checkpoints intermedios de un mismo entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 (según metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin confirmar) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 2.000 de 9.976 |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta sobre trillones de tokens y posteriormente alineado con técnicas de instrucción y preferencias. El checkpoint aquí publicado no modifica esa arquitectura; solo aporta pesos ajustados.

El ajuste fino se realizó dentro del proyecto imagined-experience, en la rama repro/srreal, brazo IL (probablemente imitation learning), con un calendario de 9.976 pasos y batch size 4 (según el sufijo bs4 del nombre). La model card indica que los pesos corresponden al paso 2.000, que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones técnicas propias.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno (según el modelo base).
- Posible especialización en tareas de agente en entornos tipo WebShop (compra simulada), inferida del nombre del modelo, no confirmada en la model card.
- Soporte de tool calling y function calling: no disponible de forma explícita; el modelo base Llama 3.2 3B Instruct lo soporta, pero el ajuste fino podría haberlo alterado.
- Capacidades multilingües: no disponibles; se heredan del modelo base pero no se documentan.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint en el paso 2.000 para comparar curvas de aprendizaje con otros pasos del mismo entrenamiento (por ejemplo, el paso final de 9.976) y analizar la evolución del comportamiento del agente.
- Evaluación de aprendizaje por imitación en entornos WebShop: usar el modelo como política de agente en un simulador de compras para medir tasas de éxito y compararlas con el modelo base sin ajustar.
- Análisis de checkpoints intermedios: estudiar cómo cambia la distribución de respuestas entre el paso 2.000 y el modelo final, útil para trabajos sobre dinámica de entrenamiento.
- Generación de trayectorias sintéticas para aumentar datos: si el ajuste ha especializado al modelo en el dominio WebShop, puede emplearse para generar acciones de agente que sirvan como datos adicionales de entrenamiento.
- Pruebas de regresión de pipelines de ajuste fino: verificar que la infraestructura de entrenamiento (configuración, hashes, commits) reproduce resultados cargando este checkpoint y comparándolo con el estado guardado.
- Docencia y demostraciones: ilustrar en un curso o tutorial qué aspecto tiene un checkpoint intermedio de un ajuste fino de Llama 3.2 3B, sin necesidad de reproducir el entrenamiento completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7-8 GB solo para pesos, más overhead de activaciones y caché KV (que crece con la longitud de contexto).
- En cuantización de 8 bits: aproximadamente 4 GB de VRAM; en 4 bits, en torno a 2,5-3 GB.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y batch grande; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits (RTX 3060 Ti, RTX 4060, RTX 3070, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors al formato requerido.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976 | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base oficial, con benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (extensible) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en código y matemáticas |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Alternativa con licencia muy permisiva y contexto largo |

La comparación con el modelo base es la más directa: este checkpoint no aporta mejoras documentadas y su interés es exclusivamente experimental. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia clave es la licencia (Llama 3.2 Community License frente a Apache 2.0 o MIT) y la ausencia de evaluación publicada.

## Limitaciones y advertencias

- No hay benchmarks ni evaluaciones publicadas: se desconoce si el ajuste mejora o degrada las capacidades del modelo base.
- Es un checkpoint intermedio (paso 2.000 de 9.976): puede estar infraentrenado y mostrar un comportamiento inestable o incompleto.
- La model card no documenta el dataset de entrenamiento, los idiomas ni el propósito exacto; el nombre sugiere WebShop pero no se confirma.
- Riesgo de alucinación y sesgos heredados de Llama 3.2 3B Instruct, sin mitigaciones adicionales documentadas.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue.
- El estado del optimizador no se incluye, por lo que reanudar el entrenamiento exactamente desde este punto requiere la configuración de resume/ y la máquina original.
- Sin garantías de soporte ni mantenimiento por parte del autor; el repositorio tiene cero descargas y cero likes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.2000.9976
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
