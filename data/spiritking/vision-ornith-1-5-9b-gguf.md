# SpiritKing/VISION-Ornith-1.5-9B-GGUF

## Resumen

VISION-Ornith-1.5-9B-GGUF es una cuantizacion en formato GGUF del modelo VISION-Ornith-1.5-9B, un ajuste fino (LoRA) realizado por el usuario SpiritKing sobre el modelo base ornith-ai/Ornith-1.5-9B. El ajuste se ha entrenado sobre el dataset propio SpiritKing/VISION-v2-Agent-Dataset, orientado a tareas de agente y vision, y se distribuye en cuantizacion Q4_K_M de 5,24 GB para su uso con llama.cpp y Ollama. El repositorio contiene unicamente los pesos cuantizados; el adaptador LoRA original y los benchmarks asociados se publican en un repositorio separado del mismo autor.

El modelo cuenta con 8.953.803.264 parametros (aproximadamente 9B) y esta etiquetado con la arquitectura qwen3_5, lo que sugiere una base derivada de la familia Qwen 3.5. La licencia es MIT, lo que facilita su uso comercial, y el pipeline declarado es text-generation con soporte de vision segun las etiquetas del repositorio. La informacion publica disponible es escasa: no se detallan idiomas soportados, longitud de contexto ni resultados de benchmarks en la model card del repositorio GGUF.

Su relevancia practica reside en que permite ejecutar un modelo de ~9B con capacidades de vision y orientacion a agentes en hardware de consumo mediante cuantizacion Q4_K_M, con integracion directa en Ollama mediante el comando indicado por el autor. No obstante, el numero de descargas (175) y la ausencia de likes indican una adopcion todavia muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun etiquetas del repositorio; detalles no disponibles) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5,24 GB); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo base es ornith-ai/Ornith-1.5-9B, etiquetado como qwen3_5, lo que apunta a una arquitectura transformer derivada de la familia Qwen 3.5 con aproximadamente 9B parametros. Sobre esta base, SpiritKing ha aplicado un ajuste fino tipo LoRA entrenado con el dataset SpiritKing/VISION-v2-Agent-Dataset, orientado a comportamiento de agente y tareas de vision. El repositorio distribuido contiene exclusivamente la cuantizacion Q4_K_M resultante, no los pesos en precision completa ni el adaptador LoRA.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.). Tampoco se detalla el proceso de cuantizacion mas alla del tipo Q4_K_M declarado.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades de vision segun las etiquetas del repositorio (vision), aunque no se especifica el tipo de entrada multimodal ni el codificador visual.
- Orientacion a tareas de agente, derivada del dataset de ajuste VISION-v2-Agent-Dataset.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecucion local mediante llama.cpp y Ollama.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo: al ser un GGUF Q4_K_M de 5,24 GB, puede ejecutarse con Ollama mediante el comando publicado por el autor, lo que facilita prototipado rapido sin infraestructura de GPU dedicada.
- Prototipos de agentes multimodales: el ajuste sobre un dataset de agente y las etiquetas de vision permiten experimentar con flujos que combinen texto e imagen en entornos de desarrollo.
- Evaluacion comparativa de ajustes finos: util para investigadores que quieran contrastar el comportamiento de un LoRA sobre Ornith-1.5-9B frente al modelo base en tareas de agente.
- Integracion en aplicaciones de escritorio o edge: el tamano cuantizado permite empaquetar el modelo en herramientas locales con llama.cpp como backend.
- Experimentacion academica con licencia permisiva: la licencia MIT facilita su uso en proyectos de investigacion y docencia sin restricciones comerciales.
- Pruebas de pipelines de vision-lenguaje: para validar la viabilidad de tareas multimodal en hardware de consumo antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio del adaptador LoRA (SpiritKing/VISION-Ornith-1.5-9B) para consultar benchmarks, pero estos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con la cuantizacion Q4_K_M (pesos de 5,24 GB mas overhead de contexto y cache KV).
- GPU recomendadas: no especificadas por el autor; por tamano, cabria en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 8 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama (comando oficial publicado), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de contexto que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Informacion muy escasa: no se documentan idiomas, contexto, composicion del dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Adopcion limitada: 175 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.
- Riesgo de alucinacion: inherente a los modelos de ~9B y no cuantificado por el autor.
- Sesgos: no documentados; al desconocerse la composicion del dataset de ajuste, no puede evaluarse el sesgo introducido.
- Capacidades de vision: declaradas en las etiquetas pero sin especificacion tecnica del codificador ni de los formatos de imagen admitidos.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial; conviene verificar igualmente las condiciones del modelo base ornith-ai/Ornith-1.5-9B.
- Solo se distribuye la cuantizacion Q4_K_M; para otras precisiones seria necesario acudir al repositorio del adaptador o al modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B-GGUF
- Adaptador LoRA y benchmarks: https://huggingface.co/SpiritKing/VISION-Ornith-1.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/SpiritKing/VISION-v2-Agent-Dataset
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
