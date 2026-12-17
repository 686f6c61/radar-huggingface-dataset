# russellbal/ANDREA-460M

## Resumen

ANDREA-460M es un modelo de lenguaje decoder-only de 467,3 millones de parámetros desarrollado por russellbal dentro de un proyecto de "permacomputer" (código abierto, datos abiertos y pesos abiertos). Se entrenó íntegramente en una única GPU RTX 4090 mediante un currículo de datos controlado por un bandido UCB1 sobre fuentes abiertas, lo que lo convierte en un caso de estudio sobre entrenamiento de LLM a escala reducida con hardware de consumo.

El modelo destaca por no seguir ni la arquitectura GPT-2 ni la LLaMA: implementa su propio diseño con RMSNorm sin ganancia aprendible, RoPE con base 10000, SwiGLU, cabezas de atención con RMSNorm por cabeza y un tokenizador propio basado en segmentación por variedad de sucesores de Harris (1955). Tiene una ventana de contexto de 8192 tokens y un vocabulario de 24.837 entradas.

Su relevancia radica en la transparencia del proceso (pesos verificados tensor a tensor contra el checkpoint CUDA `step_1160192.bin`, historial completo de entrenamiento público) y en su formato de prompt estricto, que lo hace útil como artefacto de investigación más que como modelo de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer propio (no GPT-2 ni LLaMA) |
| Parametros totales | 467.284.480 (467,3 M) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float32) |
| Idiomas soportados | Ingles |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Especificaciones adicionales de arquitectura:

| Propiedad | Valor |
|---|---|
| Dimension de embedding | 1280 |
| Cabezas de atencion | 20 |
| Capas | 20 |
| Vocabulario | 24.837 |
| Tokenizador | Harris successor-variety, 24.576 segmentos de morfemas + 256 bytes + 4 tokens de turno + BOS |
| Pasos de entrenamiento | 1.160.192 |
| Precision | float32 |
| Tamano del repo | 14,7 GB |

## Arquitectura y entrenamiento

ANDREA es un transformer decoder-only con innovaciones especificas que deben replicarse para servir el modelo correctamente: RMSNorm sin ganancia aprendible (no existe tensor de normalizacion en el checkpoint), RoPE con base 10000 aplicado a q y k en pares (2i, 2i+1), una normalizacion sobre la suma de embeddings aplicada antes de la capa 0, RMSNorm por cabeza sin ganancia en q y k tras la proyeccion, una RMSNorm final sin ganancia sobre el residual antes del LM head (su omision lleva la entropia cruzada a centenares), MLP SwiGLU con anchura oculta 4096, ausencia total de sesgos en las proyecciones y LM head sin atar (`lm_head.weight` es un tensor independiente de `wte`). La formula exacta de RMSNorm es `x * (mean(x^2) + 1e-05) ** -0.5`.

El entrenamiento se realizo sobre el dataset ANDREA (fuentes megachat-v8: chat, dialogo, prosa, texto de referencia y logica) mediante un curriculo de bandido UCB1 por fases que repondera las fuentes segun la perdida por fuente del modelo. Los datos se filtraron para eliminar texto sucio, contenido no ingles y rechazos del asistente antes del entrenamiento. No se menciona RLHF ni DPO; el modelo no tiene ajuste de alineacion. El tokenizador Harris descubre fronteras de morfemas por propiedades distribucionales sin reglas especificas de idioma, con 256 fallbacks de byte que garantizan que cualquier secuencia de bytes codifique y decodifique sin token desconocido.

## Capacidades

- Generacion de texto en ingles con formato conversacional estricto: el corpus escribe el dialogo en una sola linea como `> pregunta / < respuesta`, con turnos separados por ` / `; el chat template del repo produce exactamente ese formato.
- Tokenizacion byte-safe: cualquier secuencia de bytes codifica y decodifica correctamente, degradando a bytes en lugar de a token desconocido.
- Tokens atomicos de turno (`<|turn_user|>`, `<|turn_asst|>`, `<|turn_tool|>`, `<|turn_result|>`) que sugieren soporte de estructura de conversacion con herramientas, aunque la model card no documenta tool calling funcional.
- Capacidad factual limitada: la model card afirma que ha absorbido material factual real, pero advierte explicitamente de alucinaciones.
- No se documentan capacidades de vision, audio, razonamiento multi-paso avanzado ni modo de pensamiento.

## Casos de uso

- Investigacion de arquitecturas y tokenizadores: el modelo sirve como banco de pruebas reproducible para estudiar RMSNorm sin ganancia, RoPE y segmentacion Harris, con pesos verificados tensor a tensor contra el checkpoint de entrenamiento.
- Estudio de curriculos con bandidos: el historial de entrenamiento y las fuentes megachat-v8 permiten analizar como el bandido UCB1 repondera fuentes segun la perdida por fuente, un caso practico para investigacion en data mixing.
- Educacion en entrenamiento de LLM en hardware de consumo: al haberse entrenado en una sola RTX 4090, es un ejemplo concreto y documentado de que escala se alcanza con 1,16 millones de pasos en una GPU de 24 GB.
- Generacion de dialogo sintetico en ingles: con el formato `> pregunta / < respuesta` y temperatura 0.7, puede generar pares de conversacion para aumentar datasets de entrenamiento de modelos mayores, siempre con revision posterior.
- Experimentos de interpretabilidad: la model card referencia ANDREA-PROBES con 15 sondas de interpretabilidad, por lo que el modelo es adecuado como sujeto de analisis de representaciones internas.
- Evaluacion de tokenizadores sin reglas linguisticas: al usar segmentacion Harris con fallbacks de byte, es util para comparar el comportamiento de tokenizadores distribucionales frente a BPE o SentencePiece en tareas de codificacion y robustez ante texto fuera de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,9 GB solo para pesos (467,3 M x 4 bytes), mas activaciones y cache KV para 8192 tokens de contexto; el repo completo ocupa 14,7 GB, por lo que conviene descargar solo los archivos necesarios.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para float32 en contexto corto; una RTX 4090 (24 GB) permite contexto completo de 8192 tokens con holgura.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 (12 GB), RTX 4070 (12 GB) o RTX 4090 (24 GB); en GPUs de 4-6 GB puede requerir cuantizacion, que no esta documentada en la informacion disponible.
- Opciones de despliegue: transformers con `trust_remote_code=True` (implementacion de referencia en los tres archivos `*_andrea.py` del repo). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; al ser una arquitectura propia, estos motores requeririan portar la implementacion.
- Latencia y throughput estimados: no disponibles.
- Nota de despliegue: es obligatorio usar el chat template del repo y `add_special_tokens=True` (el tokenizador antepone BOS por defecto); muestrear con `temperature=0.7` y evitar decodificacion greedy, que degenera en repeticion a esta escala.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANDREA-460M | 467,3 M | 8192 | Transformer propio con tokenizador Harris | AGPL-3.0 | Hugging Face, requiere `trust_remote_code` |
| GPT-2 medium | 355 M | 1024 | Transformer decoder-only estandar | MIT | Ampliamente disponible en todos los motores |
| SmolLM2-360M | 362 M | 8192 | LLaMA-like | Apache 2.0 | Disponible en transformers, llama.cpp, Ollama |
| Qwen2.5-0.5B | 494 M | 32768 | LLaMA-like con GQA | Apache 2.0 | Disponible en transformers, vLLM, llama.cpp |

ANDREA-460M se diferencia de estos modelos por su arquitectura no estandar (lo que impide usarlo en motores de inferencia convencionales sin portar el codigo), su tokenizador Harris sin reglas linguisticas y su licencia AGPL-3.0, mas restrictiva para uso comercial que las licencias permisivas de los modelos comparados. A cambio, ofrece trazabilidad completa del entrenamiento y pesos verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el corpus se filtro solo por texto sucio, no ingles y rechazos del asistente; no hay filtrado de sesgo ni de seguridad adicional.
- Riesgo de alucinacion: la model card lo declara explicitamente; el modelo produce ingles fluido y ha absorbido material factual, pero inventa hechos.
- Sin alineacion ni filtrado de seguridad: no tiene ajuste de alineacion (sin RLHF ni DPO) y no debe usarse para consejo, moderacion ni decisiones que afecten a personas.
- Dependencia critica del formato de prompt: un prompt en prosa sin el formato `> pregunta / < respuesta` esta fuera de distribucion y produce texto incoherente; omitir BOS (`add_special_tokens=False`) degrada mediblemente la generacion; la decodificacion greedy degenera en repeticion.
- Limitacion de idioma: solo ingles; no hay capacidades multilingues documentadas.
- Restricciones de licencia: AGPL-3.0 impone obligaciones de copyleft sobre obras derivadas y uso en red, lo que puede ser incompatible con productos comerciales cerrados.
- Caveat de produccion: es un artefacto de investigacion; requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio, y no hay soporte documentado en motores de inferencia de alto rendimiento.
- Contexto: 8192 tokens, inferior a los 32768 de alternativas como Qwen2.5-0.5B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russellbal/ANDREA-460M
- Repositorio de codigo fuente y procedencia: https://git.unturf.com
- Papers complementarios citados: ANDREA-WHITEPAPER (entrenamiento) y ANDREA-PROBES (15 sondas de interpretabilidad), disponibles junto al codigo fuente en git.unturf.com
