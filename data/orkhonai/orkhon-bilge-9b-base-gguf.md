# OrkhonAI/Orkhon-Bilge-9B-base-GGUF

## Resumen

Orkhon-Bilge-9B-base-GGUF es la cuantización en formato GGUF del modelo base Bilge-9B-base, desarrollado originalmente por TÜBİTAK BİLGEM (el centro de investigación en informática y ciberseguridad del consejo científico y tecnológico de Turquía). OrkhonAI se limita a convertir los pesos sin modificarlos, ofreciendo versiones Q4_K_M y Q8_0 listas para llama.cpp. El modelo cuenta con 9.031.693.312 parámetros y está pensado para completado de texto plano, no para diálogo ni respuesta a preguntas.

Se trata de un modelo base, no ajustado para instrucciones ni alineado con RLHF: la propia model card advierte que puede repetirse e inventar hechos, y que resulta inadecuado para tareas de question answering. Su relevancia radica en ser una de las primeras distribuciones en formato GGUF de un modelo turco de tamaño medio, con soporte de tokenizador específico (pre-tokenizer `bilge`) que requiere un parche en llama.cpp (PR #34397) para funcionar correctamente.

La ficha cubre únicamente lo que la información disponible permite afirmar; los datos no presentes se marcan explícitamente como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer base; detalles no publicados en la información disponible) |
| Parámetros totales | 9.031.693.312 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M, Q8_0 (GGUF); también existe una build MLX 4-bit del mismo autor |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other" con nombre propio) |
| Formato de pesos | GGUF (llama.cpp); MLX 4-bit en repositorio separado |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base (tipo de atención, número de capas, dimensiones ocultas ni estrategia de entrenamiento). Lo que sí se conoce es que se trata de un modelo base de 9.031 millones de parámetros, derivado de BILGEM-AI/Bilge-9B-base en la revisión `80a1afcddd45b33cebad7924d3233316d33dde88`, y que no ha pasado por ajuste de instrucciones ni alineación conversacional: la model card lo describe como modelo para completado de texto plano.

La innovación técnica destacable en esta distribución no está en los pesos, sino en el tokenizador: el GGUF declara `tokenizer.ggml.pre=bilge`, una definición propuesta en el PR #34397 de llama.cpp. Hasta que ese cambio se integre en una release estable, es necesario compilar llama.cpp con el parche incluido o con dicha PR. Forzar el pre-tokenizer por defecto de llama.cpp produce un 7,75 % más de tokens en muestras en turco y altera la continuación greedy, lo que evidencia que el tokenizador está adaptado específicamente a la morfología del turco.

## Capacidades

- Completado de texto plano: genera continuaciones de un prompt dado, sin formato de chat ni plantillas de instrucciones.
- Generación en turco e inglés, con tokenizador optimizado para turco.
- Inferencia en CPU y GPU mediante llama.cpp, con soporte de Metal en Apple Silicon.
- Compatible con endpoints de tipo `/completion` en llama-server.
- No soporta tool calling ni function calling de forma nativa (no se menciona en la información disponible).
- No soporta agentes ni razonamiento multi-paso estructurado (es un modelo base).
- No dispone de modo thinking, visión ni audio.
- No es adecuado para question answering según la propia model card.

## Casos de uso

- Completado de texto en turco para herramientas de escritura: el modelo puede continuar fragmentos de texto en turco aprovechando un tokenizador adaptado a la morfología aglutinante de ese idioma, lo que reduce el número de tokens y mejora la coherencia en comparación con tokenizadores genéricos.
- Generación de texto en pipelines de preprocesado o aumentación de datos: al ser un modelo base, sirve para generar continuaciones sintéticas de corpus en turco e inglés dentro de procesos batch, sin necesidad de alineación conversacional.
- Experimentación académica con modelos turcos: investigadores que necesiten un modelo de 9B en formato GGUF para estudiar el comportamiento de tokenizadores específicos o comparar cuantizaciones pueden usarlo como banco de pruebas reproducible.
- Inferencia local en Apple Silicon: con la build MLX 4-bit se alcanzan aproximadamente 95–99 tokens/s con 5,1 GB de memoria pico en un Mac Studio M2 Ultra, lo que permite prototipado rápido en equipos de sobremesa de Apple.
- Despliegue en servidores sin GPU: la cuantización Q4_K_M permite ejecutar el modelo en CPU con velocidades medidas de 76,8 tokens/s generados en un Mac Studio M2 Ultra y 49,7 tokens/s en un MacBook Pro M5 Pro.
- Base para fine-tuning posterior: al ser un modelo base sin alinear, puede servir como punto de partida para ajustes supervisados o DPO en dominios concretos (legal, sanitario, administración pública turca), siempre respetando la licencia bilge-community-1.0.
- Evaluación comparativa de cuantizaciones: Q4_K_M y Q8_0 están disponibles en el mismo repositorio, lo que facilita medir la degradación de calidad entre ambas en tareas de completado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos numéricos publicados son de velocidad de inferencia con Q4_K_M:

| Dispositivo | Tokens de prompt/s | Tokens generados/s |
|---|---:|---:|
| Mac Studio M2 Ultra, 128 GB | 850,5 | 76,8 |
| MacBook Pro M5 Pro, 48 GB | 1.047,5 | 49,7 |

Mediciones realizadas con `llama-bench -p 512 -n 128 -r 5 -ngl 99 -fa 1` sobre el commit parcheado `3a4d30417d94d6856b60ea3fcf9d4817dd512c58`. En la build MLX 4-bit sobre Mac Studio se alcanzan aproximadamente 95–99 tokens/s con 5,1 GB de memoria pico, 4,5 bits por peso y 4,7 GB de pesos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 15,1 GB e incluye Q4_K_M y Q8_0. La build MLX 4-bit reporta 5,1 GB de memoria pico y 4,7 GB de pesos.
- GPU recomendadas: no se especifican en la información disponible; las pruebas publicadas se hicieron en Apple Silicon (M2 Ultra y M5 Pro) con Metal.
- Cabe en GPU de consumo: probablemente sí con Q4_K_M en GPUs con 8–12 GB de VRAM, aunque no se confirma en la información disponible.
- Opciones de despliegue: llama.cpp (compilado con el PR #34397 o el parche incluido), llama-server con endpoint `/completion`, mlx-lm 0.32.2 o superior para la build MLX. Ollama y LM Studio requerirán releases que incorporen el soporte del tokenizador `bilge`.
- Latencia y throughput: ver tabla de benchmarks. En CPU sobre Apple Silicon se obtienen entre 49,7 y 76,8 tokens/s generados con Q4_K_M.
- Nota de compatibilidad: con llama.cpp estándar sin el parche, el tokenizador produce un 7,75 % más de tokens en turco y altera la continuación greedy.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría (modelos base turcos de ~9B ni alternativas GGUF comparables).

## Limitaciones y advertencias

- Es un modelo base sin alineación: puede repetirse e inventar hechos; la model card lo declara inadecuado para question answering.
- No soporta formato de chat ni instrucciones; usar plantillas conversacionales producirá resultados pobres.
- Riesgo elevado de alucinación en completados largos por falta de ajuste supervisado.
- Cobertura lingüística limitada a turco e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- Licencia bilge-community-1.0 (etiquetada como "other"): es necesario revisar `LICENSE`, `NOTICE` y `TRADEMARK.md` antes de cualquier uso comercial; las condiciones no se detallan en la información disponible.
- Requiere llama.cpp parcheado (PR #34397) o una release que lo incluya; las versiones estándar de Ollama y LM Studio pueden no funcionar correctamente hasta entonces.
- La conversión MLX falló con mlx-lm 0.29.1 sobre Python 3.9 por el parámetro `rope_theta`; se necesita mlx-lm 0.32.2 o superior.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica validación comunitaria muy limitada.
- No hay información pública sobre sesgos, datos de entrenamiento ni evaluación de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-GGUF
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base/tree/80a1afcddd45b33cebad7924d3233316d33dde88
- Build MLX 4-bit: https://huggingface.co/OrkhonAI/Orkhon-Bilge-9B-base-MLX-4bit
- PR de llama.cpp con el tokenizador Bilge: https://github.com/ggml-org/llama.cpp/pull/34397
- Licencia: https://bilge.gov.tr/license
- Términos de uso: https://bilge.gov.tr/terms-of-use/
