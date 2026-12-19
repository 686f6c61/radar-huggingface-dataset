# Nexiquar/Nexiquar-LLM-Zero-Model

## Resumen

Nexiquar-LLM-Zero-Model es un modelo de lenguaje de tipo transformer decoder desarrollado por Nexiquar, entrenado desde cero en NumPy sin partir de ningún modelo base ni utilizar API de pago. Incluye su propio tokenizer BPE, motor de autograd y bucle de entrenamiento implementados manualmente, lo que lo convierte en un ejercicio de ingeniería educativa y de bajo nivel más que en un modelo competitivo de producción.

El modelo está especializado en HTML, CSS, JavaScript, Python y modelado 3D, y propone un bucle de autoalimentación en el que genera sitios web, los prueba como un usuario, detecta errores, los corrige y guarda las lecciones aprendidas. Según la propia model card, se trata de un modelo pequeño (por debajo del millón de parámetros) con respuestas breves y capacidad de error, que no compite con LLMs de gran escala.

El repositorio tiene un tamaño de 0.0 GB, no registra descargas ni likes, y la model card no publica especificaciones detalladas de arquitectura, contexto ni datos de entrenamiento. Su relevancia actual es principalmente didáctica y experimental: demuestra cómo construir un pipeline completo de LLM en NumPy con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con tokenizer BPE, autograd y entrenamiento implementados en NumPy |
| Parametros totales | Menos de 1 millón (según la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (el repositorio figura con 0.0 GB) |

## Arquitectura y entrenamiento

La model card describe un transformer decoder escrito íntegramente en NumPy por Nexiquar, junto con un tokenizer BPE propio, un motor de autograd y el bucle de entrenamiento. No se parte de ningún modelo base ni se recurre a APIs de pago, lo que implica un entrenamiento desde cero sobre datos no especificados.

No se publican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La innovación destacable que menciona el autor es el bucle de autoalimentación: el modelo genera sitios web, los prueba como un usuario, encuentra bugs, los corrige y almacena las lecciones aprendidas. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto en dominios técnicos concretos: HTML, CSS, JavaScript, Python y modelado 3D.
- Generación de sitios web completos dentro del bucle de autoalimentación descrito por el autor.
- Detección y corrección de errores en el código generado (según la model card).
- Almacenamiento de lecciones aprendidas a partir de los fallos detectados.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el bucle de autoalimentación sugiere un flujo iterativo.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado educativo de LLMs: sirve para estudiar cómo se implementa un transformer decoder, un tokenizer BPE y un motor de autograd en NumPy, sin dependencias de frameworks de alto nivel.
- Generación de fragmentos de HTML, CSS y JavaScript: el modelo puede producir snippets básicos para prácticas de desarrollo web, siempre con revisión humana dada su escala reducida.
- Ejercicios de corrección de código en Python: su bucle de detección y corrección de errores permite usarlo como ejemplo de flujo iterativo de depuración en entornos de aprendizaje.
- Experimentos de modelado 3D asistido por texto: el autor lo especializa en este dominio, por lo que puede emplearse en pruebas exploratorias de generación de descripciones o código para escenas 3D.
- Investigación sobre autoalimentación y aprendizaje a partir de fallos: el mecanismo de guardar lecciones tras detectar bugs es un caso de estudio para investigar bucles de mejora sin modelos base.
- Demostración en aplicaciones Gradio: la model card incluye configuración de Gradio (sdk: gradio, app_file: app.py), lo que facilita desplegar una demo interactiva para docencia o divulgación.
- Banco de pruebas para tokenizers BPE propios: al incluir su propio tokenizer, puede usarse para comparar estrategias de tokenización en cursos o artículos técnicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB, coherente con un modelo de menos de un millón de parámetros; el repositorio figura con 0.0 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente; no se requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la model card indica Gradio (sdk: gradio, sdk_version: 6.34.0, app_file: app.py). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato de pesos no está disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas de la misma categoría. A modo orientativo, se compara con modelos pequeños de referencia, aunque los datos de este modelo son escasos:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nexiquar-LLM-Zero-Model | Menos de 1 millón | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| TinyStories-style models (referencia) | 1M-33M | 512-2048 | Varía | Hugging Face |
| SmolLM-135M (referencia) | 135M | 2048 | Apache 2.0 | Hugging Face |

Los datos de los modelos de referencia son orientativos y no provienen de la información proporcionada; la comparativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Modelo muy pequeño (menos de un millón de parámetros): la propia model card advierte de respuestas breves y de que puede equivocarse.
- No compite con LLMs de gran escala; no debe usarse en producción para tareas críticas sin supervisión humana.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: alto en relación con su escala; la model card reconoce que puede fallar.
- Limitaciones de contexto e idioma: no disponibles; la model card está en italiano y no se declaran idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no ofrece garantías de calidad.
- El repositorio figura con 0.0 GB y sin descargas ni likes, lo que sugiere que los pesos pueden no estar publicados o no ser utilizables directamente.
- No se especifica el formato de pesos ni instrucciones de carga, lo que dificulta su integración en pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/Nexiquar/Nexiquar-LLM-Zero-Model
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
