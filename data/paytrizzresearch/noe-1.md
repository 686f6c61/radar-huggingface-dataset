# PaytrizzResearch/Noe-1

## Resumen

Noe-1 es un modelo conversacional compacto bilingüe (indonesio e inglés) desarrollado por PayTrizz Research, un laboratorio de IA independiente fundado por Syahril Haryono. Se trata de un ajuste fino mediante LoRA sobre el modelo base Qwen/Qwen3.5-2B, con aproximadamente 2.000 millones de parámetros, pensado para inferencia local en hardware de consumo.

El modelo resuelve el problema de disponer de un asistente conversacional ligero que mantenga una identidad consistente (nombre, creador y postura neutral frente a otros modelos de IA) y exhiba un tono informal en indonesio y un tono claro en inglés. Es relevante ahora porque demuestra el patrón de "identidad por ajuste fino" en modelos pequeños: combina auto-destilación sobre el modelo base para preservar capacidades generales con un conjunto sintético compacto de identidad, todo ejecutable en un portátil.

La distribución se realiza exclusivamente en formato GGUF, con versiones cuantizadas Q4_K_M (~1,3 GB) y Q8_0 (~2,1 GB), además de un proyector visual opcional mmproj-BF16 (~0,7 GB). El repositorio ocupa 4,1 GB y fue creado el 28 de octubre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (herencia del modelo base Qwen3.5-2B; detalles internos no disponibles) |
| Parametros totales | ~2B (según model card; alcance sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2048 tokens (configuración de entrenamiento; no se especifica contexto máximo del base) |
| Tipos de cuantizacion | Q4_K_M (~1,3 GB), Q8_0 (~2,1 GB), mmproj BF16 (~0,7 GB) |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 (sujeta también a los términos del base Qwen3.5-2B) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Noe-1 es un ajuste fino LoRA del modelo Qwen3.5-2B. El entrenamiento utilizó LoRA en 16 bits con rango 16, alfa 16 y aplicación en todas las capas lineales. Se realizaron 3 épocas con learning rate 2e-4, batch efectivo de 16 (2 x 8 con acumulación de gradientes), contexto de entrenamiento de 2048 tokens y aproximadamente 1.260 ejemplos. El tooling empleado fue Unsloth Studio.

Los datos de entrenamiento se dividen en dos partes. La primera, de auto-destilación para capacidad general, toma prompts de yahma/alpaca-cleaned y cahya/instructions_indonesian, y las respuestas fueron generadas por el propio modelo base para mantener las habilidades cotidianas cerca del original y evitar deriva. La segunda es un conjunto sintético compacto de identidad que cubre nombre del asistente, creador, comprobaciones de identidad, negativas cuando el usuario afirma que es otro modelo y respuestas neutrales sobre otros modelos de IA (ChatGPT, Gemini, Claude, Llama, etc.). Se filtraron respuestas que reclamaban ser otro modelo, que revelaban el modelo base como identidad propia o que estaban truncadas.

El repositorio contiene el resultado de la ejecución de entrenamiento v4. No se han publicado detalles sobre innovaciones técnicas adicionales, decodificación especulativa ni datos de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en indonesio e inglés, con tono informal en indonesio y claro en inglés.
- Mantenimiento de identidad consistente como asistente Noe-1 y discusión objetiva de otros modelos de IA como terceros.
- Capacidades generales preservadas por auto-destilación (razonamiento básico, código, matemáticas elementales), limitadas por el tamaño de 2B parámetros.
- Conversaciones multi-turno dentro de la ventana de contexto de entrenamiento de 2048 tokens.
- Capacidad de visión opcional mediante el proyector mmproj-BF16 (~0,7 GB), no necesaria para chat solo de texto.
- Soporte de cuantización GGUF para ejecución local; no se documenta soporte de tool calling ni function calling.
- No se documenta soporte explícito de agentes o razonamiento multi-paso.

## Casos de uso

- Asistente local en portátil: con la cuantización Q4_K_M (~1,3 GB) el modelo cabe en equipos con 8 GB de RAM o VRAM, permitiendo un chat privado sin conexión a internet.
- Atención al cliente en indonesio: el modelo mantiene conversaciones multi-turno con tono informal adecuado para usuarios indonesios, dentro de la ventana de 2048 tokens.
- Prototipado de asistentes con identidad propia: útil como plantilla para equipos que quieran ajustar un modelo base pequeño con una identidad concreta mediante LoRA y un dataset sintético compacto.
- Educación y pruebas de alineación: el conjunto de identidad (negativas cuando el usuario afirma que es otro modelo) sirve como caso de estudio sobre control de identidad en modelos pequeños.
- Integración en LM Studio o Ollama: el formato GGUF y las instrucciones de Modelfile permiten desplegar el modelo en escritorio con los parámetros de muestreo recomendados (temperatura 0.7, top_p 0.8, top_k 20).
- Evaluación de cuantizaciones: comparar Q4_K_M frente a Q8_0 para observar el impacto de la cuantización en la calidad de las respuestas en un modelo de 2B.
- Asistente con capacidad visual experimental: usando el proyector mmproj-BF16 se puede explorar interacción con imágenes, aunque el foco del modelo es texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB con Q4_K_M y 2,5-3 GB con Q8_0 (estimación según tamaño de archivo; no verificada por el autor).
- GPU recomendadas: no disponibles específicamente; por tamaño cabe en cualquier GPU consumer moderna.
- Cabe en consumer GPU: sí, en GPUs con 4 GB o más de VRAM (RTX 3050, RTX 4060, RTX 4090, etc.) o incluso en CPU con RAM suficiente.
- Opciones de despliegue: llama.cpp (llama-cli con modo -cnv), LM Studio, Ollama (mediante Modelfile). TGI o vLLM no se documentan en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos ni benchmarks que permitan comparar rendimiento con alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de 2B parámetros: expectativas realistas, puede cometer errores e inventar detalles, especialmente sobre hechos de PayTrizz Research fuera de su pequeño conjunto de entrenamiento.
- A veces introduce chino en medio de una respuesta; bajar la temperatura y usar top_k=20 reduce este comportamiento.
- Puede confundir la perspectiva y usar "tú" donde debería usar "yo" al describirse.
- Algunas respuestas pueden ser largas y cargadas de viñetas.
- No es una fuente de hechos verificados; conviene contrastar cualquier información importante.
- La licencia Apache-2.0 está sujeta también a los términos del modelo base Qwen3.5-2B.
- Los prompts de entrenamiento provienen de yahma/alpaca-cleaned y cahya/instructions_indonesian; revisar sus respectivas condiciones.
- Si las respuestas parecen extrañas, puede que la plantilla de chat no se haya aplicado correctamente; añadir la plantilla de chat de Qwen en el Modelfile.
- La longitud de contexto de entrenamiento es de 2048 tokens; no se documenta soporte para contextos mayores.

## Enlaces

- Hugging Face: https://huggingface.co/PaytrizzResearch/Noe-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Web de PayTrizz Research: https://paytrizz.com
- Unsloth: https://unsloth.ai
- Dataset yahma/alpaca-cleaned: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Dataset cahya/instructions_indonesian: https://huggingface.co/datasets/cahya/instructions_indonesian
