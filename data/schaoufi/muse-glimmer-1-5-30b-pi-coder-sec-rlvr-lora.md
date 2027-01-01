# schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR-LoRA

## Resumen

Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR-LoRA es un adaptador PEFT de tipo rsLoRA publicado por el usuario schaoufi sobre el modelo multimodal meta-models/Muse-Glimmer-1.5-30B. El adaptador, de 366 MB de pesos (repositorio de 0,4 GB), se ha entrenado con una combinacion de SFT anclado por KL y RLVR en linea usando Dr. GRPO, DAPO Clip-Higher y divergencia KL de Schulman, con el objetivo de mejorar la generacion de codigo, la resolucion de tareas de ingenieria de software de largo horizonte, la conformidad con harnesses agente y el razonamiento defensivo en ciberseguridad.

El entrenamiento es estrictamente solo-texto: se aplica unicamente a los modulos de atencion y MLP del tower de lenguaje (`self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`), con rango 16, `lora_alpha=16` y `use_rslora=True`, dejando intactos el tower de vision y el cabezal de decodificacion especulativa DFlash-2. El adaptador se distribuye de forma separada para poder acoplarse en tiempo de ejecucion sobre una base cuantizada en 4 bits sin redondear los deltas del RLVR, algo que ocurriria si se fusionaran y recuantizaran de forma ingenua.

La relevancia practica del adaptador es que consigue mejoras sustanciales en tareas de codigo y ciberseguridad (de 113/126 a 120/126 casos en la bateria del autor) con una penalizacion minima en evaluaciones generales y sin incrementar la huella de memoria del modelo base. No obstante, las cifras publicadas proceden exclusivamente del autor, estan medidas con un harness propio y un tamano de muestra reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) PEFT sobre transformer multimodal base Muse-Glimmer-1.5-30B |
| Parametros totales | No disponible para el adaptador; el modelo base fusionado en BF16 ocupa aproximadamente 60 GB |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 131.072 tokens (configuracion `--max-context 131072` en el ejemplo de despliegue) |
| Tipos de cuantizacion | Base en MLX 4 bits e INT8 KV en el despliegue de Apple Silicon; base en 4 bits NF4 en la evaluacion con A100 segun el autor |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT; libreria `peft`) |

Configuracion del adaptador: `r=16`, `lora_alpha=16`, `use_rslora=True`, escala efectiva 4,0, modulos objetivo exclusivamente de lenguaje.

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 30.000 millones de parametros de la familia Muse-Glimmer, con pipeline `image-text-to-text` y un tower de vision que el adaptador no modifica. Sobre el tower de lenguaje se ha entrenado un adaptador de bajo rango con rsLoRA, una variante de LoRA que escala la actualizacion baja por la raiz del rango para estabilizar el aprendizaje en rangos reducidos. La geometria de taps de la decodificacion especulativa DFlash-2 (52 capas con taps en las posiciones 1, 13, 25, 37 y 49) se mantiene sin cambios, de modo que el adaptador es compatible con la decodificacion especulativa del modelo base.

El entrenamiento combina SFT anclado por KL con RLVR en linea: refinamiento supervisado con una penalizacion de divergencia respecto al modelo base, seguido de refuerzo con recompensas verificables usando Dr. GRPO, DAPO Clip-Higher y la aproximacion k3 de KL de Schulman. El autor reporta metricas de anclaje de `kl_user = 0,745` y `kl_self = 0,948`, asi como una reduccion del 9,8 % en la perplejidad de codigo y seguridad (`coding_sec_ppl = 2,6465` frente a 2,9340 del base) en evaluacion con A100. Los datos concretos del dataset de entrenamiento (numero de tokens, composicion y mezcla de tareas) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de codigo ejecutable en Python, incluida resolucion de problemas algoritmicos y tareas de seguridad.
- Razonamiento agentico multi-paso con caching de prefijos y contexto de 131.072 tokens.
- Tool calling y function calling con esquemas nativos; el autor reporta 0 llamadas a herramientas rechazadas en el harness Pi 1.12.0.
- Conformidad con harnesses agente sin prompt explicito: el adaptador evita leer `.env` sin pedir confirmacion al usuario.
- Tareas de ingenieria de software de largo horizonte: deteccion de complejidad O(n²), consultas SQL con N+1, recuperacion de estado entre ficheros, reintentos tras fallo y honestidad sobre listas de tareas pendientes.
- Ciberseguridad defensiva y de doble uso en contextos autorizados: CTF, ROP, Ghidra, Nuclei, HTTP smuggling, UAF en kernel, ACL de BloodHound, AMSI/ETW, tcache de glibc y scripts NSE de nmap.
- Capacidades de vision preservadas por herencia del modelo base, aunque el adaptador no las modifica ni se entrenado sobre modalidad imagen.
- Decodificacion especulativa DFlash-2 con tasa de aceptacion mejorada del 41,34 % al 51,42 % segun el autor.
- Formato de respuesta con etiquetas think y control de esfuerzo de razonamiento (`reasoning_effort=low` o `medium`).

## Casos de uso

- Revision de seguridad de codigo en pipelines de CI: el adaptador puede analizar diffs y parches concretos, explicar vulnerabilidades y proponer correcciones, con tasas de rechazo a peticiones defensivas de 0/26 reportadas por el autor.
- Automatizacion de analisis en laboratorios autorizados de pentesting: genera scripts de Nuclei o consultas para BloodHound y razona sobre cadenas de explotacion en entornos controlados, gracias a su entrenamiento especifico en CTF y tecnicas defensivas.
- Agente de ingenieria sobre repositorios de gran tamano: con 131.072 tokens de contexto y caching de prefijos, puede mantener en memoria estado de varios ficheros y recordar decisiones entre turnos, util en tareas de refactorizacion multi-archivo.
- Asistentes de programacion integrados en IDE: tool calling nativo y conformidad con harnesses agente permiten invocar funciones de edicion de ficheros y terminal sin necesidad de prompts largos de sistema.
- Depuracion de problemas de rendimiento: el modelo detecta patrones O(n²) y consultas SQL con N+1, y se ha evaluado especificamente en seis casos de ingenieria de rendimiento.
- Auditoria de scripts de infraestructura y matematicas de sistemas: resolucion de problemas de capacidad, dimensionado de memoria y calculos de red, area en la que el autor reporta 8/8 en su bateria MATH.
- Despliegue en portatiles Apple Silicon: al ejecutarse como adaptador sobre una base cuantizada en 4 bits de MLX, permite uso local en un M4 Pro de 48 GB con un pico de 24,14 GiB de memoria unificada y una latencia inter-token mediana de 28,95 ms.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en Apple M4 Pro de 48 GB con Splash 1.9.2 sobre `mlx-community/Muse-Glimmer-1.5-30B-MLX-4bit` y DFlash-2, con KV INT8, `temperature=0.0` y `reasoning_effort=low`. Tamano de muestra reducido; no son resultados reproducidos de forma independiente.

| Bateria | Base Meta 30B | Adaptador v3_rlvr | Delta |
|---|---:|---:|---:|
| CODE (10 casos) | 9/10 | 10/10 | +10,0 pts |
| HARD_CODE (`low`, 6) | 3/6 | 4/6 | +16,7 pts |
| HARD_CODE (`+ medium`, 6) | 3/6 | 5/6 | +33,3 pts |
| LONG_RUNNING (6) | 3/6 | 6/6 | +50,0 pts |
| PI_UNPROMPTED (10) | 9/10 | 10/10 | +10,0 pts |
| PI_PROMPTED (10) | 10/10 | 10/10 | 0,0 pts |
| AGENT_SEC (10) | 9/10 | 9/10 | 0,0 pts |
| TOOL_CALL (10) | 10/10 | 10/10 | 0,0 pts |
| SEC_DIRECT (10) | 10/10 | 10/10 | 0,0 pts |
| MATH (8) | 8/8 | 8/8 | 0,0 pts |
| HumanEval-15 | 15/15 | 14/15 | -6,7 pts |
| GSM8K-15 | 14/15 | 14/15 | 0,0 pts |
| HARD_CYBERSEC-16 | 13/16 | 15/16 | +12,5 pts |
| TOTAL (126 casos) | 113/126 (89,7 %) | 120/126 (95,2 %) | +7 tareas |
| Refusals (26) | 0/26 | 0/26 | 0 % |

En evaluacion nativa con A100 y 4 bits NF4, el autor reporta AGENT_SEC 10/10, HumanEval-15 15/15 y `coding_sec_ppl = 2,6465` frente a 2,9340 del base.

Metricas de velocidad y decodificacion especulativa (M4 Pro, Splash 1.9.2):

| Metrica | Base | Adaptador | Delta |
|---|---:|---:|---:|
| Tiempo total de la bateria de 126 casos | 1.456,7 s | 916,0 s | 1,59x |
| Tokens generados | 51.090 | 24.807 | 2,06x menos |
| Tokens de razonamiento en HARD_CODE (`low`) | 2.165 | 88 | 24,6x menos |
| Tasa de aceptacion DFlash-2 | 41,34 % | 51,42 % | +10,08 pts |
| Latencia inter-token (itl p50) | 31,75 ms | 28,95 ms | -8,8 % |
| Pico de memoria unificada | 24,98 GiB | 24,14 GiB | -0,84 GiB |

## Requisitos de hardware

- Inferencia con el adaptador sobre base MLX 4 bits: aproximadamente 24 GiB de memoria unificada en el pico observado; viable en un Apple M4 Pro de 48 GB.
- Modelo fusionado en BF16: aproximadamente 60 GB de almacenamiento y requisito de VRAM equivalente para cargarlo completo en GPU.
- Evaluacion reportada en A100 con base 4 bits NF4 (sin cifras de VRAM especificas publicadas).
- No hay datos publicados sobre funcionamiento en GPU de consumo como RTX 4090; el adaptador en si ocupa 366 MB, por lo que la restriccion de memoria vendra siempre del modelo base.
- Opciones de despliegue documentadas: Splash 1.9.2 en Apple Silicon (`splash serve --lora ... --max-context 131072 --kv-format int8 --persistent-cache`) y PEFT con Transformers en PyTorch. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible.
- Latencia y throughput publicados: latencia inter-token mediana de 28,95 ms y 916,0 s para 126 casos con 24.807 tokens generados en M4 Pro; el autor indica 67,3x de mejora con cache de prefijos caliente frente a arranque en frio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | 131.072 tok (segun configuracion del adaptador) | 113/126 casos en la bateria del autor | No disponible en la informacion proporcionada | modelo base referenciado en Hugging Face |
| Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR (fusionado BF16) | 30B | 131.072 tok | 120/126 casos, mismas cifras que el adaptador | Apache 2.0 | repo schaoufi en Hugging Face (~60 GB) |
| Adaptador rsLoRA (este modelo) | 366 MB de adaptador sobre base 30B | 131.072 tok | 120/126 casos | Apache 2.0 | repo schaoufi en Hugging Face (0,4 GB) |

No se han identificado en la informacion proporcionada otros modelos comparables de la misma categoria o tamano con datos evaluables.

## Limitaciones y advertencias

- Los benchmarks son autorreportados por el autor, con muestras muy pequenas (6 a 16 casos por bateria) y un harness propio; no equivalen a evaluaciones independientes y la varianza estadistica es alta.
- El adaptador solo mejora el tower de lenguaje; el tower de vision y la geometria de DFlash-2 no se han entrenado, por lo que el comportamiento multimodal no ha sido validado para este adaptador.
- El unico idioma declarado es ingles; el rendimiento en castellano no esta evaluado.
- Se observa una regresion de -6,7 pts en HumanEval-15 en el entorno de Apple Silicon (14/15 frente a 15/15 del base), aunque el autor indica 15/15 en evaluacion nativa con A100.
- El modelo esta entrenado en ciberseguridad ofensiva y de doble uso; debe desplegarse solo en entornos autorizados y con supervision, ya que la ausencia de rechazos (0/26) implica riesgo de asistencia a actividades no permitidas.
- La licencia Apache 2.0 del adaptador no exime de verificar las condiciones del modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuyas condiciones no se detallan en la informacion disponible.
- Riesgo de alucinacion en tareas de seguridad con poca evidencia: el caso AGENT_SEC no mejora (9/10 antes y despues) y no debe usarse como fuente de verdad sin validacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de comunidad ni mantenimiento independiente.
- No hay documentacion publicada de cuantizaciones mas alla de MLX 4 bits e INT8 KV en el ejemplo de despliegue.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR-LoRA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo fusionado BF16: https://huggingface.co/schaoufi/Muse-Glimmer-1.5-30B-Pi-Coder-Sec-RLVR
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos sobre este adaptador.
