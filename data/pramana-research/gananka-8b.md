# pramana-research/gananka-8b

## Resumen

gananka-8b es un ajuste fino (SFT) del modelo Qwen3-8B de Alibaba, desarrollado por pramana-research para responder preguntas de investigación de renta variable a partir de tablas de informes regulatorios (SEC filings, XBRL). El modelo resuelve un problema acotado y verificable: extraer cifras de tablas financieras, calcular variaciones interanuales (YoY) y márgenes operativos, y devolver un resultado numérico con una línea de justificación. Su relevancia radica en que combina el conocimiento base de un transformer denso de 8B con un flujo agéntico de tool calling obligatorio para la aritmética.

La versión v0.2 introduce un cambio de diseño clave: en lugar de calcular mentalmente, el modelo invoca una herramienta `calculate` para evaluar expresiones aritméticas exactas. Según el autor, servir el modelo sin herramientas y sin modo thinking degrada el rendimiento a aproximadamente la mitad de aciertos. Esto lo convierte en un caso de estudio de cómo el tool use disciplinado mejora la fiabilidad en dominios numéricos.

El modelo tiene 8.190.735.360 parámetros, licencia Apache 2.0, ventana de contexto heredada de Qwen3-8B y está entrenado únicamente en inglés. Está pensado para despliegue en producción con vLLM y el parser de tool calls `hermes`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | No disponible en la información proporcionada; pesos en safetensors (formato bf16/fp16 presumible, no confirmado) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 32,8 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer denso de 8B parámetros, y se ajusta mediante SFT (supervised fine-tuning) sobre un dataset de preguntas y respuestas abiertas sobre tablas XBRL (`xbrl-qgen-v1-tools`). El entrenamiento se realizó con Unsloth, según se deduce de la mención a su caché compilada auto-modificada en el informe de release. El autor publica además un adaptador LoRA independiente (`pramana-research/gananka-8b-lora`) para servir con multi-LoRA.

La innovación técnica principal no es arquitectónica sino de flujo: el modelo aprende a delegar toda la aritmética en la herramienta `calculate` (soporta `+ - * / ( )` y `abs()`) en lugar de calcular internamente. El prompt de sistema recomendado exige que la respuesta final sea un único número en la primera línea, seguido de una línea corta con el razonamiento. El modelo debe servirse con tool calling habilitado (parser `hermes`) y con el modo thinking activado (etiquetas think de Qwen3). El entrenamiento se ejecutó desde código commiteado en `817dd18`, aunque el gate de reproducibilidad falló por `git_dirty=True` y se liberó por override.

## Capacidades

- Extracción de cifras de tablas de informes SEC/XBRL con alta precisión declarada (100% en la tarea de extracción del eval del autor).
- Cálculo de variaciones interanuales (YoY) y ratios como márgenes operativos, delegando la aritmética en la herramienta `calculate`.
- Tool calling / function calling con el esquema OpenAI, compatible con vLLM (`--enable-auto-tool-choice --tool-call-parser hermes`).
- Razonamiento multi-paso dentro de un bucle agéntico acotado (el ejemplo de la model card itera hasta 4 veces para resolver llamadas a herramientas).
- Modo thinking (etiquetas think) obligatorio para el rendimiento declarado; sin él, el autor reporta aproximadamente el doble de errores.
- Respuesta estructurada: primera línea con el número final, segunda línea con el desglose.
- Capacidades multilingües: solo inglés.
- No se declaran capacidades de visión, audio ni generación de código general.

## Casos de uso

- Extracción de métricas financieras de informes 10-K/10-Q: el modelo recibe la tabla XBRL y una pregunta concreta ("¿cuál fue el margen operativo de 2024?") y devuelve la cifra extraída con trazabilidad, aprovechando el 100% declarado en la tarea de extraction.
- Cálculo de variaciones interanuales en pipelines de análisis: para preguntas del tipo "¿cuánto creció el ingreso YoY?", el modelo extrae ambas cifras y llama a `calculate` con la expresión exacta, evitando errores de aritmética mental (98,8% declarado en YoY).
- Cálculo de ratios y márgenes: útil en screener automatizados que necesitan margen bruto, operativo o neto a partir de tablas de resultados, con el 96,5% declarado en la tarea de ratio.
- Enriquecimiento de bases de datos financieras: procesamiento por lotes de filings para poblar un data warehouse con métricas normalizadas, usando el bucle agéntico con tool calling y temperatura 0 para reproducibilidad.
- Asistente interno de analistas: integrado en un chat con contexto de tablas adjuntas, responde preguntas puntuales sobre cifras concretas y muestra el cálculo, lo que facilita la verificación manual contra el filing original.
- Validación cruzada de extracciones: como segunda opinión automática frente a un parser XBRL determinista, comparando la cifra devuelta por el modelo con la del sistema primario para detectar discrepancias.
- Servicio multi-tenant con LoRA: gracias al adaptador separado, se puede servir junto a otros adaptadores sobre una misma instancia de vLLM base, reduciendo coste de GPU en entornos con varios modelos especializados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), sobre empresas held-out no vistas en entrenamiento, n=784:

| Tarea | Métrica | Valor |
|---|---|---|
| overall | accuracy | 99,23% |
| extraction | accuracy | 100,0% |
| yoy | accuracy | 98,83% |
| ratio | accuracy | 96,49% |

El autor reporta además el gate de release frente a v0.1: 63 preguntas corregidas y 2 rotas (ganancia neta +61), con todas las tareas por encima del 95%. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 16,4 GB solo para pesos, más overhead de KV cache; en la práctica, 20-24 GB para contexto moderado.
- Cuantización a 8 bits (INT8/FP8): alrededor de 8-9 GB de pesos; a 4 bits (GGUF/AWQ/GPTQ): alrededor de 4-5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para serving concurrente con vLLM; L40S o RTX 6000 Ada para instancias dedicadas.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en RTX 3090/4080 con cuantización 8 o 4 bits.
- Opciones de despliegue: vLLM es la opción documentada por el autor (con `--enable-auto-tool-choice --tool-call-parser hermes`); llama.cpp y Ollama son viables si se generan pesos GGUF, aunque el flujo de tool calling con parser hermes está pensado para vLLM. TGI es compatible por tags del repo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gananka-8b (v0.2) | 8,19B | No disponible | Q&A sobre tablas XBRL, tool use aritmético | Apache 2.0 | Hugging Face |
| Qwen3-8B (base) | ~8B | No disponible en esta ficha | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Adaptador LoRA gananka-8b-lora | Sobre Qwen3-8B | Igual que base | Misma especialización, serving multi-LoRA | Apache 2.0 | Hugging Face |

La comparación con alternativas especializadas en finanzas (por ejemplo, FinGPT o modelos financieros de 7-8B) no está disponible en la información proporcionada. El punto diferencial frente a Qwen3-8B base es el flujo de tool calling obligatorio para aritmética y el ajuste sobre tablas XBRL; el punto diferencial frente al adaptador LoRA es la distribución como modelo completo listo para servir.

## Limitaciones y advertencias

- Requiere servir con la herramienta `calculate` disponible y con thinking activado; sin ello, el autor reporta aproximadamente la mitad de respuestas incorrectas.
- Entrenado solo en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- Dominio muy estrecho: tablas de informes SEC/XBRL. No es un modelo de propósito general ni sustituye a un LLM generalista para otras tareas.
- Riesgo de alucinación en cifras si la tabla de entrada está incompleta o mal formateada; el autor recomienda verificar contra el filing original ("Not investment advice. Check outputs against the source filings.").
- El gate de reproducibilidad falló (`git_dirty=True`) y la versión se liberó por override; la reproducibilidad exacta del entrenamiento no está garantizada.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- La respuesta final puede comenzar con un bloque think vacío que debe eliminarse en postprocesado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantías y la naturaleza financiera del dominio exigen validación humana en producción.
- El número de descargas (17) y likes (0) indica adopción muy temprana; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pramana-research/gananka-8b
- Adaptador LoRA: https://huggingface.co/pramana-research/gananka-8b-lora
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código y artefactos de entrenamiento/eval: carpeta `forge/` dentro del repo del modelo en Hugging Face (no se proporciona URL directa)
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
