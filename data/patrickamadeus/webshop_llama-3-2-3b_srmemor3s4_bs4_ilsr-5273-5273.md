# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5273.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5273.5273 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación correspondiente al paso 5.273 de un entrenamiento de 5.273 pasos, ejecutado dentro del repositorio github.com/patrickamadeus/imagined-experience (rama repro/srreal, brazo SRmemoR3S4, run NR_RUN=srrwsmemor3s4). El nombre del modelo sugiere un entrenamiento orientado al entorno WebShop, un benchmark de agentes para compras web, aunque la model card no lo confirma explícitamente.

El modelo conserva la arquitectura y el tamaño del base: 3.212.749.824 parámetros en formato safetensors, con una ventana de contexto heredada de Llama 3.2 (128.000 tokens según la familia original). No se han publicado métricas de rendimiento, idiomas soportados ni detalles del dataset de ajuste en la información disponible. El repositorio ocupa 12,9 GB y no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada fuera del contexto de investigación: se trata de un artefacto reproducible de un experimento concreto, no de un modelo listo para producción. Resulta útil para quienes quieran replicar el entrenamiento o inspeccionar el efecto del ajuste sobre el comportamiento del base en tareas de agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el base Llama 3.2 admite 128.000 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212.749.824 parámetros con atención causal estándar y RoPE. No se introduce ninguna modificación arquitectónica conocida: el checkpoint es un ajuste fino del base, no una variante estructural.

El entrenamiento consistió en 5.273 pasos (batch size 4, según el sufijo bs4 del nombre) dentro del brazo SRmemoR3S4 del proyecto imagined-experience. La model card indica que solo se publican los pesos: el estado del optimizador permanece en la máquina de entrenamiento, y la carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El nombre del modelo apunta a WebShop, un entorno de compras simuladas para evaluar agentes, pero no hay confirmación explícita en la información disponible.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Ajuste orientado (presumiblemente) a interacción con entornos de agente tipo WebShop, aunque no se documenta el alcance exacto.
- Soporte de tool calling y function calling heredado del modelo base Instruct.
- Capacidad multilingüe heredada del base, sin lista oficial de idiomas en esta ficha.
- No se documentan capacidades de visión, audio ni modo thinking extendido.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint y comparar su comportamiento con el base Llama-3.2-3B-Instruct para aislar el efecto del ajuste en tareas de agente.
- Evaluación de agentes en entornos de compra simulada: usar el modelo como política en WebShop u otros benchmarks similares para medir tasas de éxito en tareas multi-paso.
- Análisis de checkpoints intermedios: al ser el paso final de una schedule de 5.273 pasos, sirve para estudiar la convergencia del entrenamiento frente a checkpoints previos.
- Prototipado de asistentes con tool calling en local: con 3.200 millones de parámetros cabe en GPUs de consumo y permite iterar sobre pipelines de function calling sin coste de API.
- Fine-tuning posterior: al estar en safetensors y con licencia llama3.2, puede servir como punto de partida para nuevos ajustes dentro de los términos de la licencia.
- Docencia y divulgación: ejemplo concreto de cómo se publica un artefacto reproducible de entrenamiento (configuración, hashes y commit incluidos).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (estimaciones según el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 o H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB usando cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors al formato requerido.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5273.5273 | 3.212.749.824 | no disponible (base: 128.000) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 (extensible) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | ~3.800 millones | 128.000 | MIT | Hugging Face |

El modelo aquí descrito no aporta mejoras documentadas frente al base; su interés es exclusivamente experimental. Frente a Qwen2.5-3B-Instruct o Phi-3.5-mini-instruct, la diferencia clave es la licencia (llama3.2 frente a Apache 2.0 o MIT) y la ausencia de métricas publicadas.

## Limitaciones y advertencias

- No hay benchmarks ni evaluación publicada: se desconoce si el ajuste mejora o degrada el rendimiento del base.
- Riesgo de alucinación inherente a los modelos de 3.000 millones de parámetros, sin mitigaciones documentadas.
- Sesgos del dataset de entrenamiento no caracterizados; la model card no describe la composición de los datos.
- Licencia llama3.2: el uso comercial está sujeto a los términos de Meta, incluida la política de nombres y atribución; conviene revisarla antes de desplegar.
- Checkpoint de investigación sin mantenimiento: 0 descargas y 0 likes en el momento de la consulta, sin garantía de soporte.
- El estado del optimizador no se incluye, por lo que reanudar el entrenamiento exacto requiere acceso a la máquina original.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no se ha verificado tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.5273.5273
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
