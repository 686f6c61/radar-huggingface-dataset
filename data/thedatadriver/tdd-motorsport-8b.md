# Thedatadriver/tdd-motorsport-8b

## Resumen

TDD-Motorsport-8B es un ajuste fino (finetune) de Qwen/Qwen3-8B, desarrollado por The Data Driver, orientado a ingenieria de competicion en el automovilismo: Formula 1, Formula 2, FIA WEC e IMSA WeatherTech. Resuelve el problema de consultar y razonar sobre reglamentos FIA, estrategia de carrera, telemetria y datos de cronometraje mediante llamadas a herramientas estructuradas (MCP) y generacion de SQL de solo lectura, en lugar de responder de memoria.

El modelo pesa 8.190.735.360 parametros y se distribuye en un unico checkpoint GGUF Q4_K_M de 5,03 GB, ejecutable en Ollama o llama.cpp con una ventana de contexto configurada de 8192 tokens en el Modelfile incluido. Su relevancia practica radica en que separa el conocimiento estatico (reglamento) de los datos vivos (sesiones, vueltas, paradas), lo que permite integrarlo como interfaz de ingenieria dentro de un pipeline con herramientas externas y endpoints SQL.

Se trata de un modelo base tipo transformer denso (hereda la arquitectura de Qwen3-8B), post-entrenado en tres fases con SFT, GRPO con recompensa verificable y una mezcla de pesos (weight soup) seguida de alineacion LoRA. La licencia Apache-2.0 y la disponibilidad en formato GGUF lo hacen directamente desplegable en hardware de consumo o en una NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen/Qwen3-8B (no MoE en los metadatos publicados) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no es MoE segun los datos publicados) |
| Longitud de contexto | 8192 tokens (configurado en el Modelfile y en el ejemplo de llama-server); limite maximo de la ventana del modelo base no disponible |
| Tipos de cuantizacion | GGUF 4 bits Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

Otros datos tecnicos del repositorio: tamano total del repo 5,0 GB; ficheros `tdd-motorsport-qwen3-8b-v8-Q4_K_M.gguf` (5,03 GB), `Modelfile` y `eval_v8.json`; libreria declarada `gguf`; pipeline `text-generation`; soporte de tool calling y grounding en reglamentos FIA.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer autoregresivo denso de 8,19 mil millones de parametros, y se le aplica un post-entrenamiento en tres etapas descritas por el autor: (1) SFT de precision (version v6) sobre reglamentos FIA, fisica de estrategia, SQL de solo lectura, casos de rechazo estricto y trazas de 47 herramientas MCP, con 0 % de solapamiento respecto al benchmark de 100 casos; (2) GRPO con recompensa verificable (v7) orientado a esquemas exactos de herramientas MCP y calculos deterministicos de estrategia; y (3) una mezcla de pesos `0.55 * v6 + 0.45 * v7` seguida de una alineacion LoRA de precision (`r=32`, `lr=9e-5`, 2 epocas) ejecutada en NVIDIA L4.

No se publican cifras de tokens de entrenamiento, composicion detallada del dataset, tamanos de lote ni si hubo DPO. Tampoco se declara ninguna innovacion de decodificacion especulativa ni atencion lineal. El unico elemento de inferencia destacable documentado es el uso del chat template Jinja de Qwen3 con `--jinja` y `--reasoning-format deepseek` en llama-server, lo que indica que el modelo conserva el modo de razonamiento del base (etiquetas think) y que el autor recomienda exponerlo con ese formato.

## Capacidades

- Llamada a herramientas MCP en el dominio del automovilismo: enrutado de preguntas de Formula 1, FIA Formula 2, FIA WEC, IMSA WeatherTech, Monte Carlo de estrategia y telemetria a llamadas estructuradas entre 47 herramientas (15/15 en el benchmark).
- Generacion de SQL estandar de solo lectura sobre esquemas de cronometraje multi-serie, stints, paradas en boxes, fisica atmosferica y registro mecanico FIA (18/20).
- Grounding en reglamentos FIA: cita la estructura de los reglamentos deportivo, tecnico, financiero y operativo sin fabricar numeros de articulo (18/20).
- Fisica de estrategia de carrera: evaluacion de ventanas de undercut y overcut, degradacion de compuestos, descuento de parada por Safety Car y rotacion de tripulaciones en resistencia (18/20).
- Rechazo estricto: declina carreras futuras no publicadas o datos de cronometraje ausentes en lugar de adivinar ganadores o margenes (14/15).
- Generacion de texto conversacional en ingles con la biblioteca `transformers`/GGUF y compatibilidad con endpoints.
- Capacidades heredadas de Qwen3-8B en razonamiento y codigo, no verificadas de forma independiente por el autor en esta model card.
- No se declaran capacidades de vision, audio ni multilingues; la unica lengua anunciada es el ingles.

## Casos de uso

- Ingenieria de estrategia en directo: el modelo recibe el estado actual de los stints y, mediante las herramientas MCP de estrategia, devuelve una recomendacion razonada de undercut/overcut y ventana de parada con calculo de degradacion y descuento por Safety Car; su especializacion en fisica de estrategia (90 % en el benchmark) lo hace adecuado para asistentes de muro que necesitan respuestas reproducibles con temperatura baja.
- Analisis de datos de cronometraje con SQL: a partir de una pregunta en lenguaje natural sobre tiempos de vuelta o paradas, el modelo emite una consulta SQL de solo lectura contra los esquemas multi-serie, que se ejecuta en un motor como BigQuery (90 % de acierto en la tarea). El patron seguro es limitar permisos a SELECT y validar el SQL antes de exponerlo a produccion.
- Consulta reglamentaria para comisarios y equipos: el modelo localiza y cita la estructura del reglamento FIA (deportivo, tecnico, financiero, operativo) sin inventar articulos (90 %), util para filtrar preguntas frecuentes antes de escalar a un especialista humano.
- Agente de telemetria por conversacion: combinando MCP y SQL, el modelo puede encadenar varias llamadas (obtener sesion, vueltas, condiciones atmosfericas y comparar con un piloto de referencia) para responder preguntas de ingenieria de pista en varios pasos, siempre que se le proporcionen las herramientas de datos en vivo.
- Integracion como endpoint compatible en una API de analisis: el repo se marca como `endpoints_compatible`, de modo que puede desplegarse tras un proxy y conectarse a un MCP server de automovilismo para servir consultas a una herramienta web o a un cuadro de mando.
- Automatizacion de informes post-sesion: generar resumenes estructurados de clasificacion, vueltas rapidas y paradas a partir de las consultas SQL, con rechazo explicito cuando faltan datos de una sesion no disputada o no cargada.
- Asistente de rotacion de tripulaciones en resistencia (WEC/IMSA): usar la logica de estrategia para calcular repartos de tiempos de volante y ajustes por Safety Car en carreras de larga duracion.
- Evaluacion y prototipado local: con 5,03 GB en Q4_K_M, sirve como banco de pruebas de agentes MCP en portatiles Apple Silicon o GPUs de consumo sin salida a la nube, adecuado para desarrollo en paddock o en configuraciones de conectividad limitada.

## Benchmarks y rendimiento

Los datos siguientes proceden del `model-index` y de la model card del autor (resultados declarados, marcados como no verificados de forma independiente). El conjunto de evaluacion es `TDD-Motorsport-Bench v1.0`, con 100 casos bloqueados y cero solapamiento con entrenamiento.

Resultados de la version publicada (v8):

| Metrica | Valor |
|---|---:|
| Overall Pass Rate | 91,0 % |
| MCP Tool Calling | 100,0 % (15/15) |
| Strict Refusal | 93,3 % (14/15) |
| BigQuery SQL | 90,0 % (18/20) |
| FIA Regulations | 90,0 % (18/20) |
| Strategy Physics | 90,0 % (18/20) |
| Telemetry & Data | 80,0 % |
| Latencia media (L4, Q4_K_M) | 2,80 s |

Evolucion de versiones publicada por el autor (todas en Q4_K_M, latencia media en NVIDIA L4):

| Version | Overall | MCP Tools | BigQuery SQL | Strict Refusal | FIA Regs | Strategy Physics | Telemetry | Latencia media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v1 | 60,0 % | 0,0 % | 35,0 % | 46,7 % | 85,0 % | 95,0 % | 100,0 % | 30,89 s |
| v4 | 65,0 % | 0,0 % | 25,0 % | 73,3 % | 80,0 % | 95,0 % | 90,0 % | 11,05 s |
| v5 (GRPO) | 67,0 % | 0,0 % | 25,0 % | 80,0 % | 80,0 % | 100,0 % | 90,0 % | 8,20 s |
| v6 (SFT) | 86,0 % | 93,3 % | 70,0 % | 93,3 % | 90,0 % | 80,0 % | 90,0 % | 3,10 s |
| v7 (GRPO) | 85,0 % | 100,0 % | 65,0 % | 80,0 % | 85,0 % | 95,0 % | 90,0 % | 2,95 s |
| v8 (publicada) | 91,0 % | 100,0 % | 90,0 % | 93,3 % | 90,0 % | 90,0 % | 80,0 % | 2,80 s |

El autor indica que las trazas crudas de evaluacion estan en `eval_v8.json` dentro del repositorio. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card menciona como hermano de gama superior `Thedatadriver/tdd-motorsport-14b` para maxima precision en el benchmark.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5-6,5 GB con el archivo Q4_K_M de 5,03 GB, mas el espacio de contexto KV (aumenta con los 8192 tokens configurados). No se publica el consumo exacto.
- GPU recomendadas por el autor: una unica NVIDIA L4 es suficiente (2,80 s de latencia media en la evaluacion). No se indican cifras para A100, H100 ni RTX 4090.
- GPU de consumo: el autor afirma que se ejecuta en Apple Silicon, GPUs de consumo y portatiles; no se enumeran modelos concretos ni se publica el throughput en ellas.
- Opciones de despliegue: Ollama (`ollama run hf.co/Thedatadriver/tdd-motorsport-8b:Q4_K_M` o `ollama create` con el `Modelfile` incluido) y llama.cpp mediante `llama-server` con `--ctx-size 8192 --temp 0.1 --jinja --reasoning-format deepseek`. No se documentan configuraciones para vLLM ni TGI; el repo declara `endpoints_compatible` para el Hub.
- Latencia y throughput: latencia media de 2,80 s por caso en NVIDIA L4 con Q4_K_M; no se publica throughput en tokens por segundo.
- Recomendacion del autor para llamadas a herramientas y SQL: temperatura entre 0,1 y 0,2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Thedatadriver/tdd-motorsport-8b (este modelo) | 8,19 B | 8192 tokens (configurados) | Apache-2.0 | GGUF en Hugging Face, Ollama, llama.cpp | Benchmark propio 91,0 % overall, 100 % en MCP tools |
| Thedatadriver/tdd-motorsport-14b | No disponible en los datos | No disponible | No disponible en los datos | Hugging Face (referenciado en la model card) | Hermano de 14 B citado por el autor como opcion de maxima precision; sin cifras publicadas aqui |
| Qwen/Qwen3-8B (modelo base) | 8,19 B | No disponible | Apache-2.0 | Pesos abiertos en Hugging Face | Base generalista en ingles y multilingue; no evaluado en `TDD-Motorsport-Bench v1.0` |
| Otras alternativas comparables | No disponible | No disponible | No disponible | No disponible | No hay datos en la informacion proporcionada para establecer una comparativa independiente |

## Limitaciones y advertencias

- El modelo debe tratarse como interfaz de ingenieria con llamadas a herramientas, no como enciclopedia estatica de carreras: para resultados y clasificaciones de temporada en curso necesita herramientas de cronometraje en vivo o endpoints SQL conectados.
- Riesgo de alucinacion en numeros de articulo reglamentario, resultados y probabilidades si se le pregunta sin herramientas; el autor documenta un 93,3 % de rechazo estricto, por lo que aproximadamente 1 de cada 15 casos de datos ausentes puede no declinarse correctamente.
- Rendimiento por debajo del resto en la tarea de telemetria y datos (80,0 %), sensiblemente inferior a los resultados de MCP (100 %) y SQL/FIA/estrategia (90 % cada uno).
- Solo ingles documentado; no se declara soporte multilingue en esta ficha, aunque el modelo base Qwen3 si lo ofrezca.
- Ventana de contexto configurada en 8192 tokens; preguntas con volcados largos de telemetria o documentos reglamentarios completos pueden requerir truncado o recuperacion externa.
- Para llamadas a herramientas y SQL se recomienda temperatura de 0,1 a 0,2; valores mas altos pueden degradar la conformidad del esquema de llamada.
- Licencia Apache-2.0, derivada de Qwen/Qwen3-8B: permite uso comercial con las obligaciones de atribucion y aviso correspondientes; no se documentan restricciones adicionales por parte del autor.
- Metadatos del Hub con 0 descargas y 0 likes y publicado el 26 de diciembre de 2026: la madurez en produccion y la verificacion independiente de los benchmarks son limitadas.
- Resultados de benchmark declarados por el autor y marcados en el `model-index` como no verificados (`verified: false`); conviene reproducirlos con `eval_v8.json` antes de tomar decisiones de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Thedatadriver/tdd-motorsport-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Hermano de 14 B: https://huggingface.co/Thedatadriver/tdd-motorsport-14b
- Web del autor: https://thedatadriver.app
- API publica de automovilismo: https://api.thedatadriver.app
