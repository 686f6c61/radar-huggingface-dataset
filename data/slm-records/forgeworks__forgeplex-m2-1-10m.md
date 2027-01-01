# SLM-Records/ForgeWorks__ForgePlex-M2.1-10M

## Resumen
ForgePlex-M2.1-10M es un modelo de lenguaje decoder-only de 9,99 millones de parametros desarrollado por ForgeWorks y publicado en el Hub bajo el perfil SLM-Records. Se entrenó sobre 40.000 millones de tokens y es la iteración mas refinada de la familia M2: amplía la capa feed-forward de 707 a 712 neuronas intermedias, reentrena el tokenizador y alarga el entrenamiento con mejor ajuste hiperparamétrico.

La arquitectura combina GQA (8 cabezas de consulta, 2 de clave/valor, head_dim=32), RoPE estilo NeoX, RMSNorm y SwiGLU, con puertas de salida de atención inspiradas en Qwen3.5 en todas las capas y puertas de refresco estilo GPT-S2 en las capas 5 y 10 (kernel 9). El modelo tiene 11 capas de 256 dimensiones ocultas, vocabulario BPE personalizado de 4.096 tokens, contexto de 1.024 tokens y pesos atados entre embedding y cabeza de salida.

Su relevancia radica en demostrar cuánto rendimiento se puede extraer en el regimen por debajo de los 10 millones de parametros, donde modelos así caben en cualquier dispositivo, incluso CPU o microcontroladores con memoria suficiente. Su licencia Apache-2.0 lo hace apto para experimentación y despliegue comercial sin restricciones de peso, aunque su escala limita drásticamente el razonamiento de alto nivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer con GQA, RoPE (NeoX even/odd, theta=5.000), RMSNorm (eps=1e-6), SwiGLU, attention output gates y refresh gates |
| Parametros totales | 9.991.938 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | no disponible (repo en safetensors; el código de ejemplo carga en float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (con requirements de custom_code / trust_remote_code) |

Otras especificaciones: 11 capas x 256 dimensiones ocultas, intermedias SwiGLU = 712, atencion 8Q/2KV con head_dim=32, refresh gates en capas 5 y 10 con kernel 9, sin bias, weight tying, vocabulario BPE custom de 4.096 tokens, XSA desactivado.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only con atención multi-consulta agrupada (GQA) de 8 cabezas de consulta y 2 de clave/valor con dimension de cabeza 32. La codificacion posicional es RoPE con theta=5.000 en disposicion NeoX even/odd. La normalizacion es RMSNorm con eps=1e-6 y la feed-forward es SwiGLU con tamaño intermedio 712. Cada capa incorpora una attention output gate ("Qwen3.5-style"), y las capas 5 y 10 contienen refresh gates ("GPT-S2-style") con kernel 9 que reintroducen informacion de estados previos. XSA está desactivado. Los pesos conservan el layout original de claves (sin remapeo Llama) y usan weight tying entre embedding y capa de salida.

El entrenamiento se realizó sobre 40.000 millones de tokens, lo que supone una ratio de aproximadamente 4.000 tokens por parametro. Respecto a M2, la versión 2.1 amplía la feed-forward de 707 a 712 neuronas, reentrena el tokenizador BPE personalizado y alarga el entrenamiento con ajuste de hiperparametros. No se detalla en la información disponible la composición del dataset, ni si hubo RLHF, DPO o decodificación especulativa.

## Capacidades
- Generacion de texto auto-regresiva en ingles a partir de prompts cortos.
- Continua un prefijo ("Once upon a time") con un máximo configurable de tokens nuevos, tal como el snippet de uso.
- Compatible con el ecosistema transformers mediante `AutoModelForCausalLM` y `trust_remote_code=True`.
- Ejemplo de descodificacion greedy (`do_sample=False`) y control basico de tokens generados.
- Evaluación en tareas de sentido comun y aritmetica de baja complejidad: HellaSwag, ARC, PIQA y ArithMark-3.
- No se declara soporte de tool calling, function calling, agentes, multi-turno, vision, audio ni modo de razonamiento extendido.
- No se declara capacidad multilingue: solo ingles.

## Casos de uso
- Prototipado de pipelines de generacion de texto en transformers: util para validar integraciones de custom_code, tokenizers BPE propios y configuraciones GQA en entornos de desarrollo antes de escalar a modelos mayores.
- Pruebas de cuantizacion y benchmarking de inferencia en ludado: su tamaño de ~10M permite medir latencias y comportamiento de kernels en CPU, Raspberry Pi, moviles o aceleradores embebidos sin coste de GPU.
- Educacion e investigacion: modelo manejable para explicar mecanismos como RoPE, RMSNorm, SwiGLU, GQA y puertas de atencion en un caso real de bajo coste.
- Generacion de completions cortas con contexto acotado (hasta 1.024 tokens): util para experimentos de prompting con plantillas fijas en ingles, como continuar frases o encabezados.
- Investigacion sobre arquitecturas alternativas: permite estudiar el efecto de refresh gates y attention output gates frente a un transformer equivalente sin estas puertas.
- Evaluaciones comparativas por debajo de 10M: util como baseline en rankings experimentales de modelos <10M usando HellaSwag, PIQA o ARC.
- Despliegue en edge como demostrador local: con 9,99M parametros y pesos en float32 ocupa aproximadamente 40 MB, viable para demos offline sin GPU.

## Benchmarks y rendimiento

| Benchmark | ForgePlex-M2.1-10M |
|---|---|
| Intelligence Index | 10,70 |
| HellaSwag | 29,09 % |
| ARC (combined) | 29,66 % |
| PIQA | 59,14 % |
| ArithMark-3 | 35,50 % |

La model card afirma que M2.1 lidera a los modelos <10M actuales en HellaSwag y PIQA y se mantiene competitivo en ARC y ArithMark, pero no se proporcionan tablas numericas de los modelos comparados, solo graficos (`chart_competitors.png`, `chart_m2_vs_m21.png`). No hay datos publicados de MMLU, HumanEval, GSM8K u otros benchmarks mayores. Frente a M2, se indica mejora en HellaSwag, PIQA y ArithMark y ARC aproximadamente igual, sin valores concretos.

## Requisitos de hardware
- VRAM estimada para inferencia: ~40 MB en float32 (pesos completos), ~20 MB en float16/bf16, ~6-10 MB en cuantizaciones de 4 bits (no se publican archivos cuantizados).
- GPU recomendadas: cualquiera de gama baja o integrada; funciona en GTX 1050, GTX 1650, RTX 3050, Intel Arc A380 o incluso en CPU moderna. No necesita A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer e incluso en placas con eMMC o en microcontroladores con al menos 40-64 MB de RAM libre.
- Despliegue: transformers con `trust_remote_code=True` como via oficial; la compatibilidad con llama.cpp, Ollama o TGI no está declarada y dependera de que se implemente la arquitectura `forgeplex_m2` y las puertas personalizadas.
- Latencia y throughput: no disponibles; al tamaño de 9,99M con contexto 1.024, en CPU el throughput sera del orden de cientos de tokens por segundo (estimacion; no validada con datos del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento declarado | Notas |
|---|---|---|---|---|---|
| ForgePlex-M2.1-10M | 9,99M | 1.024 | Apache-2.0 | HellaSwag 29,09 %, PIQA 59,14 %, ARC 29,66 %, ArithMark 35,50 % | GQA + attention output gates + refresh gates |
| ForgePlex-M2 | no disponible (misma clase) | 1.024 | Apache-2.0 | Inferior en HellaSwag, PIQA y ArithMark según el autor | Intermedia 707, tokenizador anterior |
| Otros modelos <10M (referenciados en graficos) | no disponible | no disponible | no disponible | no disponible (solo curva comparativa) | No se listan nombres ni cifras |

No se dispone de datos numericos concretos de modelos competidores en la información proporcionada; la comparativa queda limitada a los graficos del autor y a la afirmacion de liderazgo en HellaSwag y PIQA dentro de la categoría <10M.

## Limitaciones y advertencias
- Escala muy reducida: 9,99M parametros implican conocimiento del mundo minimo, razonamiento aritmetico bajo (ArithMark-3 35,50 %) y alta tasa de alucinaciones; no es apto para decisiones factuales.
- Contexto de solo 1.024 tokens, limitando el dialogo multi-turno y las tareas que requieren contexto largo.
- Solo ingles: no se declara soporte multilingue, por lo que su uso en castellano sera ineficaz pese a la licencia abierta.
- Requiere `trust_remote_code=True` y código personalizado (`forgeplex_m2`), lo que implica revisar el codigo del repo por seguridad antes de ejecutarlo.
- Rendimiento competitivo frente a modelos <10M según el autor, pero sin comparativas publicadas con cifras verificables: no puede extrapolarse a tareas reales.
- Licencia Apache-2.0 sin restricciones para uso comercial, aunque el autor cita "ForgeWorks/ForgePlex-M2.1-10M" en la model card mientras el ID del Hub es `SLM-Records/ForgeWorks__ForgePlex-M2.1-10M`; hay que asegurarse de cargar el ID correcto.
- Repo creado el 31 de diciembre de 2026 con 0 descargas y 0 likes: ecosistema e integraciones inexistentes en el momento de la ficha.
- No se publican datos sobre sesgos, ni archivos cuantizados, ni benchmarks adicionales, lo que dificulta una evaluación exhaustiva.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/ForgeWorks__ForgePlex-M2.1-10M
- README citado (modelo original referenciado por el autor): https://huggingface.co/ForgeWorks/ForgePlex-M2.1-10M
- Repositorio de codigo adicional (usage.py, assets): solo disponible a traves del repo del Hub, sin enlaces externos adicionales en la busqueda web.
