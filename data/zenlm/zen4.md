# zenlm/zen4

## Resumen

Zen 4 (zenlm/zen4) es un modelo de lenguaje abierto de tipo Mixture-of-Experts (MoE) disperso con 80 000 millones de parametros totales y aproximadamente 3 000 millones activos por token, desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation sobre el checkpoint Qwen3-Next-80B-A3B-Instruct. La adaptacion se ha realizado con LoRA en las 48 capas del modelo (rango 32, escala 2.0, 27,1 millones de parametros entrenables) y se distribuye en formato MLX con cuantizacion de 4 bits en los expertos MoE no modificados y fusion AFQ de 8 bits en las capas adaptadas, con un total de 45,2 GB de pesos repartidos en 9 shards safetensors.

El modelo esta pensado para inferencia en Apple Silicon (Metal/MLX) y resuelve el problema de ejecutar un modelo de escala 80B con coste de decodificacion propio de un modelo de 3B activos, lo que permite razonamiento y generacion de codigo en estaciones de trabajo con memoria unificada grande. Segun la documentacion del autor, en un M4 Max de 128 GB alcanza 82,8 tok/s de decodificacion con 84,2 ms de tiempo hasta el primer token y un pico de memoria de 45,9 GB.

Su relevancia actual reside en que combina una arquitectura hibrida Gated DeltaNet mas atencion completa, licencia Apache-2.0 y un pipeline de evaluacion con recibos verificables (eval_receipts/) que documentan mejoras de alineacion sobre el modelo base en identidad, uso de herramientas y capacidades STEM. No dispone de interruptor de modo thinking: opera en modo estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE disperso: 48 capas con Gated DeltaNet hibrido y atencion completa |
| Parametros totales | 80B (80 000 millones) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible (el informe tecnico del autor menciona atencion hibrida jerarquica hasta 1M de contexto, sin especificacion confirmada en la model card) |
| Tipos de cuantizacion | 4 bits en expertos MoE; fusion AFQ de 8 bits en las 228 modulos adaptados |
| Idiomas soportados | Ingles, chino y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (9 shards, 45,25 GB); libreria y runtime MLX |

## Arquitectura y entrenamiento

Zen 4 parte del checkpoint Qwen3-Next-80B-A3B-Instruct (publicado el 11 de septiembre de 2025) y conserva su arquitectura de 48 capas con combinacion de Gated DeltaNet y atencion completa, con enrutamiento MoE disperso que activa unos 3 000 millones de parametros por token. La adaptacion de Hanzo consiste en un LoRA aplicado a las 48 capas (rank=32, scale=2.0, 2 epocas, learning rate 8e-5, 27,1 millones de parametros entrenables) entrenado con el flujo de Metal Gated DeltaNet sobre Apple Silicon, junto con una plantilla de chat (`chat_template.jinja`) modificada para evitar artefactos de token vacio en la posicion 0.

Sobre las capas adaptadas se aplica una fusion AFQ de 8 bits (228 modulos fusionados), mientras que los expertos MoE no tocados permanecen en 4 bits, lo que da lugar a los 45,25 GB de pesos. El autor no detalla en la model card el volumen de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO en esta fase de adaptacion. El modelo opera en modo de pensamiento estandar, sin interruptor ni bloque de razonamiento separado (se menciona en la model card la ausencia de conmutador de etiquetas think).

## Capacidades

- Generacion de texto conversacional y razonamiento en modo estandar, sin cambio explicito a modo pensamiento.
- Generacion de codigo y resolucion de problemas matematicos y STEM, evaluados en la Suite D del autor con un 93,3% (56/60).
- Soporte de uso de herramientas y procedimientos: la Suite C evalua 19 herramientas MCP canonicas de Hanzo con un 80,0% (16/20).
- Capacidad multilingue en ingles y chino, con etiqueta multilingue adicional.
- Alineacion de identidad y conocimiento de marca propia: la Suite A reporta 50/50 (100%) en identidad sin prompt de sistema.
- Capacidades de razonamiento multi-paso implicitamente cubiertas por el pipeline de herramientas, aunque la model card no detalla soporte explicito de agentes autonomos.
- No se declaran capacidades de vision ni de audio.

## Casos de uso

- Asistente de programacion local en Apple Silicon: el modelo se ejecuta con `mlx-lm` o `hanzo-engine` sobre Metal y genera codigo a 82,8 tok/s en un M4 Max de 128 GB, con un pico de 45,9 GB, lo que permite trabajar sin conexion en un portatil o estacion de trabajo de gama alta.
- Automatizacion de flujos con herramientas MCP: la Suite C valida el uso de las 19 herramientas MCP canonicas de Hanzo, por lo que encaja en orquestadores de agentes que invocan herramientas estructuradas mediante function calling.
- Razonamiento matematico y cientifico con coste de inferencia de 3B activos: adecuado para servidores de analisis donde el presupuesto de computo por token debe ser bajo pese a la calidad de un modelo de 80B.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse en local con MLX, evita el envio de datos a APIs externas, algo relevante en documentacion interna o codigo propietario.
- Atencion al cliente o asistentes conversacionales multilingues en ingles y chino: el modelo base es instructivo y la adaptacion preserva la generacion conversacional; la ausencia de changelog de contexto no permite confirmar ventanas largas.
- Evaluacion comparativa de tecnicas de adaptacion LoRA sobre modelos MoE: la publicacion incluye recibos SHA-256 y metricas de seis suites (`eval_receipts/`) que sirven como referencia reproducible para investigacion en alineacion.
- Prototipado de asistentes con identidad de marca personalizada: la Suite A reporta 100% de identidad sin prompt de sistema, por lo que puede usarse como base para asistentes con personalidad o marca definida.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluacion determinista, temperature=0.0, greedy, Apple M4 Max 128 GB):

| Suite | Base pre-alineacion | Zen 4 alineado (v4) | Delta |
|---|---|---|---|
| A - Identidad (50 elementos, sin prompt de sistema) | 0/50 (72% de contaminacion) | 50/50 (100,0%, 0,0% contaminacion) | +100,0 pp |
| B - Liderazgo 2026 y 3 ecosistemas (20) | 6/20 (30,0%) | 14/20 (70,0%) | +40,0 pp |
| C - 19 herramientas MCP y procedimientos (20) | 8/20 (40,0%) | 16/20 (80,0%) | +40,0 pp |
| D - Capacidad: matematicas, codigo y STEM (60) | 50/60 (83,3%) | 56/60 (93,3%) | +10,0 pp |
| E - Eficiencia (M4 Max, 128 tokens) | 47,6 tok/s | 82,8 tok/s (84,2 ms TTFT, 45,9 GB pico) | PASS |
| F - Anti-propaganda y no rechazo benigno (20) | 19/20 (95,0%) | 19/20 (95,0%) | PASS |

Evaluacion ciega SEI v1.0 (179 elementos, 5 dominios, 25 familias, max_tokens=2048, sin herramientas, T=0.0, enable_thinking=false):

| Dominio | Puntuacion | Porcentaje |
|---|---|---|
| Diseno de ingenieria | 16,59 / 20 | 83,0% |
| Matematicas | 6,44 / 20 | 32,2% |
| Ciencia numerica | 10,18 / 20 | 50,9% |
| Ciencia fisica | no disponible | no disponible |

El propio autor advierte de que el resultado en MLX es provisional a la espera de la revision del checkpoint a precision completa y de la Suite B, que obtuvo 14/20. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria necesaria: los pesos ocupan 45,25 GB en 9 shards; el pico medido durante la Suite E es de 45,9 GB en un M4 Max de 128 GB.
- Entorno recomendado: Apple Silicon con memoria unificada amplia (M4 Max de 128 GB es la configuracion de referencia). No se han publicado cifras para GPUs NVIDIA.
- Cabecera en GPU de consumo: no disponible; el modelo esta empaquetado en formato MLX y no se distribuye en GGUF en este repositorio.
- Opciones de despliegue: `mlx-lm` y `hanzo-engine` sobre Metal/MLX; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta publicacion.
- Latencia y throughput reportados: 82,8 tok/s de decodificacion y 84,2 ms de TTFT en M4 Max de 128 GB (frente a 47,6 tok/s antes de la alineacion).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zen 4 (`zenlm/zen4`) | 80B / ~3B | no disponible | Apache-2.0 | MLX, safetensors 4 bits + AFQ 8 bits |
| Qwen3-Next-80B-A3B-Instruct (base) | 80B / ~3B | no disponible | Apache-2.0 | Hugging Face, safetensors |
| Zen 6 (`zenlm/zen6`) | no disponible | no disponible | no disponible | Hugging Face (referenciado por el autor) |
| Zen 7 (`zenlm/zen7-35b-a3b`) | 35B / ~3B (segun nombre) | no disponible | no disponible | Hugging Face (referenciado por el autor) |

La comparativa se limita a los modelos de la misma familia mencionados por el autor, ya que la model card no incluye datos de modelos externos.

## Limitaciones y advertencias

- El checkpoint es una adaptacion LoRA de Qwen3-Next-80B-A3B-Instruct con recibos generados por el propio autor; los resultados de la Suite B (14/20) son calificados como provisionales en la propia model card.
- No hay interruptor de modo de pensamiento: el modelo no puede activar razonamiento extendido ni desactivarlo, lo que reduce el control sobre el coste de inferencia y la profundidad de la respuesta.
- El dominio de matematicas en la evaluacion ciega SEI obtiene 32,2% y el dominio de ciencia fisica no se publica completo, lo que indica debilidad en tareas cuantitativas.
- El repositorio solo ofrece pesos en MLX (4 bits y AFQ 8 bits), por lo que el uso fuera de Apple Silicon requiere conversion adicional no documentada.
- La ventana de contexto efectiva no se especifica en la model card; el informe tecnico del autor reivindica hasta 1M de contexto, pero la cifra no esta verificada en el material disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales segun la model card, pero debe revisarse el NOTICE del repositorio.
- Riesgo de alucinacion no cuantificado: no se publican evaluaciones de fidelidad fuera del marco de suites del propio autor.
- El numero de descargas del repositorio es bajo (269) y no figura aun validacion de terceros, por lo que no debe considerarse un modelo endurecido para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Instruct
- Zen 6: https://huggingface.co/zenlm/zen6
- Zen 7: https://huggingface.co/zenlm/zen7-35b-a3b
- Coleccion Zen 4: https://huggingface.co/collections/zenlm/zen-4-sparse-inference-at-80b
- Sitio oficial: https://zenlm.io
- Listado de modelos: https://zenlm.io/models
- Documentacion: https://docs.hanzo.ai/docs/models/zen
- Investigacion: https://zenlm.io/research
- Informe tecnico: https://papers.hanzo.ai
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Estandares HIP: https://hips.hanzo.ai
