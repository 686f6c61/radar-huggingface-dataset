# s3t4/LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF

## Resumen

LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF es una distribucion cuantizada en formato GGUF del checkpoint LFM3-1.7B-Indonesian-Distilled-v2, un ajuste fino del modelo LiquidAI/LFM3-1.7B (1.728.801.600 parametros) realizado por el autor s3t4 mediante destilacion de conocimiento multi-profesor. El objetivo es especializar un modelo pequeno de proposito general en indonesio, idioma escasamente cubierto por los modelos fundacionales de este tamano. Los profesores empleados son google/gemma-4-31B-it y Qwen/Qwen3.8-27B, de los que se generaron 4.892 registros SFT.

El modelo base LFM3-1.7B emplea una arquitectura tri-hibrida (combinacion de atencion y capas de estado) con una ventana de contexto declarada de 256K tokens. Esta distribucion GGUF anade calibracion con matriz de importancia (imatrix) especifica para indonesio, generada con un corpus de 400 KB procedente de CohereLabs/aya_dataset y AksaraLLM/aksara-sft-clean-v1 (100 fragmentos a 2048 tokens de contexto).

La relevancia practica reside en que ofrece un modelo compacto (1,26 GB en Q5_K_M) ejecutable en hardware de consumo, con mejoras medibles en IndoMMLU Bahasa Indonesia (+25,34 puntos porcentuales frente al base) y velocidades de generacion de 360,6 tok/s en A100-40GB. La licencia es lfm1.0, heredada del modelo base, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tri-hibrida (LFM3, combinacion de atencion y capas de estado) |
| Parametros totales | 1.728.801.600 (1,73B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (256K, segun model card) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, F16 (referencia) |
| Idiomas soportados | indonesio (id), ingles (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | GGUF (tambien existen pesos HF BF16 del checkpoint origen) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B de LiquidAI utiliza una arquitectura tri-hibrida que combina mecanismos de atencion con capas de estado, disenada para reducir el coste computacional en contextos largos frente a un transformer denso convencional. Sobre ese checkpoint se aplico un proceso de destilacion de conocimiento multi-profesor: el profesor A (google/gemma-4-31B-it) aporto 1.942 registros de chat general y lengua indonesia, mientras que el profesor B (Qwen/Qwen3.8-27B) aporto 2.600 registros de conocimiento general, razonamiento causal, instrucciones en escritura Aksara y datos de replay en ingles. El dataset SFT final contiene 4.892 filas y esta publicado de forma independiente.

La cuantizacion se realizo con el flujo estandar de llama.cpp (convert_hf_to_gguf.py, llama-imatrix y llama-quantize). La matriz de importancia se genero con un corpus de calibracion indonesio de 400 KB (100 fragmentos a 2048 tokens) extraido de CohereLabs/aya_dataset y AksaraLLM/aksara-sft-clean-v1. No se documenta en la informacion disponible el uso de RLHF o DPO; el entrenamiento descrito es exclusivamente SFT por destilacion.

## Capacidades

- Generacion de texto conversacional en indonesio e ingles.
- Razonamiento causal y conocimiento general en indonesio, reforzado por el profesor Qwen3.8-27B.
- Comprension de inferencia causal en indonesio, medida mediante XCOPA-ID (71,20% en Q5_K_M).
- Conocimiento academico en indonesio, medido mediante IndoMMLU en las categorias Bahasa Indonesia y Pengetahuan Umum.
- Procesamiento de instrucciones en escritura Aksara (incluido en el dataset de destilacion).
- Modo de razonamiento desactivable: la evaluacion se realizo con enable_thinking=False, lo que implica soporte de etiquetas think en la plantilla de chat (chat_template.jinja incluida en el repo).
- Compatibilidad con llama.cpp, Ollama, LM Studio y AnythingLLM.
- No se documenta soporte de tool calling, function calling, vision, audio ni capacidades de agente multi-paso en la informacion disponible.

## Casos de uso

- Atencion al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno en indonesio con un contexto declarado de 256K tokens, suficiente para incorporar historial extenso o documentacion de producto sin truncar.
- Clasificacion y respuesta a preguntas academicas: con un 50,67% en IndoMMLU Bahasa Indonesia, es util para asistentes educativos de bajo coste que respondan preguntas de conocimiento general en indonesio en dispositivos locales.
- Inferencia causal en texto indonesio: el 71,20% en XCOPA-ID lo hace adecuado para tareas de comprension lectora y razonamiento sobre relaciones causa-efecto en corpus indonesios.
- Despliegue en hardware de consumo: con 1,10 GB en Q4_K_M y 367,3 tok/s de generacion, puede ejecutarse en portatiles sin GPU dedicada mediante Ollama o llama.cpp para prototipos y demos offline.
- Traduccion y adaptacion de contenido id-en: al soportar ambos idiomas y haberse entrenado con datos de replay en ingles, sirve para tareas de reescritura y adaptacion de contenido entre ambos idiomas.
- Procesamiento por lotes de bajo coste: la velocidad de prefill (14.737,9 tok/s en Q5_K_M sobre A100) permite procesar grandes volumenes de texto indonesio en pipelines batch economicos.
- Base para ajuste fino posterior: al publicarse el dataset de destilacion y los pesos GGUF, sirve como punto de partida para especializaciones adicionales en indonesio.

## Benchmarks y rendimiento

Evaluacion zero-shot sobre 1.100 preguntas bloqueadas (300 IndoMMLU Bahasa Indonesia, 300 IndoMMLU Pengetahuan Umum, 500 XCOPA-ID), sin solapamiento con el entrenamiento:

| Variante | IndoMMLU BI | IndoMMLU Umum | XCOPA-ID | Combinado | Media macro |
|---|---|---|---|---|---|
| LiquidAI/LFM3-1.7B (base) | 25,33% | 26,00% | 58,60% | 40,64% | 36,64% |
| SFT only | 36,33% | 33,33% | 58,40% | 45,55% | 42,69% |
| v1 destilado (Gemma-4-12B, BF16) | 47,00% | 46,67% | 75,40% | 59,82% | 56,36% |
| v2 multi-profesor (BF16) | 49,33% | 44,00% | 69,80% | 57,18% | 54,38% |
| v2 GGUF F16 | 49,33% | 43,33% | 69,20% | 56,73% | 53,96% |
| v2 GGUF Q8_0 | 50,00% | 44,00% | 68,80% | 56,91% | 54,27% |
| v2 GGUF Q6_K (imatrix) | 48,67% | 43,67% | 69,20% | 56,64% | 53,84% |
| v2 GGUF Q5_K_M (imatrix) | 50,67% | 44,33% | 71,20% | 58,27% | 55,40% |
| v2 GGUF Q4_K_M (imatrix) | 46,33% | 42,00% | 71,40% | 56,55% | 53,24% |

Rendimiento y compresion (llama-bench sobre A100-40GB):

| Variante | Tamano | Compresion | pp512 (tok/s) | tg128 (tok/s) | Latencia media | Concordancia vs F16 |
|---|---|---|---|---|---|---|
| v2 F16 | 3,47 GB | 1,00x | 27.780,4 | 258,3 | 21,99 ms/q | 100,00% |
| v2 Q8_0 | 1,85 GB | 1,88x | 15.838,1 | 309,2 | 26,18 ms/q | 97,55% |
| v2 Q6_K (imatrix) | 1,43 GB | 2,43x | 14.439,6 | 350,6 | 27,02 ms/q | 96,45% |
| v2 Q5_K_M (imatrix) | 1,26 GB | 2,75x | 14.737,9 | 360,6 | 26,52 ms/q | 91,09% |
| v2 Q4_K_M (imatrix) | 1,10 GB | 3,15x | 15.298,2 | 367,3 | 26,15 ms/q | 82,91% |

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,5-2,0 GB para Q4_K_M (1,10 GB de pesos mas overhead de contexto), 1,7-2,2 GB para Q5_K_M, 2,0-2,5 GB para Q6_K y 2,5-3,0 GB para Q8_0.
- GPU recomendadas: A100-40GB para los datos de rendimiento publicados (360,6 tok/s en Q5_K_M); cualquier GPU consumer con 4 GB o mas de VRAM es suficiente para las cuantizaciones Q4_K_M y Q5_K_M.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y equivalentes; tambien en CPU pura o iGPU con suficiente RAM.
- Opciones de despliegue: llama.cpp (llama-server), Ollama, LM Studio y AnythingLLM, segun los tags y la model card.
- Latencia y throughput: 360,6 tok/s de generacion y 14.737,9 tok/s de prefill en Q5_K_M sobre A100-40GB; 367,3 tok/s y 15.298,2 tok/s respectivamente en Q4_K_M. La latencia media por pregunta ronda los 26 ms en todas las cuantizaciones evaluadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IndoMMLU BI | XCOPA-ID | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (v2 Q5_K_M) | 1,73B | 256K | 50,67% | 71,20% | lfm1.0 | GGUF en HF |
| LFM3-1.7B-Indonesian v1 (destilado Gemma-4-12B) | 1,73B | 256K | 47,00% | 75,40% | lfm1.0 | GGUF en HF |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | 25,33% | 58,60% | lfm1.0 | HF y GGUF |
| LFM3-1.7B-Indonesian SFT only | 1,73B | 256K | 36,33% | 58,40% | lfm1.0 | HF |

La comparativa se limita a variantes del mismo linaje porque la informacion disponible no incluye datos de modelos de otros autores con caracteristicas equivalentes. Destaca que v1 supera a v2 en XCOPA-ID (75,40% frente a 71,20%) y en IndoMMLU Umum (46,67% frente a 44,33%), mientras que v2 gana en IndoMMLU Bahasa Indonesia (50,67% frente a 47,00%).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse sobre destilaciones de Gemma-4 y Qwen3.8, puede heredar sesgos de ambos profesores.
- Riesgo de alucinacion: el modelo base obtiene un 26,00% en IndoMMLU Umum, y aunque la destilacion lo eleva al 44,33%, sigue siendo un rendimiento bajo en conocimiento factual; no es fiable como fuente de hechos sin verificacion.
- Limitaciones de idioma: solo indonesio e ingles; no se garantiza un comportamiento correcto en otros idiomas.
- Limitaciones de contexto: aunque la model card declara 256K tokens, no se aportan mediciones de rendimiento mas alla de 2048 tokens de calibracion; el rendimiento en contextos muy largos no esta verificado.
- Restricciones de licencia: la licencia lfm1.0 del modelo base puede imponer condiciones al uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- Caveat de cuantizacion: Q4_K_M presenta solo un 82,91% de concordancia con F16 y menor recall factual; para tareas sensibles a la precision conviene usar Q5_K_M o superior.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s3t4/LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF
- Dataset de destilacion: https://huggingface.co/datasets/s3t4/LFM3-Indonesian-Multi-Teacher-Distill-v2-Dataset
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Profesor A (Gemma-4-31B-it): https://huggingface.co/google/gemma-4-31B-it
- Profesor B (Qwen3.8-27B): https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset IndoMMLU: https://huggingface.co/datasets/indolem/IndoMMLU
- Dataset XCOPA: https://huggingface.co/datasets/cambridgeltl/xcopa
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Aksara SFT: https://huggingface.co/datasets/AksaraLLM/aksara-sft-clean-v1
- Version v1 del modelo: https://huggingface.co/s3t4/LFM3-1.7B-Gemma-4-12B-Distill-Indonesian-GGUF
