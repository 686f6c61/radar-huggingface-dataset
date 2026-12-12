# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248

## Resumen

webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248 es un checkpoint intermedio de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una instantánea de pesos correspondiente al paso 500 de un programa de entrenamiento de 5.248 pasos, dentro de un experimento reproducible alojado en el repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, ejecución NR_RUN=srrwsabmemo, brazo IWM).

El nombre del repositorio sugiere que el ajuste se ha realizado sobre el entorno WebShop (un benchmark de compras online con interacción en lenguaje natural), probablemente con técnicas de memoria episódica o simulación de experiencias imaginadas (IWM, "imagined world model" o similar) y un tamaño de batch de 4. El sufijo WM.4728.4728_IL.500.5248 indica la ventana de memoria y la longitud de interacción utilizadas en el entrenamiento.

Su relevancia es limitada: se trata de un artefacto de investigación con 0 descargas y 0 likes, sin model card descriptiva más allá de la procedencia del checkpoint. No obstante, resulta útil para reproducir experimentos concretos de agentes sobre WebShop con Llama 3.2 3B, o para estudiar el efecto de checkpoints intermedios en tareas de decisión secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, basado en meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; el modelo base soporta 131.072 tokens, pero el ajuste puede haberla modificado) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se han publicado versiones GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 500 de 5.248 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.2 3B Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA), activación SwiGLU, RoPE y normalización RMSNorm. El modelo base fue entrenado por Meta con datos multilingües y ajustado con RLHF/DPO para instrucciones; incorpora además capacidades de tool calling y un formato de chat propio con etiquetas de rol.

El checkpoint publicado corresponde al paso 500 de un programa de 5.248 pasos, dentro de un experimento de ajuste fino sobre el entorno WebShop. Según la model card, el brazo de entrenamiento se denomina IWM (probablemente "imagined world model" o memoria episódica simulada) y el run NR_RUN=srrwsabmemo. El repositorio incluye una carpeta resume/ con la configuración exacta de entrenamiento, hashes del dataset y el commit de git, lo que permite reproducibilidad completa. No se especifican el número total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales sobre el modelo base. Tampoco se documenta ninguna innovación arquitectónica propia: se trata de un ajuste estándar de pesos con safetensors.

## Capacidades

- Generación de texto y razonamiento general, heredados del Llama 3.2 3B Instruct.
- Ejecución de tareas de agente sobre entornos tipo WebShop: búsqueda de productos, selección de atributos y compra simulada.
- Soporte de tool calling / function calling, heredado del modelo base.
- Razonamiento multi-paso en interacciones de varias turnos (el sufijo IL.500 sugiere interacciones de hasta 500 pasos).
- Capacidades multilingües del modelo base (8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés), aunque no se confirma que se conserven tras el ajuste.
- Memoria episódica o simulación de experiencias (IWM), según la nomenclatura del autor.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación en agentes de compra online: el checkpoint permite reproducir el experimento WebShop del autor y comparar el rendimiento en el paso 500 frente a checkpoints posteriores o al modelo base.
- Evaluación de memoria episódica en agentes: útil para estudiar cómo la memoria simulada (IWM) afecta a la toma de decisiones en entornos con horizonte largo.
- Baseline para ajuste fino sobre WebShop: sirve como punto de partida para quien quiera continuar el entrenamiento con su propio dataset y configuración.
- Estudio de checkpoints intermedios: permite analizar la evolución del comportamiento del agente a lo largo del entrenamiento sin necesidad de reentrenar desde cero.
- Reproducibilidad de experimentos: la carpeta resume/ facilita la réplica exacta del run en otras máquinas.
- Prototipado de agentes con tool calling en dominios de comercio electrónico, aprovechando las capacidades del modelo base.
- Docencia y experimentación con Llama 3.2 3B en entornos de investigación con recursos limitados (cabe en GPUs de consumo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 9-10 GB en total con contexto corto).
- Cuantización a 8 bits: ~4 GB de pesos; a 4 bits: ~2 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso en GPUs de 8 GB si se cuantiza a 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF, no incluida en el repo), Ollama (previa conversión), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6 B | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens | Apache 2.0 | Hugging Face, muy usado |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face, muy usado |

El modelo de este repositorio no aporta mejoras medibles frente al modelo base en benchmarks públicos; su interés es exclusivamente de investigación y reproducibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.248): su rendimiento puede ser inferior al del modelo base o al de un checkpoint final.
- No hay model card descriptiva, ni benchmarks, ni evaluación de sesgos o alucinaciones.
- Riesgo de alucinación inherente al modelo base, posiblemente amplificado por el ajuste sobre un entorno sintético.
- No se confirma la conservación de las capacidades multilingües ni de tool calling tras el ajuste.
- La licencia llama3.2 impone restricciones de uso comercial (requiere aceptar los términos de Meta y respetar la política de uso aceptable).
- El repositorio no incluye estado del optimizador ni scripts de entrenamiento; solo los pesos y la configuración en resume/.
- No se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ), por lo que el despliegue en producción requiere conversión manual.
- El nombre del repositorio y la ausencia de documentación dificultan su adopción fuera del contexto del experimento original.
- Fecha de creación futura (2026-12-12) en los metadatos de Hugging Face, lo que puede indicar un artefacto de subida o un error de fecha.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.500.5248
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno WebShop (referencia): https://webshop-pnlp.github.io/
