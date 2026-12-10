# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ6e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ6e es una cuantizacion mixta de precision del modelo LFM2.5-1.2B-Instruct-Thinking, un modelo de lenguaje de aproximadamente 1.170 millones de parametros desarrollado originalmente por Liquid AI dentro de la familia LFM2. Esta version concreta ha sido publicada por el usuario TiGa-RCE y esta orientada especificamente a la inferencia en Apple Silicon mediante la libreria MLX de Apple. El sufijo "Claude-High-Reasoning" sugiere un ajuste fino orientado a razonamiento extenso con etiquetas think, aunque no se dispone de documentacion que lo confirme.

El modelo resuelve el problema de ejecutar un LLM de razonamiento en hardware de consumo Apple con un peso de checkpoint de tan solo 0.913 GiB, gracias a una cuantizacion oQ de precision mixta (6.700 bits/peso de media) generada con oMLX v0.8.6rc1. Esto lo hace atractivo para prototipado local, asistentes embebidos y despliegues en portatiles Mac sin GPU dedicada.

Es relevante ahora porque combina tres tendencias: modelos pequenos con capacidad de razonamiento explicito, cuantizacion de precision mixta que preserva capas sensibles en 8 bits y BF16, y el ecosistema MLX que permite aprovechar la memoria unificada de los chips Apple. Sin embargo, la informacion publicada es muy escasa: no hay model card del modelo base, ni benchmarks, ni licencia declarada en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (familia LFM2 de Liquid AI; presumiblemente transformer, sin confirmar) |
| Parametros totales | 1.170.340.608 (1.170B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ mixta: affine 6-bit group 64 (90.044% de pesos), affine 8-bit group 64 (9.945%), BF16 (0.011%); media efectiva 6.700 bits/peso |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (MLX), cuantizacion oQ |
| Tamano del checkpoint | 0.980 GB / 0.913 GiB |
| Libreria de inferencia | MLX |
| Fecha de publicacion | 2026-12-09 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LFM2.5-1.2B-Instruct-Thinking. Por el nombre se infiere que pertenece a la familia LFM2 (Liquid Foundation Models 2) de Liquid AI, pero no se confirma si emplea un transformer clasico, una arquitectura hibrida con capas convolucionales o un diseno tipo SSM. Tampoco se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO o ajuste supervisado. El sufijo "Claude-High-Reasoning" sugiere un ajuste adicional orientado a cadenas de razonamiento largas con etiquetas think, pero no hay evidencia publicada de ello.

La innovacion tecnica documentada se limita al proceso de cuantizacion. El checkpoint se genero con oQ (oMLX v0.8.6rc1), un esquema de cuantizacion de precision mixta que asigna 6 bits con grupo de 64 a la mayoria de las matrices (90.044% de los pesos logicos), reserva 8 bits para un 9.945% de los pesos (probablemente capas sensibles como embeddings o proyecciones de atencion) y mantiene un 0.011% en BF16. El resultado es un checkpoint de 0.913 GiB con una media de 6.700 bits/peso, lo que reduce el uso de memoria aproximadamente un 58% respecto a un checkpoint BF16 equivalente.

## Capacidades

- Generacion de texto en espanol e ingles presumiblemente, aunque los idiomas no estan declarados oficialmente.
- Razonamiento explicito con etiquetas think, segun indica el nombre del modelo.
- Instrucciones de seguimiento (sufijo Instruct), aunque no se detalla el formato de prompt.
- Razonamiento multi-paso y cadenas de pensamiento largas, segun el sufijo High-Reasoning.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmadas.
- Vision o audio: no disponibles.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Prototipado local en Mac: el checkpoint de 0.913 GiB permite cargar el modelo en un MacBook con 8 GB de memoria unificada y ejecutar inferencia con MLX sin GPU dedicada, ideal para experimentar con razonamiento antes de escalar a modelos mayores.
- Asistente de razonamiento en el dispositivo: al ser un modelo pequeno con modo thinking, puede emplearse para tareas de analisis paso a paso (descomposicion de problemas, explicaciones) en aplicaciones de escritorio que no pueden enviar datos a la nube.
- Generacion de codigo asistida en local: integrable en editores o scripts de CLI mediante MLX para autocompletado y explicacion de fragmentos, siempre que se valide su calidad real con benchmarks propios.
- Educacion y tutoria: el modo de razonamiento permite mostrar al usuario la cadena de pasos intermedios, util en herramientas de aprendizaje de matematicas o logica.
- Evaluacion de cuantizacion: sirve como referencia practica para comparar el impacto de oQ 6.700 bits frente al modelo base BF16 en tareas de razonamiento, midiendo degradacion de calidad.
- Filtrado y clasificacion de texto: con 1.170B de parametros y bajo consumo de memoria, puede desplegarse en pipelines de preprocesamiento para etiquetado o resumen de documentos cortos.
- Base para ajuste fino ligero: al ser un checkpoint pequeno y en safetensors, es viable aplicar LoRA o QLoRA sobre el en Apple Silicon para dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: aproximadamente 0.913 GiB para los pesos; con overhead de MLX y KV cache, se estima un consumo de 1.5-2.5 GB en funcion de la longitud de contexto (no confirmado).
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada de 8 GB o superior.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada. No esta pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm, oMLX. No es compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion de formato.
- Latencia y throughput: no disponibles. En un M2 con 16 GB se espera decodificacion de decenas de tokens por segundo para un modelo de este tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-mlx-oQ6e (este) | 1.170B | No disponible | MLX safetensors | No disponible | Hugging Face, 0 descargas |
| LFM2.5-1.2B-Instruct-Thinking (base) | 1.170B | No disponible | Probablemente safetensors | No disponible | Referenciado en el nombre, no localizado en la busqueda |
| Qwen2.5-1.5B-Instruct | 1.54B | 32.768 | safetensors, GGUF | Apache 2.0 | Ampliamente disponible |
| Llama-3.2-1B-Instruct | 1.24B | 131.072 | safetensors, GGUF | Llama 3.2 Community License | Ampliamente disponible |

La comparativa con Qwen2.5-1.5B y Llama-3.2-1B es orientativa por tamano; no se dispone de datos de rendimiento del modelo evaluado para comparar calidad.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, lo que impide determinar si el uso comercial esta permitido. Debe consultarse la licencia del modelo base LFM2.5-1.2B-Instruct-Thinking antes de cualquier despliegue en produccion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-09), por lo que no hay validacion de la comunidad ni evidencia de calidad.
- No se documentan sesgos, comportamiento multilingue ni riesgos de alucinacion especificos. Como todo LLM de 1.170B, la tasa de alucinacion en tareas factuales es previsiblemente alta.
- La cuantizacion a 6.700 bits/peso puede degradar el razonamiento de cadena larga respecto al modelo base; no hay evaluacion publicada del impacto.
- El formato MLX limita el despliegue a hardware Apple; no es portable a CUDA ni a CPU generica sin conversion.
- No se especifica la longitud de contexto soportada, dato critico para planificar el uso en produccion.
- El nombre "Claude-High-Reasoning" no implica ninguna relacion con Anthropic ni con modelos Claude; parece una etiqueta descriptiva del ajuste de razonamiento.
- La model card no incluye formato de prompt ni plantilla de chat, por lo que el uso correcto de las etiquetas think requiere inspeccionar los ficheros del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ6e
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
- Libreria MLX de Apple: https://github.com/ml-explore/mlx
- Documentacion de mlx-lm: https://github.com/ml-explore/mlx-lm
- Liquid AI (familia LFM2): https://www.liquid.ai/
