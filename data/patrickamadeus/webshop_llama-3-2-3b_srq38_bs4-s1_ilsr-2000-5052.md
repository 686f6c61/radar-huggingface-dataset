# patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2000.5052

## Resumen

El modelo `webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2000.5052` es un fine-tuning del modelo base `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento más largo (paso 2.000 de un total de 5.052), orientado aparentemente a tareas del entorno WebShop, un benchmark de agentes que navegan una tienda online simulada para completar compras. El nombre del repositorio incluye referencias a una rama de trabajo (`repro/srreal`) y a un proyecto llamado `imagined-experience`, lo que sugiere un experimento de investigación sobre aprendizaje por refuerzo o imitación en entornos interactivos.

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parámetros en formato safetensors y un tamaño de repositorio de 7,2 GB (lo que corresponde a pesos en precisión de 16 bits). No se han publicado resultados de benchmarks, datos de entrenamiento detallados ni una model card extensa más allá de la nota sobre el checkpoint y la configuración de reanudación.

Por su naturaleza de checkpoint intermedio de un experimento académico, su relevancia práctica es limitada: no hay garantías de calidad conversacional, no se documentan capacidades adicionales y la licencia Llama 3.2 impone restricciones de uso comercial. Está pensado para reproducibilidad de investigación más que para despliegue en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el base Llama 3.2 3B Instruct soporta 128.000 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantización | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | No disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por grupos (GQA), RoPE y activación SwiGLU, de 3.606 millones de parámetros. Sobre esa base se ha realizado un fine-tuning cuyo checkpoint publicado corresponde al paso 2.000 de un schedule de 5.052 pasos, con tamaño de batch 4 y semilla 1, según la información del nombre del repositorio y de la model card. El entrenamiento se enmarca en el proyecto `imagined-experience` (repositorio GitHub del autor) y se asocia al entorno WebShop, lo que apunta a un ajuste orientado a comportamiento de agente en tareas de compra simulada.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje por refuerzo. La model card indica que el estado del optimizador no se publica y que la carpeta `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad pero no aporta detalles técnicos adicionales en la ficha. No se documentan innovaciones arquitectónicas propias: se trata de un fine-tuning estándar sobre la arquitectura Llama.

## Capacidades

- Generación de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Capacidad potencial de actuación como agente en entornos interactivos (WebShop), aunque no se documentan resultados que lo confirmen.
- Soporte de tool calling y function calling: no confirmado para este fine-tuning (el base lo soporta parcialmente, pero no hay evidencia en la información disponible).
- Razonamiento multi-paso y planificación: no confirmado.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o analizar el entrenamiento en el paso 2.000, útil para estudios sobre aprendizaje por refuerzo o imitación en entornos WebShop.
- Evaluación de agentes en entornos simulados: puede emplearse para comparar el comportamiento en tareas de compra simulada frente al modelo base, aunque sin garantías de rendimiento.
- Análisis de dinámica de entrenamiento: al ser un checkpoint intermedio, sirve para estudiar cómo evoluciona el comportamiento del modelo a lo largo del schedule.
- Fine-tuning posterior controlado: como punto de partida para experimentos que necesiten un modelo parcialmente ajustado a tareas de agente.
- Docencia y divulgación: ejemplo práctico de fine-tuning de Llama 3.2 3B con configuración reproducible.
- Pruebas de infraestructura de despliegue: al tener el mismo tamaño que el base, puede usarse para validar pipelines de inferencia (vLLM, TGI) sin esperar calidad de producción.

No se recomienda su uso en atención al cliente, generación de código en producción ni aplicaciones comerciales sin una evaluación exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB de pesos, más overhead de activaciones y KV cache (en torno a 8-10 GB en total para contextos moderados).
- VRAM estimada en cuantización 8 bits: ~4 GB; en 4 bits: ~2,5 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: A100, H100 o L40S para fp16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para fp16 en contextos cortos.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) con holgura en fp16, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), Transformers con `accelerate`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRq38 (este) | 3,6 B | No disponible | llama3.2 | Hugging Face (0 descargas) | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 tokens | llama3.2 | Hugging Face (ampliamente usado) | Modelo base oficial, calidad conversacional validada |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face | Alternativa permisiva para uso comercial |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia permisiva y buen rendimiento en razonamiento |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.052): no representa el modelo final del entrenamiento y puede tener un comportamiento inestable o incompleto.
- No se han publicado evaluaciones de calidad, benchmarks ni análisis de sesgos.
- Riesgo elevado de alucinación y de degradación conversacional respecto al modelo base, al haber sido ajustado a una tarea específica (WebShop).
- Idiomas soportados no documentados; se desconoce si conserva el multilingüismo del base.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribución, restricciones de uso aceptable, límite de 700 millones de usuarios mensuales para el titular de la licencia), pero el fine-tuning hereda estas restricciones.
- No se publican cuantizaciones oficiales ni garantías de compatibilidad con herramientas de despliegue.
- Uso en producción no recomendado sin una evaluación propia y sin confirmar la procedencia y estabilidad del checkpoint.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRq38_bs4-s1_ILSR.2000.5052
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto (mencionado en la model card): https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop (referencia del benchmark): no disponible en la información proporcionada.
