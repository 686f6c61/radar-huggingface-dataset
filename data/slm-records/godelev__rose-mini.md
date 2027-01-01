# SLM-Records/GODELEV__Rose-Mini

## Resumen

Rose-Mini es un modelo de lenguaje causal de tipo decoder-only desarrollado por SLM-Records (bajo el identificador GODELEV) y publicado en Hugging Face el 31 de diciembre de 2026. Se trata del primer modelo público construido sobre Rose X1, una arquitectura propia del autor, con 49,44 millones de parámetros, 14 capas y un tamaño de repo de 0,2 GB. No es un modelo generalista de gran escala, sino una exploración de arquitectura compacta orientada a extraer más capacidad de menos parámetros.

La relevancia de Rose-Mini no reside en su rendimiento bruto, sino en su condición de arquitectura personal documentada de forma pública: incorpora Grouped Query Attention (GQA), RMSNorm, normalización QK, RoPE, SwiGLU y unas denominadas "refresh gates" en las capas 4 y 9. El autor indica que la arquitectura se inspiró en ideas de la arquitectura TX4 de Datdanboi25, sin ser una reproducción de la misma.

El modelo está entrenado con más de 12,2 mil millones de tokens y se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y código personalizado (campo `custom_code` en los metadatos). Su única lengua declarada es el inglés. La model card no proporciona datos de benchmarks, ventana de contexto ni detalles de composición del dataset.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Rose X1 (decoder-only causal, transformer con GQA, QK-norm, RoPE, SwiGLU, refresh gates) |
| Parametros totales | 49.443.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura declarados en la model card: 14 capas, tamaño oculto de 512, 8 cabezas de atención, 2 cabezas KV, normalización QK activada, refresh gates en las capas 4 y 9, entrenamiento en BF16 y optimizador Muon AdamW.

## Arquitectura y entrenamiento

Rose X1 es una arquitectura decoder-only causal presentada por el autor como un diseño propio en lugar de una variación de un transformer existente. Combina componentes convencionales de los transformers modernos —Grouped Query Attention con 8 cabezas de consulta y 2 cabezas KV, RMSNorm, normalización QK, embeddings rotatorios (RoPE) y SwiGLU— con un elemento diferenciador denominado refresh gate, aplicado en las capas 4 y 9. La model card califica el diseño como ligero y orientado a la eficiencia arquitectónica, pero no detalla la formulación matemática de los refresh gates ni la geometría de atención más allá de los parámetros de configuración. El campo `custom_code` de los metadatos indica que el repositorio incluye código propio de implementación, necesario para cargar el modelo con `AutoModelForCausalLM.from_pretrained()`.

El entrenamiento se realizó sobre 12.206.861.568 tokens, lo que el autor describe como su mayor ejecución de preentrenamiento hasta la fecha, con optimizador Muon AdamW y precisión BF16. No se especifica la composición del dataset, el número de pasos, el tamaño de lote, el hardware de entrenamiento ni si hubo fases de instrucción, RLHF o DPO. Tampoco se documentan técnicas de inferencia como decodificación especulativa o decodificación con caché KV avanzada. La ventana de contexto efectiva de entrenamiento no se declara en la información disponible.

## Capacidades

- Generación de texto autoregresiva en inglés mediante pipeline `text-generation`.
- Modelo base de tipo causal LM: no se documentan ajustes de instrucciones, chat ni alineamiento con preferencias.
- Carga compatible con Hugging Face mediante código personalizado (`custom_code`), con clases de configuración y mapeo automático implementadas por el autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Multilingüismo no disponible: solo se declara inglés.
- No se documentan capacidades multimodales (visión, audio) ni modo de razonamiento explícito con etiquetas think.
- Algoritmos de decodificación soportados: los estándar de la librería de transformers, según la implementación del autor; no hay detalle adicional.

## Casos de uso

- Prototipado de generación de texto en inglés con recursos muy limitados: con 49,4 millones de parámetros y pesos safetensors de 0,2 GB, el modelo se puede cargar y ejecutar en una CPU moderna o en una GPU de gama de entrada para experimentos de continuación de texto y pruebas de tuberías.
- Investigación en arquitecturas compactas: útiles como referencia para estudiar el efecto de GQA con 8 cabezas de consulta y 2 KV, la normalización QK y los refresh gates en las capas 4 y 9, comparando configuraciones sobre una misma base de código.
- Educación y análisis de código de modelado: al incluir una implementación personalizada de Rose X1, el repositorio sirve como ejemplo didáctico de cómo registrar una arquitectura propia en transformers con configuración, modelado, mapeo automático y guardado/carga.
- Experimentos de eficiencia de parámetros: con 12,2 mil millones de tokens vistos por 49,4 millones de parámetros, el modelo permite analizar el equilibrio entre cantidad de datos y tamaño de red en modelos pequeños.
- Base para fine-tuning ligero: su licencia Apache 2.0 y su tamaño permiten ajustes supervisados rápidos en tareas de dominio concreto en inglés, como clasificación de texto, generación de resúmenes cortos o completado de plantillas.
- Evaluación comparativa de diseños alternativos: puede emplearse como línea base en estudios que comparen arquitecturas compactas con transformers convencionales de tamaño similar, por ejemplo en mediciones de perplejidad o en tareas de generación controlada.
- Generación de texto en entornos embebidos o sin GPU: al ser un modelo de menos de 50 millones de parámetros, es candidato para pruebas en dispositivos con memoria restringida, siempre que se confirme la disponibilidad de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card no incluye resultados de MMLU, HumanEval, GSM8K, perplejidad ni comparaciones numéricas con otros modelos. Tampoco se proporcionan mediciones de latencia o throughput.

## Requisitos de hardware

- Memoria para inferencia: con 49,44 millones de parámetros en BF16, los pesos ocupan aproximadamente 0,1 GB; en FP32, unos 0,2 GB. El tamaño del repositorio es de 0,2 GB, coherente con estas cifras. La memoria real necesaria incluye además activaciones y caché KV, cuyo tamaño no se puede calcular sin conocer la longitud de contexto.
- GPU recomendadas: no hay recomendaciones publicadas. Por tamaño, el modelo cabe holgadamente en cualquier GPU con al menos 1-2 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 3060, RTX 4060, RTX 4090, A100 y H100.
- GPU de consumo: sí cabe en tarjetas de consumo, incluso en modelos con 4-8 GB de VRAM, siempre que la implementación personalizada y la longitud de secuencia no incrementen de forma notable el consumo de activaciones.
- Despliegue: la carga está prevista vía transformers con `trust_remote_code` o el mecanismo de código personalizado indicado por el campo `custom_code`. No se documenta soporte de vLLM, llama.cpp, Ollama, TGI ni formatos GGUF.
- Cuantización: no se documentan tipos de cuantización ni checkpoints cuantizados. Sin cuantización oficial, las opciones se reducen a ejecutar el modelo en BF16 o FP32 con la implementación incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | Rose-Mini | Alternativa 1 | Alternativa 2 |
|---|---|---|---|
| Arquitectura | Rose X1 (decoder-only, GQA, QK-norm, refresh gates) | no disponible en la información proporcionada | no disponible en la información proporcionada |
| Parámetros | 49,44 M | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Licencia | Apache 2.0 | no disponible | no disponible |
| Disponibilidad | Hugging Face, safetensors, código personalizado | no disponible | no disponible |

No se dispone de datos sobre modelos comparables en la información proporcionada. La model card menciona la arquitectura TX4 de Datdanboi25 como inspiración y cita los proyectos previos del mismo autor (Archaea, Ant, Exp-1, Archaea-74M-V1.1), pero no aporta tablas comparativas de parámetros, contexto o rendimiento frente a ellos. Cualquier comparación numérica sería no verificable con las fuentes disponibles.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia documentada de calidad de generación, por lo que no debería asumirse aptitud para tareas en producción.
- Modelo base sin alineamiento declarado: no se documentan fases de instrucción, RLHF o DPO, de modo que es esperable un comportamiento de continuación de texto y no de asistente conversacional.
- Riesgo de alucinación: al ser un modelo pequeño entrenado sobre un dataset no descrito, puede generar contenido plausible pero incorrecto; la falta de documentación del corpus impide acotar este riesgo.
- Idioma: solo se declara inglés; el uso en castellano o en otros idiomas no está soportado ni evaluado.
- Contexto: la longitud de contexto no está declarada, lo que impide garantizar el comportamiento en secuencias largas y complica el dimensionamiento de la caché KV.
- Licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; no obstante, el autor no ofrece garantías ni soporte, y el código personalizado debe revisarse antes de integrarlo en pipelines propios.
- Código personalizado: el modelo requiere cargar código del repositorio (`custom_code` y `trust_remote_code`), lo que implica ejecutar código de terceros; conviene auditar el archivo de modelado antes de su uso en entornos sensibles.
- Repositorio muy reciente y sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin issues ni discusiones públicas que permitan validar la implementación.
- Sin cuantizaciones oficiales ni soporte documentado en motores de inferencia optimizados, lo que limita las opciones de despliegue a la vía de transformers.
- Datos de entrenamiento no especificados: no se detalla composición, filtrado, licencias de las fuentes ni posibles sesgos derivados del corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Rose-Mini
- Visualizador de arquitectura (hfviewer), enlazado desde la model card: https://hfviewer.com/GODELEV/Rose-Mini
- Esquema de arquitectura (SVG de hfviewer): https://hfviewer.com/api/card.svg?source=GODELEV%2FRose-Mini&granularity=0
- Referencia citada en la model card: arquitectura TX4 de Datdanboi25 (sin URL disponible en la información proporcionada)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
