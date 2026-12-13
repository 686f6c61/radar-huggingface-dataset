# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5248.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5248.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación, no de un modelo conversacional de propósito general: el nombre codifica la configuración experimental (entorno WebShop, brazo "IWM", variante "nomem", batch size 4, pasos de entrenamiento 4728 y 5248) y la model card indica que son pesos en el paso 5.248 de un schedule de 5.248 pasos, dentro de un experimento reproducible alojado en el repositorio github.com/patrickamadeus/imagined-experience.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.606.752.256 parámetros reales según los safetensors del repositorio, y se distribuye bajo licencia llama3.2. El repositorio ocupa 7,2 GB y contiene únicamente los pesos (el estado del optimizador se mantiene en la máquina de entrenamiento), junto con un directorio `resume/` con la configuración exacta, los hashes del dataset y el commit de git.

Su relevancia es acotada y de carácter académico: sirve como artefacto reproducible para estudiar dinámicas de ajuste fino sobre tareas de compra web (WebShop) y no está pensado como modelo de producción. No hay pipeline declarado, cero descargas, cero likes y no se documentan idiomas soportados ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), derivada de meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens, pero el ajuste no lo documenta) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Llama 3.2 3B Instruct: un transformer decoder-only con atención por causalidad, normalización RMSNorm y activaciones SwiGLU, sin mezcla de expertos. El checkpoint no introduce cambios estructurales; lo que varía respecto al modelo original son los pesos resultantes del ajuste fino.

El entrenamiento se realizó sobre el entorno WebShop, un benchmark de compra web interactiva, con batch size 4 y un schedule de 5.248 pasos; el checkpoint publicado corresponde al paso final 5.248 (aunque el nombre incluye también 4728, presumiblemente por la configuración de warmup o de evaluación). El brazo se etiqueta "IWM" y "nomem", y la run se identifica como NR_RUN=srrwsabnomem en la rama repro/srreal del repositorio imagined-experience. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. Tampoco se detalla ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto autoregresiva heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento multi-paso y toma de decisiones secuenciales, presumiblemente orientados a la interacción con el entorno WebShop (selección de productos, navegación, compra).
- Seguimiento de instrucciones en formato chat, al derivar de una variante Instruct.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint concreto (el modelo base lo soporta, pero el ajuste no lo documenta).
- Capacidades de agente autónomo: no verificadas en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de ajuste fino: el checkpoint permite replicar exactamente el estado del paso 5.248 del schedule descrito en `resume/`, útil para comparar curvas de aprendizaje o validar resultados de la rama repro/srreal.
- Investigación en agentes de compra web: sirve como política entrenada para el entorno WebShop, de modo que un investigador puede evaluar su tasa de éxito en tareas de búsqueda y compra de productos.
- Análisis de dinámicas de entrenamiento: al conservar la configuración exacta, hashes de dataset y commit de git, permite estudiar el efecto del brazo "IWM" frente a otras variantes del mismo proyecto.
- Baseline para comparativas académicas: útil como punto de referencia de un modelo de 3B ajustado en una tarea interactiva, frente a modelos mayores o a variantes sin ajuste.
- Docencia y formación: adecuado para ilustrar cómo se publica un artefacto de investigación reproducible (pesos, configuración, hashes) sin pretensión de producción.
- Depuración de pipelines de RL o imitación: al no incluir el estado del optimizador, sirve para validar la carga de pesos y la inferencia en pipelines que luego se reanudan en la máquina de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 7,2 GB solo de pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB de VRAM para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para evaluación por lotes; RTX 4090 o RTX 3090 para inferencia individual en precisión completa.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en fp16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en cuantización 4/8 bits cabría en GPUs de 8 GB, si se generan los pesos cuantizados manualmente.
- Opciones de despliegue: transformers con PyTorch, vLLM, TGI y llama.cpp/Ollama previa conversión a GGUF; no se proporcionan artefactos preconvertidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face |

La comparación con alternativas de la misma categoría se limita a parámetros, contexto y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente al modelo base, la diferencia principal es el ajuste específico en WebShop y la ausencia de documentación sobre capacidades generales.

## Limitaciones y advertencias

- Modelo de investigación sin evaluación publicada: no hay benchmarks, ni pipeline declarado, ni idiomas documentados; no debe usarse como sustituto del Llama 3.2 3B Instruct original en producción.
- Riesgo de alucinación y de degradación del comportamiento conversacional general tras el ajuste en una tarea interactiva concreta.
- Sesgos: no documentados; hereda los del modelo base y los del dataset WebShop, que no se describe en la información disponible.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); es necesario revisar los términos completos antes de cualquier despliegue.
- El repositorio no incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento solo con estos pesos.
- Cero descargas y cero likes: no hay evidencia de uso ni validación por parte de la comunidad.
- El nombre del modelo incluye dos cifras de pasos (4728 y 5248) que no se explican en la model card; conviene consultar `resume/` para interpretarlas correctamente.
- Fecha de creación registrada en 2026-12-12, posterior a la fecha actual; conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.5248.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
