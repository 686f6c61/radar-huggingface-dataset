# ulises-c/SocratesLM-31B-stage2b-QLoRA

## Resumen

SocratesLM-31B-stage2b-QLoRA es un adaptador LoRA entrenado con QLoRA sobre el modelo base google/gemma-4-31b-it, orientado a la generacion de respuestas docentes socraticas condicionadas por el estado del alumno. Lo desarrolla ulises-c en el marco del proyecto MELE, una reproduccion y extension del framework multiagente KELE de ensenanza socratica, dentro de la asignatura CSEN 346 (Natural Language Processing) de la Santa Clara University. El adaptador se entrena sobre los datasets SocratDataset-EN y SocratDataset (ingles y chino), con 77.202 registros de entrenamiento y 8.578 de evaluacion.

El modelo resuelve un problema concreto: generar turnos de profesor que sigan una estructura socratica (preguntas guia, reformulaciones, pistas graduadas) en lugar de respuestas directas, usando un clasificador de estado determinista que sustituye el cuello de botella de un consultor LLM por turno que usaba KELE. La relevancia actual es limitada pero tecnica: se trata de un checkpoint intermedio de investigacion (paso 2350 de 4826, aproximadamente el 49% de la primera epoca), no de un modelo listo para produccion.

El estado del repositorio es de prueba de concepto: el entrenamiento esta detenido por un fallo reproducible de la GPU en el kernel rocBLAS Tensile GEMM sobre gfx1201 (RDNA4), reportado en ROCm/rocm-libraries #7992. Los checkpoints se publican principalmente como copia de seguridad y para reproducibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 31B) con adaptador LoRA |
| Parametros totales | 31B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NF4 (bitsandbytes) para el modelo base; adaptador en safetensors |
| Idiomas soportados | Ingles y chino (en, zh) |
| Licencia | Gemma (Gemma Terms of Use) |
| Formato de pesos | Safetensors (adapter_model.safetensors), con optimizer.pt y scheduler.pt por checkpoint |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0.05, aplicado sobre todas las proyecciones de atencion y MLP del modelo base (q/k/v/o_proj y gate/up/down_proj). El entrenamiento usa QLoRA con cuantizacion NF4 del base, cargado a traves del checkpoint comunitario unsloth/gemma-4-31B-it-unsloth-bnb-4bit. La tarea es SFT condicionado por estado para la generacion de respuestas docentes socraticas en la etapa 2b (respuestas estructurales).

La configuracion de entrenamiento emplea batch efectivo de 16 (batch_size=1, grad_accum=16), tasa de aprendizaje 5e-5 y backend TORCH_USE_HIPBLASLT=0 sobre la ruta rocBLAS Tensile. Se planifico una epoca; a paso 2350 la perdida era 0.6162 y la precision de tokens 0.810. El hardware fue una AMD Radeon AI PRO R9700 (gfx1201/RDNA4, 32 GB) con ROCm 7.2. El entrenamiento se detuvo por un fallo de pagina de GPU reproducible en el kernel rocBLAS Tensile GEMM (ISA1201 MT64x64x64 DTVB1) durante el backward pass de QLoRA. Como innovacion metodologica, MELE sustituye el consultor LLM por turno de KELE por un clasificador de estado determinista (ulises-c/socrates-state-classifier-qwen3.5-lora) y extiende el pipeline al SFT socratico de un modelo generativo grande.

## Capacidades

- Generacion de texto en ingles y chino orientada a dialogo docente socratico.
- Generacion de respuestas de profesor condicionadas por el estado del alumno (state-conditioned SFT).
- Seguimiento de estructura socratica: preguntas guia, reformulaciones y pistas graduadas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el modelo forma parte de un pipeline multiagente pero el adaptador en si no documenta capacidades de agente.
- Capacidades multilingues: limitadas a en y zh.
- Capacidades especiales: ninguna documentada (sin modo thinking, vision ni audio).

## Casos de uso

- Tutoria socratica automatizada en plataformas educativas: el adaptador genera turnos de profesor que guian al alumno mediante preguntas en lugar de dar la respuesta, integrándose en el pipeline MELE con el clasificador de estado para condicionar cada turno.
- Investigacion academica sobre dialogo docente: sirve como checkpoint reproducible para comparar estrategias socraticas frente al framework KELE, con el codigo de entrenamiento disponible en github.com/ulises-c/csen-346.
- Generacion de datasets sinteticos de ensenanza: combinado con el conjunto SocratDataset-SYNTHETIC, puede usarse para evaluar de forma limpia la calidad de respuestas socraticas sin la contaminacion del split de test.
- Prototipado de asistentes educativos bilingues (en/zh): el adaptador cubre ambos idiomas en el dominio de la ensenanza socratica, adecuado para pruebas de concepto en aulas con alumnado angloparlante y sinoparlante.
- Analisis de estados del alumno en pipelines de evaluacion: al estar condicionado por el clasificador de estado, permite estudiar como varian las respuestas del modelo segun el estado detectado.
- Base para experimentos de QLoRA en hardware AMD: el repositorio documenta la configuracion completa (ROCm 7.2, gfx1201, NF4) y los fallos encontrados, util como referencia tecnica para otros equipos que entrenen adaptadores en GPUs RDNA4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento proporcionado es el de entrenamiento: perdida 0.6162 y precision de tokens 0.810 en el paso 2350. Ademas, el autor advierte que las puntuaciones sobre el split de test no son una medida limpia porque aproximadamente el 90% de los turnos de cada uno de los 681 dialogos de test estan incluidos en el entrenamiento; recomienda usar el conjunto sintetico ulises-c/SocratDataset-SYNTHETIC para una comparacion limpia.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 31B en NF4 requiere aproximadamente 16-20 GB de VRAM para los pesos, mas el overhead de activaciones y contexto; el adaptador LoRA anade una cantidad marginal.
- GPU recomendadas: AMD Radeon AI PRO R9700 (32 GB, usada en el entrenamiento), NVIDIA A100 40/80 GB, H100, RTX 4090 24 GB (ajustado en NF4).
- Cabe en GPU consumer: si, en RTX 4090 24 GB con cuantizacion NF4 y contexto moderado; en GPUs de 16 GB probablemente no sin cuantizacion adicional.
- Opciones de despliegue: transformers con peft y bitsandbytes (ruta documentada por el autor); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SocratesLM-31B-stage2b-QLoRA | 31B (base Gemma 4) + LoRA | No disponible | SFT socratico condicionado por estado | Gemma | Hugging Face (checkpoint intermedio) |
| slawguy/SocratesLM-31B-SFT-GGUF | 31B (base Gemma 4) | No disponible | SFT socratico (predecesor, RTX 5090) | Gemma | Hugging Face (GGUF); el autor indica que entra en bucle sin emitir EOS |
| google/gemma-4-31b-it | 31B | No disponible | Modelo base instruct generalista | Gemma | Hugging Face |

El predecesor slawguy/SocratesLM-31B-SFT-GGUF comparte la misma configuracion LoRA (r=16, alpha=32, todas las proyecciones de atencion y MLP) y el mismo modelo base, pero su modelo fusionado presenta el problema de bucle sin EOS. El modelo base google/gemma-4-31b-it es el punto de partida sin especializacion socratica. No se dispone de datos de benchmarks comparativos entre estas alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se completo el 48,7% de la primera epoca (2350 de 4826 pasos); no es un modelo final.
- Contaminacion del split de test: aproximadamente el 90% de los turnos de los 681 dialogos de test estan en entrenamiento; las metricas sobre ese split no son fiables.
- Entrenamiento detenido por un fallo de GPU en rocBLAS Tensile GEMM sobre gfx1201/RDNA4 (ROCm/rocm-libraries #7992); la reanudacion requiere reinicios de driver.
- Predecesor con bucle sin EOS: el autor advierte de este comportamiento en el modelo fusionado de la ejecucion anterior, lo que senala un riesgo de generacion repetitiva.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no documentado; en un modelo de 31B orientado a dialogo docente existe riesgo de contenido incorrecto en materias especificas, no evaluado.
- Limitaciones de idioma: solo ingles y chino.
- Restricciones de licencia: licencia Gemma; el uso comercial esta sujeto a los Gemma Terms of Use y a la politica de uso prohibido de Google.
- Solo se documenta la ruta de carga con transformers + peft + bitsandbytes; no hay soporte verificado para otros motores de inferencia.
- El repositorio ocupa 45,6 GB e incluye estados de optimizador y scheduler por checkpoint, lo que complica el despliegue ligero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ulises-c/SocratesLM-31B-stage2b-QLoRA
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Checkpoint comunitario unsloth NF4: https://huggingface.co/unsloth/gemma-4-31B-it-unsloth-bnb-4bit
- Predecesor (RTX 5090 SFT, GGUF): https://huggingface.co/slawguy/SocratesLM-31B-SFT-GGUF
- Clasificador de estado: https://huggingface.co/ulises-c/socrates-state-classifier-qwen3.5-lora
- Dataset EN: https://huggingface.co/datasets/ulises-c/SocratDataset-EN
- Dataset: https://huggingface.co/datasets/ulises-c/SocratDataset
- Dataset sintetico: https://huggingface.co/datasets/ulises-c/SocratDataset-SYNTHETIC
- Repositorio de codigo y pipeline: https://github.com/ulises-c/csen-346
- Issue de entrenamiento: https://github.com/ulises-c/csen-346/issues/120
- Issue de diagnostico del fallo de GPU: https://github.com/ulises-c/csen-346/issues/113
- Paper KELE (EMNLP 2025 Findings): https://aclanthology.org/2025.findings-emnlp.888/
- Issue upstream ROCm: https://github.com/ROCm/rocm-libraries/issues/7992
