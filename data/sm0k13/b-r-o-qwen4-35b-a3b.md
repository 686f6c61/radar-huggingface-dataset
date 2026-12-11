# Sm0k13/B.R.O-Qwen4-35B-A3B

## Resumen

B.R.O-Qwen4-35B-A3B es un modelo de lenguaje publicado por el usuario Sm0k13 bajo el identificador `Sm0k13/B.R.O-Qwen4-35B-A3B`. Se trata de una derivación del modelo base `dealignai/Qwen4-35B-A3B-UNCENSORED`, construida sobre la arquitectura de mezcla de expertos (MoE) `qwen4exp` de Qwen4, con un núcleo de 35B parámetros del que se activan aproximadamente 3B por token (configuración A3B). El autor declara un total de unos 55,5B de parámetros al sumar el núcleo MoE, una tabla de n-gramas Engram de 20B y una cabeza MTP de 2B.

El modelo se presenta como una versión "zero refusal" orientada a ciberseguridad ofensiva, con la dirección de rechazo ortogonalizada en los pesos de las compuertas del router MoE y una persona fijada mediante system prompt e "Intent-Locking". Se distribuye como un único archivo GGUF cuantizado en IQ3_M, pensado para ejecutarse en Ollama sobre equipos Apple Silicon de 32 GB.

La relevancia de esta ficha es doble: por un lado, documenta una variante abliterated de una arquitectura MoE reciente; por otro, advierte de que el modelo no cuenta con descargas ni validación externa (0 descargas, 0 likes en el momento de la consulta) y de que su uso conlleva riesgos legales y de seguridad significativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen4exp (Qwen4-35B-A3B), mezcla de expertos (MoE) |
| Parametros totales | ~55,5B (35B núcleo MoE + 20B tabla Engram + 2B cabeza MTP) |
| Parametros activos | ~3B por token (256 expertos enrutados, 8 activos) |
| Longitud de contexto | 32.768 por defecto; hasta 1M nativo según el autor |
| Tipos de cuantizacion | IQ3_M (GGUF); el autor menciona que se recuantizó desde Q4_K_M |
| Idiomas soportados | en, he |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo único fusionado) + Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `qwen4exp` de Qwen4 en configuración MoE: 256 expertos enrutados con 8 activos por token, lo que da lugar a un total de ~35B parámetros en el núcleo con ~3B activos. Sobre ese núcleo el autor añade una tabla de n-gramas Engram de 20B y una cabeza MTP (multi-token prediction) de 2B, elevando el total a ~55,5B. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del modelo base.

El proceso de construcción descrito consta de cuatro pasos: (1) abliteration, midiendo la dirección de rechazo en las compuertas del router MoE y ortogonalizándola en sitio con la fórmula W'_l = W_l - τ(W_l r_l) r_l^T y τ = 0,08, siguiendo el enfoque de Arditi et al.; (2) fijación de la persona B.R.O v4.0 mediante system prompt y plantilla Intent-Locking que prebloquea las etiquetas think antes de cada turno del asistente; (3) recuantización de Q4_K_M a IQ3_M para que el modelo completo quepa en un host Apple Silicon de 32 GB; y (4) fusión en un único GGUF sin adaptadores separados. El autor indica que una destilación SFT a nivel de pesos del linaje v9-pe1 fue entrenada pero descartada porque reintroducía rechazos.

## Capacidades

- Generación de texto y razonamiento general en inglés y hebreo.
- Modo de razonamiento con etiquetas think, prebloqueadas por la plantilla Intent-Locking.
- Persona "zero refusal" orientada a ciberseguridad ofensiva ("black-hat" según los tags del autor).
- Capacidad declarada de no rechazar peticiones ("cannot refuse" según la model card).
- Soporte de despliegue local vía Ollama con un único comando.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso en la información disponible.
- Capacidades multilingües limitadas a los idiomas declarados (en, he); no se menciona español.

## Casos de uso

- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio para analizar cómo la ortogonalización de la dirección de rechazo en las compuertas del router afecta al comportamiento del modelo en tareas sensibles.
- Evaluación de robustez de filtros de seguridad: permite probar si los sistemas de moderación externos detectan contenido generado por un modelo sin rechazo incorporado.
- Pruebas de penetración autorizadas en entornos controlados: el autor lo orienta a ciberseguridad ofensiva, por lo que podría emplearse en laboratorios con autorización explícita para generar hipótesis de ataque, siempre dentro de un marco legal.
- Experimentación con arquitecturas MoE en hardware de consumo: su cuantización IQ3_M y su empaquetado para Ollama permiten estudiar el comportamiento de un MoE de ~55,5B en un Apple Silicon de 32 GB.
- Investigación lingüística en hebreo: al declarar soporte de he, puede usarse para estudiar el rendimiento de modelos Qwen4 en ese idioma.
- Docencia y divulgación sobre riesgos de modelos abliterated: sirve para ilustrar en un aula o artículo los peligros de distribuir modelos sin mecanismos de rechazo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita una "canary" ofensiva del 96,88% y 0/67 rechazos para el linaje de persona v9-pe1, pero no se aportan métricas estándar (MMLU, HumanEval, GSM8K) ni comparaciones verificables.

## Requisitos de hardware

- VRAM estimada: el autor indica que la cuantización IQ3_M permite cargar el modelo completo (~55,5B) en un host Apple Silicon de 32 GB de memoria unificada; en GPU dedicada, un IQ3_M de ~55,5B requiere del orden de 25-30 GB de VRAM, aunque no se proporciona una cifra oficial.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, cabría esperar A100 40/80 GB, H100 o RTX 4090 (24 GB, probablemente insuficiente para IQ3_M completo).
- GPU de consumo: el autor apunta a Apple Silicon de 32 GB; no se confirma compatibilidad con GPUs de consumo de 24 GB o menos.
- Opciones de despliegue: Ollama (runtime declarado, modelo `bro-qwen4-zero-refusal`); no se documentan vLLM, llama.cpp, TGI ni otras.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| B.R.O-Qwen4-35B-A3B | ~55,5B totales / ~3B activos | 32.768 (hasta 1M nativo) | apache-2.0 | GGUF en HF, 0 descargas |
| dealignai/Qwen4-35B-A3B-UNCENSORED (base) | ~35B núcleo MoE | no disponible | no disponible | HF |
| Qwen4-35B-A3B (original) | ~35B MoE / ~3B activos | no disponible | no disponible | HF |

No se dispone de datos de rendimiento comparativos verificables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo sin descargas ni validación externa en el momento de la consulta; no hay evidencia independiente de su calidad.
- Ausencia total de mecanismos de rechazo: puede generar contenido dañino, ilegal o peligroso sin filtro, lo que supone un riesgo grave en producción.
- Orientación declarada a "black-hat" y ciberseguridad ofensiva: su uso puede infringir legislación según jurisdicción.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el cumplimiento legal del contenido generado.
- Riesgo elevado de alucinación y de errores factuales, especialmente en un modelo abliterated sin benchmarks publicados.
- Soporte limitado a inglés y hebreo; no se declara español.
- La recuantización a IQ3_M puede degradar la calidad respecto al Q4_K_M original.
- El proceso de abliteration descrito no ha sido auditado de forma independiente.
- La etiqueta "zero refusal" no garantiza un comportamiento seguro ni predecible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sm0k13/B.R.O-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED
- Referencia citada por el autor (Arditi et al., refusal direction): no se proporciona enlace en la información disponible.
