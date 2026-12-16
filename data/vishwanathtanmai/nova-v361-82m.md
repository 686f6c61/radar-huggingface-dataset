# vishwanathtanmai/nova-v361-82m

## Resumen

`nova v 361.82m` es un modelo de lenguaje causal de 361,82 millones de parametros desarrollado por Malladi Vishwanath Tanmai (NOVA AI) mediante el SDK `nova-llm`. Se trata de un checkpoint autocontenido con arquitectura LlamaForCausalLM, disenado especificamente para generacion de codigo en 15 lenguajes de programacion y descripcion de hardware, ademas de conocimiento general en dominios cientificos (IA, biologia, quimica, matematicas, fisica, deep learning y machine learning).

El modelo se construye sobre una base Llama a la que se le fusionaron 128 adaptadores LoRA (rango 16, alpha 32) directamente en los pesos lineales, de modo que no requiere dependencias externas de adaptadores y carga como un checkpoint estandar de `transformers`. Su relevancia radica en que demuestra un enfoque de ajuste muy compacto: con solo 1.500 elementos de conocimiento (500 multidominio y 1.000 pares de preguntas y respuestas de codigo) y 3,28 millones de parametros entrenables (0,91% del total), consigue una precision del 97,83% en sondas de codigo sobre 2.073 tokens.

Con 8.192 tokens de contexto, 32 capas y atencion con GQA (15 cabezas de consulta y 5 de clave-valor), el modelo esta orientado a entornos con recursos limitados, incluyendo ejecucion en CPU, y se distribuye bajo licencia Apache 2.0 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (`model_type: llama`), transformer causal con GQA |
| Parametros totales | 361.821.120 (361,82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (`rope_theta = 100000`) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el modelo no documenta cuantizaciones oficiales) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, ~1,45 GB en float32) |

Especificaciones adicionales de arquitectura: tamano oculto de 960, tamano intermedio FFN de 2.560 con activacion SiLU, 32 capas transformer, 15 cabezas de consulta y 5 de clave-valor con `head_dim = 64`, vocabulario de 49.152 tokens con embeddings atados.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal estandar de tipo Llama con Grouped Query Attention (GQA), 32 capas y un tamano oculto de 960. El vocabulario es de 49.152 tokens con embeddings atados, y la ventana de contexto maxima es de 8.192 tokens con `rope_theta` de 100.000. El checkpoint publicado esta en float32 y ocupa aproximadamente 1,45 GB.

El entrenamiento se basa en un conjunto de 1.500 elementos de conocimiento: 500 elementos multidominio y 1.000 pares de preguntas y respuestas de codigo repartidos entre 15 lenguajes. El ajuste se realizo con 128 capas LoRA (en `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 32 capas) con rango 16 y alpha 32, lo que supone 3.276.800 parametros entrenables (aproximadamente el 0,91% del total). Se utilizo un controlador de adaptacion `ECALController(b0=1.2)`, optimizador AdamW y CosineAnnealingLR, seguido de un refuerzo de balance de clases para lenguajes subrepresentados (SQL, Bash, Verilog) y sondas en vivo sobre Java (`ArrayDeque`) y SQL (`DENSE_RANK`). Todos los adaptadores LoRA se fusionaron en los pesos lineales, por lo que el modelo final es autocontenido.

## Capacidades

- Generacion de codigo en 15 lenguajes: Swift, Python, Go, Ruby, Java, C++, TypeScript, PHP, JavaScript, Rust, Bash, Verilog, SQL, C y Kotlin.
- Descripcion de hardware en Verilog (por ejemplo, biestables D sincronos).
- Conocimiento general en dominios cientificos: IA, biologia, quimica, deep learning, machine learning, matematicas, fisica y dominio NOVA.
- Generacion de texto conversacional en formato pregunta-respuesta.
- Razonamiento de codigo de un solo paso: algoritmos clasicos como Two Sum, busqueda binaria, Dijkstra, Kadane, mochila 0/1, GCD euclideo y comprobacion de palindromos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles como idioma natural (el codigo cubre 15 lenguajes de programacion).
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Asistente de autocompletado de codigo en IDE: con 8.192 tokens de contexto y un formato de prompt fijo (`### Question:` / `### Answer:`), el modelo puede generar fragmentos de codigo deterministas en 15 lenguajes usando decodificacion greedy, adecuado para entornos de desarrollo con recursos limitados.
- Generacion de utilidades de linea de comandos en Bash: el modelo produce scripts seguros con cabeceras `set -euo pipefail`, util para automatizacion de tareas de administracion en pipelines.
- Consultas SQL analiticas: genera consultas con funciones de ventana como `DENSE_RANK` para informes de negocio (por ejemplo, top 3 salarios), integrable en herramientas de BI o notebooks.
- Educacion y tutoria de programacion: al estar ajustado sobre pares de preguntas y respuestas por lenguaje y dificultad, sirve para generar explicaciones y soluciones de ejercicios en entornos de aprendizaje.
- Prototipado de logica en Verilog: puede generar descripciones de hardware sencillas como biestables o circuitos sincronos, util en cursos de diseno digital o pruebas iniciales.
- Despliegue en CPU para entornos sin GPU: con 361,82M de parametros en float32 y una latencia media de 15,21 segundos en CPU (14 hilos, `max_new_tokens=96`), es viable en servidores modestos o equipos de desarrollo para generacion de codigo offline.
- Servicio REST local de generacion de codigo: el autor incluye `serve_nova_v360_web.py` con endpoint `POST /v1/generate` y playground en `http://localhost:8080/`, util para integrar el modelo en herramientas internas sin infraestructura de GPU.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a evaluaciones sobre el modelo standalone recargado, no a benchmarks estandar de la industria (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks estandar en la informacion disponible.

| Metrica | Valor |
|---|---|
| Precision de tokens en sondas de codigo (58 filas, 15 lenguajes, 2.073 tokens) | 97,83% |
| Perdida en sondas de codigo | 0,0969 |
| Perplejidad en sondas de codigo | 1,10 |
| Sondas de generacion en vivo y retencion | 12/13 (92,31%) |
| Latencia media de generacion en CPU (14 hilos, `max_new_tokens=96`) | 15,21 s |

Precision por lenguaje en sondas de codigo:

| Lenguaje | Tokens evaluados | Precision (%) | Perdida |
|---|---:|---:|---:|
| Swift | 144 | 99,31 | 0,0479 |
| Python | 132 | 99,24 | 0,0255 |
| Go | 147 | 98,64 | 0,0473 |
| Ruby | 121 | 98,35 | 0,0692 |
| Java | 174 | 98,28 | 0,0524 |
| C++ | 162 | 98,15 | 0,0557 |
| TypeScript | 156 | 98,08 | 0,0711 |
| PHP | 155 | 98,06 | 0,1026 |
| JavaScript | 137 | 97,81 | 0,0482 |
| Rust | 166 | 97,59 | 0,0832 |
| Bash | 81 | 97,53 | 0,2231 |
| Verilog | 62 | 96,77 | 0,1670 |
| SQL | 118 | 96,61 | 0,2188 |
| C | 175 | 96,57 | 0,1348 |
| Kotlin | 143 | 95,80 | 0,2233 |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,45 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe en cualquier GPU con 2-4 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers` (documentado por el autor), servidor web propio (`serve_nova_v360_web.py` con endpoint REST `/v1/generate`), y teoricamente compatible con text-generation-inference segun los tags del Hub, aunque no se documenta una receta oficial. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: latencia media de 15,21 s en CPU con 14 hilos y `max_new_tokens=96`; en sondas en vivo las latencias oscilaron entre 2,05 s (Bash) y 35,16 s (Java). No se publican datos de throughput en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. El modelo pertenece a la categoria de modelos de codigo de ~350M de parametros; alternativas habituales de esa franja (por ejemplo, modelos tipo Qwen2.5-Coder-0.5B o SmolLM2-360M) no aparecen evaluadas en la documentacion del autor, por lo que no es posible ofrecer una comparativa con cifras verificadas. Los datos de benchmarks disponibles son exclusivamente las sondas internas del autor descritas en la seccion anterior.

## Limitaciones y advertencias

- Entrenado sobre un conjunto muy pequeno de 1.500 elementos de conocimiento; el rendimiento fuera de los dominios y tareas documentados puede degradarse rapidamente.
- Riesgo alto de alucinacion en conocimiento general: el modelo esta ajustado para reproducir respuestas de un corpus reducido, no para razonamiento abierto.
- Las metricas publicadas (97,83% de precision en sondas de codigo) provienen de evaluaciones internas del autor sobre el mismo corpus de ajuste, no de benchmarks independientes; deben interpretarse con cautela.
- Idioma natural limitado al ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Contexto maximo de 8.192 tokens, insuficiente para repositorios grandes o conversaciones muy largas.
- El formato de prompt recomendado (`### Question:` / `### Answer:`) es rigido; desviarse de el puede degradar la calidad de las respuestas.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero al ser un modelo derivado de Llama conviene verificar las condiciones de la licencia base de Llama si el checkpoint original las hereda.
- Modelo con 0 descargas y 1 like en el Hub en el momento de la consulta: ecosistema y soporte comunitario practicamente inexistentes.
- No se documenta soporte de tool calling, agentes ni cuantizaciones oficiales, lo que limita su integracion en pipelines de produccion complejos.
- El autor recomienda decodificacion greedy o temperatura baja (0,1-0,3) con `repetition_penalty=1.08` para obtener codigo determinista; con muestreo libre la calidad puede ser inestable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vishwanathtanmai/nova-v361-82m
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
