# TreyPrograms/Oscar-Thinking-v1-GGUF

## Resumen
Oscar Thinking v1 GGUF es la variante de razonamiento de la familia Oscar v1, publicada por TreyPrograms como un fine-tune LoRA del modelo base openbmb/MiniCPM5-1B de OpenBMB. El modelo se distribuye exclusivamente en formato GGUF, con múltiples niveles de cuantización para su uso en llama.cpp, y está orientado a generación de texto con bloques de razonamiento paso a paso, código y conocimiento de hechos recientes.

Con 1.08B de parámetros y una licencia Apache 2.0, está pensado para despliegues ligeros en hardware modesto. La versión GGUF facilita su ejecución en GPU de consumo, CPU y entornos con recursos limitados, manteniendo compatibilidad con el formato de chat ChatML y las etiquetas think para el razonamiento explícito.

Su relevancia actual reside en la proliferación de modelos de razonamiento de pequeño tamaño que pueden ejecutarse localmente, así como en la transparencia del proceso de ajuste (LoRA r=16 sobre 434 filas en Colab). Conviene señalar que el repositorio tiene 16.0 GB por incluir cuantizaciones de alto coste como F32 y F16, no porque el modelo requiera esos recursos en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base: openbmb/MiniCPM5-1B, transformer) |
| Parametros totales | 1.08B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama.cpp usa -c 2048, pero no confirma el máximo) |
| Tipos de cuantizacion | F32, F16, BF16, Q8_0, Q6_K, Q5_0, Q4_K_M, Q4_K_S, Q4_0, Q3_K_L, Q3_K_M, Q3_K_S, Q2_0, Q1_0 |
| Idiomas soportados | No especificados en la ficha (la model card no los indica) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre openbmb/MiniCPM5-1B, un transformer de 1.08B de parámetros. TreyPrograms aplica un ajuste LoRA con rango 16 sobre un conjunto de 434 filas de entrenamiento, durante 5 épocas con un entrenador PyTorch casero (sin transformers ni peft) ejecutado en Colab. La composición del dataset se distribuye en categorías de código (60 filas), hechos (50), general (20), identidad (52), multimodal (72) y razonamiento (180).

El ajuste incorpora bloques de razonamiento etiquetas think en el formato ChatML. La categoría multimodal es un ajuste textual para razonar sobre imágenes, tablas, diagramas y capturas de pantalla descritas; el modelo en sí es textual y no procesa imágenes reales. No se indican datos sobre RLHF, DPO ni datos de entrenamiento adicionales al LoRA. La innovación destacable es la gestación de bloques de razonamiento explícito y la coherencia de identidad de la familia Oscar en un modelo muy pequeño.

## Capacidades

- Generación de texto con razonamiento paso a paso mediante bloques de razonamiento (etiquetas think).
- Generación de código y resolución de problemas de programación básicos, gracias al ajuste en la categoría de código.
- Razonamiento sobre descripciones textuales de imágenes, tablas, diagramas y capturas de pantalla.
- Capacidades conversacionales multi-turno en formato ChatML.
- Conocimiento de identidad propia: el modelo reconoce su tier (Oscar Thinking v1), su autor (TreyPrograms) y su modelo base.
- No se especifican capacidades de tool calling ni de agentes multi-paso.
- No se especifica soporte multilingüe ni datos de idiomas.

## Casos de uso

- Asistente de razonamiento local de bajo coste: el modelo puede ejecutarse en un portátil o en una GPU de consumo gracias a las cuantizaciones Q4_K_M y Q6_K, resolviendo preguntas de razonamiento básico con explicación paso a paso.
- Explicación de fragmentos de código: usar los bloques de razonamiento para descomponer qué hace un algoritmo y detectar errores simples en entornos de formación o prototipado.
- Análisis de tablas y diagramas descritos textualmente: en pipelines donde un sistema OCR o de visión convierte la imagen en texto y se pasa al modelo para obtener inferencias; útil en aplicaciones educativas y de análisis documental.
- Prototipado rápido con llama.cpp: integrar el modelo en scripts de línea de comandos o aplicaciones de escritorio con llama-cli y --jinja, con una ventana de 2048 tokens suficiente para tareas acotadas.
- Generación de respuestas de atención al cliente con identidad fija: el ajuste de identidad permite mantener una marca o personaje en chatbots de nicho, sin depender de prompts de sistema extensos.
- Evaluación de técnicas de cuantización y ajuste ligero: por la variedad de cuantizaciones (de F32 a Q1_0) y la documentación del método LoRA, es útil para experimentos comparativos sobre el efecto del LoRA y la cuantización en modelos de 1B.
- Aplicaciones embebidas o edge con presupuesto de VRAM inferior a 2 GB: la cuantización Q4_K_M o Q3_K permite ejecutar el modelo en dispositivos con poca memoria.
- Investigación sobre cadenas de razonamiento en modelos pequeños: los bloques etiquetas think lo posicionan como una referencia reproducible para analizar cuándo el razonamiento explícito mejora o empeora la precisión en tamaños reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (orientativa, dado que 1.08B de parámetros): menor de 1 GB en cuantizaciones Q4_0/Q4_K_S o Q2_0/Q1_0; aproximadamente 1 a 1.5 GB con Q6_K o Q8_0 y contexto de 2048 tokens; la cuantización F32 ocupa alrededor de 4,3 GB, F16/BF16 alrededor de 2,2 GB.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer con más de 2 GB de VRAM; recomendables RTX 3060 12GB, RTX 4070, RTX 4090 o superiores para mayor throughput y contexto; también funciona en CPU moderada por su tamaño (el ejemplo usa -t 4).
- Cabe en GPU consumer: sí, en cualquiera con suficiente VRAM para la cuantización elegida; Q6_K es la recomendada por el autor.
- Opciones de despliegue: llama.cpp (llama-cli con --jinja), llama.cpp server, Ollama, y en general cualquier runtime compatible con GGUF. No hay datos sobre soporte de vLLM o TGI con este formato.
- Latencia y throughput estimados: no disponibles. El repo no publica métricas de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Oscar Thinking v1 GGUF (TreyPrograms) | 1.08B | No disponible | Apache 2.0 | GGUF en Hugging Face | No disponible |
| openbmb/MiniCPM5-1B (modelo base) | 1.08B | No disponible | Apache 2.0 | Hugging Face | No disponible |
| Oscar Flash v1 y Oscar Pro v1 (misma familia) | No disponible | No disponible | Apache 2.0 | Según la model card, forman la familia Oscar v1 | No disponible |
| Oscar v2 (Flash, Thinking, Pro) | No disponible | No disponible | Apache 2.0 | Familia vigente según la model card | No disponible |

No se dispone de datos cuantitativos comparativos de benchmarks para incluir en la comparativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el ajuste sobre 434 filas implica un riesgo alto de sesgos de sobreajuste a los datos y de respuestas poco generalizables.
- Riesgo de alucinación: elevado en un modelo de 1.08B ajustado sobre un dataset pequeño; el conocimiento de hechos recientes es limitado y puede inventar datos.
- La capacidad multimodal es únicamente textual sobre descripciones; no ve imágenes directamente, lo que puede inducir errores si se espera visión real.
- Idiomas: no se especifican; el formato ChatML y los datos no garantizan un buen rendimiento fuera del inglés.
- Licencia Apache 2.0: permite uso comercial con atribución, manteniendo los avisos de licencia y de copyright; el nombre Oscar pertenece a TreyPrograms y el modelo base a OpenBMB.
- Longitud de contexto efectiva desconocida; el ejemplo de llama.cpp usa 2048 tokens, y el máximo del modelo base puede ser mayor, pero no está confirmado en la información.
- El repositorio es de 16.0 GB por las cuantizaciones F32/F16/BF16; no es necesario descargar el repo completo para usar QQ6_K.
- Advertencia de producción: el método de ajuste es experimental (entrenador casero en Colab, 434 filas, 5 épocas), por lo que conviene validar calidad antes de usarlo en sistemas críticos.
- El bateo de likes (0) y el reducido número de descargas (1664) indican que hay poca evidencia comunitaria sobre su comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TreyPrograms/Oscar-Thinking-v1-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de llama.cpp (referenciado en la model card): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Demos o espacios: no disponible en la información proporcionada
