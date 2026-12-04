# p-hoep/jevma-4-E2B-it-8bit

## Resumen

Jevma-4-E2B-it-8bit es la variante cuantizada a 8 bits (mediante bitsandbytes) de Jevma-4-E2B-it, un modelo de decisión probabilística desarrollado por el usuario p-hoep. Se construye podando el modelo multimodal google/gemma-4-E2B-it (licencia Apache 2.0) hasta conservar únicamente el decodificador de texto Gemma4TextModel, y se le acopla una cabeza de decisión MLP de dos capas en float32 (1536 → 512 → 10) que aplica enmascaramiento dinámico de logits sobre un conjunto de 2 a 10 opciones. El resultado es un modelo de "System 1" (Jev) de pasada única, orientado a clasificación y toma de decisiones probabilística de baja latencia.

El modelo no es un generador de texto conversacional: su salida es una distribución de probabilidad sobre opciones discretas, calibrada para tareas de decisión. Esta versión de 8 bits mantiene el rendimiento del original en bf16 en los conjuntos JevBench original y hard (81,94 % y 41,44 % de accuracy respectivamente) con una huella en disco de 6,91 GB y 7,50 GB de VRAM, a costa de un aumento notable de latencia (322,8 ms p50 frente a 73,0 ms en bf16 sobre una GPU L4).

Con 4.629.519.651 parámetros totales y licencia Apache 2.0, resulta relevante para pipelines de decisión automatizada donde se requiere calibración probabilística (ECE de 0,0709 en el conjunto original) y salida estructurada estricta, no para generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma4TextModel podado) + cabeza de decisión MLP float32 (1536 → 512 → 10) |
| Parametros totales | 4.629.519.651 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (bitsandbytes); existen variantes 4-bit, bf16, MLX 4/8-bit y ONNX Q4 en la familia |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye decision_head.safetensors en float32 |

## Arquitectura y entrenamiento

La arquitectura parte de google/gemma-4-E2B-it, un modelo de la familia Gemma 4, del que se elimina la torre multimodal y se conserva un decodificador de texto de 35 capas (variante L35). Sobre la representación del decodificador se añade una cabeza de decisión MLP de dos capas en float32 (1536 → 512 → 10) con enmascaramiento dinámico de logits que permite manejar entre 2 y 10 opciones por consulta. El modelo se distribuye en 8 bits con bitsandbytes, mientras la cabeza de decisión permanece sin cuantizar para preservar la calibración.

El ajuste se realizó sobre el corpus SargeDev/jev-distill-corpus-v3, un conjunto de destilación orientado a decisiones probabilísticas. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es el enfoque de pasada única con calibración explícita (medida mediante Expected Calibration Error) y enmascaramiento dinámico de opciones, en lugar de generación autoregresiva de la respuesta.

## Capacidades

- Clasificación y toma de decisiones probabilística sobre un conjunto discreto de 2 a 10 opciones.
- Salida calibrada con probabilidades por opción (evaluada con ECE y Brier score).
- Razonamiento probabilístico de pasada única ("System 1"), sin cadena de pensamiento explícita.
- Cumplimiento estricto de esquema: 0 fallos y 100 % de validez de esquema estricto en las 231 tareas públicas de JevBench.
- Soporte de enmascaramiento dinámico de logits para restringir el espacio de opciones válidas.
- Capacidades multilingües: solo inglés.
- No soporta generación de texto libre, tool calling ni razonamiento multi-paso agéntico de forma nativa.
- Integración como microservicio FastAPI con endpoint nativo /v1/systemone para JevBench.

## Casos de uso

- Triaje de incidentes en producción: dado un contexto operativo (por ejemplo, CPU al 100 % y pool de conexiones agotado), el modelo elige entre acciones predefinidas (failover, reinicio, silenciar alertas) con una distribución de probabilidad que permite umbralizar la automatización.
- Enrutamiento de tickets de soporte: clasificar cada incidencia en una de varias colas o niveles de severidad, aprovechando la calibración para derivar a revisión humana cuando la confianza es baja.
- Decisión en pipelines de CI/CD: seleccionar entre acciones de despliegue (rollback, promoción, pausa) a partir de métricas y logs, con baja latencia adecuada para bucles automatizados.
- Moderación y clasificación de contenido: asignar categorías discretas a textos con salida estructurada y probabilidades interpretables.
- Sistemas de recomendación de acción en asistentes operativos: elegir la siguiente acción entre un conjunto acotado de comandos o respuestas, con enmascaramiento dinámico según el estado del sistema.
- Evaluación de políticas de decisión: usar el modelo como componente de referencia calibrado en experimentos de investigación sobre toma de decisiones bajo incertidumbre, gracias a sus métricas ECE y Brier publicadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre JevBench Public:

| Conjunto | Tareas | Accuracy | ECE | Brier |
|---|---|---|---|---|
| JevBench easy | 48 | 0,9792 | 0,115 | no disponible |
| JevBench original | 72 | 0,8194 | 0,0709 | no disponible |
| JevBench hard | 111 | 0,4144 | no disponible | no disponible |

Comparativa interna de la familia L35 publicada en la model card:

| Variante | Disco (GB) | easy Acc | easy ECE | original Acc | original ECE | hard Acc | hard Brier | p50 original (ms) |
|---|---|---|---|---|---|---|---|---|
| L35 bf16 (L4) | 8,65 | 100,00 % | 0,1285 | 81,94 % | 0,0988 | 41,44 % | 0,7299 | 73,0 |
| L35 8-bit (L4) | 6,91 | 97,92 % | 0,1150 | 81,94 % | 0,0709 | 41,44 % | 0,7219 | 322,8 |
| L35 4-bit (L4) | 6,06 | 100,00 % | 0,1438 | 77,78 % | 0,1371 | 36,04 % | 0,7566 | 117,8 |
| L35 MLX 4-bit (Mac) | 2,46 | 100,00 % | 0,1629 | 81,94 % | 0,1507 | 39,64 % | 0,7175 | 572,1 |
| L35 MLX 8-bit (Mac) | 4,61 | 100,00 % | 0,1290 | 81,94 % | 0,1004 | 36,94 % | 0,7591 | 1638,5 |

## Requisitos de hardware

- VRAM estimada: 7,50 GB para la variante 8-bit según la model card.
- GPU recomendadas: NVIDIA L4 (mediciones oficiales), RTX 5090 (referencia para la variante L25), A100/H100 para mayor throughput.
- Cabe en GPU de consumo con al menos 8 GB de VRAM; la variante MLX 4-bit de la familia (2,46 GB) es apta para Apple Silicon.
- Opciones de despliegue: loader propio jevmma.py, microservicio FastAPI incluido (serve.py), transformers con bitsandbytes; no se documenta soporte nativo de vLLM, llama.cpp ni Ollama.
- Latencia: 322,8 ms p50 en el conjunto original sobre L4 para esta variante 8-bit; 73,0 ms en bf16 sobre el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jevma-4-E2B-it-8bit | 4,63 B | no disponible | Decisión probabilística calibrada | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it (bf16) | 4,63 B | no disponible | Decisión probabilística calibrada | Apache 2.0 | Hugging Face |
| jevma-4-E2B-it-4bit | 4,63 B | no disponible | Decisión probabilística calibrada | Apache 2.0 | Hugging Face |
| google/gemma-4-E2B-it | no disponible | no disponible | Modelo multimodal generativo base | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación se limita a variantes de la propia familia y al modelo base.

## Limitaciones y advertencias

- Modelo especializado en decisión sobre opciones discretas; no es adecuado para generación de texto libre ni conversación.
- Solo soporta inglés.
- Rendimiento limitado en tareas difíciles: accuracy de 41,44 % en JevBench hard.
- La cuantización 8-bit degrada la calibración en el conjunto easy (ECE 0,115 frente a 0,1285 en bf16) y reduce la accuracy de 100 % a 97,92 %, aunque mejora el ECE en el conjunto original.
- Latencia notablemente superior a bf16 (322,8 ms frente a 73,0 ms p50 en L4), lo que puede ser crítico en bucles de baja latencia.
- Los resultados de benchmarks están declarados por el autor y no verificados.
- Requiere el loader propio y la cabeza de decisión en float32; el pipeline genérico text-classification de transformers no es suficiente.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de clasificación cerrada, el riesgo se traslada a una elección incorrecta entre opciones.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base google/gemma-4-E2B-it.
- Longitud de contexto no documentada; conviene validar el comportamiento con contextos largos antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/p-hoep/jevma-4-E2B-it-8bit
- Modelo base (bf16): https://huggingface.co/p-hoep/jevma-4-E2B-it
- Variante 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-4bit
- Variante MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-4bit
- Variante MLX 8-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-MLX-8bit
- Variante L25 recomendada: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25
- Variante L25 MLX 4-bit: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-MLX-4bit
- Variante L25 ONNX Q4: https://huggingface.co/p-hoep/jevma-4-E2B-it-L25-ONNX-Q4
- Modelo base original: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio GitHub: https://github.com/P-Hoep/Jevmma-2b
- Demo en HF Space: https://huggingface.co/spaces/p-hoep/jevma-playground
- Demo en Cloudflare: https://jevma-playground.pages.dev
- Repositorio JevBench: https://github.com/fstandhartinger/jevbench
- Todos los modelos Jevma: https://huggingface.co/p-hoep
