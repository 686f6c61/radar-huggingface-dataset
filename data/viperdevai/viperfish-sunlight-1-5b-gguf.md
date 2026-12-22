# viperdevAI/Viperfish-Sunlight-1.5B-GGUF

## Resumen

Viperfish-Sunlight-1.5B-GGUF es la distribucion en formato GGUF de Viperfish-Sunlight-1.5B, un ajuste fino de Qwen2.5-Coder-1.5B-Instruct orientado a la generacion de codigo Swift y SwiftUI. Lo publica el usuario viperdevAI y esta pensado para ejecutarse en Ollama, llama.cpp, LM Studio y otras aplicaciones compatibles con GGUF en macOS, Windows y Linux.

El modelo base tiene 1.543.714.304 parametros (aproximadamente 1,5B) y se distribuye bajo licencia Apache-2.0. El repositorio GGUF ocupa 2,6 GB e incluye dos cuantizaciones: Q4_K_M (0,99 GB) y Q8_0 (1,65 GB). Su relevancia practica radica en que permite generar codigo Swift/SwiftUI en equipos con recursos modestos, incluidos portatiles de consumo, sin depender de infraestructura en la nube.

La particularidad tecnica mas relevante es que los pesos GGUF derivan de una version MLX de 4 bits expandida a 16 bits y recuantizada, por lo que la calidad de las cuantizaciones GGUF no puede superar a la del release MLX original. El autor lo documenta explicitamente junto con una evaluacion parcial en su propio benchmark SwiftUI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-1.5B-Instruct); no se detalla configuracion interna en la informacion disponible |
| Parametros totales | 1.543.714.304 (aprox. 1,5B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (ambas en formato GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; el modelo base se publico originalmente en MLX 4 bits |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-1.5B-Instruct, una arquitectura transformer de 1,5B parametros especializada en codigo. El ajuste fino de viperdevAI se orienta especificamente a Swift y SwiftUI, segun la model card. No se proporcionan detalles sobre el dataset de ajuste fino, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

El proceso de conversion a GGUF es un punto critico para entender el rendimiento: el modelo liberado originalmente es una build MLX de 4 bits, y los archivos GGUF se generaron expandiendo esos pesos de 4 bits a 16 bits y recuantizandolos de nuevo. Como consecuencia, Q8_0 no puede igualar la calidad del release MLX y Q4_K_M pierde algo mas de precision. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de codigo Swift y SwiftUI, su especialidad principal.
- Generacion de texto conversacional en ingles.
- Generacion de codigo en otros lenguajes, aunque con rendimiento degradado respecto al modelo base (ver limitaciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles segun los metadatos.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Autocompletado y generacion de vistas SwiftUI en el editor: el modelo puede generar snippets de codigo SwiftUI directamente en herramientas locales compatibles con GGUF (Ollama, LM Studio), lo que permite asistencia de codigo sin enviar datos a la nube.
- Desarrollo de aplicaciones macOS/iOS en equipos de gama media: al ocupar 0,99 GB en Q4_K_M, cabe en portatiles con 8 GB de RAM y permite generar codigo Swift en local durante sesiones de desarrollo.
- Prototipado rapido de interfaces: dada su especializacion en SwiftUI, es util para generar estructuras iniciales de vistas, modificadores y jerarquias de layout que el desarrollador revisa y ajusta.
- Integracion en pipelines de CI/CD para comprobacion de codigo Swift: el modelo puede generar codigo de prueba o sugerencias que se validen con el compilador Swift, aprovechando que el benchmark del autor puntua por compilacion correcta.
- Educacion y aprendizaje de SwiftUI: sirve como asistente local para explicar o generar ejemplos de codigo en un entorno controlado y sin coste de API.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp u Ollama, el codigo fuente no sale de la maquina, lo que encaja en organizaciones con restricciones de confidencialidad.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye dos niveles de cuantizacion, lo que permite medir el compromiso entre tamano y calidad en un caso real de codigo Swift.

## Benchmarks y rendimiento

El autor publica resultados parciales en su propio benchmark `viperfish-bench` (60 tareas SwiftUI, decodificacion greedy, puntuacion por compilacion correcta). Solo se han ejecutado 20 de las 60 tareas sobre la build GGUF Q4_K_M:

| Modelo / build | Tareas evaluadas | Aciertos | Notas |
|---|---|---|---|
| Viperfish-Sunlight-1.5B-GGUF Q4_K_M | 20 de 60 | 11 de 20 | Evaluado en Ollama, greedy |
| Viperfish-Sunlight-1.5B (MLX) | 20 de 60 | 12 de 20 | Mismo subconjunto |
| Qwen2.5-Coder-1.5B-Instruct (base) | 20 de 60 | 10 de 20 | Mismo subconjunto |
| Viperfish-Sunlight-1.5B (MLX) | 60 de 60 | 31 de 60 | Run completo solo en MLX |
| Qwen2.5-Coder-1.5B-Instruct (base) | 60 de 60 | 16 de 60 | Run completo solo en MLX |

Dato adicional de la model card: en HumanEval, el ajuste fino empeora respecto al base, con 56,1% frente a 67,7% (medido sobre la build MLX). No se publican resultados de MMLU, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 1 GB para Q4_K_M (archivo de 0,99 GB) y 1,7 GB para Q8_0 (archivo de 1,65 GB), mas el overhead del runtime.
- GPU recomendadas: no se especifican; al ser un modelo de 1,5B, cualquier GPU con 2-4 GB de VRAM es suficiente. Funciona tambien en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, GTX 1650, Apple Silicon M1 o superior) y en CPU con 4-8 GB de RAM.
- Opciones de despliegue: Ollama (`ollama run hf.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF:Q4_K_M`), llama.cpp, LM Studio y cualquier aplicacion compatible con GGUF en macOS, Windows y Linux.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento SwiftUI (bench del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish-Sunlight-1.5B-GGUF (Q4_K_M) | 1,5B | no disponible | 11/20 en subconjunto de 20 tareas | Apache-2.0 | GGUF en Hugging Face, Ollama |
| Viperfish-Sunlight-1.5B (MLX) | 1,5B | no disponible | 12/20 en subconjunto; 31/60 completo | Apache-2.0 | MLX en Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | no disponible | 10/20 en subconjunto; 16/60 completo | Apache-2.0 | Hugging Face, GGUF oficiales |

La comparativa se limita a las tres variantes documentadas por el autor. No se dispone de datos comparativos frente a otros modelos de codigo de tamano similar (por ejemplo, CodeLlama o StarCoder) en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion en Python: HumanEval cae de 67,7% en el modelo base a 56,1% en el ajuste fino (medido en la build MLX), por lo que no es recomendable como asistente general de Python.
- Perdida adicional por recuantizacion: los GGUF derivan de una build MLX de 4 bits expandida a 16 bits y recuantizada, de modo que Q8_0 no alcanza la calidad del release MLX y Q4_K_M pierde algo mas.
- Errores de codigo y APIs inventadas: al ser un modelo de 1,5B, comete errores y puede inventar APIs; el autor recomienda compilar y revisar todo el codigo generado.
- Formato de salida: en ocasiones omite el bloque de codigo final (code fence).
- Idioma: solo ingles segun los metadatos; no hay soporte documentado de castellano.
- Contexto: no se documenta la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- Evaluacion limitada: el benchmark GGUF solo cubre 20 de 60 tareas y no se han publicado resultados en benchmarks estandar.
- Licencia: Apache-2.0 permite uso comercial, pero el credito del modelo base corresponde al equipo de Qwen.
- Sesgos conocidos: no se documentan en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF
- Modelo base (MLX): https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Benchmark del autor: https://github.com/viperdevAI/viperfish-bench
