# paopao-ai/Muse-Glimmer-30B

## Resumen

Muse Glimmer-30B es un modelo de lenguaje causal de aproximadamente 29.600 millones de parámetros desarrollado por Meta Superintelligence Lab, publicado bajo licencia Apache 2.0 en agosto de 2026. Se trata de un transformer causal denso con un codificador de percepción dedicado que acepta entradas intercaladas de texto e imagen, y está diseñado específicamente para tareas agénticas autónomas ejecutadas en hardware de consumo, sin necesidad de infraestructura en la nube ni acceso a red.

El modelo se presenta como un destilado de Muse Spark y combina razonamiento multi-paso, uso fiable de herramientas, recuperación ante fallos y comprensión multimodal en un único modelo. Emplea una arquitectura de atención con patrón repetido [local, local, local, global], ventana deslizante de 2048 tokens, atención con compuertas y GQA con ratio 16:1. Su contexto supera los 131.072 tokens y su vocabulario alcanza los 202.048 tokens.

Su relevancia actual radica en que está optimizado para despliegue local: con cuantización de 4 bits el modelo de lenguaje ocupa menos de 20 GB, lo que permite ejecutarlo en GPUs de 24 o 32 GB junto con la caché KV, el codificador de percepción y un modelo borrador de decodificación especulativa. Además, incluye un mecanismo de decodificación especulativa basado en DFlash que acelera la generación entre 1,5x y 3,1x según el hardware.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye el codificador de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072+ tokens |
| Tipos de cuantizacion | Full precision, K-Quant-Dynamic (32 GB VRAM), K-Quant-17GB (24 GB VRAM) |
| Idiomas soportados | Más de 100 idiomas en entrenamiento (lista específica no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

Muse Glimmer-30B es un transformer causal denso de 52 capas con dimensión oculta de 6656, FFN de tipo SwiGLU con dimensión intermedia de 19.968, y 32 cabezas de consulta frente a 2 cabezas KV (GQA con ratio 16:1), con dimensión de cabeza de 128. La atención sigue un patrón repetido [local, local, local, global] con ventana deslizante de 2048 tokens, atención con compuertas y codificación posicional RoPE (θ = 500.000) aplicada solo en las capas locales. El codificador de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, anchura 1536 y tamaño de parche 14, con hasta 4.096 tokens visuales por imagen. El vocabulario es de 202.048 tokens (200.000 BPE más 2.048 especiales).

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados y enriquecidos por redes de proveedores externos y personal de Meta. El corte de conocimiento es el 4 de enero de 2026. El modelo se destila a partir de Muse Spark y se entrena y evalúa en capacidades agénticas: finalización de tareas de extremo a extremo, uso fiable de herramientas, razonamiento multi-paso, recuperación ante fallos y comprensión multimodal. Incluye un modelo borrador de decodificación especulativa basado en DFlash (5 capas, tamaño de bloque 16, atención de ventana deslizante de 2048 en todas las capas, 32 cabezas de consulta y 8 KV, longitud de secuencia 131.072, capas de características ocultas uniformes en las capas {1, 13, 25, 37, 49} de 52) que predice bloques de 16 tokens en una sola pasada. No se especifica en la información disponible el número de tokens de entrenamiento ni si se aplicaron RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso sobre horizontes largos, con planes coherentes en flujos de trabajo extensos.
- Comprensión multimodal de entrada: acepta texto e imágenes intercaladas (capturas de pantalla, gráficos, documentos) mediante el codificador de percepción; la salida es solo texto.
- Uso fiable de herramientas y function calling con esquemas precisos a lo largo de flujos extendidos.
- Recuperación ante fallos: diagnostica errores de llamadas a herramientas y reintenta en lugar de detenerse.
- Compatibilidad con scaffolds agénticos como OpenClaw, Hermes Agent y otros patrones de orquestación.
- Esfuerzo de razonamiento controlable: permite seleccionar distintos niveles de razonamiento según el equilibrio calidad/velocidad.
- Capacidades multilingües: entrenado con datos de más de 100 idiomas.
- Decodificación especulativa integrada mediante el modelo borrador DFlash.
- Finalización de tareas agénticas de extremo a extremo en benchmarks como DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench.

## Casos de uso

- Agentes autónomos locales: el modelo puede ejecutar tareas de extremo a extremo en un portátil o estación de trabajo con GPU de 24-32 GB, sin conexión a la nube, gestionando planes multi-paso y llamadas a herramientas con esquemas precisos.
- Automatización de soporte técnico con herramientas: al soportar function calling y recuperación ante fallos, puede consultar APIs internas, reintentar llamadas fallidas y resolver solicitudes multi-turno de principio a fin.
- Interpretación de documentos y capturas: gracias al codificador de percepción y a los hasta 4.096 tokens visuales por imagen, puede leer gráficos, documentos escaneados y capturas de pantalla dentro de un flujo conversacional.
- Depuración y escritura de código en pipelines: su evaluación en SWE-Bench y su compatibilidad con scaffolds agénticos permiten integrarlo en flujos de CI/CD para escribir, depurar y corregir código de forma iterativa.
- Búsqueda profunda y síntesis de información: su rendimiento en DeepSearch QA lo hace adecuado para agentes que resuelven consultas complejas con múltiples pasos de búsqueda y razonamiento.
- Asistentes multilingües: con entrenamiento en más de 100 idiomas y contexto de 131.072+ tokens, puede gestionar conversaciones largas y documentación multilingüe en un mismo hilo.
- Despliegue en hardware de consumo: con la cuantización K-Quant-17GB y el borrador DFlash cuantizado, puede ofrecer conversación fluida e interacción agéntica en tiempo real en una RTX 5090 o en un MacBook M4/M5 Max.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card menciona evaluación en DeepSearch QA, MCP-Atlas, τ3-Bench y SWE-Bench, pero no proporciona las puntuaciones.

Sí se incluyen datos de degradación por cuantización y de velocidad de generación:

| Configuracion | Degradacion media (15 benchmarks) | Hardware objetivo |
|---|---|---|
| Full precision | - | 64 GB VRAM |
| K-Quant-Dynamic | 0,2% | 32 GB VRAM |
| K-Quant-17GB | 1,0% | 24 GB VRAM |

| GPU | Sin especulacion (tok/s) | Con DFlash (tok/s) | Aceleracion |
|---|---|---|---|
| Nvidia RTX 5090 | 74,9 | 233,4 | 3,1x |
| Apple M4 Max | 23,7 | 37,8 | 1,5x |
| Apple M5 Max | 26,6 | 50,2 | 1,8x |

Mediciones con tamaño de lote 1 y decodificación greedy.

## Requisitos de hardware

- VRAM estimada: 64 GB para precisión completa; 32 GB para K-Quant-Dynamic; 24 GB para K-Quant-17GB (el modelo de lenguaje cuantizado a 4 bits ocupa menos de 20 GB, dejando margen para caché KV, codificador de percepción y borrador).
- GPU recomendadas: Nvidia RTX 5090 (medida oficial), Apple M4 Max y M5 Max (medidas oficiales); para precisión completa se requiere un envelope de 64 GB de VRAM.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB y 32 GB con las cuantizaciones K-Quant-17GB y K-Quant-Dynamic respectivamente.
- Opciones de despliegue: librería transformers (formato safetensors); la información disponible no detalla soporte explícito para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 233,4 tok/s en RTX 5090 con DFlash (3,1x sobre 74,9 tok/s sin especulación); 37,8 tok/s en M4 Max y 50,2 tok/s en M5 Max con DFlash.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (mismo tamaño o misma tarea) con los que contrastar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datos públicos, de terceros y de productos de Meta, puede heredar sesgos presentes en esas fuentes.
- Riesgo de alucinación: no se cuantifica en la model card; como modelo generativo, puede producir contenido incorrecto, especialmente en tareas de razonamiento largo o uso de herramientas.
- Limitaciones de contexto o idioma: aunque el contexto supera los 131.072 tokens y se entrena en más de 100 idiomas, no se especifica la lista de idiomas ni la calidad por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los términos de la licencia y de los datos de terceros subyacentes.
- Caveats para producción: la degradación por cuantización es del 0,2% (K-Quant-Dynamic) y del 1,0% (K-Quant-17GB) de media en 15 benchmarks; conviene validar en el dominio concreto. El rendimiento medido es con lote 1 y decodificación greedy, por lo que el throughput en producción con lotes mayores puede diferir. La salida es solo texto, aunque la entrada admita imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/paopao-ai/Muse-Glimmer-30B
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper de DFlash: https://arxiv.org/abs/2602.06036
- Paper adicional referenciado (arxiv:2610.24628): https://arxiv.org/abs/2610.24628
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
