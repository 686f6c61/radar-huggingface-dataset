# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento concreto: un entrenamiento sobre el entorno WebShop, con la variante IWM (imagined world model) y memoria simulada, batch size 4, con pesos guardados en el paso 4.500 de un calendario total de 5.248 pasos. No se trata de un modelo de propósito general, sino de un artefacto de investigación ligado a un repositorio de código concreto (github.com/patrickamadeus/imagined-experience, rama repro/srreal).

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, por lo que conserva el tamaño de 3.606.752.256 parámetros y la ventana de contexto de 128.000 tokens del modelo original. Sin embargo, el ajuste fino está orientado a tareas de agente dentro del entorno WebShop (navegación de una tienda simulada y compra de productos a partir de instrucciones en lenguaje natural), no a conversación general.

La relevancia de esta ficha es limitada y hay que enmarcarla con honestidad: el repositorio tiene cero descargas y cero likes, la model card es mínima (apenas indica el paso de entrenamiento y la configuración de reanudación), y no se publican resultados de evaluación. Es, por tanto, un checkpoint intermedio de un experimento de investigación reproducible, útil para quien quiera inspeccionar o reproducir ese pipeline, no para despliegues en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), heredada del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada; el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; al ser safetensors en bf16/fp16, admite cuantizacion posterior con herramientas estandar |
| Idiomas soportados | no disponibles en la informacion proporcionada; el modelo base es multilingue (8 idiomas oficiales de Llama 3.2) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, entrenado originalmente por Meta con un pipeline que incluye preentrenamiento, ajuste supervisado y optimización por preferencias. El fine-tune no modifica la arquitectura, solo los pesos.

El entrenamiento de este checkpoint se realizó sobre el entorno WebShop con la variante IWM (imagined world model) y memoria simulada, con batch size 4, y se detuvo en el paso 4.500 de un total de 5.248. El repositorio incluye una carpeta `resume/` con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que lo convierte en un artefacto reproducible. No se especifican en la información disponible el número de tokens vistos, la composición exacta del dataset, ni si hubo RLHF o DPO adicionales sobre este checkpoint.

## Capacidades

- Generación de texto en el dominio del entorno WebShop (interpretar instrucciones de compra y decidir acciones sobre un catálogo simulado).
- Razonamiento de agente de un solo paso o multi-paso dentro de la tienda simulada, con memoria simulada (memosim) según la variante del nombre.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generación de texto, razonamiento básico, código y matemáticas elementales, aunque el fine-tune puede haber degradado parte de estas habilidades fuera del dominio de entrenamiento.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; el modelo base lo soporta, pero no hay evidencia de que se haya preservado tras el ajuste.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint y la carpeta `resume/` para reanudar el entrenamiento exactamente en el paso 4.500 con la misma configuración, hashes y commit.
- Evaluación de agentes en WebShop: usar el modelo como política de decisión en el entorno simulado para medir tasas de éxito en tareas de compra guiada por instrucciones.
- Estudio de world models imaginados (IWM): analizar cómo la variante IWM afecta a la planificación del agente comparándola con otras ramas del mismo repositorio.
- Ablación de memoria simulada: comparar este checkpoint (memosim) con variantes sin memoria del mismo proyecto para aislar el efecto de la memoria en el rendimiento del agente.
- Docencia e investigación académica: servir como ejemplo práctico de fine-tune de un modelo de 3B sobre un entorno de agente, con trazabilidad completa de configuración y datos.
- Base para nuevos fine-tunes en dominios de comercio electrónico: partir de estos pesos y ajustar de nuevo sobre datos propios, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser safetensors, requiere conversión previa a GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | 128.000 (heredado) | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | benchmarks publicados por Meta | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 (128K en variantes) | benchmarks publicados por Alibaba | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | benchmarks publicados por Microsoft | MIT | Hugging Face |

La comparación relevante es contra el propio modelo base: este checkpoint es un fine-tune de dominio específico sin evaluación publicada, por lo que no hay evidencia de que supere al Llama 3.2 3B Instruct original fuera del entorno WebShop, y es probable que rinda peor en tareas generales.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los sesgos del modelo base Llama 3.2 3B Instruct.
- Riesgo de alucinación: alto fuera del dominio WebShop, ya que el fine-tune estrecha la distribución de entrenamiento hacia ese entorno.
- Limitaciones de contexto o idioma: la model card no documenta idiomas soportados ni el contexto efectivo tras el ajuste; el contexto de 128.000 tokens es una herencia del modelo base y no está verificado en este checkpoint.
- Restricciones de licencia: licencia Llama 3.2 Community License, que impone condiciones de uso comercial, atribución "Built with Llama" y restricciones para empresas con más de 700 millones de usuarios mensuales.
- Caveat para producción: es un checkpoint intermedio (paso 4.500 de 5.248), sin evaluación publicada, con cero descargas y sin model card detallada; no se recomienda su uso en producción sin una evaluación propia y exhaustiva.
- El estado del optimizador no está incluido en el repositorio; solo los pesos y la configuración de reanudación.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.4500.5248)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [Repositorio del proyecto: github.com/patrickamadeus/imagined-experience](https://github.com/patrickamadeus/imagined-experience) (rama repro/srreal, según la model card)
