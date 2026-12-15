# Walkowicz/kairos-sophia-2.5-9b-mlx

## Resumen

Kairos Sophia 2.5 9B (MLX) es un ajuste fino del modelo base IFM/K2-Horizon-7B, publicado por el usuario Walkowicz en Hugging Face, orientado a ingenieria de software bilingue (ingles y portugues de Brasil) con enfasis en modernizacion de codigo legacy: migracion de COBOL a Quarkus 3 y Jakarta EE, generacion agentica de codigo y tool calling en entornos multi-turno.

El modelo cuenta con 8,999B de parametros fisicos y una ventana de contexto nativa de 512K tokens mediante RoPE. Esta distribuido en formato MLX (exclusivo para Apple Silicon) en tres variantes de cuantizacion: bf16, 8 bits y 5 bits. El autor reporta metricas de paridad numerica frente al modelo original (coseno de 0,999911 en 8 bits y 0,998994 en 5 bits sobre 254 tensores) y una evaluacion de harness agentico de 7/7 en el modelo GGUF hermano.

Su relevancia radica en un nicho muy concreto: asistentes de codigo para modernizacion de sistemas mainframe, un caso de uso con demanda creciente en banca, seguros y administracion publica, donde los modelos genericos suelen degradarse con identificadores largos y sintaxis COBOL. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de IFM/K2-Horizon-7B, con RoPE) |
| Parametros totales | 8,999B (parametros fisicos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens (RoPE nativo) |
| Tipos de cuantizacion | bf16, 8 bits, 5 bits (formato MLX) |
| Idiomas soportados | Ingles y portugues de Brasil (50/50 segun el autor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); existe una edicion GGUF separada del mismo autor |

Datos adicionales de la model card:

| Parametro | Valor |
|---|---|
| Libreria | mlx (requiere mlx-vlm >= 0.8.0) |
| Tamano del repositorio | 33,8 GB |
| Modelo base | IFM/K2-Horizon-7B |
| Vocabulario | 250K tokens (mencionado en la nota sobre cuantizacion) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo es un ajuste fino de IFM/K2-Horizon-7B, un transformer con atencion rotatoria (RoPE) que soporta de forma nativa una ventana de 512K tokens. El nombre del repositorio y el recuento de parametros (8,999B) sugieren que el ajuste fino anade o modifica pesos respecto al modelo base de 7B, aunque la model card no detalla que componentes se han anadido ni si se ha realizado expansion de embeddings o cambios en las capas.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset de ajuste fino, ni sobre si se emplearon tecnicas de RLHF, DPO o SFT. Tampoco se documenta el metodo de cuantizacion (por ejemplo, si es grupo-por-grupo, group size empleado o calibracion). Lo unico verificable son las metricas de fidelidad frente al modelo sin cuantizar: coseno minimo de 0,999565 y RMSE de 0,000291 en 8 bits; coseno minimo de 0,998422 y RMSE de 0,001534 en 5 bits; paridad de logits Top-1 del 100% y Top-5 de 5/5, con KL de 0,00058 (8 bits) y 0,00949 (5 bits). El autor justifica la ausencia de una variante de 4 bits por la deriva de cuantizacion sobre identificadores COBOL/Jakarta con un vocabulario de 250K tokens.

## Capacidades

- Generacion de texto en ingles y portugues de Brasil con proporciones equilibradas segun el autor.
- Ingenieria de software: generacion, refactorizacion y explicacion de codigo, con especializacion declarada en COBOL legacy y su migracion a Quarkus 3 y Jakarta EE.
- Razonamiento multi-turno y comportamiento agentico: disenado para harnesses de codigo agentico (se mencionan Kilo, Cline, Opencode y Bionic en la evaluacion del hermano GGUF).
- Tool calling / function calling: etiquetado explicitamente en los tags del modelo.
- Contexto largo de hasta 512K tokens, adecuado para repositorios completos o ficheros COBOL extensos.
- Capacidades multilingues limitadas a los dos idiomas declarados (en, pt).
- La libreria mlx-vlm sugiere soporte de entrada multimodal en el ecosistema base, pero la model card no documenta capacidades de vision para este ajuste concreto; debe tratarse como no confirmado.

## Casos de uso

- Migracion de COBOL a Quarkus 3: el modelo recibe ficheros COBOL y genera equivalentes en Java/Jakarta EE con Quarkus, aprovechando su especializacion declarada y el contexto de 512K tokens para procesar programas completos con sus copybooks y dependencias.
- Asistentes de codigo en IDE para banca y seguros: integrado en harnesses agenticos como Cline o Kilo, puede resolver tareas multi-paso de refactorizacion sobre repositorios legacy, con tool calling para leer ficheros, ejecutar tests y aplicar parches.
- Generacion de tests de caracterizacion para sistemas mainframe: dado un programa COBOL, el modelo puede proponer casos de prueba que documenten el comportamiento actual antes de reescribirlo, reduciendo el riesgo de regresiones en la migracion.
- Documentacion tecnica bilingue: explicar logica de negocio implementada en COBOL y generar documentacion en portugues o ingles para equipos mixtos, aprovechando el entrenamiento 50/50 en ambos idiomas.
- Automatizacion de pipelines de CI/CD: con tool calling puede invocarse desde agentes que analizan fallos de compilacion, proponen correcciones y sugieren cambios de configuracion en proyectos Quarkus.
- Analisis estatico asistido: revision de codigo Jakarta EE para detectar patrones obsoletos o malas practicas y sugerir reemplazos compatibles con Quarkus 3.
- Soporte a desarrolladores junior en entornos hispanohablantes y lusofonos: el portugues de Brasil cubre el mercado brasileiro, y el ingles cubre documentacion tecnica estandar; el castellano no esta declarado como idioma soportado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas metricas publicadas son de fidelidad de cuantizacion y evaluacion de harness agentico:

| Metrica | 8 bits | 5 bits |
|---|---|---|
| Coseno sobre 254 tensores | 0,999911 | 0,998994 |
| Coseno minimo | 0,999565 | 0,998422 |
| RMSE | 0,000291 | 0,001534 |
| Paridad Top-1 | 100% | 100% |
| Paridad Top-5 | 5/5 | 5/5 |
| Divergencia KL | 0,00058 | 0,00949 |

Evaluacion del harness agentico del hermano GGUF (Walkowicz/kairos-sophia-2.5-9b): 7/7 (100%) en Kilo, Cline, Opencode y Bionic. Estos datos corresponden a la edicion GGUF, no a la edicion MLX, y el autor no detalla la metodologia ni los prompts empleados.

## Requisitos de hardware

- VRAM estimada para inferencia (edicion MLX, requiere Apple Silicon, memoria unificada):
  - bf16: aproximadamente 18 GB de pesos mas overhead de contexto KV; con 512K tokens de contexto el consumo de KV cache puede ser muy elevado y requerira cuantizacion de cache o reduccion de contexto.
  - 8 bits: aproximadamente 9 GB de pesos; viable en Mac con 16 GB de memoria unificada para contextos moderados.
  - 5 bits: aproximadamente 6 GB de pesos; viable en Mac con 16 GB o incluso 8 GB para contextos cortos.
- GPU recomendadas: la edicion MLX solo funciona en Apple Silicon (series M1, M2, M3, M4). Para GPU NVIDIA (A100, H100, RTX 4090) debe usarse la edicion GGUF o el modelo base.
- Cabe en consumer GPU: si, en Mac con 16 GB o mas de memoria unificada usando 8 bits o 5 bits; no aplica a GPU NVIDIA para esta edicion.
- Opciones de despliegue: mlx-vlm >= 0.8.0 (requisito obligatorio de carga); para Ollama, llama.cpp u otros runtimes GGUF, usar la edicion Walkowicz/kairos-sophia-2.5-9b (BF16, Q5_K_M, UD-Q3_K_XL).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kairos Sophia 2.5 9B (MLX) | 8,999B | 512K | Codigo legacy COBOL/Quarkus, agentico, en/pt | Apache 2.0 | Hugging Face (MLX y GGUF) |
| IFM/K2-Horizon-7B (modelo base) | no disponible | no disponible | Generico | no disponible | Hugging Face |
| Qwen2.5-Coder 7B | 7B | 128K | Codigo generalista multilingue | Apache 2.0 (segun version) | Amplia, GGUF y MLX |
| DeepSeek-Coder-V2-Lite | 16B (2,4B activos) | 128K | Codigo generalista | Licencia propia | Amplia |

La comparativa con modelos generalistas de codigo es orientativa: Kairos Sophia se diferencia por su especializacion declarada en COBOL y Quarkus, un nicho que los modelos generalistas cubren peor, pero carece de benchmarks publicos que permitan comparar calidad objetiva. El contexto de 512K es notablemente superior al de los modelos generalistas de su tamano.

## Limitaciones y advertencias

- No hay benchmarks estandar publicados (HumanEval, MMLU, GSM8K), por lo que la calidad real frente a alternativas no puede verificarse con datos.
- El modelo esta especializado en un nicho (COBOL a Quarkus, Jakarta EE); su rendimiento en tareas generales de codigo o razonamiento fuera de ese dominio es desconocido y probablemente inferior al de modelos generalistas.
- Solo soporta ingles y portugues de Brasil; no se declara soporte de castellano ni de otros idiomas.
- La edicion MLX solo funciona en Apple Silicon; el despliegue en GPU NVIDIA requiere la edicion GGUF separada.
- La ventana de 512K tokens implica un consumo de memoria KV muy alto; en consumer hardware habra que reducir el contexto efectivo o cuantizar la cache.
- No se documenta el dataset de ajuste fino ni el proceso de entrenamiento, lo que impide evaluar sesgos de datos y riesgo de sobreajuste a identificadores concretos.
- Riesgo de alucinacion en generacion de codigo no verificable sin ejecucion de tests; en migraciones COBOL el modelo debe acompanarse siempre de tests de caracterizacion y revision humana.
- La model card incluye HTML y afirmaciones de marketing (metricas de paridad, evaluacion 7/7) sin metodologia detallada; conviene tratarlas con cautela.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face (edicion MLX): https://huggingface.co/Walkowicz/kairos-sophia-2.5-9b-mlx
- Hugging Face (edicion GGUF): https://huggingface.co/Walkowicz/kairos-sophia-2.5-9b
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
