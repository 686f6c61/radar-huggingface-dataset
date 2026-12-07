# Xylolabs/Llama-3.2-3B-MLX-8bit

## Resumen

Llama-3.2-3B-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo meta-llama/Llama-3.2-3B, publicada por Xylolabs. Su propósito es ofrecer una versión del modelo de 3.200 millones de parámetros ejecutable de forma eficiente en Apple Silicon mediante el framework MLX de Apple, manteniendo una fidelidad muy alta respecto al modelo original en BF16. No es un modelo nuevo ni un fine-tuning: es un artefacto de compresión pensado para inferencia local en Mac.

El modelo base Llama 3.2 3B es un transformer decoder-only de Meta con 3.212.749.824 parámetros, entrenado con una ventana de contexto de 128K tokens (la model card de esta cuantización documenta despliegue a 32K en configuraciones de memoria unificada de 16 GB en adelante). La cuantización emplea cuantización afín de 8 bits con grupo de tamaño 64 y mantiene normas, escalas y sesgos en BF16, lo que limita la degradación a una divergencia KL media de 0,001035 frente a la referencia BF16.

La relevancia de esta ficha es práctica: permite a desarrolladores que trabajan en macOS desplegar un modelo de 3B con calidad casi idéntica al original ocupando 3,41 GB de disco, sin GPU dedicada. El autor publica además una variante de 4 bits calibrada con OBS para quienes priorizan tamaño sobre fidelidad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en MLX |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K documentado en la model card para despliegue en Apple Silicon (modelo base: 128K) |
| Tipos de cuantización | 8 bits afín, grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible en la información proporcionada |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (MLX), librería mlx |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama 3.2 3B de Meta: un transformer decoder-only con atención por grupos (GQA), activación SwiGLU y normalización RMSNorm, entrenado originalmente por Meta con datos multilingües y ajuste por instrucciones. Esta publicación no entrena el modelo: aplica cuantización post-entrenamiento en el ecosistema MLX.

La innovación técnica de esta ficha reside en el esquema de cuantización. Se usa cuantización afín de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos para preservar precisión numérica. El autor reporta métricas de fidelidad frente a la referencia BF16 sobre WikiText-2 y prosa reservada: divergencia KL media de 0,001035 y 0,001092 respectivamente, con acuerdo top-1 del 97,68 % y 97,64 %. La variante de 4 bits del mismo autor, calibrada con OBS (Optimal Brain Surgeon) y Hessiana, baja a KL de 0,0359 y acuerdo top-1 del 90,18 %, lo que ilustra la diferencia de fidelidad entre ambas compresiones.

## Capacidades

- Generación de texto autoregresiva en inglés y otros idiomas del modelo base (la lista concreta no está documentada en esta ficha).
- Razonamiento de propósito general y respuesta a instrucciones heredadas del Llama 3.2 3B.
- Generación de código y tareas básicas de programación, limitadas por el tamaño de 3B parámetros.
- Capacidad de seguir instrucciones multi-turno dentro de la ventana de contexto desplegada (32K documentados).
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de CUDA.
- Compatibilidad con el ecosistema `mlx_lm` para generación, chat y evaluación.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio para esta cuantización.

## Casos de uso

- Prototipado local en macOS: un desarrollador puede ejecutar `mlx_lm.generate` con este modelo en un MacBook Air de 16 GB para validar prompts y flujos antes de desplegar en infraestructura mayor, gracias a los 3,41 GB de peso y la ventana de 32K.
- Asistentes de escritorio offline: aplicaciones nativas de macOS que requieren privacidad total pueden integrar el modelo vía MLX y procesar texto sin enviar datos a la nube.
- Generación de borradores y resúmenes: tareas de redacción asistida donde la fidelidad al modelo BF16 (KL ~0,001) garantiza que la salida sea prácticamente indistinguible de la del Llama 3.2 3B original.
- Evaluación comparativa de cuantizaciones: investigadores que estudian el impacto de la compresión pueden usar este artefacto junto a la variante de 4 bits del mismo autor para medir la relación tamaño-calidad en MLX.
- Educación y experimentación: entornos docentes con hardware Apple pueden desplegar un modelo de 3B cuantizado sin GPU dedicada, con contexto suficiente para ejercicios de RAG ligero.
- Backend de baja latencia en edge: servicios locales o embebidos en Mac mini que necesitan generación de texto con contexto medio y sin acelerador NVIDIA.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a la referencia BF16, publicadas por el autor:

| Cuantización | Tamaño | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 3,41 GB | 0,001035 | 97,68 % | 0,001092 | 97,64 % |
| Xylolabs MLX 4-bit (OBS) | 1,85 GB | 0,035929 | 90,18 % | 0,036630 | 88,92 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 3,41 GB de pesos en 8 bits; con overhead de contexto y runtime, un equipo de 16 GB de memoria unificada es suficiente para 32K de contexto según el autor.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en adelante). No aplica a GPU NVIDIA ni AMD en este formato.
- Cabe en consumer hardware: sí, en MacBook Air y Mac mini desde 16 GB de memoria unificada.
- Equipos documentados por el autor: MacBook Air/Mac mini (16 GB), MacBook Pro/Mac mini (24 GB), MacBook Pro (36 GB), MacBook Pro/Mac mini (48 GB), MacBook Pro/Mac Studio (64 GB), Mac Studio (128 GB), Mac Studio Ultra (256 GB), todos con 32K de contexto.
- Opciones de despliegue: `mlx_lm` (generación y chat), integración con MLX en Python. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3,21B | 32K (desplegado) | MLX safetensors 8-bit | llama3.2 | Hugging Face |
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3,21B | 32K (desplegado) | MLX safetensors 4-bit | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B | 3,21B | 128K | safetensors BF16 | llama3.2 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la información disponible; no se dispone de datos de rendimiento de tareas para comparar con otras familias de 3B.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda todos los sesgos y limitaciones del Llama 3.2 3B de Meta, incluidos los sesgos de sus datos de entrenamiento.
- Riesgo de alucinación propio de un modelo de 3B parámetros; no debe usarse como fuente de verdad sin verificación.
- La ventana de contexto documentada para despliegue es de 32K, inferior a los 128K del modelo base; planificar aplicaciones de contexto largo en consecuencia.
- La lista de idiomas soportados no está documentada en esta ficha; conviene validar el comportamiento multilingüe antes de producción.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta, que incluyen restricciones y obligaciones de atribución; revisar antes de desplegar.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no es portable a CUDA sin reconversión.
- El autor reporta métricas de fidelidad frente a BF16, pero no benchmarks de calidad de tareas; la calidad absoluta del modelo base debe evaluarse por separado.
- El repositorio tiene un volumen de descargas bajo (67) y ningún "like", lo que sugiere poca validación comunitaria; conviene verificar los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-8bit
- Variante de 4 bits del mismo autor: https://huggingface.co/Xylolabs/Llama-3.2-3B-MLX-4bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del autor: BENCHMARKS.md (enlazado desde la model card)
