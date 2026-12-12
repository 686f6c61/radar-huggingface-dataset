# patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248

## Resumen

webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248 es un checkpoint intermedio de un proceso de ajuste fino (fine-tuning) sobre meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre codifica los detalles del experimento: una variante de entrenamiento denominada IWM (probablemente "imagined world model" o "imagination world model", a partir del repositorio github.com/patrickamadeus/imagined-experience), un batch size de 4, un paso de warmup/mixed de 4728 y un horizonte de entrenamiento IL de 2000 sobre un total de 5248 pasos. Se trata, por tanto, de un artefacto de investigación más que de un modelo listo para producción.

El checkpoint corresponde al paso 2.000 de un schedule de 5.248 pasos, por lo que representa un estado parcial del entrenamiento y no el modelo final. El autor indica explícitamente que solo se publican los pesos, manteniendo el estado del optimizador en la máquina de entrenamiento, y que el directorio resume/ contiene la configuración exacta, los hashes del dataset y el commit de git. Esta información es relevante para reproducibilidad, pero no hay descripción funcional del modelo ni de sus capacidades.

Por su base (Llama-3.2-3B-Instruct, 3.606.752.256 parámetros reales según safetensors) y su licencia llama3.2, hereda las características del modelo original de Meta: arquitectura transformer decoder-only, contexto de 128.000 tokens, soporte multilingüe limitado a ocho idiomas oficiales y capacidad de instrucción. No obstante, el ajuste fino específico sobre tareas de webshop (entornos de compra simulados) sugiere un uso orientado a agentes y razonamiento multi-paso, aunque no se documenta en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; se hereda 128.000 tokens de Llama-3.2-3B-Instruct |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponibles (se heredan los 8 idiomas oficiales de Llama 3.2: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama-3.2-3B-Instruct: un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU, atención con RoPE y GQA (grouped-query attention). El modelo base fue entrenado por Meta con aproximadamente 9 billones de tokens y posteriormente alineado mediante SFT y RLHF/DPO. Sobre esta base, el checkpoint aquí descrito aplica un ajuste fino adicional cuyo propósito exacto no se detalla en la model card.

El entrenamiento se realizó con batch size 4, un schedule total de 5.248 pasos y el checkpoint publicado corresponde al paso 2.000. El identificador incluye referencias a "IWM" y "realshared", así como al repositorio github.com/patrickamadeus/imagined-experience, lo que apunta a un experimento de investigación sobre mundos imaginados o experiencia simulada, probablemente en el entorno WebShop. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta fase. El autor conserva el estado del optimizador fuera del repositorio y publica en resume/ la configuración, hashes y commit para reproducibilidad.

## Capacidades

- Generación de texto e instrucciones: hereda las capacidades del modelo base Llama-3.2-3B-Instruct, incluyendo seguimiento de instrucciones y conversación multi-turno.
- Razonamiento multi-paso orientado a agentes: el ajuste sobre WebShop sugiere entrenamiento para navegación y toma de decisiones en entornos simulados de compra.
- Tool calling / function calling: el modelo base Llama-3.2-3B-Instruct soporta function calling; no se documenta si el ajuste lo preserva.
- Capacidades multilingües: limitadas a los ocho idiomas oficiales de Llama 3.2; no se documenta un refuerzo específico.
- Capacidad de visión: no disponible (Llama-3.2-3B-Instruct es solo texto; la variante 3.2-11B es la multimodal).
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- No se documentan capacidades adicionales específicas del ajuste fino.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo puede emplearse para reproducir experimentos de WebShop, evaluando políticas de navegación y selección de productos en entornos simulados, dado que fue ajustado sobre ese dominio.
- Reproducción de experimentos de "imagined experience": útil para equipos que quieran replicar el pipeline del repositorio imagined-experience y comparar checkpoints intermedios frente al modelo final.
- Baseline para comparativas de fine-tuning: al ser un checkpoint en el paso 2.000 de 5.248, sirve como referencia de progreso intermedio en estudios de curvas de aprendizaje.
- Prototipado de asistentes de compra: con 3.600 millones de parámetros y pesos safetensors, puede desplegarse en una GPU de 24 GB para probar flujos de recomendación y comparación de productos.
- Evaluación de robustez en entornos de decisión secuencial: permite medir cómo un modelo de 3B se comporta en tareas de acción-observación con horizonte largo antes de escalar a modelos mayores.
- Docencia y experimentación académica: su tamaño reducido y licencia Llama 3.2 lo hacen adecuado para cursos de ajuste fino y evaluación de agentes sin grandes infraestructuras.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache (en torno a 10-12 GB en la práctica para contextos moderados).
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia cómoda en fp16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantización 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión) y transformers con accelerate.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWM (este) | 3.606.752.256 | no disponible (heredado 128k) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3.090 millones | 32.768 tokens (128k en variantes) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3.820 millones | 128.000 tokens | MIT | Hugging Face |

La comparación con el modelo base es la más directa: este checkpoint parte de Llama-3.2-3B-Instruct y añade un ajuste específico sobre WebShop, pero al ser un paso intermedio (2.000/5.248) no se puede garantizar que supere al base en tareas generales. Frente a Qwen2.5-3B-Instruct y Phi-3.5-mini-instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0 y MIT) y el propósito especializado en agentes de compra, no documentado con métricas.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 2.000 de 5.248, por lo que no es el modelo final y su rendimiento puede ser inferior al de un entrenamiento completo.
- Falta de documentación: la model card no describe el dataset, la metodología ni las capacidades resultantes; no hay benchmarks ni evaluación publicada.
- Sesgos heredados: al derivar de Llama-3.2-3B-Instruct, arrastra los sesgos del corpus de Meta y de los datos de alineación originales.
- Riesgo de alucinación: propio de modelos de 3B, especialmente en tareas de razonamiento largo o dominios especializados como WebShop.
- Contexto e idioma: aunque el modelo base soporta 128.000 tokens y ocho idiomas, no se verifica que el ajuste preserve estas capacidades; el entrenamiento parece centrado en inglés.
- Licencia llama3.2: permite uso comercial bajo condiciones, pero requiere cumplir la política de uso aceptable de Meta y atribuir "Built with Llama"; conviene revisar las restricciones antes de producción.
- Uso en producción: no recomendado sin evaluación adicional, dado que es un artefacto de investigación con cero descargas y sin validación externa.
- Reproducibilidad: el estado del optimizador no está incluido, por lo que la reanudación exacta del entrenamiento requiere acceso a la máquina original o a los artefactos en resume/.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMrealshared_bs4_WM.4728.4728_IL.2000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- WebShop (entorno de referencia): https://webshop-pnlp.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
