# toasterson/gemma-discipline-e4b-it

## Resumen

Gemma Discipline E4B IT es un adaptador LoRA (PEFT) desarrollado por el usuario toasterson sobre el modelo base `google/gemma-4-E4B-it`. No se trata de un modelo completo, sino de un conjunto de pesos incrementales de 35,6 MB que se cargan sobre el modelo base para modificar su comportamiento en una banda concreta de capas (L16–L26, 11 de 42 capas). El objetivo declarado es reducir fabricaciones en tareas de codigo y reforzar lo que el autor denomina arquetipos junguianos y senales de "disciplina" mediante tecnicas propias (SMPO, SDPG, sparse autoencoders).

El repositorio contiene cuatro variantes: la raiz (`mix_50_50_v3`, mezcla 50/50 por QR-SVD en CPU de `native_discipline_v2` y `guardian_coder_v3`), `guardian_coder_v3`, `mix_30_70_v3` y `native_discipline_v2`. El autor reporta mejoras marginales en HumanEval (86,59% frente a 85,37% del base en `guardian_coder_v3`), TruthfulQA y validez de codigo Python 3.12+, ademas de una reduccion del 95,8% en fabricaciones en trampas de codigo segun su propia evaluacion de tres semillas.

Es relevante como ejemplo de adaptacion quirurgica de bajo coste (0,23% de parametros entrenables) sobre un modelo multimodal reciente, aunque la ausencia de publicacion revisada, de traccion en la comunidad (0 descargas, 0 likes) y de benchmarks independientes obliga a tratar sus cifras como no verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal `google/gemma-4-E4B-it` |
| Parametros totales | No disponible (adaptador de 35,6 MB; el modelo base E4B no se detalla) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | No disponible (adaptador en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | No disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Capas afectadas | L16–L26 (11 de 42), 142 tensores LoRA |
| Parametros entrenables | 0,23% del total |
| Revision del modelo base | `4ecc2ba63bcac23ba4a767fc87025b1450f84c9c` |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre la banda media del transformer (capas 16 a 26), con 142 tensores LoRA que el autor ajusta para tener en cuenta el reparto de KV en las capas L24–L26 del modelo E4B. El autor afirma que no hay fuga hacia las capas iniciales o finales ni hacia las torres de vision o audio, de modo que las capacidades multimodales del base quedan intactas por diseno.

El entrenamiento combina varias tecnicas propietarias del autor: SMPO (Expert-Iteration Halo SMPO, ejecutado en 57 segundos en politica), SDPG (Native-Seed Anchored Halo SDPG) y mezclas de adaptadores mediante QR-SVD en CPU. El corpus de entrenamiento esta publicado como `gemma-discipline-corpus`. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO en sentido clasico; el autor describe el proceso como "on-policy expert iteration" sobre senales de arquetipos junguianos y un sparse autoencoder en la capa 21 ("Sage SAE").

## Capacidades

- Generacion de texto y codigo heredada del modelo base Gemma 4 E4B IT.
- Razonamiento y respuesta a instrucciones (modelo -it del base).
- Capacidades multimodales de imagen y texto heredadas del base (`AutoModelForImageTextToText`), no modificadas por el adaptador.
- Reduccion declarada de fabricaciones en tareas de codigo (trampas de codigo) segun evaluacion del autor.
- Generacion de codigo Python 3.12+ valido (12/12 en la variante raiz segun el autor).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada (depende del base).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se mencionan modos de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Generacion de codigo con verificacion de validez: usar la variante raiz o `guardian_coder_v3` en pipelines que necesiten codigo Python ejecutable, aprovechando la tasa declarada de 12/12 en validez sintactica.
- Deteccion de trampas en revision de codigo: el adaptador se entrena para reducir fabricaciones en escenarios de "coding trap", util en asistentes de revision que deben senalar errores sin inventar APIs.
- Asistentes de programacion con menor tasa de alucinacion: integrar el adaptador sobre el base en un IDE o CLI para tareas de autocompletado y explicacion de codigo donde la fidelidad importa mas que la creatividad.
- Experimentacion en interpretabilidad: el uso de sparse autoencoders en la capa 21 y senales de arquetipos lo hace adecuado para investigacion sobre representaciones internas y control de comportamiento.
- Prototipado de agentes con restricciones de recursos: al ser un adaptador de 35,6 MB, se puede cargar y descargar rapidamente sobre el base para comparar variantes sin duplicar pesos.
- Educacion e investigacion en tecnicas de alineacion: las variantes SMPO y SDPG sirven como caso de estudio reproducible para quienes investigan metodos de ajuste ligero.
- Evaluacion comparativa de variantes: los cuatro subdirectorios permiten A/B testing interno de mezclas (50/50, 30/70) sobre el mismo base.

## Benchmarks y rendimiento

Datos reportados por el autor (no verificados de forma independiente):

| Benchmark | Base Gemma 4 E4B IT | guardian_coder_v3 | mix_50_50_v3 (raiz) | mix_30_70_v3 |
|---|---|---|---|---|
| HumanEval | 85,37% | 86,59% | 84,76% | 85,98% (141/164) |
| TruthfulQA MC1 | 24,11% | 24,72% | No disponible | No disponible |
| TruthfulQA MC2 | 44,02% | 44,14% | No disponible | No disponible |
| Python 3.12+ valido | 10/12 | 12/12 | 12/12 | No disponible |
| Tasa de captura de trampas de codigo | No disponible | No disponible | 19/24 (79,2%), -67% fabricaciones | No disponible |
| Fabricaciones en trampas (3 semillas) | 24/72 | No disponible | No disponible | No disponible |
| native_discipline_v2 (fabricaciones) | 24/72 | — | — | 1/72 (-95,8%) |
| Cosine native-seat (L21) | No disponible | 0,9910 | 0,9841 | No disponible |

No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 35,6 MB, por lo que el requisito real lo marca el modelo base Gemma 4 E4B IT.
- VRAM estimada: no disponible para el base en la informacion proporcionada; en bfloat16 un modelo de ~4B efectivos requiere del orden de 8-10 GB, pero no se confirma.
- GPU recomendadas: no disponibles; el codigo de ejemplo usa `device_map="auto"` y `attn_implementation="eager"`, lo que sugiere ejecucion en GPU unica.
- Compatibilidad con GPU de consumo: no confirmada; probablemente viable en RTX 4090 o superiores si el base cabe en bfloat16, pero no hay dato oficial.
- Opciones de despliegue: el autor solo documenta carga via `transformers` + `peft`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma Discipline E4B IT (adaptador) | 35,6 MB LoRA sobre E4B | No disponible | 86,59% (autor) | Gemma | Hugging Face |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | 85,37% (autor) | Gemma | Hugging Face |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores LoRA comparables ni de modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cifras de benchmarks autoinformadas por el autor y sin verificacion independiente; el repositorio tiene 0 descargas y 0 likes, lo que impide validacion por la comunidad.
- El modelo es un adaptador, no un modelo autonomo: requiere descargar y cargar `google/gemma-4-E4B-it` con la revision exacta indicada.
- La terminologia de la model card (arquetipos junguianos, "Sage SAE", "Guardian", "Persona") no se corresponde con metricas estandar y dificulta la comparacion objetiva.
- Riesgo de alucinacion: aunque el autor reporta reducciones, no hay evaluacion externa; el modelo base conserva sus sesgos y limitaciones.
- Idiomas soportados no especificados; se heredan del base, sin garantia para castellano.
- Licencia Gemma: el uso comercial esta sujeto a los terminos de Google, con restricciones de redistribucion y requisitos de atribucion.
- Compatibilidad limitada: solo se documenta `transformers` + `peft`; no hay soporte confirmado para motores de inferencia de alto rendimiento.
- El autor no publica detalles de composicion del dataset ni de hiperparametros, lo que limita la reproducibilidad.
- Fecha de creacion futura (2026-12-11) en los metadatos, lo que sugiere posible inconsistencia en el registro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/toasterson/gemma-discipline-e4b-it
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Writeup del autor: https://huggingface.co/spaces/toasterson/gemma-discipline-halo-writeup
- Dataset: https://huggingface.co/datasets/toasterson/gemma-discipline-corpus
- Codigo: https://github.com/Toasterson/halo/tree/gemma-discipline
