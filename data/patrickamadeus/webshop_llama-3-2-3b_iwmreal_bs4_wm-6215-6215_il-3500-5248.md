# patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3500.5248

## Resumen

webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3500.5248 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 3.500 de un schedule de 5.248 pasos, dentro de la rama de trabajo "repro/srreal" del repositorio github.com/patrickamadeus/imagined-experience. El nombre del repositorio sugiere un entrenamiento orientado a tareas de agente en el entorno WebShop (comercio electronico simulado), con las siglas IWM, WM e IL apuntando a variantes de modelado de mundo (world model) e imitation learning.

El modelo no es un lanzamiento de producto, sino un artefacto de investigacion: no incluye pipeline declarado, no tiene descargas ni likes, y la model card se limita a indicar el origen de los pesos y que el estado del optimizador permanece en la maquina de entrenamiento. El directorio `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

Por su tamano (3.606.752.256 parametros reales en safetensors) y su base Llama 3.2 3B Instruct, es un modelo que cabe en GPU de consumo y resulta util para experimentar con agentes conversacionales de compra, aunque su naturaleza de checkpoint intermedio y la ausencia de evaluacion publicada lo hacen inadecuado para produccion sin validacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct: 128.000 tokens, no confirmado en este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atencion por grupos (GQA) y tokenizer BPE multilingue. Sobre esa base, este checkpoint ha sido ajustado durante 3.500 pasos de un schedule de 5.248, con tamano de batch 4 (bs4 en el nombre) y las variantes IWM y WM en la etiqueta, que apuntan a un entrenamiento con modelado de mundo y posiblemente imitation learning (IL.3500.5248).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card unicamente remite al repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, run NR_RUN=srrwsiwm) para consultar la configuracion exacta, los hashes del dataset y el commit de git. Al ser un checkpoint intermedio, los pesos no representan el estado final del entrenamiento y el estado del optimizador no se distribuye.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Presunta especializacion en tareas de agente dentro del entorno WebShop (navegacion de catalogo, seleccion de productos, emision de acciones), segun el nombre del repositorio.
- Soporte de instrucciones en formato chat (base Instruct), aunque no se documenta el formato exacto de prompt utilizado en el ajuste.
- Capacidades multilingues: no disponibles de forma especifica para este checkpoint.
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes de compra simulada: el modelo puede emplearse como politica de agente en entornos WebShop para reproducir experimentos de modelado de mundo e imitation learning, dado que el checkpoint y la configuracion de entrenamiento son publicos.
- Reproduccion de experimentos academicos: al incluir `resume/` con hashes de dataset y commit, sirve para replicar el entrenamiento y comparar curvas de aprendizaje en el paso 3.500.
- Baseline para ajuste fino posterior: su tamano de 3,6B permite reanudar el entrenamiento en una unica GPU de 24 GB con precision mixta y batch reducido.
- Prototipado de asistentes de compra en local: util para iterar sobre prompts de seleccion de producto en un entorno controlado antes de pasar a modelos mayores.
- Evaluacion de tecnicas de world modeling: permite contrastar la variante IWM frente a otras ramas del mismo repositorio.
- Docencia y experimentacion con Llama 3.2: sirve como ejemplo de fine-tune intermedio y de gestion de checkpoints en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB de pesos; en 4 bits, alrededor de 2 GB (requiere convertir los safetensors a GGUF o AWQ, no publicado).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4070 12 GB o superiores con cuantizacion, y en RTX 4090 sin cuantizar.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF; transformers con accelerate para pruebas rapidas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMreal (este) | 3,6B | no disponible | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | llama3.2 | Hugging Face, modelo oficial |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | Apache 2.0 | Hugging Face, modelo oficial |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | MIT | Hugging Face, modelo oficial |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.500 de 5.248): no representa el modelo final y puede mostrar comportamiento inestable o incompleto.
- No hay evaluacion publicada ni benchmarks, por lo que se desconoce su calidad real frente a la base.
- La model card no documenta sesgos, idiomas ni formato de prompt; el uso en produccion requiere validacion exhaustiva.
- Riesgo de alucinacion heredado de Llama 3.2 3B, potencialmente agravado por el ajuste a un dominio estrecho (WebShop).
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue.
- El estado del optimizador no se distribuye, lo que limita reanudar el entrenamiento exactamente donde se dejo sin reconstruirlo.
- No se publican pesos en GGUF ni cuantizaciones, de modo que el despliegue en llama.cpp u Ollama requiere conversion manual.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMreal_bs4_WM.6215.6215_IL.3500.5248
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
