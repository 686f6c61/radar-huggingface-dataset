# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio indica que se trata de un checkpoint intermedio (paso 5.000 de un total de 5.273) de un entrenamiento orientado a la tarea WebShop, un entorno de compra online simulado utilizado habitualmente en investigación sobre agentes y aprendizaje por refuerzo. La nomenclatura del nombre (SRmemoR3S4, bs4, ILSR) sugiere un experimento con memoria, tamaño de batch 4 y alguna variante de aprendizaje por refuerzo o imitación.

El modelo conserva la arquitectura del Llama 3.2 3B Instruct original: un transformer decoder-only de 3.212.749.824 parámetros, con licencia Llama 3.2. No se trata de un modelo generalista nuevo, sino de un artefacto de investigación que documenta un punto concreto de un proceso de entrenamiento reproducible (el repositorio incluye la carpeta `resume/` con la configuración exacta, hashes de dataset y commit de git).

Su relevancia es limitada fuera del contexto del experimento: no tiene descargas ni likes, no se declara pipeline ni idiomas, y la model card es mínima. Resulta útil para quien quiera reproducir o inspeccionar el entrenamiento de agentes en WebShop sobre una base Llama 3.2 3B, pero no está pensado como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atención por grupos (GQA) y tokenizador BPE, del que hereda toda la arquitectura. El ajuste fino se realizó sobre la tarea WebShop, un entorno de navegación y compra en una tienda online simulada, con un tamaño de batch de 4 (según el sufijo `bs4`) y una variante identificada como `SRmemoR3S4` dentro de la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience.

El checkpoint corresponde al paso 5.000 de un schedule de 5.273 pasos, por lo que no es el modelo final del entrenamiento. El repositorio incluye únicamente los pesos (el estado del optimizador permanece en la máquina de entrenamiento) y una carpeta `resume/` con la configuración de entrenamiento, hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento heredados de Llama 3.2 3B Instruct.
- Ajuste específico para la tarea WebShop: navegación por catálogo, selección de productos y ejecución de acciones de compra en un entorno simulado.
- Posible soporte de tool calling y razonamiento multi-paso, heredado del modelo base, aunque no se documenta en la model card.
- Capacidades multilingües del base no declaradas explícitamente para este ajuste.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) específicas para este checkpoint.

## Casos de uso

- Investigación en agentes de compra online: el modelo puede evaluarse en el entorno WebShop para medir la tasa de éxito en tareas de búsqueda y selección de productos, aprovechando su ajuste específico sobre esa tarea.
- Reproducción de experimentos: sirve como punto de control para replicar el entrenamiento descrito en el repositorio `imagined-experience`, comparando el paso 5.000 con el checkpoint final.
- Estudio de aprendizaje por refuerzo o imitación en entornos simulados: permite analizar cómo evoluciona el comportamiento del agente a lo largo del entrenamiento.
- Baseline para comparativas de agentes: útil como referencia frente a otros ajustes de Llama 3.2 3B sobre WebShop u otros entornos similares.
- Análisis de estabilidad del entrenamiento: al ser un checkpoint intermedio, permite inspeccionar la calidad de las políticas generadas antes de la convergencia.
- Docencia y formación: ejemplo práctico de fine-tuning de un modelo pequeño sobre una tarea de agente, con configuración y hashes disponibles para su estudio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y KV cache.
- En cuantización de 8 bits: alrededor de 3,5 GB; en 4 bits: alrededor de 2 GB (estimaciones según el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16 o 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 4 u 8 bits; en FP16 se recomienda 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se respete la licencia Llama 3.2.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k (según model card oficial) | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3,09 B | 32k | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128k | MIT | Hugging Face |

La comparativa se limita a parámetros y licencia, ya que no hay datos de rendimiento publicados para este checkpoint. Frente al base Llama 3.2 3B Instruct, este modelo está especializado en WebShop y no está pensado como sustituto generalista.

## Limitaciones y advertencias

- Modelo de investigación con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación externa.
- Es un checkpoint intermedio (paso 5.000 de 5.273), no el modelo final del entrenamiento; su rendimiento puede ser inferior al del checkpoint convergido.
- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas.
- No se declaran idiomas soportados ni longitud de contexto para este ajuste; se heredan del base sin verificación.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de Meta, incluida la política de uso aceptable y los requisitos de atribución ("Built with Llama").
- Especialización en WebShop: fuera de ese entorno, el comportamiento puede degradarse respecto al modelo base.
- No se proporcionan datos de benchmarks, por lo que no es posible comparar su calidad de forma objetiva.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5000.5273
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
