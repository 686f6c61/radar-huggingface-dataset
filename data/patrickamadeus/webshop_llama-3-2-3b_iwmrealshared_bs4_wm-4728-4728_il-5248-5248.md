# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5248.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5248.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: un entrenamiento sobre el entorno WebShop (compra simulada en tienda online) con un brazo o variante denominada IWM, batch size 4, y un checkpoint correspondiente al paso 5.248 de un calendario total de 5.248 pasos, es decir, el estado final del entrenamiento. El modelo conserva la arquitectura y el tamaño del Llama 3.2 3B Instruct original (3.606.752.256 parámetros según los pesos en safetensors).

El interés de esta ficha es acotado: no se trata de un modelo de propósito general nuevo, sino de un artefacto de investigación que documenta un experimento de aprendizaje por experiencia imaginada (imagined experience) aplicado a un agente que opera en un entorno de compra. La model card es mínima y remite al repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, para reproducir el entrenamiento. El autor indica explícitamente que solo se publican los pesos, no el estado del optimizador, y que la carpeta resume/ contiene la configuración exacta, los hashes del dataset y el commit de git.

Dado que el modelo base es Llama 3.2 3B Instruct, hereda su ventana de contexto de 128.000 tokens, su licencia Llama 3.2 y sus capacidades de instrucción, tool calling y multilingüismo, aunque el ajuste fino sobre WebShop puede haber alterado el comportamiento en tareas generales. El número de descargas y likes es cero en el momento de la consulta, lo que confirma su carácter de artefacto de investigación más que de modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), según el modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base; no verificada tras el fine-tune) |
| Tipos de cuantizacion | no disponible en el repositorio; el modelo base admite cuantizaciones estándar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponibles en la model card; el modelo base soporta oficialmente inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 5.248 de 5.248 (checkpoint final) |
| Entorno de entrenamiento | WebShop, brazo IWM, batch size 4 |
| Repositorio de entrenamiento | github.com/patrickamadeus/imagined-experience, rama repro/srreal |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU, con 3.606.752.256 parámetros. No se ha modificado la arquitectura; el autor solo publica pesos ajustados sobre esa base. El modelo base fue entrenado por Meta con un corpus multilingüe de aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF con DPO, según la documentación pública de Llama 3.2.

El ajuste fino se realizó sobre el entorno WebShop, un benchmark de compra online en el que un agente debe navegar por un catálogo, buscar productos y completar una compra a partir de una instrucción en lenguaje natural. El nombre del repositorio indica el uso de "imagined experience" (experiencia imaginada) como método de entrenamiento, en la línea de trabajos que generan trayectorias sintéticas o rollouts internos para mejorar la política del agente sin interacción real. El entrenamiento se ejecutó con batch size 4 durante 5.248 pasos, y el checkpoint publicado corresponde al paso final. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO adicionales sobre el fine-tune.

La model card no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La única información reproducible es la configuración guardada en resume/ dentro del repositorio de entrenamiento, que incluye hashes del dataset y el commit de git, lo que permite replicar el experimento pero no inferir detalles adicionales desde la ficha de Hugging Face.

## Capacidades

- Generación de texto y seguimiento de instrucciones: heredadas del Llama 3.2 3B Instruct, aunque el fine-tune sobre WebShop puede haber especializado el modelo hacia tareas de agente y degradado ligeramente el rendimiento en tareas generales.
- Razonamiento multi-paso en entornos de agente: el entrenamiento sobre WebShop está orientado a decisiones secuenciales (buscar, filtrar, seleccionar, comprar).
- Tool calling / function calling: el modelo base lo soporta; no se verifica que el fine-tune lo conserve.
- Capacidades multilingües: heredadas del modelo base (ocho idiomas oficiales), no verificadas tras el ajuste.
- Código y matemáticas: capacidades del modelo base, no evaluadas en este checkpoint.
- Modo thinking: no disponible; el modelo base no incluye etiquetas think.
- Visión y audio: no soportados.

## Casos de uso

- Investigación en aprendizaje por refuerzo para agentes: el modelo sirve como política entrenada en WebShop para comparar variantes (brazo IWM frente a otros brazos) y reproducir el experimento del repositorio imagined-experience.
- Evaluación de agentes de compra simulada: permite medir la tasa de éxito en tareas de WebShop con un checkpoint final de 5.248 pasos y compararlo con el modelo base sin ajustar.
- Generación de trayectorias sintéticas: al estar entrenado con experiencia imaginada, puede usarse para producir rollouts que alimenten otros entrenamientos o análisis de comportamiento.
- Estudio de olvido catastrófico: al ser un fine-tune especializado sobre una base general, es útil para medir cuánto se degradan las capacidades de instrucción general tras el ajuste.
- Reproducibilidad de experimentos: la carpeta resume/ con configuración, hashes y commit permite replicar el entrenamiento y verificar resultados.
- Baseline en benchmarks de agentes: sirve como referencia para comparar nuevos métodos de entrenamiento de agentes sobre el mismo entorno y modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WebShop (tasa de éxito, recompensa media), ni evaluaciones de MMLU, HumanEval o GSM8K para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 10-12 GB.
- VRAM en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para fp16 con contexto moderado.
- GPU de consumo: cabe en RTX 4060 Ti 16 GB, RTX 4070 Ti Super 16 GB y superiores en cuantización de 8 o 4 bits; en fp16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con accelerate; el formato safetensors es compatible con todas ellas.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWM (este) | 3,6 B | 128.000 (heredado) | llama3.2 | Hugging Face, 0 descargas | Fine-tune de investigación sobre WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado | Modelo base generalista |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 | MIT | Hugging Face | Alternativa generalista de tamaño similar |

La comparación con modelos generalistas es solo orientativa: este checkpoint está especializado en un entorno de agente concreto y no se han publicado métricas que permitan comparar su rendimiento en tareas generales frente a esas alternativas.

## Limitaciones y advertencias

- Model card mínima: no se documentan datos de entrenamiento, composición del dataset ni métricas, lo que dificulta evaluar sesgos y calidad.
- Especialización estrecha: el fine-tune sobre WebShop puede degradar las capacidades generales del modelo base (olvido catastrófico), especialmente en instrucción general, código y matemáticas.
- Riesgo de alucinación: inherente a los modelos de 3 B de parámetros; el ajuste sobre un entorno de agente no lo elimina y puede agravarlo en dominios fuera de WebShop.
- Idiomas: no verificados tras el ajuste; el modelo base soporta ocho idiomas, pero el fine-tune se realizó presumiblemente en inglés.
- Licencia Llama 3.2: permite uso comercial con restricciones (política de uso aceptable, obligación de atribución "Built with Llama", límite de 700 millones de usuarios mensuales para licenciatarios que no sean Meta).
- Estado del optimizador no publicado: solo se comparten los pesos, lo que impide reanudar el entrenamiento desde el checkpoint exacto.
- Sin descargas ni validación comunitaria: no hay evidencia de uso en producción ni informes independientes de calidad.
- Contexto largo no verificado: aunque el modelo base soporta 128.000 tokens, el fine-tune puede no haber preservado esa capacidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.5248.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Documentación de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Entorno WebShop: https://github.com/princeton-nlp/WebShop
