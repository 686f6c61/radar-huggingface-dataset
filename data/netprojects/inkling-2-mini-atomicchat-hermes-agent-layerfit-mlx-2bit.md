# netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2bit

## Resumen

Inkling 2 Mini AtomicChat Hermes Agent LayerFit MLX 2-bit es una distribución cuantizada a 2 bits en formato MLX del modelo Inkling 2 Mini, sobre el que se ha fusionado (merge) el adaptador LoRA Hermes Agent publicado por AtomicChat. El resultado lo empaqueta el usuario netprojects como un port listo para ejecutarse sobre Apple Silicon mediante la librería MLX, con un runner propio (`serve_text.py`) que expone una API local compatible con tool calling.

El modelo resuelve un problema muy concreto: permitir desplegar un modelo de aproximadamente 26.000 millones de parámetros en equipos con memoria unificada limitada (Mac con Apple Silicon), aplicando una cuantización agresiva de 2 bits combinada con una técnica de ajuste por capas denominada LayerFit, y conservando el comportamiento de agente conversacional que aporta el adaptador Hermes Agent de AtomicChat.

Es relevante para desarrolladores que quieren probar flujos de agentes con function calling en local sin GPU dedicada. No obstante, conviene subrayar que se trata de un artefacto derivado (un port de un merge de un LoRA sobre una base cuantizada), con documentación mínima, sin benchmarks publicados y sin garantías de calidad comparativa frente al modelo original. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Inkling 2, tag `inkling2_loop`); detalles internos no disponibles |
| Parámetros totales | 26.070.385.152 (≈26,07 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 2 bits (MLX); el adaptador original se entrenó sobre base de 4 bits de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 9,4 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Inkling 2 Mini más allá del tag `inkling2_loop`, que sugiere algún tipo de mecanismo recurrente o de bucle en capas, pero no se aportan especificaciones sobre número de capas, atención, cabezas o composición del dataset de preentrenamiento. Tampoco se documenta el proceso de alineación (RLHF, DPO u otros) del modelo original.

Lo que sí se describe es el pipeline de construcción de este artefacto concreto: se parte del modelo stock Inkling 2 Mini, se fusiona el adaptador LoRA `AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA` con un multiplicador externo de 0,5 (el valor usado por AtomicChat), y el resultado se transfiere al layout stock de NetProjects y se cuantiza a 2 bits en MLX con la técnica LayerFit. El adaptador original se entrenó sobre una base cuantizada a 4 bits de Unsloth, por lo que este build implica una transferencia de cuantización (de 4 a 2 bits) que puede introducir degradación adicional. Se excluyeron explícitamente los pesos de visión y de decodificación especulativa, de modo que el modelo es solo texto y no soporta speculative decoding.

## Capacidades

- Generación de texto conversacional en formato chat, heredado del adaptador Hermes Agent.
- Soporte de tool calling / function calling: el autor indica que el paquete pasó una prueba local de dos turnos con llamada a herramienta vía API.
- Comportamiento orientado a agentes (harness-adapter), pensado para integrarse en bucles de agente multi-turno.
- Ejecución nativa en Apple Silicon mediante MLX.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Sin visión: los pesos multimodales fueron excluidos.
- Sin decodificación especulativa: los pesos correspondientes también se excluyeron.

## Casos de uso

- Pruebas de agentes locales en Mac: el runner `serve_text.py` levanta una API en `127.0.0.1:8000` que permite validar flujos de tool calling en un entorno de desarrollo sin depender de servicios en la nube.
- Prototipado de asistentes conversacionales con memoria de conversación: al ser un modelo de chat con adaptador de agente, sirve para iterar sobre prompts de sistema y esquemas de herramientas antes de pasar a producción.
- Automatización de tareas de escritorio en Apple Silicon: integrable en scripts que necesiten un endpoint local compatible con OpenAI para clasificar, resumir o encadenar acciones.
- Evaluación de cuantización extrema: útil como banco de pruebas para medir cuánto degrada el paso a 2 bits frente a la base de 4 bits sobre la que se entrenó el LoRA.
- Desarrollo offline y con requisitos de privacidad: al ejecutarse en local, los datos no salen del equipo, lo que encaja en entornos con restricciones de confidencialidad.
- Integración en harness de agentes propios: el tag `harness-adapter` sugiere que está pensado para conectarse a frameworks de orquestación de agentes que consuman una API de chat con herramientas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se probaron el rendimiento del cliente Hermes Agent, la decodificación especulativa ni la calidad comparativa de tareas.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 9,4 GB en pesos a 2 bits; se necesita memoria adicional para el contexto y el runtime de MLX, por lo que un equipo con 16 GB de memoria unificada es el mínimo razonable y 24-32 GB ofrece margen.
- GPU recomendadas: Apple Silicon (series M1/M2/M3/M4, especialmente variantes Pro, Max y Ultra). No está pensado para GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: sí, en el sentido de que cabe en Mac con memoria unificada; no aplica a GPUs discretas de consumo por el formato MLX.
- Opciones de despliegue: MLX y MLX-VLM 0.8.2 con el runner incluido (`serve_text.py`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Inkling 2 Mini Hermes Agent LayerFit MLX 2-bit) | ≈26,07 mil millones | no disponible | MLX safetensors 2 bits | Apache 2.0 | Port de un merge LoRA, solo texto, Apple Silicon |
| AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA | no disponible | no disponible | LoRA (base 4 bits) | no disponible en la información | Adaptador original sin fusionar |
| Inkling 2 Mini (stock) | no disponible | no disponible | no disponible | no disponible en la información | Modelo base sin adaptador |

No se dispone de datos suficientes para comparar con alternativas de otros fabricantes en la misma categoría.

## Limitaciones y advertencias

- Artefacto derivado y no oficial: es un port de un merge de LoRA sobre una base cuantizada, no una publicación del equipo original de Inkling 2 Mini.
- Cuantización a 2 bits: pérdida de calidad esperable, agravada por el hecho de que el adaptador se entrenó sobre una base de 4 bits y aquí se transfiere a un layout distinto.
- Sin benchmarks: no hay evidencia publicada de calidad, por lo que no debe asumirse un rendimiento equiparable al modelo completo.
- Solo texto: sin visión ni decodificación especulativa.
- Idiomas no declarados: no se puede garantizar un comportamiento multilingüe correcto.
- Documentación mínima: el autor recomienda descargar los ficheros localmente y revisar el runner incluido antes de usarlo.
- Riesgo de alucinación: inherente a los modelos generativos y no cuantificado en esta ficha.
- Licencia Apache 2.0 declarada: permite uso comercial, pero conviene verificar los ficheros LICENSE y NOTICE incluidos, ya que las obligaciones de atribución de la base y del adaptador pueden no estar reflejadas en el metadato.
- Sin descargas ni likes: ecosistema de validación prácticamente nulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-2bit
- Adaptador base: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Revisión concreta del adaptador citada por el autor: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA/tree/9abe79568bf21dd60ca23ee98b8007c7b766fddc
- Librería MLX: https://github.com/ml-explore/mlx
- MLX-VLM: https://github.com/Blaizzy/mlx-vlm
