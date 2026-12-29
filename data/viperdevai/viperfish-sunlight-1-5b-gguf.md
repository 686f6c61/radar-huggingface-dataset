# viperdevAI/Viperfish-Sunlight-1.5B-GGUF

## Resumen

Viperfish Sunlight 1.5B (GGUF) es la version cuantizada en formato GGUF de un ajuste fino de Qwen2.5-Coder-1.5B-Instruct orientado a generacion de codigo Swift y SwiftUI. Lo desarrolla viperdevAI y la publica en el Hub de Hugging Face con licencia Apache-2.0. El modelo resuelve la necesidad de disponer de un asistente de codigo especializado en Swift que pueda ejecutarse de forma local en ordenadores personales, incluidos Mac con Apple Silicon, mediante motores compatibles con GGUF como Ollama, llama.cpp o LM Studio.

Con 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y un repositorio de 2,6 GB, se distribuye en dos cuantizaciones: Q4_K_M (0,99 GB) y Q8_0 (1,65 GB). Es relevante por su enfoque especifico en un nicho poco cubierto, el desarrollo Swift/SwiftUI, y por su proceso de conversión particular: parte de los pesos MLX en 4 bits del modelo original, los expande a 16 bits y los vuelve a cuantizar en GGUF, lo que introduce una perdida adicional de precision frente a la version MLX.

La informacion disponible indica que el modelo esta orientado a generacion de texto y codigo conversacional, con soporte documentado para ejecucion directa en Ollama y otras aplicaciones GGUF en Mac, Windows y Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct; no se detallan capas ni dimensiones) |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base; el build MLX en 4 bits es el origen de la conversion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parametros del equipo Qwen. Viperfish Sunlight adapta ese modelo base hacia tareas de generacion de codigo Swift y SwiftUI, tal como reflejan las etiquetas del repositorio (swift, swiftui, code). No se publican en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino ni si se emplearon metodos como RLHF o DPO.

La innovacion tecnica mas destacable de esta publicacion es el proceso de conversion a GGUF: el modelo liberado originalmente es un build MLX en 4 bits, y los archivos GGUF se generaron expandiendo esos pesos de 4 bits a 16 bits y volviendolos a cuantizar. Como consecuencia, el propio autor advierte que Q8_0 no puede superar al release MLX y que Q4_K_M pierde algo mas de calidad. El pipeline es de generacion de texto (text-generation) y conversacional.

## Capacidades

- Generacion de codigo en Swift y SwiftUI, nicho principal del ajuste fino.
- Generacion de texto y respuestas conversacionales en ingles.
- Uso como asistente de programacion en tareas de codigo de un solo turno y multiturno.
- Ejecucion local en Ollama, llama.cpp, LM Studio y otras aplicaciones compatibles con GGUF.
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles documentado.
- Capacidades de vision o audio: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no documentado en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de vistas en SwiftUI: el modelo se usa dentro de editores o asistentes locales para generar estructuras de vistas, modifiers y componentes SwiftUI en proyectos Xcode, aprovechando su ajuste especifico en este framework.
- Prototipado rapido de apps para macOS, iOS, watchOS y visionOS: permite crear bosquejos de pantallas y logicas de interfaz desde una descripcion en lenguaje natural en un portatil con Apple Silicon, sin depender de servicios en la nube.
- Asistencia en tareas de CI para proyectos Swift: integrado via Ollama o llama.cpp en scripts que generan o corrigen fragmentos de codigo Swift y verifican su compilacion, util como primer filtro antes de la revision humana.
- Formacion y aprendizaje de SwiftUI: al ser un modelo de 1,5B ejecutable en equipos modestos, sirve para entornos educativos donde se quiere un asistente offline que explique APIs y genere ejemplos de codigo.
- Migracion y refactorizacion de codigo UIKit a SwiftUI: pese a sus limitaciones, puede proponer equivalentes declarativos de patrones imperativos, que el desarrollador revisa y compila.
- Despliegue offline en entornos con restricciones de red o privacidad: empresas que no pueden enviar codigo a APIs externas pueden ejecutar el modelo en local con cuantizacion Q4_K_M (0,99 GB) en portatiles o estaciones de trabajo.
- Evaluacion de modelos pequenos de codigo: como base reproducible en experimentos de investigacion sobre ajuste fino de modelos de 1,5B en lenguajes poco representados, junto con el banco viperfish-bench del autor.

## Benchmarks y rendimiento

El autor publica resultados sobre viperfish-bench, un conjunto de 60 tareas SwiftUI evaluadas por compilacion (type-check) con decodificacion greedy. Los datos disponibles comparan el build MLX con el modelo base y una verificacion parcial del build Q4_K_M en Ollama:

| Evaluacion | Base (Qwen2.5-Coder-1.5B) | Viperfish Sunlight MLX | Viperfish Sunlight Q4_K_M (GGUF) |
|---|---|---|---|
| viperfish-bench completo (60 tareas SwiftUI) | 16/60 | 31/60 | No disponible (solo se ejecuto sobre MLX) |
| Subconjunto de 20 tareas SwiftUI (Ollama, greedy) | 10/20 | 12/20 | 11/20 |
| HumanEval (Python) | 67,7% | 56,1% | No disponible |

Nota: HumanEval se midio sobre el build MLX, no sobre el GGUF. No hay resultados de MMLU ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 0,99 GB en disco y Q8_0 ocupa 1,65 GB; el requisito de memoria en ejecucion sera del orden de esos tamanos mas la cache KV, que depende del contexto configurado (longitud de contexto no disponible).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente por tamano; modelos como RTX 3060, RTX 4060 o superiores lo ejecutan con holgura. En entornos de servidor, A100 o H100 son innecesarias para este tamano y resultan sobredimensionadas.
- Caben en GPU de consumo: si, en practicamente cualquier GPU consumer reciente (RTX 20xx en adelante, integradas con suficiente memoria compartida) y en Apple Silicon mediante Metal o MLX.
- Opciones de despliegue: Ollama (`ollama run hf.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF:Q4_K_M`), llama.cpp, LM Studio y otras aplicaciones compatibles con GGUF; en Apple Silicon existe ademas la version MLX del modelo base.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish Sunlight 1.5B (GGUF) | 1,5B | No disponible | 31/60 en viperfish-bench (MLX); 11/20 en subconjunto Q4_K_M | Apache-2.0 | Hugging Face (GGUF y MLX) |
| Qwen2.5-Coder-1.5B-Instruct (modelo base) | 1,5B | No disponible en la informacion | 16/60 en viperfish-bench; HumanEval 67,7% | Apache-2.0 | Hugging Face, muy extendido |
| Viperfish Twilight 4B (GGUF) | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face (mencionado por el autor como alternativa mayor) |

La comparativa muestra el compromiso tipico del ajuste fino: mejora sustancial en tareas SwiftUI (31/60 frente a 16/60 del base en MLX) a costa de degradar Python (HumanEval 56,1% frente a 67,7%). La cuantizacion GGUF Q4_K_M anade una pequena perdida adicional (11/20 frente a 12/20 en el subconjunto de 20 tareas).

## Limitaciones y advertencias

- Regresion en Python: HumanEval cae de 67,7% (base) a 56,1% (MLX), por lo que no es recomendable como asistente general de Python.
- Perdida por la conversion: los pesos GGUF se obtuvieron expandiendo el build MLX de 4 bits a 16 bits y recuantizando; Q8_0 no puede igualar al MLX y Q4_K_M pierde calidad adicional.
- Errores de modelo pequeno: con 1,5B de parametros comete errores e inventa APIs; el autor recomienda compilar y revisar todo el codigo generado.
- Formato de salida: a veces omite el bloque de codigo final (code fence).
- Idioma: solo se documenta ingles; no hay soporte multilingue declarado, en particular para castellano.
- Alucinaciones: riesgo inherente en modelos de este tamano, especialmente en APIs de SwiftUI poco frecuentes.
- Licencia: Apache-2.0 permite uso comercial, pero el credito del modelo base corresponde al equipo Qwen; conviene conservar las atribuciones.
- Contexto: la longitud de contexto no esta publicada en la informacion disponible, lo que dificulta planificar usos con ventanas largas.
- Evaluacion del GGUF incompleta: solo se verifico Q4_K_M en 20 de las 60 tareas de viperfish-bench; no hay datos completos del build GGUF.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Repository en Hugging Face: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF
- Modelo base Viperfish Sunlight 1.5B (MLX): https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Alternativa mayor Viperfish Twilight 4B GGUF: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-GGUF
- Modelo original Qwen2.5-Coder-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Benchmark viperfish-bench: https://github.com/viperdevAI/viperfish-bench
