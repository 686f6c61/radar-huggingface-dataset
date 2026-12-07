# XL4/pretrain0

## Resumen

XL4/pretrain0 es un modelo de lenguaje de tipo transformer decoder-only de 82,76 millones de parámetros, desarrollado por el usuario XL4. Se trata de un modelo entrenado desde cero ("from scratch") sobre el que posteriormente se ha realizado un ajuste fino supervisado (SFT) para obtener un modelo conversacional. El repositorio aloja tanto el checkpoint base como el modelo afinado, y su interés radica en ser un ejemplo de entrenamiento completo de un LLM pequeño en chino, útil para experimentación y aprendizaje.

La arquitectura emplea una configuración compacta: dimensión oculta de 640, 14 capas, 10 cabezas de atención y un vocabulario de 16.384 tokens. El modelo base se preentrenó desde cero y después se afinó con 906.000 ejemplos del dataset `gongjy/minimind_dataset` (concretamente `sft_t2t_mini.jsonl`) durante una época.

Es relevante ahora como caso de estudio de modelos pequeños (sub-100M) orientados a conversación en chino e inglés, con licencia Apache 2.0, aunque sus propias limitaciones declaradas lo sitúan lejos de un uso en producción seria: el autor advierte explícitamente de que la factualidad es débil y que no debe usarse para preguntas y respuestas serias.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (custom_code, familia minimind) |
| Parámetros totales | 82.759.552 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con seq 768 en SFT) |
| Tipos de cuantización | No disponible (pesos en fp16; compatible con cuantización estándar de transformers) |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 14 capas, dimensión oculta de 640, 10 cabezas de atención y vocabulario de 16.384 tokens, preentrenado desde cero por el autor. El checkpoint base (`XL4/pretrain0`) sirve como punto de partida para el ajuste fino conversacional. El repositorio incluye código personalizado (`custom_code`), por lo que es necesario usar `trust_remote_code=True` al cargarlo con transformers.

El ajuste fino supervisado (SFT) se realizó sobre 906.000 ejemplos del archivo `sft_t2t_mini.jsonl` del dataset `gongjy/minimind_dataset`, durante una única época, con batch de 16 y longitud de secuencia 768, precisión fp16 y tasa de aprendizaje 1e-5, totalizando 56.608 pasos. La pérdida descendió de 3,17 a aproximadamente 1,81. No se menciona en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores.

## Capacidades

- Generación de texto conversacional en chino e inglés, con plantilla de chat (`apply_chat_template`).
- Formato de diálogo multi-turno mediante roles user/assistant.
- Fluidez básica en chino, según declara el autor.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de visión, audio ni modo de razonamiento (thinking).
- Capacidad multilingüe limitada a los idiomas declarados (zh, en).

## Casos de uso

- Experimentación educativa: reproducción del pipeline completo de preentrenamiento y SFT de un LLM pequeño, útil para aprender el flujo de trabajo con transformers y datasets en chino.
- Prototipado rápido de chatbots de dominio cerrado: dado su tamaño reducido (0,3 GB de repo), permite iterar rápidamente en local sobre respuestas conversacionales de formato controlado.
- Generación de texto corto en chino: adecuado para tareas de completado o paráfrasis donde la factualidad no sea crítica.
- Pruebas de infraestructura de despliegue: sirve como modelo de juguete para validar pipelines de inferencia (transformers, servidores ligeros) antes de escalar a modelos mayores.
- Fine-tuning posterior: al ser un modelo base con licencia Apache 2.0, puede usarse como punto de partida para ajustes específicos de dominio con datasets propios.
- Investigación sobre modelos sub-100M: referencia para estudiar el comportamiento de modelos muy pequeños en tareas de conversación y sus límites de factualidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,17 GB para los pesos (82,76M × 2 bytes), más overhead de activaciones y caché KV; en la práctica cabe holgadamente en cualquier GPU consumer.
- En cuantización de 8 bits o 4 bits, el modelo ocupa decenas de MB, por lo que puede ejecutarse incluso en CPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (RTX 3060, RTX 4090, A100, H100); también es viable en CPU para pruebas.
- Cabe en GPU consumer sin problema, incluidas GPU de gama baja e integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers (requiere `trust_remote_code=True` por el código personalizado); no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| XL4/pretrain0 | 82,76M | No disponible | Apache 2.0 | Hugging Face |
| Modelos de la familia minimind (referencia del autor) | No disponible en la información | No disponible | No disponible | No disponible |
| Alternativas sub-100M comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Factualidad débil: el propio autor advierte de que el conocimiento factual es limitado y que el modelo puede inventar respuestas en instrucciones complejas.
- No apto para preguntas y respuestas serias ni para producción crítica, según la model card.
- Entrenamiento limitado: solo una época de SFT sobre un modelo de 82,76M preentrenado con datos limitados; el formato y la fluidez son aceptables, pero la robustez es baja.
- Ventana de contexto efectiva reducida: el SFT se realizó con secuencias de 768 tokens, lo que limita el manejo de contextos largos.
- Idiomas limitados a chino e inglés; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de sesgos: no se documenta ninguna evaluación de sesgos ni de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor desaconseja explícitamente su uso en escenarios serios; conviene evaluar el riesgo de alucinación antes de cualquier despliegue.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código personalizado del repositorio; conviene revisarlo antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XL4/pretrain0
- Modelo afinado (SFT): https://huggingface.co/XL4/trainfromzer0
- Dataset de SFT: https://huggingface.co/datasets/gongjy/minimind_dataset
