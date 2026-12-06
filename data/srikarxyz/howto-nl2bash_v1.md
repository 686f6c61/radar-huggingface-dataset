# srikarxyz/howto-nl2bash_v1

## Resumen

howto-nl2bash_v1 es un ajuste fino supervisado (SFT) del modelo base SmolLM3-3B-Base de Hugging Face, publicado por el usuario srikarxyz. Su objetivo es transformar instrucciones en lenguaje natural del tipo "how do I..." en comandos de shell (bash), un caso de uso concreto de traducción de intenciones a comandos. El modelo conserva la arquitectura y el tamaño del base, con 3.075.098.624 parámetros totales, y se distribuye bajo licencia MIT.

El ajuste se realizó con LoRA (r=256, alpha=256, all-linear) fusionado en los pesos del modelo base, usando SFT con pérdida únicamente sobre la completación y el dataset srikarxyz/nl2bash_v1. Al estar construido sobre SmolLM3-3B-Base, hereda el contexto largo y la arquitectura transformer del base, aunque la model card no detalla estos datos. La relevancia actual radica en su especialización: un modelo pequeño que cabe en hardware modesto y que aborda la conversión de lenguaje natural a bash, útil para asistentes de terminal y automatización ligera.

Es importante señalar que el modelo es de 3B parámetros y el propio autor advierte de que las salidas pueden ser inexactas. No hay información publicada sobre idiomas soportados, benchmarks ni detalles del dataset de entrenamiento más allá de su identificador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de SmolLM3-3B-Base; detalles no disponibles) |
| Parametros totales | 3.075.098.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó max length 1024 con packing) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se puede cuantizar a GGUF/AWQ con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de SmolLM3-3B-Base y se ajusta mediante SFT con LoRA de rango 256, alpha 256 y adaptadores en todas las capas lineales, fusionados posteriormente en los pesos base. El entrenamiento usó pérdida solo sobre la completación (completion-only loss), 2 épocas, learning rate 1e-4, batch size 2 con acumulación de gradientes de 8, longitud máxima de 1024 con packing y precisión bf16. La pérdida final de entrenamiento fue de 0.179.

El dataset de ajuste es srikarxyz/nl2bash_v1, orientado a pares de instrucción en lenguaje natural y comando bash. No se especifica el número de tokens ni la composición del dataset. Las herramientas empleadas fueron TRL 0.23.1, Transformers 5.5.4, PyTorch 2.11.0, Datasets 4.3.0 y Tokenizers 0.22.2. No se menciona RLHF ni DPO, solo SFT.

## Capacidades

- Generación de comandos bash a partir de instrucciones en lenguaje natural ("how do I...").
- Generación de texto general, heredada del modelo base.
- Razonamiento básico y respuesta a instrucciones, limitado por el tamaño de 3B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles (no declaradas).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Asistente de terminal: el modelo recibe una pregunta como "how do I list files by size" y devuelve el comando `ls -lS`, adecuado para integrarse en un CLI o plugin de shell.
- Automatización de tareas de administración: generar comandos para operaciones habituales (copiar, mover, buscar, comprimir) a partir de descripciones en lenguaje natural, reduciendo la necesidad de recordar sintaxis.
- Educación y documentación: explicar o sugerir comandos bash en tutoriales interactivos, con la advertencia de verificar cada salida antes de ejecutarla.
- Generación de scripts en pipelines de CI/CD: producir fragmentos de shell para tareas de build o despliegue, siempre con revisión humana previa.
- Prototipado rápido en entornos con hardware limitado: al ser un modelo de 3B, puede ejecutarse en GPU de consumo y servir como base para experimentos de NL2Bash.
- Herramientas de ayuda integradas en editores o IDE: sugerir comandos bash mientras el usuario escribe una descripción de la tarea.
- Filtrado y preprocesado de datos: generar comandos para tareas de manipulación de ficheros y texto en flujos de trabajo de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 8-10 GB.
- En cuantización de 8 bits: alrededor de 3-4 GB; en 4 bits: alrededor de 2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para producción; RTX 4090, RTX 3090 o RTX 4080 para uso local en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16; en 4 bits puede caber en 4-6 GB.
- Opciones de despliegue: transformers (pipeline), vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| howto-nl2bash_v1 | 3,07B | no disponible | MIT | Especializado en NL2Bash, SFT sobre SmolLM3-3B-Base |
| SmolLM3-3B-Base | 3,07B | no disponible en la informacion | no disponible en la informacion | Modelo base generalista del que deriva |
| Alternativas NL2Bash de mayor tamano | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion |

No se dispone de datos de benchmarks que permitan comparar el rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo pequeño: el propio autor advierte de que las salidas pueden ser inexactas y deben verificarse antes de ejecutarlas.
- Riesgo de alucinación en comandos: un comando bash incorrecto puede ser destructivo; se recomienda revisión humana y entornos aislados.
- Sesgos: no documentados, pero heredados potencialmente del modelo base y del dataset de ajuste.
- Idiomas: no se declaran idiomas soportados; el ajuste parece orientado a instrucciones en inglés ("how do I...").
- Contexto: el entrenamiento usó longitud máxima de 1024 con packing; no se garantiza un contexto mayor en producción.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre la calidad o seguridad de las salidas.
- Sin datos de benchmarks ni evaluación formal publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srikarxyz/howto-nl2bash_v1
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM3-3B-Base
- Dataset de ajuste: https://huggingface.co/datasets/srikarxyz/nl2bash_v1
