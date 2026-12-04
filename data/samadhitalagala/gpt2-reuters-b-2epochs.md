# samadhitalagala/gpt2-reuters-B-2epochs

## Resumen

gpt2-reuters-B-2epochs es un modelo de lenguaje causal de tipo GPT-2 entrenado desde inicialización aleatoria (sin pesos preentrenados) por el usuario samadhitalagala sobre el conjunto de datos de artículos de Reuters. Se trata de un trabajo académico (CS4681 Assignment 02) cuyo objetivo es reproducir el pipeline de entrenamiento de un transformer decoder sobre un corpus periodístico en inglés, empleando un tokenizador específico del mismo corpus.

El modelo es deliberadamente pequeño: 6 capas, 8 cabezas de atención, dimensión de embedding de 512 y 45.670.400 parámetros totales, con una longitud de contexto de 256 tokens. No es un modelo destinado a producción ni a comparación con LLM modernos, sino una pieza didáctica que demuestra el ciclo completo de entrenamiento desde cero sobre un dataset concreto.

Su relevancia es limitada fuera del ámbito educativo: sirve como referencia para estudiar el comportamiento de modelos pequeños entrenados con pocos recursos (7,4 minutos de entrenamiento, 2 épocas) y para tareas de generación de texto muy acotadas al dominio de noticias de Reuters. No dispone de licencia declarada ni de documentación sobre composición del dataset o evaluación estandarizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal estilo GPT-2 |
| Parametros totales | 45.670.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 estándar: un transformer decoder causal con 6 capas, 8 cabezas de atención y una dimensión de embedding de 512. Se entrenó desde inicialización aleatoria, sin partir de pesos preentrenados, lo que lo convierte en un experimento de entrenamiento puro sobre un corpus específico. El tokenizador utilizado es `ingeniumacademy/gpt2-reuters-tokenizer`, adaptado al mismo dominio.

El entrenamiento se realizó durante 2 épocas con un learning rate de 0,0005, scheduler cosine con 5 % de warmup, batch size de 32 y una duración total de 7,4 minutos. La pérdida de validación reportada es de 4,921 (perplejidad 137,2) y la de test de 4,686 (perplejidad 108,5). No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables en un modelo de este tipo).

## Capacidades

- Generación de texto causal en inglés, limitada al dominio de artículos periodísticos de Reuters.
- Continuación de texto a partir de un prompt breve dentro de la ventana de 256 tokens.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión, audio ni otras capacidades especiales.
- No se documenta entrenamiento en instrucciones (no es un modelo instruct).

## Casos de uso

- Estudio académico de entrenamiento desde cero: sirve para analizar curvas de pérdida, perplejidad y comportamiento de un transformer pequeño sobre un corpus concreto, replicando el pipeline completo en pocos minutos.
- Generación de titulares o párrafos breves de estilo periodístico: dado un prompt en inglés sobre noticias, el modelo puede continuar texto con un registro similar al de Reuters, aunque con coherencia limitada por su tamaño.
- Experimentos de tokenización: permite evaluar el impacto del tokenizador `ingeniumacademy/gpt2-reuters-tokenizer` sobre la calidad de generación en un dominio específico.
- Docencia y demostraciones: útil para ilustrar conceptos de modelado causal, perplejidad y sobreajuste en cursos de NLP, con un coste computacional mínimo.
- Pruebas de infraestructura de despliegue: al ser un modelo de 45 M de parámetros, sirve para validar pipelines de inferencia (vLLM, llama.cpp, TGI) antes de escalar a modelos mayores.
- Generación de datos sintéticos de baja fidelidad para pruebas de pipelines: puede producir texto de relleno con estructura de noticia para tests de sistemas que no requieran veracidad factual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta pérdida y perplejidad de validación y test:

| Métrica | Valor |
|---|---|
| Pérdida de validación | 4,921 |
| Perplejidad de validación | 137,2 |
| Pérdida de test | 4,686 |
| Perplejidad de test | 108,5 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,18 GB solo para pesos (45,67 M de parámetros × 4 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en fp16/bf16: aproximadamente 0,09 GB para pesos.
- Cabe holgadamente en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU.
- GPU recomendadas: innecesarias para este tamaño; cualquier GPU con al menos 1 GB de VRAM es suficiente.
- Opciones de despliegue: transformers (PyTorch), llama.cpp si se convierte a GGUF, y potencialmente vLLM o TGI aunque no están documentados para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera latencia de milisegundos en GPU consumer y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-reuters-B-2epochs | 45,67 M | 256 | no disponible | Hugging Face |
| GPT-2 small (openai-community/gpt2) | 124 M | 1024 | MIT | Hugging Face |
| DistilGPT-2 (distilbert/distilgpt2) | 82 M | 1024 | Apache 2.0 | Hugging Face |

Frente a GPT-2 small y DistilGPT-2, este modelo tiene menos parámetros, menor contexto y está entrenado desde cero sobre un corpus restringido, por lo que su calidad general de generación será previsiblemente inferior. Su ventaja es la reproducibilidad y el bajo coste de entrenamiento en un dominio concreto.

## Limitaciones y advertencias

- Modelo entrenado desde cero con solo 2 épocas y 7,4 minutos de cómputo: la calidad de generación es muy limitada y propensa a incoherencias.
- Ventana de contexto de solo 256 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Entrenado exclusivamente en inglés y sobre un corpus periodístico de Reuters, con sesgo de dominio y de estilo.
- Riesgo elevado de alucinación y de generar texto factualmente incorrecto; no debe usarse para información veraz.
- Licencia no declarada: no se especifican condiciones de uso comercial, por lo que se debe tratar como uso restringido hasta confirmación del autor.
- No es un modelo instruct ni ha pasado por alineación (RLHF/DPO); no sigue instrucciones de forma fiable.
- No se documenta la composición del dataset ni posibles sesgos presentes en los artículos de Reuters utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/samadhitalagala/gpt2-reuters-B-2epochs
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
