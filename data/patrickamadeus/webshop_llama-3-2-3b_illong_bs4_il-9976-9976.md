# patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.9976.9976

## Resumen

webshop_Llama-3.2-3B_ILlong_bs4_IL.9976.9976 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación entrenado sobre el entorno WebShop, un banco de pruebas de agentes para compras online, dentro de un proyecto denominado imagined-experience. El nombre codifica la configuración del experimento: variante IL (imitation learning), rama ILlong, batch size 4 y paso final 9.976 de un calendario de 9.976 pasos.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los metadatos del Hub), por lo que hereda sus capacidades generales de generación de texto e instrucciones. Su interés es fundamentalmente académico: sirve como artefacto reproducible de un experimento de aprendizaje por imitación en un entorno de agente, no como un modelo de propósito general listo para producción.

La model card es extremadamente escueta y solo aporta metadatos del entrenamiento: pesos en el paso 9.976, run NR_RUN=srrwsillong, brazo IL, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience, y una carpeta resume/ con la configuración exacta, hashes del dataset y commit de git. No se documentan datos de evaluación, composición del dataset ni detalles de hiperparámetros más allá de lo indicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens, pero no se confirma que se conserve) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de llama.cpp/vLLM, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.600 millones de parámetros con atención por grupos (GQA) y tokenizador BPE de Llama 3. Sobre esa base se aplicó un ajuste fino supervisado en el marco del proyecto imagined-experience, en la rama repro/srreal, brazo IL (imitation learning), variante ILlong, con batch size 4. El entrenamiento se ejecutó durante 9.976 pasos, y el checkpoint publicado corresponde exactamente al paso final de ese calendario.

No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset (más allá de su asociación con WebShop), ni si se emplearon técnicas de RLHF, DPO o decodificación especulativa. La model card indica que la carpeta resume/ del repositorio contiene la configuración exacta, los hashes del dataset y el commit de git, lo que permite reproducir el experimento, pero esos datos no se han publicado en la ficha de Hugging Face.

## Capacidades

- Generación de texto e instrucciones heredadas del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a tareas de agente, presumiblemente entrenado para el entorno WebShop (navegación de catálogo, selección de productos, finalización de compra).
- Soporte de tool calling y function calling: no confirmado explícitamente para este checkpoint, aunque el modelo base lo soporta.
- Capacidades multilingües: no documentadas para este ajuste; el modelo base cubre principalmente inglés y otros idiomas europeos.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint sirve como referencia reproducible del brazo IL del experimento imagined-experience, útil para comparar curvas de aprendizaje y reproducir resultados con la configuración de resume/.
- Evaluación de agentes en WebShop: permite medir la tasa de éxito en tareas de compra simulada y contrastarla con el modelo base sin ajustar.
- Estudio de olvido catastrófico: al ser un ajuste fino sobre un modelo instruct, es un caso práctico para analizar cuánto se degradan las capacidades generales tras el entrenamiento específico de dominio.
- Reproducibilidad de experimentos: los hashes y el commit documentados en resume/ permiten replicar el entrenamiento en otras máquinas y verificar la equivalencia de pesos.
- Análisis de dinámica de entrenamiento: el nombre del checkpoint (paso 9.976 de 9.976) facilita estudiar el estado final frente a checkpoints intermedios si se publican en el futuro.
- Docencia y formación: como ejemplo didáctico de fine-tuning de un modelo de 3B para una tarea de agente concreta, con licencia Llama 3.2 y pesos en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 10-12 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2 GB de pesos.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 con margen.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superior con cuantización de 8 o 4 bits; en FP16 requiere al menos 12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se genere el formato GGUF o se use safetensors directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_ILlong_bs4_IL.9976.9976 | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones (3B) | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-1B-Instruct | 1.240 millones (1B) | 128.000 tokens | llama3.2 | Hugging Face |
| Qwen2.5-3B-Instruct | 3.090 millones (3B) | 32.768 tokens | Apache 2.0 | Hugging Face |

El checkpoint aquí descrito comparte arquitectura con Llama-3.2-3B-Instruct, pero no se dispone de datos de rendimiento comparativos. La comparación con Qwen2.5-3B-Instruct es pertinente por tamaño y propósito general, aunque la licencia Apache 2.0 de este último es más permisiva para uso comercial.

## Limitaciones y advertencias

- Model card mínima: no se documentan sesgos, datos de entrenamiento ni evaluaciones, lo que impide valorar su calidad fuera del entorno WebShop.
- Riesgo de sobreajuste al dominio: al ser un ajuste fino específico sobre WebShop, es probable que las capacidades generales de instrucción se hayan degradado respecto al modelo base.
- Riesgo de alucinación: no evaluado; el modelo base Llama-3.2-3B-Instruct ya presenta alucinaciones en tareas abiertas, y el ajuste fino no aporta garantías adicionales.
- Idiomas: no se especifican; se desconoce si el ajuste conserva el multilingüismo del modelo base.
- Uso comercial: la licencia llama3.2 impone las condiciones de Meta para Llama 3.2, incluidas restricciones de uso aceptable y obligaciones de atribución; conviene revisarlas antes de cualquier despliegue.
- Reproducibilidad: los detalles completos del entrenamiento solo están en la carpeta resume/ del repositorio del autor, no en Hugging Face, lo que limita la verificación independiente.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_ILlong_bs4_IL.9976.9976
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
