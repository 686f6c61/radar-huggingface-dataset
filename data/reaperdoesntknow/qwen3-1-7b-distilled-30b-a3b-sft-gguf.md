# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF

## Resumen

Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF es la versión cuantizada en formato GGUF del modelo reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT, desarrollado por Reaperdoesntrun / Convergent Intelligence LLC (Research Division). Se trata de un modelo de 1.700 millones de parámetros derivado de Qwen/Qwen3-1.7B mediante un proceso de destilación de conocimiento desde el modelo profesor Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de razonamiento STEM (cadena de pensamiento, matemáticas, física, ingeniería) y posterior fine-tuning supervisado con el dataset Alignment-Lab-AI/Lawyer-Instruct para añadir instrucciones y dominio legal.

El objetivo es llevar capacidades de razonamiento estructurado y derivación paso a paso a entornos locales y de borde (edge), donde un modelo de 30B no cabe. Las cuantizaciones disponibles van desde Q4_K_M (~1,2 GB) hasta F16 (~3,8 GB), pensadas para ejecutarse mediante llama.cpp, Ollama, LM Studio y runtimes compatibles, con licencia Apache 2.0 que permite uso comercial.

Es relevante ahora por la popularidad creciente de modelos destilados pequeños orientados a dispositivos con poca VRAM y porque este ejemplo documenta una pipeline de dos fases (destilación con pérdida ponderada por derivación + SFT legal) que puede reproducirse y auditarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), denso |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | No es MoE (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Tamaño del repositorio | 9,0 GB |
| Librería | llama.cpp |

## Arquitectura y entrenamiento

Arquitectura transformer decoder-only densa basada en Qwen3-1.7B, con aproximadamente 2,03 mil millones de pesos. El entrenamiento se estructuró en dos fases:

1. **Destilación informada por DISC**: el modelo de 1,7B aprendió del profesor Qwen3-30B-A3B-Instruct-2507 sobre 6.122 muestras de cadena de pensamiento STEM (procedentes de 12 datasets del autor 0xZee). Se empleó una pérdida de entropía cruzada ponderada por pruebas (con factor 2,5x que decae a 1,5x en los tokens de derivación) junto con divergencia KL a temperatura 2.0. El énfasis estuvo en el razonamiento multi-paso más que en el emparejamiento de la respuesta final.

2. **SFT legal**: fine-tuning supervisado adicional sobre Alignment-Lab-AI/Lawyer-Instruct para incorporar capacidad de seguimiento de instrucciones y conocimiento legal sobre la base STEM.

La versión GGUF preserva las capacidades de razonamiento mediante cuantización estándar de llama.cpp (Q8_0, Q5_K_M, Q4_K_M, F16), sin cambios arquitectónicos adicionales. El autor describe que las fronteras estructurales detectadas por el operador discrepancy $Df(x)$ durante el entrenamiento quedan fijadas en los pesos y no dependen de la precisión, aunque esta afirmación no viene respaldada por benchmarks publicados en la información disponible.

## Capacidades

- Generación de texto en inglés con seguimiento de instrucciones conversacionales.
- Razonamiento estructurado con derivaciones paso a paso (cadena de pensamiento) en matemáticas, física y áreas STEM.
- Resolución de problemas de matemáticas y ecuaciones diferenciales con formato de prueba formal.
- Razonamiento legal a nivel introductorio (doctrinas, definiciones, ejemplos trabajados).
- Dos formatos de prompt diferenciados según la fase de entrenamiento: "### Instruction / ### Response" y plantilla tipo "Solve ... / Problem / Proof".
- Generación conversacional básica; la model card declara formato conversational.
- No se documentan tool calling, function calling, capacidades de agente, visión, audio ni modo thinking explícito en la información proporcionada.
- Capacidad multilingüe limitada: únicamente inglés declarado en los metadatos.

## Casos de uso

- **Tutoría STEM offline en dispositivos móviles**: con la cuantización Q4_K_M (~1,2 GB) el modelo puede embeberse en una aplicación móvil y generar derivaciones paso a paso de problemas de matemáticas y física sin conexión.
- **Asistente legal preliminar**: la fase SFT sobre Lawyer-Instruct permite responder preguntas introductorias sobre terminología legal (por ejemplo, "res judicata", "promissory estoppel") en un espacio de 1,2-1,4 GB de VRAM, adecuado como borrador que luego revisa un profesional.
- **Pipelines de CI/CD para generación de explicaciones de código matemático**: integrándolo vía llama.cpp Python o un servidor local (por ejemplo, llama-cpp-server), puede generar comentarios y justificaciones de fórmulas en repositorios.
- **Procesamiento local en edge computing para laboratorios**: equipos con GPUs integradas o incluso CPU pueden ejecutar Q4_K_M para analizar resultados de experimentos y generar derivaciones de errores de medida.
- **Herramientas de estudio para ingeniería y ciencias**: plugin de LM Studio o extensión de Obsidian que permita pegar un enunciado en formato "Problem / Proof" y obtener una derivación para estudio personal.
- **Soporte de atención técnica a nivel interno**: aunque limitado al inglés, puede usarse como FAQ bots internos que respondan consultas técnicas con contexto de cadena de razonamiento, siempre que el contexto requerido quepa en la ventana del modelo.
- **Generación de borradores para redacciones técnicas**: combinando el prompt "### Instruction / ### Response" puede producir explicaciones breves de conceptos físicos y matemáticos para documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye tablas comparativas con MMLU, HumanEval, GSM8K ni otros benchmarks en la model card de la versión GGUF ni en los metadatos proporcionados.

## Requisitos de hardware

- **VRAM estimada para inferencia** (según cuantización y overhead de contexto, no detallado en la información):
  - Q4_K_M (~1,2 GB de pesos): aproximadamente 1,4-1,8 GB de VRAM con contexto moderado, dependiendo de la `n_ctx`.
  - Q5_K_M (~1,4 GB de pesos): aproximadamente 1,6-2,0 GB de VRAM.
  - Q8_0 (~2,1 GB de pesos): aproximadamente 2,3-2,7 GB de VRAM.
  - F16 (~3,8 GB de pesos): aproximadamente 4,0-4,5 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer con >= 2 GB de VRAM libre ejecuta Q4_K_M; RTX 2060/3050 o superiores caben holgadamente. A100, H100 y GPUs de datacenter son innecesarias y poco eficientes para este tamaño (el cuello de botella es memoria, no cómputo).
- **Cabe en consumer GPU**: sí, en tarjetas como GTX 1650 4GB, RTX 3050, RTX 4060. También en dispositivos móviles con memoria unificada ≥ 2 GB mediante Q4_K_M.
- **Opciones de despliegue**: llama.cpp (CLI y Python vía `llama-cpp-python`), Ollama (creando un Modelfile a partir del GGUF), LM Studio, y runtimes compatibles con GGUF como llama-cpp-server.
- **Latencia y throughput estimados**: no disponibles en la información proporcionada; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF (este) | ~2,03B | No disponible | Apache 2.0 | GGUF | Destilado de Qwen3-30B-A3B-Instruct-2507 + SFT legal |
| Qwen/Qwen3-1.7B (modelo base) | ~2B | No disponible en la información | Apache 2.0 | safetensors/GGUF en su repo | Modelo generalista sin destilación STEM específica |
| Qwen3-1.7B-Distilled-30B-A3B (sin SFT) | ~2B | No disponible | No disponible | HF (safetensors) | Solo fase de destilación, sin SFT legal |
| Qwen3-1.7B-Thinking-Distil | No disponible | No disponible | No disponible | No disponible | Variante "thinking" listada en modelos relacionados del autor |

Los datos de rendimiento de las alternativas no están disponibles en la información proporcionada; comparación de calidad cuantitativa no puede establecerse sin benchmarks.

## Limitaciones y advertencias

- **Riesgo de alucinación**: el propio autor advierte que el modelo puede producir derivaciones fluidas pero incorrectas; no sustituye a la verificación formal de pruebas ni al asesoramiento legal o de ingeniería profesional.
- **Sesgos conocidos**: no documentados explícitamente en la información proporcionada; al estar entrenado sobre datasets STEM y Lawyer-Instruct, su sesgo de dominio es fuerte y cubre principalmente inglés técnico.
- **Limitación de dominio**: rendimiento más débil en áreas infrarrepresentadas como biología molecular y fisiología, según la propia model card.
- **Idioma**: soporta únicamente inglés; no se recomienda su uso en producción para castellano u otros idiomas sin evaluación previa.
- **Contexto**: la longitud de contexto no está documentada; los ejemplos de uso emplean `n_ctx=1024`, por lo que ventanas superiores podrían degradar capacidades sin verificación.
- **Formato de prompt**: requiere seguir dos plantillas distintas ("### Instruction/Response" o "Solve/Problem/Proof"); usar otras plantillas puede degradar la calidad notablemente.
- **Licencia**: Apache 2.0 permite uso comercial sin restricciones adicionales, pero al derivar de Qwen3-1.7B conviene revisar también las condiciones de la licencia original del modelo Qwen (que en el momento de los hechos era Apache 2.0 para las variantes 1.7B).
- **Producción**: no usar como sustituto de razonamiento legal formal ni en aplicaciones de alto riesgo sin validación humana y supervisión; el modelo no dispone de benchmarks publicados que respalden afirmaciones de calidad.
- **Curacion de conjuntos de datos**: los datos de SFT (Lawyer-Instruct) pueden contener errores o sesgos propios, no auditados en la información proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT-GGUF
- Modelo fuente (SFT, sin cuantizar): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Autor de datasets STEM: https://huggingface.co/0xZee
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo relacionado Qwen3-1.7B-Distilled-30B-A3B: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Sitio del desarrollador: https://convergentintel.com
- llama.cpp: https://github.com/ggerganov/llama.cpp
- LM Studio: https://lmstudio.ai/
