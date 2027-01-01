# saikarthikabburi/telugu-125m-base

## Resumen

Telugu 125M (base) es un modelo de lenguaje de 122,7 millones de parámetros entrenado desde cero para telugu por el desarrollador independiente saikarthikabburi. Sigue la arquitectura de Llama (`LlamaForCausalLM` con RMSNorm, RoPE, SwiGLU y atención de consultas agrupadas), con una longitud de contexto de 1024 tokens y un tokenizador BPE byte-level propio de 16.384 entradas. El entrenamiento consumió 6.000 millones de tokens en una única GPU NVIDIA A40 alquilada durante 20 horas y 40 minutos, lo que lo convierte en un caso reproducible de entrenamiento de extremo a extremo para un idioma de bajos recursos.

Es un modelo base de continuación de texto: no responde preguntas ni sigue instrucciones. Su interés radica en que documenta de forma pública el pipeline completo (código, datos y registros de entrenamiento en GitHub) y sirve como punto de partida para ajustes finos en telugu. El autor publica además una variante afinada para preguntas de Panchangam con soporte de herramientas y un hermano menor de 44 millones de parámetros entrenado en un portátil.

La relevancia actual está en la cobertura de telugu, un idioma con pocos modelos pequeños abiertos entrenados íntegramente desde cero, y en la licencia CC-BY-SA-4.0, que permite uso comercial con obligación de compartir bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama: RMSNorm, RoPE, SwiGLU, atención de consultas agrupadas (GQA), embeddings atados |
| Parametros totales | 122.708.736 (122,7M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Telugu (te), inglés (en) y telugu romanizado ("Tenglish") |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (float16, se carga como float32); repositorio de 0,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 16 capas, dimensión 768, 12 cabezas de atención (4 para clave/valor), dimensión de FFN de 2304 y embeddings atados. Se escribió y entrenó en PyTorch puro y después se convirtió al formato de Llama; según el autor, la conversión produce los mismos logits que el original. El tokenizador es un BPE byte-level de 16.384 tokens entrenado específicamente sobre telugu, inglés y Tenglish.

El corpus de entrenamiento lee 6.000 millones de tokens (unos 50 por parámetro) procedentes de 4.500 millones de tokens únicos: texto web en telugu (74%), Wikipedia en telugu (3%), Simple English Wikipedia (5%), telugu romanizado (14%) y texto de Panchangam generado por el motor del propio proyecto (4%). Las fuentes pequeñas se leyeron hasta 4 veces y el texto web 1,3 veces. El run constó de 11.445 pasos de 524.000 tokens, 20 h 40 min en una NVIDIA A40 de 48 GB a 84.000 tokens/s, con AdamW, tasa máxima de aprendizaje 6e-4 con warmup y decaimiento coseno hasta el 10%, precisión mixta bfloat16 y `torch.compile`. Los pesos publicados corresponden al paso 11.250, el de menor pérdida de validación. No se aplicó RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación y continuación de texto en telugu y en inglés, siempre arrancando con el token `<|bos|>` como en el entrenamiento.
- Continuación de telugu romanizado ("Tenglish").
- Modelo base: no sigue instrucciones, no responde preguntas ni mantiene rol de asistente.
- Sin soporte de tool calling, function calling ni agentes.
- Sin modo de razonamiento (thinking) ni capacidades de visión o audio.
- Multilingüismo limitado a telugu, inglés y transliteraciones de telugu.

## Casos de uso

- Estudio pedagógico de un entrenamiento completo: el repositorio de GitHub incluye código, pipeline de datos y registros, de modo que se puede auditar cada fase del entrenamiento con 11.445 pasos y 6.000 millones de tokens documentados.
- Punto de partida para ajuste fino en telugu: al estar bajo licencia CC-BY-SA-4.0 y en formato `safetensors` compatible con `transformers`, se puede continuar el preentrenamiento con datos propios o aplicar SFT para tareas específicas.
- Experimentación académica con modelos de menos de 150 millones de parámetros: sirve como línea base para comparar curvas de pérdida con hermanos como el de 44M (p. ej. 3,01 frente a 3,50 en texto web de telugu).
- Generación de datos sintéticos de bajo coste en telugu: su fluidez local de pocas frases permite producir frases de entrenamiento o aumentación, siempre filtrando por corrección factual.
- Investigación en transliteración y Tenglish: el 14% del corpus es telugu romanizado y la pérdida de validación en esa variante (2,39) es la más baja del modelo tras Panchangam.
- Prototipado rápido en entornos con poca VRAM: plano en fp16 ocupa unos 0,25 GB, por lo que cabe en cualquier GPU de consumidor y permite ciclos de evaluación cortos sin infraestructura dedicada.
- Generación de texto de dominio Panchangam: la porción sintética de 4% del corpus le da un dominio estrecho de baja pérdida (0,17), útil como base del modelo afinado `telugu-panchangam-125m`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí reporta pérdidas de validación en texto retenido, comparadas con el modelo hermano de 44M:

| Texto | Este modelo (125M) | 44M |
|---|---:|---:|
| Texto web en telugu | 3,01 | 3,50 |
| Wikipedia en telugu | 2,51 | 2,78 |
| Simple English Wikipedia | 2,44 | 2,64 |
| Telugu romanizado (Sangraha) | 2,39 | 2,73 |
| Telugu romanizado del proyecto | 2,60 | 3,14 |
| Texto de Panchangam | 0,17 | 0,22 |

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 0,25 GB solo para pesos; con caché KV para contexto de 1024 tokens y lote pequeño, la huella práctica ronda 0,5-1 GB.
- GPU recomendadas: cualquier NVIDIA con al menos 2 GB de memoria, desde RTX 3050 o RTX 4060 hasta A40, A100 o H100 si se entrena o se ejecuta en lote grande. El entrenamiento original usó una A40 de 48 GB.
- Cabe en GPU de consumidor sin dificultad; también en CPU para generación con baja latencia aceptable en textos cortos.
- Opciones de despliegue: `transformers` (recomendada por el autor), text-generation-inference (la model card incluye el tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama si se convierte a GGUF (no se distribuyen pesos GGUF oficiales).
- Latencia y throughput: no se publica latencia de inferencia. Como referencia del coste de entrenamiento, 84.000 tokens/s en una A40 con lote grande.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Telugu 125M (base) | 122,7M | 1024 | te, en, Tenglish | CC-BY-SA-4.0 | Pérdida 3,01 en web telugu |
| Telugu 44M (base), mismo autor | ~44M | No disponible | te, en, Tenglish | CC-BY-SA-4.0 (según el formato del proyecto) | Pérdida 3,50 en web telugu |
| Telugu Panchangam 125M | 122,7M | No disponible | te | CC-BY-SA-4.0 (según el formato del proyecto) | No publicado |

No disponible para modelos comparables de terceros con datos verificados en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no responde instrucciones, no está alineado y no incluye entrenamiento de seguridad. El texto web puede inducir salidas incorrectas u ofensivas.
- Alucinación factual alta: el propio autor muestra una muestra con hechos inventados (un responsable político y fechas incoherentes) pese a una prosa fluida.
- Fluidez limitada: el texto se mantiene coherente pocas frases y luego deriva.
- Contexto de solo 1024 tokens, insuficiente para documentos largos o conversaciones multi-turno extensas.
- Cobertura temática sesgada hacia el texto web en telugu (74%); otros dominios están poco representados.
- Requiere iniciar la generación con `<|bos|>` en todos los textos; omitirlo degrada la salida.
- Licencia CC-BY-SA-4.0 impone obligaciones de atribución y de compartir bajo la misma licencia las obras derivadas, incluidos pesos afinados; revisar compatibilidad en uso comercial o en productos propietarios.
- Los datos de Wikipedia (CC-BY-SA-3.0) y Sangraha (CC-BY-4.0) tienen condiciones adicionales de atribución que deben documentarse en cualquier redistribución.

## Enlaces

- [Hugging Face: saikarthikabburi/telugu-125m-base](https://huggingface.co/saikarthikabburi/telugu-125m-base)
- [Modelo afinado: saikarthikabburi/telugu-panchangam-125m](https://huggingface.co/saikarthikabburi/telugu-panchangam-125m)
- [Hermano menor: saikarthikabburi/telugu-44m-base](https://huggingface.co/saikarthikabburi/telugu-44m-base)
- [Código, pipeline de datos y registros: github.com/abburisaikarthik/telugu-panchangam-llm](https://github.com/abburisaikarthik/telugu-panchangam-llm)
- [Licencia CC-BY-SA-4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [Dataset AI4Bharat Sangraha](https://huggingface.co/datasets/ai4bharat/sangraha)
- [Dataset Wikimedia Wikipedia](https://huggingface.co/datasets/wikimedia/wikipedia)
- [Dataset AI4Bharat Aksharantar](https://huggingface.co/datasets/ai4bharat/Aksharantar)
