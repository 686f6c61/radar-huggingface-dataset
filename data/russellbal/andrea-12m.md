# russellbal/ANDREA-12M

## Resumen

ANDREA-12M es un modelo de lenguaje decoder-only de 12,78 millones de parametros desarrollado por russellbal dentro del proyecto permacomputer, una iniciativa de modelos pequenos, abiertos en datos, codigo y pesos, entrenados en GPUs de consumo. El modelo se entreno en una unica RTX 4090 durante 43.587 pasos con un curriculum controlado por un bandido UCB1 sobre el corpus megachat-v8, y sus pesos publicados son identicos bit a bit al checkpoint CUDA `step_43587.bin`.

Arquitectonicamente es deliberadamente heterodoxo: no es ni GPT-2 ni LLaMA. Usa RMSNorm sin ganancia aprendible, embeddings posicionales absolutos aprendidos (sin RoPE ni ALiBi), una normalizacion sobre la suma de embeddings antes de la capa 0, MLP ReLU a 4x, sin sesgos en ninguna proyeccion y cabezal LM sin atar. Su tokenizador Harris (segmentacion por variedad sucesora de 1955) tiene un vocabulario de 2.305 tokens con fallback a bytes, lo que permite codificar cualquier secuencia.

Es relevante como artefacto de investigacion reproducible y como semilla ultra-pequena de la familia ANDREA, que incluye variantes de 120M y 460M. Su contexto de 1.024 tokens y su falta de alineacion lo sitúan fuera de uso en produccion, pero lo hacen util para estudiar tokenizacion morfologica, curriculos adaptativos y arquitecturas minimalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (ANDREA), RMSNorm sin ganancia, posiciones absolutas aprendidas, MLP ReLU 4x, sin sesgos, LM head sin atar |
| Parametros totales | 12.780.288 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

Datos adicionales de arquitectura: dimension de embedding 384, 12 cabezas de atencion, 6 capas, vocabulario de 2.305 tokens (256 bytes de fallback + 2.048 segmentos aprendidos + BOS en id 2304), precision float32, 43.587 pasos de entrenamiento, tamano del repo 0,1 GB.

## Arquitectura y entrenamiento

ANDREA-12M es un transformer decoder-only con un diseno propio que rompe con las convenciones de GPT-2 y LLaMA. El flujo es: `x = wte[tok] + wpe[pos]`, seguido de una RMSNorm definida como `x * (mean(x^2) + 1e-05) ** -0.5` aplicada una sola vez antes de la capa 0; en cada capa se aplica atencion con residual y MLP ReLU a 4x con residual; finalmente `logits = lm_head(x)` sin normalizacion final. No hay ganancia aprendible en las RMSNorm, no hay sesgos en las proyecciones, el cabezal LM no comparte pesos con `wte` y las posiciones son embeddings absolutos aprendidos, por lo que el modelo no puede extrapolar mas alla de 1.024 tokens y lanza un error en lugar de adivinar.

El tokenizador Harris segmenta morfemas a partir de propiedades distribucionales del texto sin reglas especificas de idioma; cualquier secuencia de bytes se codifica y decodifica de vuelta, degradando a bytes cuando el segmento no esta en la tabla. El entrenamiento se realizo sobre el corpus megachat-v8 mediante un curriculum por fases con bandido UCB1 que re-pondera las fuentes segun la perdida por fuente del modelo; los datos se filtraron para eliminar texto sucio, contenido no ingles y rechazos del asistente. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto en ingles con formato conversacional especifico: el corpus escribe dialogos en una linea como `> pregunta / < respuesta` con turnos separados por ` / `, y el chat template del repo reproduce exactamente ese formato.
- Generacion condicional y no condicional (muestreo desde BOS con `input_ids=[[bos]]`).
- Codificacion robusta de cualquier secuencia de bytes gracias al fallback de 256 bytes del tokenizador Harris.
- Capacidad factual limitada: segun la model card, ha absorbido material factual real, pero alucina.
- No dispone de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente multi-paso.
- Multilingue: solo ingles; el corpus se filtro para eliminar contenido no ingles.

## Casos de uso

- Investigacion sobre tokenizacion morfologica: el tokenizador Harris permite estudiar como la segmentacion por variedad sucesora afecta a la perdida y a la generacion en modelos muy pequenos, comparandolo con BPE en el mismo presupuesto de parametros.
- Estudio de curriculos adaptativos: el entrenamiento con bandido UCB1 sobre fuentes ponderadas por perdida es reproducible y sirve como banco de pruebas para tecnicas de curriculum learning en modelos de menos de 20M de parametros.
- Experimentos de interpretabilidad: la familia ANDREA incluye 15 sondas de interpretabilidad (ANDREA-PROBES) y este checkpoint es la semilla mas pequena, util para analizar representaciones en redes de 6 capas y 384 dimensiones.
- Educacion y divulgacion: el modelo cabe en 0,1 GB y se ejecuta en CPU, lo que permite demostrar en aula el ciclo completo de tokenizacion, entrenamiento y generacion sin infraestructura GPU.
- Generacion de dialogos sinteticos en formato `> pregunta / < respuesta`: util para aumentar datos de entrenamiento de otros modelos pequenos dentro del mismo formato de corpus.
- Pruebas de regresion de implementaciones: al ser su propia arquitectura con tres archivos `*_andrea.py` de referencia, sirve para validar reimplementaciones en otros frameworks (por ejemplo, ports a llama.cpp o a JAX) comparando logits tensor a tensor contra el checkpoint CUDA.
- Prototipado de pipelines de inferencia: con 12,8M de parametros y 1.024 tokens de contexto, es adecuado para medir latencias y throughput de herramientas de despliegue (transformers, vLLM, TGI) antes de escalar a los modelos de 120M o 460M de la familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en float32 ocupan aproximadamente 51 MB (12.780.288 parametros x 4 bytes); con overhead de activaciones y contexto de 1.024 tokens, el uso total es inferior a 1 GB.
- GPU recomendadas: cualquier GPU consumer es suficiente; la model card indica que el entrenamiento se realizo en una unica RTX 4090, y la inferencia cabe en GPUs integradas o incluso en CPU.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con al menos 1 GB de VRAM (desde GTX 1050 en adelante), y tambien en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (unica via documentada, ya que la arquitectura es propia y requiere los archivos `*_andrea.py` del repo); no hay conversiones a GGUF ni soporte documentado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ANDREA-12M | 12,8M | 1.024 | Decoder-only propio (RMSNorm sin ganancia, posiciones absolutas, ReLU 4x) | AGPL-3.0 | Hugging Face, requiere `trust_remote_code` |
| ANDREA-120M | 98,7M | 1.024 | Dense base de la misma familia (768d / 12h / 12L) | No disponible en la informacion proporcionada | Hugging Face |
| ANDREA-460M | 467,3M | No disponible en la informacion proporcionada | 1280d / 20Q:4KV GQA / 20L / SwiGLU / RoPE+YaRN / QK-Norm | No disponible en la informacion proporcionada | Hugging Face (flagship activo) |
| GPT-2 small | 124M | 1.024 | Decoder-only clasico (GELU, posiciones absolutas, LM head atado) | MIT | Hugging Face, ampliamente soportado |

La comparativa con GPT-2 small es la referencia natural por tamano de contexto y epoca, aunque ANDREA-12M es diez veces menor en parametros. Frente a las variantes mayores de su propia familia, ANDREA-12M comparte tokenizador Harris y filosofia de entrenamiento, pero usa una arquitectura mas simple (sin GQA, sin RoPE, sin SwiGLU). No se dispone de datos de rendimiento comparativos para ninguno de los modelos citados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el corpus se filtro para eliminar contenido no ingles y rechazos del asistente, lo que puede introducir sesgos de seleccion en el estilo de respuesta.
- Riesgo de alucinacion: alto; la model card advierte explicitamente que el modelo alucina y que, aunque ha absorbido material factual real, no es fiable para hechos.
- Sin alineacion ni filtrado de seguridad: no hay RLHF, DPO ni filtros de seguridad mas alla de la limpieza del corpus; no debe usarse para consejos, moderacion ni decisiones que afecten a personas.
- Contexto limitado a 1.024 tokens con posiciones absolutas aprendidas: no puede extrapolar y lanza un error si se intenta superar ese limite.
- Idioma: solo ingles; el rendimiento en castellano no esta soportado ni evaluado.
- Formato de prompt critico: un prompt en prosa sin el formato `> pregunta / < respuesta` del chat template esta fuera de distribucion y produce texto incoherente; usar `add_special_tokens=False` degrada la generacion; la decodificacion greedy degenera en repeticion, por lo que se recomienda `temperature=0.7`.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial es posible pero exige liberar el codigo derivado bajo la misma licencia, lo que puede ser incompatible con productos propietarios.
- Dependencia de codigo remoto: requiere `trust_remote_code=True`, lo que implica ejecutar codigo Python del autor del repositorio; debe auditarse antes de usarlo en entornos de produccion.
- Escala: con 12,8M de parametros y 2.305 tokens de vocabulario, es un artefacto de investigacion, no un modelo apto para tareas de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/russellbal/ANDREA-12M
- Hub de la familia ANDREA: https://huggingface.co/russellbal/ANDREA
- ANDREA-460M: https://huggingface.co/russellbal/ANDREA-460M
- ANDREA-120M: https://huggingface.co/russellbal/ANDREA-120M
- ANDREA-120M-ft: https://huggingface.co/russellbal/ANDREA-120M-ft
- ANDREA-120M-jlens: https://huggingface.co/russellbal/ANDREA-120M-jlens
- Codigo fuente, historial de entrenamiento y papers (ANDREA-WHITEPAPER, ANDREA-PROBES): https://git.unturf.com
