# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. Se trata de un checkpoint intermedio: los pesos corresponden al paso 2.500 de un entrenamiento planificado de 5.080 pasos, dentro de la rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience. El nombre del artefacto sugiere un experimento de aprendizaje por refuerzo o imitacion sobre el entorno WebShop (compra simulada en tienda online), con una variante identificada como MemoSimR3S4 y un tamano de lote de 4.

El modelo hereda la arquitectura y el tokenizador de Llama 3.2 3B Instruct, con 3.212.749.824 parametros en formato safetensors y un repositorio de 12,9 GB. No es un modelo de proposito general publicado de forma estable, sino un artefacto de investigacion sin model card descriptiva, sin datos de evaluacion y sin pipeline declarado. Resulta relevante unicamente para quienes replican o auditan el experimento concreto de su autor; no debe considerarse una alternativa a modelos instruct consolidados.

La licencia declarada es llama3.2, heredada del modelo base, lo que impone las condiciones de uso de la Llama 3.2 Community License. No se dispone de informacion sobre idiomas soportados, composicion del dataset de ajuste ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.2 3B Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), activacion SwiGLU, normalizacion RMSNorm y embeddings rotatorios (RoPE). El ajuste fino parte de los pesos instruct oficiales de Meta y se ejecuta en la rama `repro/srreal` del repositorio `imagined-experience`, con identificador de ejecucion `srrwsmemoqr3s4` y brazo experimental `MemoSimR3S4`.

El entrenamiento se planifico a 5.080 pasos con tamano de lote 4, y el checkpoint publicado corresponde al paso 2.500, es decir, aproximadamente el 49 % del schedule. El repositorio incluye un directorio `resume/` con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, pero no se publica el estado del optimizador. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o aprendizaje por imitacion. El nombre del modelo apunta a WebShop, un entorno de compra simulada usado habitualmente en investigacion de agentes, pero la model card no lo confirma de forma explicita.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados del modelo base Llama 3.2 3B Instruct.
- Seguimiento de instrucciones y conversaciones multi-turno, en la medida en que el ajuste fino no los haya degradado.
- Capacidad potencial de actuar como agente en tareas de compra o navegacion simulada, si el entrenamiento se realizo efectivamente sobre WebShop.
- Soporte de tool calling y function calling heredado del modelo base, no verificado tras el ajuste.
- Capacidades multilingues del modelo base (8 idiomas oficiales de Llama 3.2), no verificadas en este checkpoint.
- No se documentan modos especiales (thinking, vision, audio) ni capacidades adicionales anadidas por el ajuste.

## Casos de uso

- Replicacion de experimentos de investigacion: el checkpoint permite reanudar o comparar la evolucion del entrenamiento en el paso 2.500 frente a otros brazos del mismo estudio, usando la configuracion de `resume/`.
- Estudio de agentes en entornos simulados: si el ajuste se realizo sobre WebShop, sirve para analizar el comportamiento de un Llama 3.2 3B en tareas de compra con recompensa, sin necesidad de reentrenar desde cero.
- Analisis de degradacion por fine-tuning: util para medir cuanto pierde un modelo instruct de 3B en tareas generales tras un ajuste parcial de 2.500 pasos sobre un dominio concreto.
- Base para ajustes posteriores: al ser un checkpoint intermedio, puede usarse como punto de partida en experimentos de curricula o de mezcla de datos, siempre que se respete la licencia Llama 3.2.
- Evaluacion de estabilidad de entrenamiento: comparar sus salidas con las del paso final o con el modelo base ayuda a detectar sobreajuste o colapso de capacidades.
- Docencia y divulgacion: ejemplo practico de artefacto de investigacion reproducible con hashes de dataset y commit de git, adecuado para explicar buenas practicas de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16/bf16: en torno a 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 10-12 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB de pesos, viable en GPUs consumer de 8 GB con contexto moderado.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2-2,5 GB de pesos, viable en GPUs de 6-8 GB, aunque no se publican variantes GGUF oficiales.
- GPUs recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 con contexto largo; RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB) para fp16 o 8 bits; RTX 4060 Ti (16 GB) y RTX 3060 (12 GB) para cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, aunque las variantes GGUF tendrian que generarse a partir de los safetensors publicados.
- Latencia y throughput: no disponibles; no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080 | 3,21 B | no disponible (base: 128.000) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 (hasta 131.072 con RoPE) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 | MIT | Hugging Face |

El checkpoint de patrickamadeus no aporta mejoras documentadas frente al modelo base; su interes es exclusivamente experimental. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, ofrece menor libertad de licencia y ausencia total de evaluacion publicada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 2.500 de 5.080 pasos, por lo que las capacidades pueden estar por debajo del modelo base o del resultado final del entrenamiento.
- Ausencia de model card descriptiva: no hay informacion sobre dataset, hiperparametros, evaluacion ni limitaciones declaradas por el autor.
- Riesgo de sobreajuste al dominio de entrenamiento (presuntamente WebShop) y de degradacion de capacidades generales e instruct.
- Sesgos: no documentados; hereda los sesgos de Llama 3.2 3B Instruct y anade los del dataset de ajuste, desconocido.
- Riesgo de alucinacion: no evaluado en este checkpoint; el modelo base ya presenta alucinaciones en tareas de conocimiento factual.
- Idiomas: no se especifican; el ajuste podria haber reducido el rendimiento multilingue del modelo base.
- Licencia llama3.2: impone restricciones de uso comercial, obligaciones de atribucion ("Built with Llama") y limites de usuarios mensuales para determinados supuestos; revisar la Llama 3.2 Community License antes de cualquier despliegue.
- Sin soporte ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; no hay garantia de actualizaciones ni de correccion de errores.
- No apto para produccion sin una evaluacion propia exhaustiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2500.5080
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
