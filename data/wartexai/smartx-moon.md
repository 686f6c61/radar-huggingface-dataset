# Wartexai/SmartX-Moon

## Resumen

SmartX-Moon es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct en version cuantizada a 4 bits, desarrollado por Wartexai y publicado en Hugging Face bajo licencia Apache 2.0. El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, una version ya cuantizada del Qwen2.5-3B-Instruct de Alibaba, y ha sido entrenado utilizando Unsloth junto con la libreria TRL de Hugging Face, lo que permite un entrenamiento aproximadamente 2 veces mas rapido que el flujo estandar.

Con 3.085.938.688 parametros y un tamano de repositorio de 6,2 GB, se trata de un modelo de texto de ~3.000 millones de parametros orientado a generacion de texto conversacional en ingles. Su relevancia practica radica en que, al derivar de Qwen2.5-3B-Instruct, hereda la arquitectura transformer Qwen2 y las capacidades del modelo base (razonamiento, codigo, matematicas y soporte multilingue parcial), pero con un ajuste adicional realizado por el autor cuyos datos de entrenamiento no estan documentados en la model card.

La model card publicada es minima: no detalla el dataset de ajuste, el numero de tokens de entrenamiento ni los hiperparametros empleados. Por tanto, las capacidades y el rendimiento deben considerarse heredados del modelo base Qwen2.5-3B-Instruct, con la incertidumbre propia de un fine-tune no documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, aunque no se confirma para este fine-tune) |
| Tipos de cuantizacion | 4 bits (bnb-4bit, heredado del modelo base); no se detallan otras variantes |
| Idiomas soportados | Ingles (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

SmartX-Moon emplea la arquitectura Qwen2, un transformer decoder-only con atencion por ventana deslizante y atencion completa combinadas, tal como se define en la familia Qwen2.5. El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, que es una version del Qwen2.5-3B-Instruct cuantizada a 4 bits mediante bitsandbytes y optimizada por Unsloth para entrenamiento eficiente en memoria.

El ajuste fino se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la model card. Unsloth aplica kernels optimizados y tecnicas de ahorro de memoria que aceleran el entrenamiento aproximadamente 2 veces respecto al flujo estandar. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF, DPO u otra tecnica de alineacion, ni los hiperparametros del ajuste. Tampoco se documentan innovaciones tecnicas adicionales mas alla del propio flujo de entrenamiento con Unsloth.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-3B-Instruct.
- Razonamiento de proposito general y resolucion de problemas de matematicas basicas e intermedias (capacidades del modelo base, no verificadas especificamente en este fine-tune).
- Generacion y comprension de codigo en lenguajes comunes (capacidad del modelo base).
- Soporte de conversaciones multi-turno mediante plantilla de chat de Qwen2.
- Capacidad multilingue limitada: los metadatos declaran unicamente ingles, aunque el modelo base Qwen2.5 soporta varios idiomas; no se confirma el alcance multilingue tras el ajuste.
- No se documenta soporte explicito de tool calling, function calling, modo agente ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno gracias a la plantilla de chat de Qwen2 y a su tamano de ~3B parametros, adecuado para despliegues con recursos moderados. La longitud de contexto efectiva debe validarse empiricamente, ya que la model card no la especifica.
- Generacion de texto en aplicaciones de bajo coste: al ser un modelo de 3B en 4 bits, puede ejecutarse en GPUs de consumo, lo que lo hace util para prototipos y aplicaciones donde el coste por inferencia es critico.
- Completado y redaccion de contenido en ingles: tareas de resumen, reescritura y generacion de borradores donde no se requiere razonamiento profundo ni contexto extremadamente largo.
- Educacion y tutoria basica: explicaciones de conceptos y resolucion de problemas sencillos de matematicas o programacion, aprovechando las capacidades heredadas del modelo base.
- Generacion de codigo en entornos con recursos limitados: el modelo puede asistir en autocompletado y explicacion de fragmentos de codigo, aunque su tamano de 3B limita la complejidad de las tareas frente a modelos mayores.
- Experimentacion e investigacion en ajuste fino: al estar entrenado con Unsloth y TRL, sirve como ejemplo reproducible de pipeline de fine-tune eficiente sobre un modelo cuantizado a 4 bits.
- Clasificacion y extraccion de informacion en ingles: tareas de etiquetado de texto o extraccion de campos estructurados mediante prompting, siempre que se valide la calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar cuantizado a 4 bits con ~3.086 millones de parametros, se estima un uso de aproximadamente 2-3 GB de VRAM para los pesos, mas memoria adicional para el contexto y el estado de la cache KV (estimacion orientativa; no confirmada en la documentacion).
- GPU recomendadas: GPUs de consumo como RTX 3060 (12 GB), RTX 4070 o RTX 4090 pueden ejecutar el modelo con holgura en cuantizacion 4 bits; GPUs de datacenter como A100 o H100 no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 4 GB o mas de VRAM en cuantizacion 4 bits, y en GPUs con 8 GB o mas con mayor margen para contexto.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), y potencialmente llama.cpp u Ollama si se genera una conversion a GGUF (no se proporciona en el repositorio).
- Latencia y throughput estimados: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SmartX-Moon (este modelo) | ~3,09B | no disponible (base: hasta 32.768) | Apache 2.0 | Hugging Face (Wartexai/SmartX-Moon) |
| Qwen2.5-3B-Instruct (modelo base) | ~3,09B | hasta 32.768 tokens | Apache 2.0 | Hugging Face (Qwen) |
| Llama 3.2 3B Instruct | ~3,2B | 128.000 tokens | Llama 3.2 Community License | Hugging Face (Meta) |
| Phi-3.5-mini-instruct | ~3,8B | 128.000 tokens | MIT | Hugging Face (Microsoft) |

SmartX-Moon comparte arquitectura y tamano con Qwen2.5-3B-Instruct, del que deriva, por lo que su rendimiento esperado es cercano al del base salvo por el efecto del ajuste no documentado. Frente a Llama 3.2 3B y Phi-3.5-mini, ofrece una licencia permisiva (Apache 2.0) y un tamano ligeramente menor, pero con menor documentacion de contexto y sin benchmarks publicados.

## Limitaciones y advertencias

- La model card no documenta el dataset de ajuste ni los hiperparametros, por lo que no es posible evaluar el riesgo de sobreajuste, sesgos introducidos por el fine-tune ni la calidad real del ajuste.
- Riesgo de alucinacion inherente a los modelos de ~3B parametros, especialmente en tareas de conocimiento factual y razonamiento complejo.
- Soporte de idiomas limitado al ingles segun los metadatos; el rendimiento en castellano no esta garantizado ni documentado.
- La longitud de contexto efectiva no se especifica en la model card; debe validarse antes de usarlo en produccion con contextos largos.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el modelo base Qwen2.5-3B-Instruct tambien es Apache 2.0, por lo que no se identifican restricciones adicionales conocidas; aun asi, conviene revisar la licencia del modelo base y de Unsloth.
- El modelo esta cuantizado a 4 bits (bnb-4bit), lo que puede degradar ligeramente la precision respecto a la version en punto flotante del modelo base.
- No se documenta soporte de tool calling ni de modo agente; si se requiere, debe verificarse empiricamente o considerarse el modelo base Qwen2.5-3B-Instruct.
- El repositorio tiene 59 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Wartexai/SmartX-Moon
- Modelo base en Hugging Face: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria TRL de Hugging Face: https://github.com/huggingface/trl
