# SLM-Records/Sqersters__MinVoid-1.0

## Resumen

MinVoid-1.0 es un modelo de lenguaje causal byte-level de 2,96 millones de parámetros entrenado desde cero por SLM-Records, sin tokenizador ni pre-tokenización: el texto de entrada se codifica directamente como bytes UTF-8, con un vocabulario de 258 símbolos (bytes 0-255 más BOS 256 y EOS 257). Se trata de un transformer decoder-only de 6 capas y dimensión 128 que incorpora dos mecanismos de atención propios: GLA (Grouped Latent Attention, arXiv:2505.21487) y XSA (Exclusive Self-Attention, arXiv:2603.09078).

El modelo se plantea como una pieza experimental de investigación a escala muy pequeña: fue entrenado con unos 250 millones de tokens en aproximadamente 45 minutos sobre una única GPU de consumo, con una ventana de contexto de 512 tokens. Su interés actual es doble: por un lado, sirve de banco de pruebas reproducible para evaluar arquitecturas de atención con caché KV comprimida en latentes; por otro, demuestra que un modelo byte-level sin tokenizador puede entrenarse de forma viable en hardware doméstico.

Los resultados publicados son coherentes con su escala: el índice compuesto Int Index es 2,39 y los scores de benchmarks están en el entorno del azar (HellaSwag 25,93; PIQA 51,41; ARC-Challenge 24,32). No es, por tanto, un modelo para producción, sino una referencia técnica para estudio de arquitecturas y métodos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GLA (Grouped Latent Attention) y XSA (Exclusive Self-Attention); FFN SwiGLU, pre-RMSNorm, RoPE (theta 10000) |
| Parametros totales | 2.959.232 (2,96 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles en los metadatos del Hub; los datos de entrenamiento son en ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (con código personalizado `modeling_minvoid.py`) |

## Arquitectura y entrenamiento

MinVoid-1.0 es un transformer causal de 6 capas con `d_model` 128, 4 cabezas de consulta de dimensión 32 y 2 cabezas latentes de dimensión 64 para GLA. La caché KV almacena latentes en lugar de claves y valores completos, con 128 valores por token y capa, lo que reduce el coste de memoria de la atención frente a una implementación estándar. XSA se define como la salida de la atención menos su proyección sobre el vector de valor propio. El bloque FFN usa SwiGLU con dimensión oculta 1120 (aproximadamente 8,8x `d_model`) y los embeddings están atados entre entrada y salida. El vocabulario es puramente byte-level: 258 tokens correspondientes a los bytes 0-255, BOS 256 y EOS 257, de modo que el tokenizador se reduce a `s.encode('utf-8')` y `bytes(ids).decode('utf-8', errors='replace')`.

El entrenamiento abarcó unos 250 millones de tokens con cerca de 4,2 GB de texto en inglés: light novels, TinyStories, wikitext-103, OASST1, datos de instrucciones alpaca/dolly, corpus de conversación cotidiana, problemas de matemáticas al estilo GSM8K, MathInstruct, OpenMathReasoning-CoT y corpus de diccionario y citas. Se excluyeron las particiones de evaluación de benchmarks. No se indican fases de RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva mediante el metodo `generate_bytes`, que implementa un bucle de decodificacion con caché latente GLA.
- Codificacion byte-level directa: acepta cualquier cadena UTF-8 sin tokenizador externo.
- Aprendizaje de estilos de datos variados: ficcion, wiki, instrucciones y problemas matematicos al estilo GSM8K.
- No se documentan `tool calling`, function calling ni modos de razonamiento extendido.
- No se documentan capacidades de vision, audio ni agentes multi-paso.
- El soporte multilingue no esta declarado; los datos de entrenamiento proceden de corpus en ingles.

## Casos de uso

- Investigacion de arquitecturas de atencion: permite medir en hardware de consumo el impacto de la atencion latente GLA y de XSA sobre un modelo de 2,96 M de parametros, con un coste de entrenamiento de unos 45 minutos en una GPU.
- Estudio de modelos byte-level: sirve para experimentar con codificacion UTF-8 directa sin tokenizador y analizar el comportamiento de los modelos frente a vocabularios de 258 simbolos.
- Prototipado de caché KV comprimida: la caché de 128 valores por token y capa permite validar ideas de reduccion de memoria de atencion antes de escalar a modelos mayores.
- Docencia y aprendizaje practico: el tamaño (2,96 M) y el tiempo de entrenamiento permiten reproducir el pipeline completo en una sola GPU de consumo.
- Evaluacion de pipelines con `lm-evaluation-harness`: el autor publica el protocolo de evaluacion 0-shot, lo que lo convierte en un caso de prueba reproducible para integrar modelos pequenos en el arnes.
- Generacion de texto en entornos extremadamente limitados: al ocupar pocos megabytes de pesos, permite demostrar inferencia local con cuantizacion o en CPU, aunque la calidad resultante es muy baja.
- Experimentos de analisis de tokens y logits a nivel de byte, utiles para interpretabilidad de modelos pequenos.

## Benchmarks y rendimiento

Evaluados en 0-shot con el protocolo Open SLM Leaderboard:

| Benchmark | Resultado |
|---|---|
| HellaSwag (acc_norm) | 25,93 |
| ARC-Easy (acc_norm) | 26,43 |
| ARC-Challenge (acc_norm) | 24,32 |
| Combined ARC | 25,37 |
| PIQA (acc_norm) | 51,41 |
| ArithMark-3 (acc_norm) | 29,80 |
| Int Index | 2,39 |

El Int Index se define como (HellaSwag + ARC + PIQA + 0,65 x ArithMark-3) / 3,65, con normalizacion N(score, chance) = 100*(score - chance)/(100 - chance) y probabilidades de azar de 25, 25, 50 y 25 respectivamente. La evaluacion se realizo con `lm-evaluation-harness` para HellaSwag, ARC y PIQA y con el protocolo oficial de ArithMark-3. Los valores estan en el entorno del azar salvo PIQA, que se sitúa ligeramente por encima.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en precisión completa ocupan alrededor de 6 MB (2,96 M de parametros x 2 bytes en fp16), por lo que la inferencia cabe en memoria de cualquier GPU moderna y en CPU.
- GPU recomendadas: cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) o incluso CPU; no se requiere A100 ni H100. El entrenamiento del autor se realizo en una única GPU de consumo en unos 45 minutos para 250 M de tokens.
- Cabe en consumer GPU: si, con un margen enorme; la restriccion real es el coste de la atención sobre la ventana de 512 tokens, no la memoria de pesos.
- Opciones de despliegue: via `transformers` con `trust_remote_code=True` para cargar `modeling_minvoid.py`; el ejemplo incluido se ejecuta con `python run.py "your prompt"`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el método `model.generate()` genérico no está soportado y debe usarse `generate_bytes`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas frente a modelos comparables de la misma categoría (modelos byte-level o SLM de menos de 5 M de parámetros). El autor incluye una imagen de comparación con el Open SLM Leaderboard (`leaderboard_comparison.png`), pero no se dispone de las cifras de los modelos de contraste.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MinVoid-1.0 | 2,96 M | 512 tokens | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Escala mínima: con 2,96 M de parámetros y 250 M de tokens de entrenamiento, el conocimiento del mundo y la calidad de generación son muy limitados; los benchmarks están en el entorno del azar.
- Riesgo alto de alucinación y de texto incoherente en generaciones largas, especialmente fuera del dominio de los datos de entrenamiento.
- Ventana de contexto de 512 tokens, insuficiente para tareas de contexto largo o conversaciones extensas.
- Datos de entrenamiento exclusivamente en inglés: aunque la codificación byte-level admite cualquier UTF-8, no hay garantía de calidad en otros idiomas.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el modelo no es apto para producción por su calidad.
- Dependencia de código personalizado: requiere `trust_remote_code=True` para cargar `modeling_minvoid.py`, lo que implica revisar el código antes de ejecutarlo en entornos de confianza.
- No funciona con `model.generate()` estándar; debe usarse `generate_bytes`, lo que limita la compatibilidad con frameworks de inferencia habituales.
- Repositorio sin tracción: 0 descargas y 0 likes en el Hub, sin pipeline declarado ni idiomas declarados en los metadatos, lo que sugiere un proyecto experimental y sin mantenimiento verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Sqersters__MinVoid-1.0
- Paper GLA (Grouped Latent Attention): https://arxiv.org/abs/2505.21487
- Paper XSA (Exclusive Self-Attention): https://arxiv.org/abs/2603.09078
