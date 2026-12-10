# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.500.5248 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un artefacto de investigación asociado al repositorio github.com/patrickamadeus/imagined-experience, y no de un modelo listo para producción. El nombre codifica el entorno de entrenamiento (WebShop), el modelo base (Llama-3.2-3B), la configuración del brazo experimental (SRreal), el tamano de batch (bs4), el paso de la ejecución (s1) y el paso concreto de pesos guardados (500 de un total de 5.248).

El checkpoint contiene únicamente los pesos del modelo en formato safetensors (3.606.752.256 parámetros, aproximadamente 7,2 GB en el repositorio), sin el estado del optimizador. El autor indica que el estado del optimizador permanece en la máquina de entrenamiento y que la carpeta `resume/` del repositorio contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git utilizado.

La relevancia de esta ficha es limitada y de carácter técnico-documental: no hay model card sustantiva, no se publican métricas, no se especifican idiomas ni datos de entrenamiento más allá del nombre del experimento. Cualquier evaluador debe tratarlo como un snapshot de investigación reproducible a partir de los metadatos del repositorio, no como un modelo con garantías de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada presumiblemente de Llama-3.2-3B-Instruct, sin confirmación en la información proporcionada) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base es Llama-3.2-3B-Instruct, un transformer decoder-only de Meta con 3.606.752.256 parámetros. Sobre esa base, este checkpoint es el resultado de un ajuste fino supervisado (o de un proceso de entrenamiento con recompensa, según el nombre "SRreal", no aclarado en la información disponible) ejecutado sobre el entorno WebShop. El nombre del artefacto sugiere un entrenamiento con batch de tamano 4 (bs4) y una semilla o ejecución identificada como s1, en la rama `repro/srreal` del repositorio `imagined-experience`.

El checkpoint corresponde al paso 500 de un total de 5.248 pasos planificados, por lo que representa un estado intermedio del entrenamiento, no el modelo final. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO posteriores. La carpeta `resume/` del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el entrenamiento, pero esos datos no se detallan en la model card.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ajuste específico para el entorno WebShop, orientado a tareas de compra interactiva y toma de decisiones multi-paso (según el nombre del artefacto y el repositorio asociado).
- Soporte de tool calling y function calling: presumiblemente heredado del modelo base, aunque no se confirma en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking mode): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el checkpoint permite reanudar o comparar el estado del entrenamiento en el paso 500 frente a otros pasos, usando la configuración de `resume/` para validar la reproducibilidad del pipeline.
- Evaluación de agentes en entornos interactivos: dado el nombre WebShop, puede usarse para medir el comportamiento del agente en tareas de compra simulada, comparando el checkpoint intermedio con el modelo base sin ajustar.
- Análisis de dinámica de entrenamiento: al ser un snapshot intermedio, sirve para estudiar cómo evolucionan las capacidades del modelo a lo largo del entrenamiento (paso 500 frente al paso final).
- Fine-tuning adicional controlado: puede servir como punto de partida para experimentos que necesiten un modelo parcialmente ajustado a WebShop, aunque sin garantías de calidad.
- Docencia y divulgación: útil como ejemplo de artefacto de investigación con metadatos de reproducibilidad (hashes de dataset, commit de git, configuración de entrenamiento).
- Pruebas de infraestructura de despliegue: permite validar pipelines de carga de safetensors y de inferencia con un modelo de 3,6B parámetros antes de pasar a checkpoints finales o a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB para pesos, más overhead.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 GB para pesos, más overhead.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 y RTX 3090 para inferencia en fp16 con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en fp16; en cuantización de 4 bits podría caber en GPUs de 8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no publicada), Ollama (requiere conversión), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.500.5248 | 3,6B | no disponible | llama3.2 | Hugging Face (checkpoint intermedio) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (según model card oficial) | llama3.2 | Hugging Face (modelo oficial) |
| Qwen2.5-3B-Instruct | 3,1B | 32k (según model card oficial) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128k (según model card oficial) | MIT | Hugging Face |

La comparación con los modelos oficiales es solo orientativa: este checkpoint es un artefacto de investigación sin métricas publicadas, por lo que no puede compararse en rendimiento con los modelos base o alternativas comerciales.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene los pesos del paso 500 de 5.248, por lo que no representa el modelo final ni un estado convergido.
- Ausencia de model card sustantiva: no se documentan datos de entrenamiento, composición del dataset, ni proceso de alineación.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni en tareas de WebShop.
- Idiomas no especificados: se desconoce si el ajuste fino ha degradado capacidades multilingües del modelo base.
- Riesgo de alucinación: heredado del modelo base y potencialmente amplificado por el ajuste fino en un dominio específico.
- Sesgos conocidos: no documentados en la información proporcionada; se heredan los del modelo base Llama-3.2.
- Restricciones de licencia: la licencia llama3.2 de Meta impone condiciones de uso comercial y de atribución; debe revisarse antes de cualquier despliegue en producción.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/` y el estado del optimizador que permanece en la máquina de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4-s1_ILSR.500.5248
- Repositorio de código: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
