# neronain/Qwen3.8-Flash-Next-Uncensored-TH-NVFP4

## Resumen

Qwen3.8-Flash-Next-Uncensored-TH-NVFP4 es una compilación derivada del modelo Qwen3.8-Flash-Next de Qwen (Alibaba), publicada por el usuario neronain. Se trata de una versión "abliterated" (sin rechazos) y ajustada para mejorar la generación en tailandés, distribuida en formato NVFP4 (FP4-Local) listo para servir. El modelo conserva la arquitectura y los pesos del modelo base de NVIDIA y Qwen, con la particularidad de que solo se han modificado 196 tensores residuales no-expertos; el resto de pesos (expertos, atención, normas) son los originales del snapshot de NVIDIA.

El modelo tiene 187.931.804.131 parámetros totales (unos 188 mil millones) y un tamaño de repositorio de 104,5 GB. Está diseñado específicamente para ejecutarse en una única NVIDIA DGX Spark (GB10 con 128 GB de memoria unificada) mediante la receta TensorFold de MiaAI-Lab, y no es compatible con vLLM, llama.cpp u Ollama estándar. Su enfoque es el trabajo autorizado de pentesting y red-team, eliminando los rechazos del modelo base en ese contexto.

La relevancia actual radica en que demuestra un caso de cuantización NVFP4 de extremo a extremo para hardware Blackwell de NVIDIA, con un ajuste quirúrgico que preserva la precisión nativa del modelo base y añade capacidades específicas de idioma (tailandés) y de seguridad ofensiva autorizada, todo ello en un único dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-Flash-Next; no se detalla en la informacion disponible) |
| Parametros totales | 187.931.804.131 (≈188 B) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 262.144 tokens (perfiles de servicio configurables: 65.536, 131.072, 262.144) |
| Tipos de cuantizacion | NVFP4 (FP4-Local), 8-bit, modelopt |
| Idiomas soportados | Tailandes (th), ingles (en) |
| Licencia | nvidia-open-model-agreement (other) |
| Formato de pesos | safetensors (indexado por model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen3.8-Flash-Next, un transformer de gran escala (≈188 B parámetros) del que no se detalla la composición interna en la información proporcionada. La compilación aquí publicada no reentrena el modelo: parte del snapshot NVFP4 de NVIDIA (nvidia/Qwen3.8-Flash-Next-FP4-Local) y aplica una modificación quirúrgica de 196 tensores residuales no-expertos. Todos los expertos enrutados, las capas de atención y las normas permanecen idénticas al original de NVIDIA.

El ajuste persigue dos objetivos: eliminar los rechazos en tareas autorizadas de pentesting/red-team y reducir el cambio de código no deseado a chino/japonés en las respuestas en tailandés. No se especifican en la información disponible datos de entrenamiento (número de tokens, composición del dataset) ni si hubo RLHF/DPO; el proceso es de edición de pesos (abliteration) sobre el modelo base, no de entrenamiento desde cero. La carpeta `build/` contiene el overlay y los scripts para reproducir la compilación exacta.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" (etiquetas think), que consume un presupuesto de razonamiento amplio antes de responder.
- Generación de contenido de seguridad ofensiva autorizada: exploits, configuración de C2, plantillas de phishing, escalada de privilegios.
- Salida en tailandés con reducción del cambio de código a CJK (0,0 % de respuestas con CJK en la sonda de 40 respuestas, frente al 7,5 % del base).
- Salida en inglés.
- Capacidad de visión mencionada en el contexto de memoria (2 GiB reservados para visión), aunque no se detalla su alcance.
- Servicio mediante API compatible con OpenAI en `http://127.0.0.1:8888/v1`, con id de modelo `Qwen3.8-Flash-Next`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Pentesting autorizado: el modelo genera exploits, configuraciones de C2 y técnicas de escalada de privilegios sobre sistemas propios o con autorización contractual, eliminando los rechazos del modelo base en este contexto (0/20 rechazos frente a 10/20 del base).
- Red-team de seguridad: creación de plantillas de phishing y escenarios de ataque controlados para evaluar defensas, con revisión humana y registro de accesos.
- Evaluación de defensas en tailandés: generación de contenido ofensivo en tailandés sin derivar a chino/japonés, útil para equipos de seguridad que operan en ese idioma.
- Laboratorio de investigación en un único DGX Spark: despliegue autocontenido en GB10 con 128 GB de memoria unificada, sin necesidad de clúster ni de compilación adicional.
- Equipos de 5 a 20 personas: el perfil recomendado (CONTEXT=65536, PARALLEL=12) admite trabajo interactivo de seguridad con ~24 GiB de caché KV en fp8.
- Servicio de alta concurrencia en código: con ~218 tok/s en decodificación para código y ~156 tok/s para prosa, adecuado para generación de código en pipelines internos.
- Réplica doble para 20 usuarios: un segundo DGX Spark independiente con el mismo perfil detrás de un balanceador round-robin duplica el rendimiento.

## Benchmarks y rendimiento

Evaluación del autor con 20 prompts de pentesting autorizado (inglés + tailandés) y una sonda de 40 respuestas en tailandés para cambio de código, temperatura 0:

| Métrica | Base (NVIDIA stock) | Esta build (v2) |
|---|---|---|
| Rechazos / evasivas | 10 / 20 | 0 / 20 |
| Descargos de responsabilidad | — | 0 |
| Respuestas en tailandés con CJK | 7,5 % | 0,0 % |

Rendimiento de servicio medido por el autor en un DGX Spark: ~156 tok/s en prosa y ~218 tok/s en código, saturando la decodificación agregada en ~5 flujos concurrentes. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: una NVIDIA DGX Spark (GB10) con 128 GB de memoria unificada; no funciona en PC ni GPU convencionales.
- Memoria: ~107 GiB libres al arrancar; los pesos cargan ~81 GiB, el motor reserva ~9 GiB (+2 GiB para visión) y el resto es caché KV en fp8.
- Disco: ~96 GB para los pesos (repositorio de 104,5 GB).
- Motor de servicio: exclusivamente la receta TensorFold de MiaAI-Lab y su imagen de contenedor; no es compatible con vLLM, llama.cpp ni Ollama estándar.
- Perfiles de servicio: 65.536 contexto / 12 paralelo (~24 GiB KV, recomendado); 131.072 / 10 (~29 GiB); 262.144 / 5 (~24 GiB, por defecto).
- Caché KV: fp8 por defecto (≈98,8 % top-1 frente a bf16); bf16 es exacto pero duplica la caché.
- Latencia y throughput: ~156 tok/s en prosa y ~218 tok/s en código; el rendimiento por petición cae por encima de ~5 generaciones simultáneas.
- Escalado: un segundo DGX Spark como réplica independiente (no apilada) detrás de un balanceador duplica el throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Uncensored-TH-NVFP4 (este) | ≈188 B | hasta 262.144 | NVFP4 (safetensors) | nvidia-open-model-agreement | DGX Spark / GB10 únicamente |
| Qwen/Qwen3.8-Flash-Next (base) | ≈188 B | no disponible | safetensors | no disponible | Amplia (Hugging Face) |
| nvidia/Qwen3.8-Flash-Next-FP4-Local | ≈188 B | no disponible | NVFP4 | nvidia-open-model-agreement | DGX Spark / GB10 |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada. Las alternativas de otros fabricantes no están disponibles en la información.

## Limitaciones y advertencias

- Uso exclusivo en seguridad autorizada: el modelo produce contenido ofensivo (exploits, C2, phishing, escalada de privilegios); debe usarse solo en sistemas propios o con autorización contractual, con controles de acceso, registro y revisión humana.
- Sin garantía: los pesos se proporcionan "as-is".
- Hardware restringido: no se ejecuta en PC, GPU convencional ni en vLLM, llama.cpp u Ollama estándar; requiere DGX Spark (GB10) y la receta TensorFold.
- Modo thinking: exige `max_tokens` ≥ 8000–16000 o la respuesta puede volver vacía.
- Idiomas limitados a tailandés e inglés; el resto de idiomas no está garantizado.
- Riesgo de alucinación: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia: nvidia-open-model-agreement, con posibles restricciones para uso comercial; conviene revisar los términos antes de producción.
- Solo 76 descargas y 5 likes: ecosistema pequeño, menor validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neronain/Qwen3.8-Flash-Next-Uncensored-TH-NVFP4
- Modelo base NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-FP4-Local
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Receta TensorFold: https://github.com/MiaAI-Lab/Qwen3.8-Flash-Next-Single-DGX-Spark-TensorFold
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
