# tablinum/Lite-Beam-2.6B

## Resumen
Lite-Beam 2.6B es una cuantización GGUF del modelo LiquidAI LFM2.5-2.6B-Instruct publicada por el usuario tablinum en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una reconstrucción manual del mapa de tensores (tensor map) de los pesos originales para comprimir el modelo hasta 1,19 GiB manteniendo el rendimiento del cuantizado estándar de 4,1 bits por peso.

La propuesta resuelve un problema concreto en entornos locales y de borde: conservar la calidad de razonamiento de un modelo de 2,6B parámetros dentro de un presupuesto de memoria de un par de gigabytes, apto para inferencia en CPU, GPU con poca VRAM, dispositivos de borde y despliegues sin conexión. Se ofrece en dos niveles (rungs) de cuantización medidos de extremo a extremo: uno de 3,80 bpw (1,19 GiB) y otro de 4,72 bpw (1,48 GiB).

El modelo base son 2.697.198.592 parámetros en formato completo, con licencia LFM Open v1.0 y soporte únicamente del inglés. Las cuantizaciones están en formato GGUF y se ejecutan con llama.cpp. Es relevante ahora por su enfoque metodológico reproducible (mapa de tensores explícito con protección de tensores sensibles) y por su evaluación estadística con intervalos de confianza sobre 2.500 preguntas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base LFM2.5-2.6B-Instruct (mapa de tensores manual sobre pesos originales) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (en evaluación se usan 2.048 tokens; capacidad máxima del modelo base no especificada) |
| Tipos de cuantizacion | GGUF; dos niveles publicados: 3,80 bpw (1,19 GiB) y 4,72 bpw (1,48 GiB); tipos de tensor específicos: atención V fijada en Q5_K en las 8 capas de atención, `token_embd` en Q4_K, primer y último bloque una escala superior, FFN en el nivel más bajo seguro |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-v1.0 (licencia de tipo "other") |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento
El modelo original LFM2.5-2.6B-Instruct es un transformer de 2,6B parámetros con 30 bloques y 8 capas de atención. Lite-Beam no modifica la arquitectura: es un mapa de tensores (tensor map) construido a mano que asigna un tipo de cuantización distinto a cada tensor en lugar de aplicar una cuantización uniforme con una sola bandera.

El diseño clave es la protección selectiva de tensores sensibles: la proyección de valores (V) de la atención queda como mínimo en Q5_K en las 8 capas de atención, los embeddings (`token_embd`) se mantienen en Q4_K, y el primer y el último bloque suben un nivel completo. El cuerpo de las FFN recibe la cuantización más baja que resultó segura. Esta asignación se verificó en disco y se publica junto con su hash para reproducir el archivo byte a byte.

No hay datos de entrenamiento propios: el autor no entrenó el modelo, solo cuantizó pesos de LiquidAI. Tampoco se describe en la información disponible el método de alineación del modelo base (RLHF, DPO, etc.). El benchmark empleado usa un instrumento congelado de 2.500 preguntas de opción múltiple con respuesta de una letra extraídas de MMLU-Pro, GPQA y BBH, con protocolo `llama-server -ngl 99`, contexto de 2.048 tokens, 12 hilos, prefijo de respuesta forzado y argmax sobre las letras A–J.

## Capacidades
- Generación de texto conversacional en inglés, en formato chat (pipeline text-generation, tag "conversational").
- Razonamiento de nivel 2,6B verificado en MMLU-Pro, GPQA y BBH mediante el instrumento de evaluación del autor.
- Inferencia local y sin conexión en llama.cpp, con soporte de CPU y de GPU.
- Compatible con endpoints estilo OpenAI a través de la herramienta terrabeam, que expone `http://127.0.0.1:8080/v1`.
- Memoria a largo plazo opcional mediante la bandera `--memory long-term` de terrabeam.
- Proxy hacia ejecuciones existentes de Ollama, LM Studio o vLLM con `terrabeam proxy`.
- Integración documentada con Open WebUI, Claude Code, Cursor y otros clientes.
- No se mencionan capacidades de visión, audio, tool calling ni modo de pensamiento en la información disponible.

## Casos de uso
- Asistentes locales en portátiles sin GPU: el archivo de 1,19 GiB permite ejecutar el modelo en CPU con llama.cpp o en una GPU integrada, manteniendo el razonamiento de un 2,6B con calidad comparable a un Q3_K_M estándar.
- Aplicaciones de escritorio con presupuesto de memoria ajustado: integrar el modelo en un cliente de chat local que debe caber en menos de 2 GB de VRAM o RAM dedicada al modelo.
- Despliegue en sistemas de borde o embebidos con GPU pequeñas: el nivel de 4,72 bpw (1,48 GiB) ofrece respuestas estadísticamente indistinguibles del modelo F16 original según la evaluación del autor, con un espacio 5 % menor que Q4_K_M.
- Alternativa local a APIs en la nube en entornos aislados o sin conexión: el modelo funciona offline y expone una API compatible con OpenAI mediante terrabeam, lo que facilita migrar clientes existentes.
- Prototipado de agentes y pipelines con clientes de desarrollo: la documentación de terrabeam incluye soporte para Cursor, Claude Code y Open WebUI, lo que permite usarlo como backend local en herramientas de programación asistida.
- Evaluación y experimentación metodológica en cuantización: el repo publica el mapa de tensores, el hash y los resultados por ítem del benchmark, permitiendo reproducir el archivo byte a byte y analizar el impacto de proteger tensores sensibles.
- Estudios de consumo energético y latencia en despliegues on-premise: el nivel 3,80 bpw reduce el tamaño un 6,2 % frente a Q3_K_M estándar con un empate estadístico de precisión, útil para comparar eficiencia en hardware fijo.

## Benchmarks y rendimiento
Instrumento: 2.500 preguntas de opción múltiple con respuesta de una letra de MMLU-Pro, GPQA y BBH. Métrica: aciertos sobre 2.500. Protocolo: `llama-server -ngl 99`, contexto 2.048, 12 hilos, prefijo de respuesta forzado, argmax sobre A–J.

| Variante | bpw | Tamaño | Aciertos / 2500 | Comparación | Resultado estadístico |
|---|---|---|---|---|---|
| Lite-Beam 3,80 bpw | 3,80 | 1,194 GiB | 734 | vs. Q3_K_M estándar (740; 1,273 GiB) | −0,0024 de precisión, p = 0,81 (empate), 6,2 % menos de bytes |
| Lite-Beam 4,72 bpw | 4,72 | 1,48 GiB | 767 | vs. F16 base (779; 5,03 GiB) | p = 0,45 (indistinguible), 5,0 % menor que Q4_K_M con igual precisión (p = 0,40) |
| Q3_K_M estándar | no disponible | 1,273 GiB | 740 | — | — |
| Q4_K_M estándar | no disponible | no disponible | igual que Lite-Beam 4,72 bpw | — | — |
| F16 base | 16 | 5,03 GiB | 779 | — | — |

No se han publicado resultados de benchmarks en la información disponible más allá del instrumento descrito (no hay desglose por MMLU-Pro, GPQA o BBH por separado, ni HumanEval, GSM8K u otros).

## Requisitos de hardware
- VRAM estimada para inferencia: ≈1,2 GB para el nivel 3,80 bpw y ≈1,5 GB para el 4,72 bpw, más el overhead de contexto (evaluado con 2.048 tokens).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el nivel bajo; el modelo cabe en GPU integradas y en tarjetas de consumo como RTX 3050, RTX 4060 o superiores. No requiere A100/H100.
- Cabe en GPU de consumo: sí, en todas las tarjetas con ≥2 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`, `-ngl 99` en el protocolo de evaluación), herramienta terrabeam del autor (instalación con `install.sh` o `install.ps1` en Windows), y proxy hacia Ollama, LM Studio o vLLM mediante `terrabeam proxy --upstream <URL> --format tablinum`.
- Latencia y throughput: no disponibles de forma explícita; la evaluación se hizo con 2.048 tokens de contexto y 12 hilos.
- Medios de instalación: `curl -fsSL https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh | sh` (Windows: `irm .../install.ps1 | iex`), seguido de `terrabeam run tablinum/Lite-Beam-2.6B`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lite-Beam 2.6B (este) | 2,6B | no disponible | 3,80 y 4,72 bpw; 1,19 y 1,48 GiB | LFM Open v1.0 | Hugging Face, 249 descargas |
| LiquidAI LFM2.5-2.6B-Instruct (base) | 2,6B | no disponible | F16; 5,03 GiB | LFM Open v1.0 | Hugging Face |
| Q3_K_M estándar de LFM2.5-2.6B | 2,6B | no disponible | 1,273 GiB | LFM Open v1.0 | Paquete de cuantizaciones del modelo base |
| Q4_K_M estándar de LFM2.5-2.6B | 2,6B | no disponible | > 1,48 GiB (5 % mayor que Lite-Beam 4,72 bpw) | LFM Open v1.0 | Paquete de cuantizaciones del modelo base |

La comparación se limita a variantes del mismo modelo base, ya que la información disponible no incluye otros modelos de la misma categoría. En términos de calidad, Lite-Beam 3,80 bpw empata con Q3_K_M estándar (p = 0,81) usando un 6,2 % menos de espacio, y Lite-Beam 4,72 bpw es estadísticamente indistinguible del F16 (p = 0,45) ocupando un 70 % menos.

## Limitaciones y advertencias
- Solo inglés: los idiomas soportados declarados son únicamente en; no se garantiza calidad en castellano.
- Riesgo de alucinación: es un modelo de 2,6B parámetros; los autores advierten implícitamente de que el modelo "no lleva la mayor parte del conocimiento" y recomiendan añadir pasajes de una biblioteca en cada pregunta (el propio terrabeam lo hace).
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: LFM Open v1.0 es una licencia "other"; no se detallan aquí las cláusulas de uso comercial, por lo que hay que revisar el archivo LICENSE antes de usarlo en producción.
- La evaluación del benchmark se hizo en un instrumento concreto (opción múltiple de una letra, contexto 2.048, prefijo forzado); el rendimiento en otras tareas (código, matemáticas abiertas, conversación libre) no está medido en la información disponible.
- Las métricas de empate estadístico se refieren al instrumento del autor y su protocolo de bootstrap; no son directamente comparables con cifras publicadas de otros benchmarks.
- El modelo es una cuantización, no un modelo nuevo: cualquier cambio en el tokenizador o en la plantilla de chat del autor puede degradar el rendimiento.
- El repo ocupa 2,9 GB en total (incluye los dos niveles y los artefactos de evaluación); descargar solo el archivo GGUF elegido.

## Enlaces
- Hugging Face: https://huggingface.co/tablinum/Lite-Beam-2.6B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Instruct
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Documentación de clientes (harnesses): https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Instalador Unix: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Instalador Windows: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.ps1
- Licencia (archivo en el repo): LICENSE (en https://huggingface.co/tablinum/Lite-Beam-2.6B)
