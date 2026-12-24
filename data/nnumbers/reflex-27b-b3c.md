# nnumbers/Reflex-27B-B3c

## Resumen

Reflex-27B-B3c es un adaptador LoRA publicado por el usuario nnumbers sobre el modelo base Qwen/Qwen3.8-27B, orientado a tareas de clasificación de texto y toma de decisiones para agentes y uso de herramientas (tool use). El repositorio se presenta como un checkpoint de investigación ("research-checkpoint") dentro de un proyecto denominado "Reflex", con un pipeline declarado de text-classification y soporte para inglés, español y portugués.

Se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,5 GB, lo que concuerda con un adaptador LoRA de rango reducido en lugar de pesos completos. El acceso está restringido (gated): es necesario aceptar las condiciones de la licencia nnumbers-open-model-license en Hugging Face antes de poder descargarlo.

Su relevancia ahora es acotada y experimental: no tiene descargas ni "likes" registrados, la fecha de creación y actualización es la misma (24 de diciembre de 2026) y no se han publicado métricas de evaluación ni documentación técnica detallada en la información disponible. Debe tratarse como una pieza de investigación reproducible, no como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.8-27B; arquitectura interna del adaptador no disponible |
| Parámetros totales | No disponible (repositorio de 0,5 GB; el modelo base Qwen/Qwen3.8-27B tiene 27B según su denominación) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantización | No disponible (pesos del adaptador en safetensors; cuantizaciones del modelo base no indicadas) |
| Idiomas soportados | Inglés (en), español (es), portugués (pt) |
| Licencia | nnumbers-open-model-license (etiquetada como "other") |
| Formato de pesos | PEFT + safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA entrenado mediante PEFT sobre el modelo base Qwen/Qwen3.8-27B, según los metadatos del repositorio (`base_model:adapter:Qwen/Qwen3.8-27B`, `lora`, librería `peft`). El pipeline declarado es text-classification, y las etiquetas apuntan a un "decision-model" para agentes y tool use dentro del proyecto Reflex.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y los módulos objetivo del adaptador, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, modos de razonamiento, etc.). Cualquier afirmación sobre estos puntos sería especulativa y no debe asumirse.

## Capacidades

- Clasificación de texto: el pipeline declarado es text-classification, por lo que la función principal esperada es asignar etiquetas o categorías a entradas de texto.
- Toma de decisiones para agentes: las etiquetas "decision-model" y "agents" sugieren su uso como componente de decisión dentro de bucles de agentes.
- Uso de herramientas (tool use): etiqueta explícita "tool-use", orientada a seleccionar o invocar herramientas desde un agente.
- Multilingüe limitado: inglés, español y portugués según los metadatos.
- Generación de texto libre, razonamiento matemático, código, visión o audio: no disponible en la información proporcionada; el pipeline declarado es clasificación, no generación.
- Modo de razonamiento extendido ("thinking") o etiquetas think: no disponible.
- Capacidades de function calling nativo: no confirmadas; solo la etiqueta genérica "tool-use".

## Casos de uso

- Enrutamiento de consultas en un sistema de atención al cliente: usar el adaptador como clasificador que asigna cada mensaje entrante a una intención o departamento (facturación, soporte técnico, reclamaciones), aprovechando su naturaleza de text-classification y su soporte para español y portugués.
- Selección de herramientas en un agente: dado un objetivo en lenguaje natural y un catálogo de herramientas, el adaptador actúa como decisor que elige la herramienta adecuada antes de que un LLM generador ejecute la llamada.
- Moderación y filtrado de contenido: clasificar textos de usuario en categorías de riesgo o política antes de pasarlos a un modelo generativo, reduciendo coste frente a una llamada completa al modelo base.
- Pipeline de triaje de tickets en soporte interno: etiquetar incidencias por prioridad y tipo para alimentar un sistema de colas, con el adaptador cargado sobre Qwen3.8-27B mediante PEFT.
- Evaluación de investigación sobre agentes: el repositorio se declara "research-checkpoint", por lo que su uso natural es reproducir experimentos de decisión y tool use en entornos controlados.
- Clasificación multilingüe en mercados ibéricos y latinoamericanos: aprovechar el soporte declarado de español y portugués para categorizar documentos o consultas en inglés, español y portugués con un único adaptador.
- Componente de verificación en pipelines de CI/CD: clasificar informes de fallos o mensajes de error en categorías accionables antes de disparar acciones automáticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,5 GB en disco; la VRAM necesaria viene determinada casi por completo por el modelo base Qwen/Qwen3.8-27B, cuyo requisito exacto no está disponible.
- Con un modelo base de 27B parámetros, la inferencia en precisión completa (BF16/FP16) requiere del orden de 54 GB de VRAM solo para pesos, más memoria para KV cache; no cabe en GPU de consumo de 24 GB sin cuantización.
- GPU de datacenter recomendadas para el modelo base sin cuantizar: A100 80 GB, H100 80 GB o configuraciones multi-GPU.
- En GPU de consumo (RTX 4090 24 GB, RTX 3090 24 GB) solo sería viable con cuantización agresiva del modelo base (4 bits o inferior), no especificada en la información disponible.
- Opciones de despliegue: al ser un adaptador PEFT, debe cargarse junto con el modelo base mediante la librería PEFT; el soporte en vLLM, llama.cpp, Ollama o TGI no está confirmado en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Acceso restringido (gated): es obligatorio aceptar la licencia nnumbers-open-model-license en Hugging Face antes de descargar el modelo, lo que puede bloquear automatizaciones y pipelines de CI.
- Licencia "other" (nnumbers-open-model-license): no se detallan en la información disponible los términos de uso comercial, atribución o redistribución; debe revisarse el texto completo de la licencia antes de cualquier uso en producción.
- Sin métricas publicadas: no hay benchmarks, evaluación de precisión de clasificación ni validación de robustez; no es posible estimar su calidad frente a alternativas.
- Riesgo de alucinación y errores de clasificación: al ser un checkpoint de investigación sin evaluación publicada, no se puede descartar un comportamiento errático en clases fuera de distribución.
- Dependencia del modelo base: el adaptador solo funciona junto a Qwen/Qwen3.8-27B; cualquier limitación de contexto, sesgo o idioma del modelo base se hereda.
- Idiomas limitados a inglés, español y portugués; el rendimiento en otros idiomas no está garantizado.
- Repositorio con 0 descargas y 0 "likes" y creado el mismo día de su actualización: no hay evidencia de uso comunitario ni de mantenimiento continuado.
- No se documenta el rango del LoRA ni los módulos adaptados, lo que dificulta la reproducibilidad del entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/nnumbers/Reflex-27B-B3c
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
