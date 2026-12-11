# rishikksh20/olmicro-275M-sft-instruct

## Resumen

OLMicro 275M SFT Instruct es un ajuste fino supervisado (SFT) de parámetros completos sobre el modelo base OLMicro de 275 millones de parámetros publicado por Ai2 (Allen Institute for AI). Lo desarrolla el usuario rishikksh20 y se distribuye en Hugging Face con licencia Apache 2.0. El modelo está orientado a instrucciones, razonamiento y llamada a herramientas, e incorpora una plantilla ChatML con marcas de protocolo de chat asignadas a ocho identificadores reservados del vocabulario.

Se trata de un checkpoint intermedio (paso 7.000 de entrenamiento, aproximadamente 0,69 épocas) pensado para experimentación con modelos pequeños de arquitectura híbrida. El interés principal reside en su tamano reducido (275 millones de parámetros, repositorio de 1,1 GB) y en que emplea una arquitectura híbrida con Gated DeltaNet, lo que lo convierte en un banco de pruebas accesible para estudiar decodificación eficiente y ajuste de instrucciones en modelos compactos.

Por su escala, no compite con modelos frontera: es relevante para quienes investigan el comportamiento de modelos pequenos en tareas agénticas, para despliegues en hardware muy limitado y para reproducir pipelines de SFT sobre bases abiertas de Ai2. La model card advierte de que es un checkpoint intermedio con limitaciones de formato y razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (kernel Flash Linear Attention 0.5.2) |
| Parametros totales | 275.493.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; originales en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `allenai/olmicro-275m-base` (revisión `04437a6ce781aa9fbd3063f74d372cf7e1999c06`) y conserva su arquitectura híbrida, que combina mecanismos de atención con capas Gated DeltaNet implementadas mediante los kernels de Flash Linear Attention 0.5.2. La model card menciona una caché de generación híbrida que se activa durante la inferencia. El ajuste se realizó con parámetros completos sobre 162.024 ejemplos retenidos (más 500 de validación) del dataset `rishikksh20/olmicro-hybrid-sft-200k-agentic`, con una mezcla de instrucciones, razonamiento y llamada a herramientas.

El entrenamiento usó una longitud máxima de secuencia de 4.096 tokens, batch efectivo de 16 ejemplos, optimizador 8-bit AdamW con tasa de aprendizaje pico de 1e-4 y decaimiento coseno, durante 7.000 pasos (aproximadamente 0,69 épocas). La pérdida se calculó solo sobre tokens del asistente, incluyendo los tramos de razonamiento etiquetados y las marcas de fin de turno. No se menciona RLHF ni DPO; es SFT puro. La plantilla ChatML asigna las marcas del protocolo de chat a ocho identificadores reservados del vocabulario y admite un mensaje de sistema explícito o el predeterminado de entrenamiento.

## Capacidades

- Generación de texto conversacional con plantilla ChatML y soporte de mensajes de sistema.
- Seguimiento de instrucciones, incluyendo tareas de razonamiento matemático sencillo (el ejemplo de la model card resuelve una ecuación lineal).
- Llamada a herramientas (tool calling), al haberse entrenado sobre un dataset con ejemplos agénticos.
- Modo de razonamiento opcional mediante el parámetro `enable_thinking`, que abre un bloque de pensamiento con etiquetas think; el modelo puede cerrarlo de inmediato o generar una traza más larga.
- Razonamiento multi-paso limitado, sujeto a las advertencias del autor sobre trazas incorrectas o repetitivas.
- Capacidades multilingües: no disponibles; la model card no documenta idiomas.
- Sin capacidades de visión ni audio.

## Casos de uso

- Experimentación académica con arquitecturas híbridas: sirve para estudiar el comportamiento de capas Gated DeltaNet y de la caché de generación híbrida en un modelo de 275M parámetros, con un coste de cómputo mínimo.
- Prototipado de asistentes conversacionales en local: con 1,1 GB de pesos en FP16, se puede desplegar en una GPU de consumo o incluso en CPU para validar flujos de chat con plantilla ChatML antes de escalar a modelos mayores.
- Pruebas de pipelines agénticos: al haberse entrenado con ejemplos de tool calling, permite validar el formato de llamadas a funciones y el parseo de respuestas en un entorno controlado y barato.
- Evaluación de modo de razonamiento: el parámetro `enable_thinking` permite comparar respuestas con y sin traza de pensamiento en tareas matemáticas simples, útil para investigar el efecto del razonamiento explícito en modelos pequenos.
- Generación de texto de bajo coste en entornos embebidos o con recursos muy limitados, donde un modelo de 275M cabe en memoria y ofrece latencia baja.
- Base para ajuste adicional: al ser un checkpoint intermedio con licencia Apache 2.0, sirve como punto de partida para SFT o DPO posteriores en dominios específicos sin restricciones comerciales.
- Docencia y demostraciones: su tamano permite ejecutar ejemplos completos de entrenamiento e inferencia en un portátil con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, los pesos ocupan aproximadamente 0,55 GB (275M parámetros × 2 bytes); con overhead de activaciones y caché, cabe holgadamente en 2 GB de VRAM. En FP32 serían unos 1,1 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema. También es viable en CPU para pruebas.
- Cabe en GPU de consumo: sí, en prácticamente todas las GPU discretas modernas e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Transformers (versión 5.12 a 5.15) con `trust_remote_code=True`, PyTorch 2.11 y Flash Linear Attention 0.5.2 para los kernels Gated DeltaNet. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; al requerir código personalizado, la integración con esos motores no está garantizada.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamano del modelo se espera latencia muy baja en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OLMicro 275M SFT Instruct | 275M | 4.096 | Apache 2.0 | Checkpoint intermedio de SFT sobre base híbrida de Ai2 |
| OLMicro 275M base (allenai) | 275M | no disponible | Apache 2.0 | Modelo base sin ajuste de instrucciones |
| SmolLM2-360M-Instruct (Hugging Face) | 360M | no disponible | Apache 2.0 | Alternativa compacta orientada a instrucciones |
| Qwen2.5-0.5B-Instruct | 500M | no disponible | Apache 2.0 | Modelo mayor, con mejor soporte de ecosistema |

La comparación con alternativas se limita a datos de tamano y licencia; no hay benchmarks publicados de este checkpoint que permitan comparar rendimiento de forma rigurosa.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 7.000, 0,69 épocas): el autor advierte de que puede fallar en requisitos exactos de formato y producir razonamientos incorrectos o repetitivos.
- En pruebas locales del autor, a veces devuelve la respuesta correcta con texto adicional y suele cerrar el bloque de pensamiento de inmediato ante prompts cortos.
- Riesgo de alucinación elevado por su escala reducida y por el ajuste limitado.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe fiable.
- Contexto limitado a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere `trust_remote_code=True` y versiones específicas de PyTorch, Transformers y Flash Linear Attention; la incompatibilidad de versiones puede romper la carga del modelo.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks y las advertencias del autor desaconsejan su uso en producción sin evaluación previa.
- No se documentan sesgos conocidos; al ser un modelo pequeno entrenado con un dataset específico, es probable que herede sesgos de esos datos, aunque no hay análisis publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rishikksh20/olmicro-275M-sft-instruct
- Modelo base de Ai2: https://huggingface.co/allenai/olmicro-275m-base
- Dataset de entrenamiento: https://huggingface.co/datasets/rishikksh20/olmicro-hybrid-sft-200k-agentic
