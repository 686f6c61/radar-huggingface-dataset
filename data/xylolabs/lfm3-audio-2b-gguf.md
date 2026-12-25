# Xylolabs/LFM3-Audio-2B-GGUF

## Resumen
LFM3-Audio-2B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal any-to-any LiquidAI/LFM3-Audio-2B, publicada por el usuario Xylolabs el 20 de diciembre de 2026. El modelo base, de aproximadamente 1.728 millones de parametros, procesa y genera de forma nativa contenido de audio y texto, y esta pensado para inferencia conversacional con entrada de audio y salida de texto (transcripcion, dialogo por voz, comprension de audio). La version GGUF permite ejecutarlo en llama.cpp con cuantizaciones desde Q8_0 hasta Q3_K_M, incluyendo un proyector de audio `mmproj` en Q8_0 de 0,30 GB.

La relevancia de esta ficha radica en que ofrece una via de despliegue local de un modelo any-to-any de 2B con cuantizaciones verificadas contra BF16 mediante divergencia KL sobre WikiText-2, chats y texto reservado. El autor publica ademas una tabla de precision por cuantizacion (Q8_0 llega al 97,91 % de coincidencia Top-1 frente a BF16, mientras Q4_K_M cae al 92,66 % y Q3_K_M al 86,16 %), lo que permite elegir la cuantizacion segun la memoria disponible.

La licencia heredada es LFM Open License v1.0, la misma del repositorio upstream de LiquidAI. No hay resultados de benchmarks de tarea publicados en la informacion disponible; los unicos datos cuantitativos son los de fidelidad de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal any-to-any; etiqueta `pipeline_tag: any-to-any`) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M; proyector de audio en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (`other`, con archivo LICENSE y NOTICE) |
| Formato de pesos | GGUF (llama.cpp); safetensors en el modelo base upstream |
| Tamano del repo | 9,2 GB (incluye todas las cuantizaciones) |
| Metodo de cuantizacion | imatrix |
| Modelo base | LiquidAI/LFM3-Audio-2B (`58b8831d76`) |

## Arquitectura y entrenamiento
La informacion disponible no describe la arquitectura interna del modelo base: se indica que es un modelo any-to-any de LiquidAI con capacidad de audio y texto, con 1.728.801.600 parametros, pero no se detalla si emplea transformer, MoE, SSM o una combinacion, ni el numero de capas, dimensiones o longitud de contexto. El texto de la model card se centra en la cuantizacion, no en el entrenamiento original.

En lo relativo a la cuantizacion, Xylolabs aplica imatrix (importancia matricial) para generar GGUF de 8 a 3 bits. La validacion se realizo con llama.cpp compilacion b13270 y `-ngl 99` frente a BF16 en tres conjuntos: WikiText-2, chat y texto reservado, midiendo divergencia KL y coincidencia Top-1. Destaca que IQ4_XS (1,07 GB) mantiene un 90,88 % de Top-1, y que Q8_0 (1,85 GB) apenas se desvia (KL media 0,00161) del BF16. No se informa de RLHF, DPO ni datos de pretraining.

## Capacidades
- Procesamiento y generacion any-to-any con audio y texto.
- Transcripcion de audio (demo en model card con `--audio sample.wav -p "Transcribe this audio."`).
- Conversacion multimodal de turnos multiples (etiqueta `conversational`).
- Comprension de audio combinada con generacion de texto.
- Integracion con llama.cpp mediante `llama-mtmd-cli` y proyector mmproj.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento.
- Idiomas soportados: no disponibles.

## Casos de uso
- Transcripcion local de audio: usando `llama-mtmd-cli` con el proyector `mmproj-LFM3-Audio-2B-Q8_0.gguf`, se puede transcribir ficheros WAV en una maquina sin GPU dedicada; la cuantizacion Q4_K_M (1,19 GB) cabe en memoria de CPU.
- Asistentes de voz conversacionales: el modelo procesa audio de entrada y responde en texto, lo que permite construir interfaces habladas en tiempo real con una arquitectura local sin depender de APIs externas.
- Analisis de notas de voz en flujos empresariales: cuantizacion Q5_K_S (1,28 GB) o Q6_K (1,43 GB) equilibran calidad (Top-1 95,22 % y 96,15 %) y memoria en servidores modestos.
- Investigacion en modelos any-to-any pequeños: la tabla de precision por cuantizacion facilita estudiar el impacto de bits y KL en modelos multimodales de ~2B.
- Despliegue en entornos con memoria muy limitada: IQ4_XS (1,07 GB) y Q3_K_M (0,97 GB) permiten ejecutar el modelo en dispositivos con 2-4 GB de RAM, aceptando la perdida de calidad documentada.
- Pipelines de moderacion o etiquetado de audio: el modelo puede describir o clasificar contenido de audio en lotes, aunque no hay benchmarks de tarea que garanticen precision.
- Prototipado rapido con agentes de codigo: la model card ofrece un prompt para que un agente lance el modelo en llama.cpp siguiendo los pasos de inicio rapido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos cuantitativos son los de fidelidad de cuantizacion medidos con llama.cpp b13270 (`-ngl 99`) frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,85 GB | 0,00163 | 0,00153 | 0,00168 | 0,00161 | 97,91 % |
| Q6_K | 1,43 GB | 0,00604 | 0,00460 | 0,00781 | 0,00615 | 96,15 % |
| Q5_K_S | 1,28 GB | 0,00992 | 0,00956 | 0,01168 | 0,01039 | 95,22 % |
| Q4_K_M | 1,19 GB | 0,02215 | 0,02151 | 0,02614 | 0,02327 | 92,66 % |
| Q4_K_S | 1,12 GB | 0,02721 | 0,02518 | 0,03097 | 0,02779 | 92,07 % |
| IQ4_XS | 1,07 GB | 0,03515 | 0,02970 | 0,03877 | 0,03454 | 90,88 % |
| Q3_K_M | 0,97 GB | 0,08524 | 0,07423 | 0,10566 | 0,08838 | 86,16 % |

Answers (coincidencias en preguntas de control): 5/7 para Q8_0, Q6_K, IQ4_XS y Q3_K_M; 4/7 para Q5_K_S, Q4_K_M y Q4_K_S.

## Requisitos de hardware
- VRAM estimada para inferencia: entre ~1,3 GB (Q3_K_M, 0,97 GB de pesos) y ~2,2 GB (Q8_0, 1,85 GB) incluyendo proyector de audio (0,30 GB) y margen de contexto.
- Proyector de audio obligatorio para capacidades de audio: `mmproj-LFM3-Audio-2B-Q8_0.gguf` (0,30 GB).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100) es suficiente para el modelo de 2B cuantizado.
- Cabe en GPU de consumo: si, desde tarjetas con 4 GB de VRAM en cuantizaciones Q4_K_M/Q4_K_S y practicamente cualquier integrada con 2-3 GB en Q3_K_M.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, y por compatibilidad de formato GGUF con llama.cpp); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El unico dato de rendimiento es que la medicion se hizo con `-ngl 99` (todos los capas en GPU) en llama.cpp b13270.

## Comparativa con modelos similares
No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada. La informacion disponible solo permite indicar el modelo base upstream LiquidAI/LFM3-Audio-2B (mismo modelo sin cuantizar, licencia LFM Open License v1.0) y el repositorio GGUF cuantizado de Xylolabs, que difiere en formato y tamano pero no en arquitectura.

| Aspecto | Xylolabs/LFM3-Audio-2B-GGUF | LiquidAI/LFM3-Audio-2B |
|---|---|---|
| Formato | GGUF (Q8_0 a Q3_K_M) | Safetensors (BF16) |
| Parametros | 1.728.801.600 | 1.728.801.600 |
| Contexto | no disponible | no disponible |
| Licencia | LFM Open License v1.0 | LFM Open License v1.0 |
| Despliegue | llama.cpp | ecosistema Hugging Face / LiquidAI |
| Benchmarks de tarea | no disponibles | no disponibles |

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan sesgos en la informacion disponible; al ser un modelo entrenado con datos web, es razonable esperar sesgos, pero no hay evidencia publicada.
- Riesgo de alucinacion: no hay benchmarks de tarea ni evaluaciones de fidelidad; la incertidumbre es alta especialmente en cuantizaciones Q3_K_M y IQ4_XS.
- Limitaciones de contexto, idioma y audio: no se especifican ventana de contexto, idiomas ni formato o duracion maxima de audio.
- Restricciones de licencia: LFM Open License v1.0 ("other") incluye condiciones especificas que deben revisarse antes de uso comercial; no se detallan en la model card.
- Caveats para produccion: la cuantizacion imatrix puede degradar el comportamiento en tareas de audio o conversacionales de forma distinta a los KL de texto medidos; no hay datos de rendimiento, latencia ni robustez de audio.
- El proyector `mmproj` es necesario para audio; si se usa solo el GGUF sin el, no hay capacidad de audio.
- Los datos de accuracy por cuantizacion provienen del propio autor (Xylolabs) y no de una evaluacion independiente.

## Enlaces
- Modelo GGUF: https://huggingface.co/Xylolabs/LFM3-Audio-2B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Documentacion de LiquidAI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground de LiquidAI: https://playground.liquid.ai/talk
- Consola/API: https://console.liquid.ai/dashboard
- Blog de LFM3: https://www.liquid.ai/blog/lfm3
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv tag: arxiv:2612.00514 (sin enlace explicito en la informacion disponible)
