# skaltenp/Llama-3.2-1B-home-assistant

## Resumen

Llama-3.2-1B-home-assistant es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario skaltenp en Hugging Face. Se trata de un modelo derivado de la familia Llama 3.2 de Meta, en su variante más pequeña de 1.000 millones de parámetros, especializado mediante SFT (supervised fine-tuning) en tareas de control de domótica y asistente del hogar. El entrenamiento se ha realizado con la librería TRL sobre el dataset skaltenp/amlta-2026-home-assistant.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con un contexto nativo de 128.000 tokens en el modelo base. Su relevancia radica en demostrar cómo un modelo de tan solo 1B parámetros, ajustado con un conjunto de datos específico, puede resolver tareas concretas de un dominio vertical (calefacción, iluminación, consultas conversacionales) con tasas de acierto cercanas al 100 % en el conjunto de evaluación del propio autor, partiendo de un rendimiento inicial muy bajo en varias de esas categorías.

La ficha se basa exclusivamente en la información pública disponible en Hugging Face y en la model card del autor; los datos no publicados se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, modelo base Llama-3.2-1B-Instruct) |
| Parametros totales | 1.000 millones (1B, heredados del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Llama 3.2 1B soporta 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo contiene pesos safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero el ajuste no declara idiomas) |
| Licencia | no disponible (la model card indica "licence: license" sin especificar; el modelo base Llama 3.2 tiene Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,1 GB |
| Libreria | transformers |
| Framework de entrenamiento | TRL 1.19.0, Transformers 5.27.0, PyTorch 2.14.1+cu130, Datasets 5.2.0, Tokenizers 0.23.3 |
| Dataset de entrenamiento | skaltenp/amlta-2026-home-assistant |
| Metodo de entrenamiento | SFT (supervised fine-tuning) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por SFT del checkpoint meta-llama/Llama-3.2-1B-Instruct, que emplea la arquitectura transformer decoder-only estándar de Llama 3.2 con 1.000 millones de parámetros. No se introducen cambios arquitectónicos: el ajuste se limita a actualizar los pesos del modelo base con el dataset skaltenp/amlta-2026-home-assistant mediante TRL. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; únicamente confirma el uso de SFT.

El autor reporta la evolución de la pérdida de validación a lo largo de 126 actualizaciones (steps), descendiendo desde 0,118 en el step 20 hasta 0,062 en los steps 120-126, lo que sugiere una convergencia estable sin señales evidentes de sobreajuste en ese rango. El dataset parece estar orientado a tareas de domótica (categorías "heating", "light", "warmer", "question", "two" e "impossible" según la tabla de resultados), lo que indica un entrenamiento de instrucciones específico del dominio y no un ajuste generalista. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Llama-3.2-1B-Instruct.
- Control de domótica: el ajuste mejora de forma drástica tareas de calefacción (de 0 % a 100 % en el test del autor) e iluminación (de 0 % a 93 %).
- Manejo de instrucciones compuestas ("two"): pasa de 0 % a 100 % en tareas que combinan dos acciones.
- Consultas conversacionales ("question"): pasa de 25 % a 100 % en el conjunto de evaluación.
- Detección de instrucciones imposibles o no ejecutables ("impossible"): pasa de 86 % a 100 %.
- Ajuste de temperatura ("warmer"): pasa de 0 % a 100 %.
- Soporte de tool calling / function calling: no disponible explícitamente en la model card; el modelo base Llama 3.2 1B-Instruct lo soporta, pero el ajuste no lo documenta.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la model card.
- Capacidades multilingües: no declaradas; el modelo base es multilingüe, pero el ajuste no especifica idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Control de calefacción por voz o texto: el modelo resuelve con un 100 % de acierto en el test del autor las instrucciones de encendido, apagado y ajuste de temperatura, por lo que puede integrarse en un asistente doméstico que traduzca lenguaje natural a comandos de termostato.
- Gestión de iluminación: con un 93 % de acierto en el test, es adecuado para interpretar órdenes como encender, apagar o regular luces y convertirlas en llamadas a una API de domótica.
- Asistente conversacional de hogar: responde a preguntas del usuario (100 % en la categoría "question") manteniendo el contexto de la conversación gracias a la ventana de contexto heredada del modelo base.
- Ejecución de instrucciones compuestas: maneja peticiones que combinan dos acciones (100 % en la categoría "two"), útil en escenarios donde el usuario pide varias cosas en una sola frase.
- Detección de comandos no ejecutables: identifica instrucciones imposibles o fuera de alcance (100 % en "impossible"), lo que permite devolver un mensaje de error controlado en lugar de ejecutar una acción errónea.
- Ajuste fino de parámetros ambientales: interpreta instrucciones de "más calor" o "más frío" (100 % en "warmer") y las traduce en incrementos concretos de temperatura.
- Prototipado de asistentes de hogar en entornos con recursos limitados: al tratarse de un modelo de 1B parámetros y 0,1 GB de pesos, puede desplegarse en hardware modesto para pruebas de concepto.

## Benchmarks y rendimiento

El autor publica resultados sobre 50 tareas del dataset skaltenp/amlta-2026-home-assistant, comparando el modelo antes y después del ajuste:

| Tipo de tarea | Antes | Después |
|---|---|---|
| heating | 0 % | 100 % |
| impossible | 86 % | 100 % |
| light | 0 % | 93 % |
| question | 25 % | 100 % |
| two | 0 % | 100 % |
| warmer | 0 % | 100 % |
| all | 16 % | 98 % |

Pérdida de validación durante el entrenamiento:

| Actualización | Pérdida de validación |
|---|---|
| 20 | 0,118 |
| 40 | 0,092 |
| 60 | 0,077 |
| 80 | 0,064 |
| 100 | 0,063 |
| 120 | 0,062 |
| 126 | 0,062 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 1B parámetros con pesos safetensors de 0,1 GB, la inferencia en precisión completa requiere aproximadamente 2-3 GB de VRAM; en cuantización de 8 bits, alrededor de 1-1,5 GB; en 4 bits, menos de 1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo en fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para mayor throughput, A100 o H100 si se despliega en servidor.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs consumer modernas (RTX 3060 en adelante) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (pipeline de text-generation, como muestra la model card), TRL, y previsiblemente vLLM, llama.cpp u Ollama si se generan cuantizaciones GGUF (no publicadas actualmente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-home-assistant | 1B | no disponible (base: 128k) | 98 % en test propio de domótica | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-1B-Instruct | 1B | 128k | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| meta-llama/Llama-3.2-3B-Instruct | 3B | 128k | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |

La comparativa con alternativas de la misma categoría (modelos de 1-3B para domótica) no está disponible en la información proporcionada, ya que no se han encontrado ajustes equivalentes documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar el modelo base Llama 3.2 1B, puede reproducir sesgos presentes en sus datos de preentrenamiento.
- Riesgo de alucinación: el modelo base es propenso a alucinaciones en tareas abiertas; el ajuste SFT sobre un dominio estrecho puede no eliminar este comportamiento fuera del ámbito de domótica.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto efectiva tras el ajuste; el uso fuera del dominio de domótica no está evaluado.
- Restricciones de licencia para uso comercial: la licencia no está especificada en la model card ("licence: license"); el modelo base Llama 3.2 está sujeto a la Llama 3.2 Community License, que impone restricciones de uso comercial y de atribución. Es necesario verificar la licencia del ajuste antes de un uso en producción.
- Caveat para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad; los resultados publicados proceden de un test de 50 tareas del propio autor y no de benchmarks independientes.
- El repositorio es muy reciente (creado y actualizado el 2026-12-08) y no se han publicado cuantizaciones ni artefactos de despliegue adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skaltenp/Llama-3.2-1B-home-assistant
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/skaltenp/amlta-2026-home-assistant
- Repositorio TRL: https://github.com/huggingface/trl
