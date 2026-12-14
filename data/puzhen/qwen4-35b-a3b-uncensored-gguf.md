# puzhen/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-GGUF es una versión cuantizada y "abliterada" (sin mecanismos de rechazo) del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario puzhen y derivada del trabajo de cuantización de AtomicChat. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí la denominación A3B), desarrollado originalmente por el equipo Qwen de Alibaba. La versión uncensored elimina las respuestas de rechazo mediante técnicas de abliteration, de modo que el modelo responde a instrucciones que el modelo original declinaría.

El repositorio contiene pesos en formato GGUF (para llama.cpp) junto con variantes en safetensors (BF16, FP8 y NVFP4), y está pensado para ejecución local en hardware de consumo. El pipeline declarado es image-text-to-text, lo que indica capacidades multimodales de entrada de imagen y texto. La licencia declarada es Apache 2.0.

La relevancia actual radica en que ofrece un modelo MoE de gran tamaño con contexto amplio y capacidades multimodales en un formato optimizado para inferencia local, aunque su naturaleza "uncensored" conlleva consideraciones éticas y de seguridad importantes para uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), según modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (según denominación del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (según denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AD-IQ2_XS, AD-IQ2_XXS, AD-IQ3_S y otras variantes GGUF (rango 23 GB a 60 GB); safetensors BF16, FP8, NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (BF16, FP8, NVFP4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de transformer con capas de mezcla de expertos (MoE), con 35.000 millones de parámetros totales de los que aproximadamente 3.000 millones se activan por token procesado. Esta configuración permite un rendimiento computacional cercano al de un modelo denso de 3B mientras se dispone de la capacidad representacional de un modelo de 35B. El pipeline image-text-to-text indica que el modelo acepta entradas multimodales de imagen y texto.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La variante uncensored se ha obtenido mediante abliteration, una técnica que identifica y neutraliza las direcciones en el espacio de activaciones asociadas a los comportamientos de rechazo, y se ha cuantizado con el método AD-IQ (Atomic Dynamic IQ) con tablas de importancia (imatrix). El autor menciona una Repair LoRA para la versión v6 que, según sus pruebas, reduce el uso de tokens de salida en un 19,1% y el tiempo de finalización en un 17,1% en ocho formatos evaluados.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): acepta imágenes como entrada junto con instrucciones textuales.
- Generación de código y matemáticas (capacidad esperada del modelo base, no verificada en la información disponible).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente.
- Multilingüismo: no disponible; el modelo base Qwen suele ser multilingüe, pero no se detalla en esta ficha.
- Modo "uncensored": responde a prompts que el modelo original rechazaría (en las pruebas del autor, el original rechazó 19 de 20 prompts dañinos y la variante uncensored no rechazó ninguno).
- Etiquetas think: no se mencionan en la información disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas con el modelo base para analizar sesgos y patrones de cumplimiento.
- Generación de contenido creativo sin restricciones temáticas: útil para escritura de ficción que aborde temas sensibles, donde el modelo original declinaría la petición.
- Procesamiento local de documentos con imágenes: al aceptar entrada image-text-to-text, puede extraer y resumir información de capturas, diagramas o documentos escaneados en un entorno local sin depender de APIs externas.
- Asistencia en tareas de red teaming: evaluación de la robustez de sistemas de moderación y filtros de contenido frente a un modelo que no rechaza instrucciones.
- Despliegue en hardware de consumo: las cuantizaciones de menor tamaño (desde 23 GB) permiten ejecución local en GPUs con VRAM limitada mediante llama.cpp, útil para prototipado sin infraestructura cloud.
- Análisis de conversaciones multi-turno con contexto amplio: adecuado para resumir hilos largos o mantener diálogos extendidos, siempre que se confirme la ventana de contexto del modelo base.
- Generación de código en entornos controlados: si el modelo base conserva sus capacidades de programación, puede integrarse en asistentes de desarrollo locales, aunque no hay confirmación de tool calling en esta variante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta métricas internas de eficiencia para la versión v6 con Repair LoRA: reducción del 19,1% en tokens de salida y del 17,1% en tiempo de finalización en ocho formatos GGUF. También reporta que el modelo original rechazó 19 de 20 prompts dañinos, mientras que la variante uncensored no rechazó ninguno de los 20 prompts dañinos ni de los 20 seguros.

## Requisitos de hardware

- VRAM estimada: las cuantizaciones GGUF van de 23 GB (AD-IQ2_XXS) a 60 GB (variantes de mayor precisión); los safetensors BF16 requieren aproximadamente 70 GB o más.
- GPU recomendadas: para cuantizaciones de 23-30 GB, una RTX 4090 (24 GB) puede ser insuficiente en el extremo inferior si se necesita contexto largo; se recomienda A100 40 GB, H100 o configuraciones multi-GPU para las variantes de mayor tamaño.
- Cabe en GPU de consumo: sí, en el rango de 23-30 GB con cuantizaciones agresivas (IQ2/IQ3) y contexto reducido; las variantes de 40-60 GB requieren GPUs profesionales o múltiples GPU.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF), Atomic Chat (aplicación recomendada por el autor), y presumiblemente vLLM y TGI para los safetensors (no confirmado en la información disponible).
- Latencia y throughput: no disponibles; el autor reporta mejoras relativas del 17,1% en tiempo de finalización con la Repair LoRA, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF y safetensors en HF |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | HF oficial |
| Qwen3.8-27B (referenciado por AtomicChat) | 27B | no disponible | no disponible | GGUF en HF |
| Otras variantes uncensored de Qwen | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Naturaleza uncensored: el modelo no aplica rechazos ante prompts dañinos, lo que lo hace inadecuado para aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad para esta variante.
- Sesgos conocidos: no documentados en la información disponible; la abliteration puede alterar el comportamiento del modelo de formas no evaluadas.
- Idiomas soportados: no especificados; no se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto: no disponible; debe verificarse en la documentación del modelo base antes de usarlo en tareas de contexto largo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el uso de un modelo uncensored puede contravenir políticas de plataformas y normativas locales; la responsabilidad legal recae en el desplegador.
- Recuento de parámetros sin verificar: el tamaño del repo (517,5 GB) y la denominación del modelo no garantizan las cifras de parámetros; no deben inferirse requisitos de VRAM a partir de ellos.
- Calidad de cuantización: las variantes IQ2 son muy agresivas y pueden degradar notablemente la calidad; se recomienda validar en la tarea concreta.

## Enlaces

- Hugging Face: https://huggingface.co/puzhen/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio original de cuantización (AtomicChat): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-qwen-4-35b-uncensored-locally
- Resultados de pruebas: https://huggingface.co/datasets/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF-public-metrics
- Aplicación Atomic Chat: https://atomic.chat/
- Repositorio GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X (Twitter): https://x.com/atomic_chat_hq
- API: https://aimlapi.com/lp/qwen4-35b-a3b-uncensored
