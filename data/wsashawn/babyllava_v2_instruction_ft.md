# wsashawn/babyllava_v2_instruction_ft

## Resumen

BabyLLaVA v2 instruction-ft es un modelo multimodal vision-lenguaje publicado por el usuario wsashawn en Hugging Face. Se construye sobre la arquitectura llava_llama, es decir, un modelo de lenguaje tipo LLaMA acoplado a un codificador visual mediante un proyector, siguiendo el esquema clásico de LLaVA (Large Language-and-Vision Assistant). El checkpoint concreto ha sido sometido a un ajuste fino supervisado orientado a instrucciones, lo que sugiere que está pensado para seguir órdenes del usuario en tareas que combinan imagen y texto.

El dato más relevante es su escala reducida: 1.303.149.568 parámetros totales según los pesos en safetensors (aproximadamente 1,3 mil millones). Esto lo sitúa en la categoría de modelos pequeños, adecuados para experimentación en hardware de consumo y para prototipado rápido de asistentes visuales. El repositorio ocupa 41,7 GB, un tamaño desproporcionado para el número de parámetros, lo que apunta a que contiene múltiples checkpoints o pesos en precisión completa junto con posibles ficheros auxiliares.

La información pública disponible es muy escasa: no hay model card descriptiva, no se declaran idiomas, licencia ni pipeline, y las descargas son apenas 20 con cero likes. Se trata, por tanto, de un modelo de nicho, probablemente un experimento personal o un trabajo en curso, y debe evaluarse con cautela antes de considerarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llava_llama (LLM tipo LLaMA + codificador visual + proyector, esquema LLaVA) |
| Parametros totales | 1.303.149.568 (aprox. 1,3 mil millones) |
| Parametros activos | no disponible (no es MoE según los tags) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen safetensors; no hay GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada mediante el tag llava_llama corresponde al diseño LLaVA: un codificador visual (habitualmente CLIP ViT) que extrae características de la imagen, un proyector que las transforma al espacio del modelo de lenguaje, y un LLM tipo LLaMA que recibe la secuencia combinada de tokens visuales y de texto. El sufijo instruction_ft indica que el checkpoint ha pasado por un ajuste fino supervisado sobre pares instrucción-respuesta, el segundo estadio típico del entrenamiento LLaVA tras el alineamiento inicial del proyector.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el codificador visual concreto, la longitud de contexto del LLM base ni si se aplicaron técnicas de RLHF o DPO. Tampoco hay detalles sobre innovaciones técnicas (atención lineal, decodificación especulativa, etc.). Todo ello debe considerarse no disponible.

## Capacidades

- Generación de texto condicionada por imagen: al seguir el esquema LLaVA, el modelo puede responder preguntas sobre el contenido visual de una imagen.
- Ajuste a instrucciones: el sufijo instruction_ft sugiere capacidad de seguir órdenes en formato conversacional, aunque no se documenta el formato exacto de prompt.
- Razonamiento multimodal básico: descripción de imágenes, respuesta a preguntas visuales (VQA) y posible OCR limitado, condicionado al codificador visual empleado (no especificado).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking, visión avanzada o audio: no disponible; solo se confirma la naturaleza vision-lenguaje.

## Casos de uso

- Prototipado de asistentes visuales en investigación: por su tamaño de 1,3 mil millones de parámetros, es viable ejecutarlo en una GPU de consumo para experimentar con pipelines VQA antes de escalar a modelos mayores.
- Descripción automática de imágenes en entornos controlados: generación de alt-text o pies de foto para catálogos internos, aceptando que la calidad no será la de modelos de 7B o superiores.
- Educación y demos: servir como base para talleres sobre arquitecturas LLaVA, ya que su escala permite iterar rápido y observar el comportamiento del proyector visual.
- Filtrado y clasificación de imágenes con justificación textual: usar el modelo para etiquetar imágenes y producir una explicación en lenguaje natural del contenido.
- Pruebas de ajuste fino multimodal: punto de partida para experimentos de fine-tuning con datasets propios, dado el bajo coste computacional del checkpoint.
- Evaluación comparativa de alineamiento visión-lenguaje: útil como baseline pequeño frente a modelos LLaVA de mayor tamaño en estudios académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2,6 GB solo para los pesos (1,3B × 2 bytes), más el codificador visual y el proyector; en la práctica, entre 4 y 6 GB según el codificador y la longitud de contexto.
- VRAM estimada en cuantización de 8 bits: en torno a 1,5-2 GB para los pesos, más overhead del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para fp16; A100 o H100 no son necesarias por escala, aunque pueden usarse para lotes grandes.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: al no haber GGUF en el repo, llama.cpp y Ollama requerirían conversión manual; vLLM y TGI pueden servir el modelo si se confirma compatibilidad con llava_llama; Transformers con la clase correspondiente es la vía más directa.
- Latencia y throughput estimados: no disponible (no hay mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| babyllava_v2_instruction_ft | 1,3B | no disponible | no disponible | Hugging Face (20 descargas) |
| LLaVA-1.5 7B | 7B | 4K (aprox.) | LLaMA 2 (uso comercial con restricciones) | Hugging Face, ampliamente usado |
| BakLLaVA-1 | 7B (Mistral) | 4K (aprox.) | Apache 2.0 | Hugging Face |
| MobileVLM / TinyLLaVA | 1-3B | variable | variable (a menudo Apache 2.0) | Hugging Face |

La comparativa se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo evaluado para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Ausencia de model card: no hay documentación sobre datos de entrenamiento, sesgos, formato de prompt ni evaluación, lo que dificulta un uso responsable.
- Licencia no declarada: no se puede asumir uso comercial; es imprescindible contactar con el autor antes de integrarlo en productos.
- Riesgo elevado de alucinación: los modelos pequeños con ajuste fino limitado tienden a inventar detalles visuales y textuales.
- Contexto e idiomas desconocidos: no se puede garantizar soporte multilingüe ni ventanas largas.
- Tamaño reducido: la calidad en razonamiento complejo, matemáticas y código será previsiblemente inferior a la de modelos de 7B o más.
- Escasa adopción (20 descargas, 0 likes): sin validación comunitaria, la fiabilidad del checkpoint no está contrastada.
- Repositorio de 41,7 GB para 1,3B parámetros: revisar el contenido antes de descargar, ya que puede incluir múltiples checkpoints u optimizadores que no son necesarios para inferencia.
- Sin garantías de mantenimiento: el autor no ha publicado issues ni documentación de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/wsashawn/babyllava_v2_instruction_ft
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
