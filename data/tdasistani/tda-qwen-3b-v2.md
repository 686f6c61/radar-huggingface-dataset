# TDAsistani/tda-qwen-3b-v2

## Resumen

TDA (Türk Dünyası Asistanı Anka) 3B es un ajuste fino (fine-tuning) en turco del modelo Qwen/Qwen2.5-3B-Instruct, desarrollado por el usuario TDAsistani. Su objetivo es especializar al modelo base en conversación general y en temáticas de historia y cultura turca, manteniendo el formato conversacional instructivo original de Qwen2.5.

El ajuste se ha realizado con la librería Unsloth y la técnica LoRA (r=16, alpha=16) sobre una cuantización de 4 bits, lo que permite un entrenamiento y una inferencia eficientes en hardware modesto. El resultado es un modelo de 3.000 millones de parámetros, con licencia Apache 2.0, orientado a despliegues ligeros en turco.

Es relevante porque demuestra el patrón habitual de especialización de modelos abiertos pequeños mediante LoRA: bajo coste de entrenamiento, licencia permisiva y compatibilidad con el ecosistema de Qwen2.5. No obstante, la información pública disponible es muy limitada (sin benchmarks, sin datos de entrenamiento detallados y con 0 descargas en el momento de la consulta), por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.000 millones (3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (valor usado en el ejemplo de inferencia de la model card); el máximo nativo del base Qwen2.5-3B-Instruct no se indica en la información disponible |
| Tipos de cuantizacion | 4-bit (Unsloth, usado en entrenamiento e inferencia); no se detallan otros formatos |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atención estándar (no se mencionan mecanismos de atención lineal ni SSM). El ajuste se realizó mediante LoRA con rango 16 y alpha 16, usando Unsloth en cuantización de 4 bits, lo que reduce el consumo de memoria durante el entrenamiento y permite afinar el modelo en GPU de gama media.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá del uso de Unsloth y LoRA. La especialización declarada es en historia y cultura turca y en conversación general en turco.

## Capacidades

- Generación de texto conversacional en turco, con formato de chat instructivo (rol user/assistant).
- Especialización declarada en historia y cultura turca.
- Conversación multi-turno mediante plantilla de chat (apply_chat_template).
- Razonamiento y conocimiento general heredados de Qwen2.5-3B-Instruct (no verificados con benchmarks en la información disponible).
- Capacidad de código y matemáticas: no confirmada explícitamente para este ajuste; se hereda del base pero no hay evidencia publicada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco según la model card (el base soporta más idiomas, pero el ajuste declara solo tr).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Asistente conversacional en turco para atención al cliente: el modelo puede gestionar diálogos multi-turno con el formato de chat de Qwen, adecuado para chatbots de bajo coste en mercados turcohablantes.
- Educación y divulgación de historia y cultura turca: su ajuste específico lo hace útil para responder preguntas sobre patrimonio cultural, aunque requiere validación factual por el riesgo de alucinación.
- Prototipado rápido de aplicaciones de chat en turco: al ser un modelo de 3B con licencia Apache 2.0, permite iterar en local con GPU consumer antes de escalar a modelos mayores.
- Generación de contenido editorial en turco: borradores de artículos, resúmenes o descripciones culturales con revisión humana posterior.
- Integración en pipelines de inferencia ligeros: compatible con transformers y Unsloth, se puede desplegar en entornos con VRAM reducida (por ejemplo, 4-bit en GPUs de 8 GB).
- Base para nuevos ajustes LoRA: al estar bajo Apache 2.0 y en safetensors, sirve como punto de partida para especializaciones adicionales en turco sin restricciones comerciales.
- Evaluación comparativa de técnicas de fine-tuning: útil como caso de estudio de LoRA + Unsloth en modelos de 3B para investigadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en fp16 para 3B parámetros; en cuantización 4-bit (como indica la model card) alrededor de 2-3 GB de pesos más overhead de contexto.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para 4-bit (RTX 3060, RTX 4060, RTX 4070); A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en GPUs de 8 GB o superiores usando 4-bit; en fp16 requiere unos 8-10 GB, por lo que encaja en RTX 3080/4080 o superiores.
- Opciones de despliegue: transformers (con Unsloth o bitsandbytes para 4-bit), llama.cpp/Ollama si se convierte a GGUF (no se proporcionan pesos GGUF en la información disponible), vLLM y TGI son compatibles con la arquitectura Qwen2.5 pero no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TDA (tda-qwen-3b-v2) | 3B | 2048 tokens (ejemplo de la card) | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens (nativo del base) | Benchmarks públicos del base | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama 3.2 3B Instruct | 3B | 128.000 tokens | Benchmarks públicos | Llama 3.2 Community License | Hugging Face |
| Gemma 2 2B Instruct | 2B | 8.192 tokens | Benchmarks públicos | Gemma Terms of Use | Hugging Face |

El modelo se diferencia de sus alternativas por la especialización en turco y cultura turca, pero carece de benchmarks propios y de un contexto documentado más allá del ejemplo de 2048 tokens, lo que lo sitúa por debajo de los modelos base en trazabilidad y validación.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al heredar de Qwen2.5-3B-Instruct y ajustarse con datos no especificados, pueden persistir sesgos del base y del dataset de ajuste.
- Riesgo de alucinación: alto en un modelo de 3B ajustado con LoRA sobre temáticas históricas y culturales; no hay evaluación de fidelidad factual.
- Limitaciones de contexto o idioma: el ejemplo de inferencia usa 2048 tokens; no se confirma el contexto máximo efectivo tras el ajuste. El modelo declara solo turco, aunque el base soporta más idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: sin benchmarks, sin datos de entrenamiento y con 0 descargas en el momento de la consulta, el modelo no está validado para uso crítico. La model card incluye un identificador de ejemplo ("TDAsistani/TDA-Nova-3B") distinto del ID real del repositorio, lo que puede causar errores de carga si se copia literalmente.
- No se proporcionan pesos en GGUF ni cuantizaciones alternativas listas para usar.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/tda-qwen-3b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Logo del proyecto (referenciado en la model card): https://raw.githubusercontent.com/tdaresmi/tda-releases/b9a1b89a00d2e0c56de45189d0e1132264708b54/Logo.png
- Repositorio tda-releases: https://github.com/tdaresmi/tda-releases
- Unsloth: https://github.com/unslothai/unsloth
