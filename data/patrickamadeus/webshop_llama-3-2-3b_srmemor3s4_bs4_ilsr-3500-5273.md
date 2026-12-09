# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el contexto experimental: se trata de un checkpoint intermedio (paso 3.500 de un total de 5.273) de un entrenamiento orientado a la tarea WebShop, un entorno de benchmark para agentes que deben navegar por una tienda web simulada y completar compras. El sufijo SRmemoR3S4 y la referencia al repositorio imagined-experience sugieren un experimento de investigación sobre memoria o experiencia imaginada en agentes, no un modelo de propósito general listo para producción.

Arquitectura y tamano heredan directamente del modelo base: un transformer decoder-only de 3.212.749.824 parametros (unos 3,2 mil millones), con la ventana de contexto de 128.000 tokens que caracteriza a la familia Llama 3.2. El checkpoint se distribuye exclusivamente en formato safetensors, sin cuantizaciones publicadas, y conserva la licencia Llama 3.2 del modelo original.

La relevancia de esta ficha es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, sin model card descriptiva más allá de los metadatos de entrenamiento. No debe confundirse con un modelo instructivo general: es un checkpoint de un experimento concreto sobre WebShop, y su uso previsto es la reproducción o el análisis de dicho experimento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens segun el modelo base (no confirmado en la model card del fine-tune) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint Llama-3.2-3B-Instruct, que emplea una arquitectura transformer decoder-only con atención causal, normalización RMSNorm por capa y activación SwiGLU, además de embeddings rotatorios (RoPE) para la codificación posicional. El modelo base fue entrenado por Meta con un pipeline que incluye preentrenamiento sobre billones de tokens, ajuste supervisado y optimización por preferencias humanas (RLHF); el fine-tune aquí descrito parte de ese checkpoint ya alineado.

Los detalles del ajuste fino se limitan a lo que declara la model card: se trata del paso 3.500 de un schedule de 5.273 pasos, con batch size 4 (sufijo bs4), ejecutado en la rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience bajo el identificador de run NR_RUN=srrwsmemor3s4 y el brazo experimental SRmemoR3S4. El repositorio incluye un directorio resume/ con la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se publica el estado del optimizador. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas adicionales como DPO o decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento en el dominio del modelo base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente sobre el entorno WebShop: navegación por una tienda simulada, búsqueda de productos y acciones de compra.
- Capacidad de seguir instrucciones multi-paso, heredada del ajuste instructivo original.
- Soporte de tool calling y function calling heredado del modelo base (no verificado tras el fine-tune).
- Capacidades multilingües del modelo base (no declaradas explícitamente en este repositorio).
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Reproducción de experimentos de agentes en WebShop: el checkpoint permite reanudar o comparar el comportamiento del agente en el paso 3.500 frente a otros brazos del mismo estudio, usando el directorio resume/ para reconstruir la configuración.
- Investigación sobre memoria y experiencia en agentes: el identificador SRmemoR3S4 sugiere un mecanismo de memoria; el modelo sirve como artefacto para analizar cómo afecta ese diseño al rendimiento en tareas de compra simulada.
- Evaluación de checkpoints intermedios: útil para estudiar la curva de aprendizaje dentro de un schedule de 5.273 pasos comparando este punto con el checkpoint final.
- Análisis de estabilidad del ajuste fino: al partir de un modelo instructivo de 3,2 mil millones de parámetros, permite medir la degradación o mejora de capacidades generales tras el entrenamiento específico.
- Base para experimentos propios de agentes web: un desarrollador puede partir de este checkpoint para ajustar su propio agente de navegación, siempre que respete la licencia Llama 3.2.
- Docencia y divulgación: ejemplo práctico de cómo se publica un checkpoint intermedio con metadatos de reproducibilidad (hashes de dataset, commit de git), útil como plantilla de buenas prácticas.
- Inferencia local en hardware modesto: con 3,2 mil millones de parámetros, el modelo cabe en GPUs de consumo una vez cuantizado, lo que facilita pruebas exploratorias del comportamiento del agente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precisión completa (fp32) unos 12,8 GB; en bf16/fp16 unos 6,4 GB; en cuantización de 8 bits unos 3,2 GB; en 4 bits unos 1,6 GB (estimaciones teóricas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento o inferencia en precisión completa; RTX 4090 o RTX 3090 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en GPUs con 8 GB o más de VRAM usando cuantización de 8 o 4 bits; en bf16 requiere al menos 8-10 GB efectivos.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama, aunque el repositorio solo publica safetensors y no incluye GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,2 B | 128k (heredado) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128k | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face |

El modelo se diferencia de sus alternativas en que no es un modelo de propósito general, sino un checkpoint de investigación especializado en WebShop; en parámetros y contexto es equivalente al Llama 3.2 3B Instruct del que deriva, pero su rendimiento en tareas generales no está documentado y probablemente difiera del original tras el ajuste.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.273): no representa el resultado final del entrenamiento y puede tener un rendimiento inferior al del checkpoint completo.
- No hay model card descriptiva ni evaluación publicada: se desconoce su rendimiento real en WebShop y en tareas generales.
- Riesgo de olvido catastrófico: el ajuste específico sobre WebShop puede degradar capacidades generales del modelo base.
- Riesgo de alucinación: inherente a los modelos de 3,2 mil millones de parámetros, especialmente en tareas fuera del dominio de entrenamiento.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de Meta antes de cualquier despliegue en producción.
- Idiomas soportados no declarados: no se garantiza un comportamiento multilingüe adecuado tras el fine-tune.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- El repositorio no incluye cuantizaciones GGUF ni scripts de inferencia, lo que añade trabajo de integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.3500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
