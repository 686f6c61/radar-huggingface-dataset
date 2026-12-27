# Sor0ush/domvox-qwen3.5-0.8b-onnx

## Resumen

domvox Qwen3.5-0.8B ONNX es una version ajustada y cuantizada del modelo base Qwen3.5-0.8B, publicada por el usuario Sor0ush. El modelo se ha entrenado mediante LoRA SFT (con perdida calculada solo en la secuencia de respuesta y con el modo de razonamiento desactivado, segun la model card) sobre un conjunto de datos denominado domvox-traces, con el objetivo de narrar de forma consciente de la estructura tablas HTML y formulas matematicas.

Se distribuye como paquete ONNX en cuantizacion q4f16, con 512,43 MB de bundle (por debajo de un limite de 850 MB orientado a uso en navegador). El repo indica una arquitectura qwen3_5_text, es decir, un backbone exclusivamente de texto sin torre de vision. Esto lo hace relevante para aplicaciones de lectura automatica (Read-Aloud) que se ejecuten integramente en el navegador mediante transformers.js y WebGPU, sin depender de servidores.

El modelo cuenta con 0,8 mil millones de parametros, esta licenciado bajo Apache 2.0 y su uso practico se centra en generar texto conversacional a partir de contenido estructurado, no en tareas generales de alta complejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de solo texto (variante qwen3_5_text, sin torre de vision) |
| Parametros totales | 0,8 mil millones (segun el nombre y el modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (4 bits, ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (bundle de 512,43 MB; adaptador LoRA en la rama lora-adapter) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un backbone de texto de 0,8 mil millones de parametros. Sobre el se ha aplicado ajuste fino con LoRA y SFT con perdida calculada unicamente sobre la secuencia de completado (completion-only loss) y con la opcion enable_thinking desactivada, de modo que las respuestas se generan sin modo de razonamiento explicito.

El entrenamiento utilizo 1.220 filas de entrenamiento y 152 de validacion del conjunto domvox-traces, completando 228 pasos. La perdida de entrenamiento final fue 0,41315 y la de evaluacion 0,4661. El resultado se exporto a ONNX en cuantizacion q4f16 para su ejecucion en navegador con transformers.js y WebGPU, con un bundle de 512,43 MB que respeta el limite de 850,0 MB.

## Capacidades

- Generacion de texto conversacional de solo texto (sin vision, sin audio).
- Narracion con conciencia de estructura de tablas HTML (table-to-speech).
- Narracion de formulas matematicas (math-to-speech).
- Ajuste especifico para lectura automatica (Read-Aloud) sobre DOM estructurado.
- Ejecucion completamente en navegador mediante transformers.js y WebGPU.
- Modo de razonamiento desactivado durante el entrenamiento; no se documentan capacidades avanzadas de tool calling ni de agentes.
- Capacidades multilingues: no disponible.

## Casos de uso

- Lectura automatica de tablas en paginas web: el modelo transforma el contenido estructurado de una tabla HTML en locucion natural y ordenada por filas y columnas, manteniendo la relacion entre cabeceras y celdas.
- Accesibilidad para personas con discapacidad visual: integrado en un navegador, permite narrar contenido tabular o matematico complejo sin enviar datos a un servidor, gracias a la ejecucion local en ONNX.
- Narracion de formulas matematicas en documentacion tecnica: convierte expresiones matematicas de una pagina en texto hablado inteligible, util en entornos educativos.
- Asistentes de lectura en linea dentro de plataformas web: clubs de lectura en linea, cursos sobre contenido y portales de datos pueden incorporar un boton de lectura que funciona en el propio navegador.
- Aplicaciones educativas para tablas y algebra: alumnos que revisan ejercicios en una pagina reciben una explicacion hablada generada a partir del DOM, sin instalacion de extensiones pesadas.
- Prototipos de narracion conversacional para contenido estructurado: desarrolladores que quieran probar interacciones de voz sobre tablas y formulas con un modelo ligero y de codigo abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos de entrenamiento reportados por el autor: perdida de entrenamiento final 0,41315 y perdida de evaluacion 0,4661 sobre 1.220 filas de entrenamiento y 152 de validacion, tras 228 pasos.

## Requisitos de hardware

- Inferencia en navegador con WebGPU y transformers.js; el bundle ONNX ocupa 512,43 MB.
- Consumo de memoria estimado para el modelo cuantizado q4f16: aproximadamente 0,5-0,7 GB de pesos, mas el overhead del runtime de navegador.
- GPU recomendadas: no disponible de forma especifica; al ser un modelo de 0,8 mil millones en q4f16 cabe en GPU integradas y consumer de gama media y alta con WebGPU (por ejemplo, RTX 3060 o superiores).
- Cabe en GPU consumer: si, al ser un modelo de 0,8 mil millones cuantizado a 4 bits.
- Opciones de despliegue: transformers.js en navegador con WebGPU; el formato ONNX no es directamente compatible con ollama, llama.cpp ni vLLM en su forma actual.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion/Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| domvox Qwen3.5-0.8B ONNX | 0,8 mil millones | no disponible | q4f16 / ONNX | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8 mil millones | no disponible | pesos originales | Apache 2.0 | Hugging Face |
| no disponible | - | - | - | - | - |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo especializado en narracion de tablas HTML y formulas matematicas; su rendimiento en tareas generales no esta documentado.
- Perdida de evaluacion de 0,4661 frente a 0,41315 de entrenamiento: puede existir sobreajuste al conjunto domvox-traces.
- No se especifican idiomas soportados, por lo que el comportamiento multilingue es incierto.
- No se ha publicado la longitud de contexto.
- Licencia Apache 2.0: permite uso comercial con atribucion y avisos de licencia; no obstante, el modelo base Qwen3.5-0.8B tambien debe cumplir su propia licencia.
- El ajuste se realizo con LoRA SFT y sin modo de razonamiento, por lo que no se recomienda como modelo de razonamiento complejo.
- Uso en navegador limitado por la disponibilidad de WebGPU en el navegador del usuario.
- El adaptador LoRA esta en la rama lora-adapter; su uso requiere acceso a esa rama.

## Enlaces

- Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-onnx
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Biblioteca de ejecucion: https://www.npmjs.com/package/@huggingface/transformers
