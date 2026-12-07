# thurstonpowers/xll-statutes-qwen3.5-9b

## Resumen

XLL Statutes Qwen3.5-9B v2 es un adaptador LoRA desarrollado por thurstonpowers que convierte texto de estatutos federales estadounidenses en una estructura XLL nativa de la fuente, expresada como árbol USLM (United States Legislative Markup). No es un modelo independiente: requiere cargarse sobre Qwen/Qwen3.5-9B en la revisión concreta `c202236235762e1c871ad0ccb60c8ee5ba337b9a`. El adaptador resuelve un problema de extracción de estructura jurídica: dado un fragmento de estatuto, devuelve un árbol JSON con etiquetas, offsets de caracteres, atributos y jerarquía de provisiones.

La tarea es deliberadamente estrecha y no conversacional en la práctica. El modelo base aporta 9.000 millones de parámetros y capacidad de generación de texto, mientras que el adaptador aporta el contrato de tarea específico: entrada indexada léxicamente de forma dispersa y salida de árbol con spans que indexan el texto original. Es relevante para pipelines de digitalización normativa, publicación legislativa y anotación estructural de corpus jurídicos, donde la fidelidad al texto fuente y la trazabilidad de offsets son requisitos duros.

La versión v2 introduce un contrato de tarea nuevo respecto a la línea v1 del mismo repositorio, que particionaba líneas; el autor advierte explícitamente de que no deben compararse sus puntuaciones como una única métrica. El adaptador se distribuye en formato PEFT/safetensors con un tamaño de repositorio de 0,5 GB y acumula 61 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.5-9B; no disponible el detalle interno del modelo base |
| Parametros totales | 9.000 millones en el modelo base; no disponible el número de parámetros entrenables del adaptador |
| Parametros activos | no disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 16.384 tokens en el runtime evaluado; rechazar entradas que no quepan, sin truncar |
| Tipos de cuantizacion | no disponible; el autor especifica BF16 para la evaluación |
| Idiomas soportados | no disponible; la tarea está orientada a texto legal federal en inglés |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3.5-9B |
| Decodificación | greedy (`do_sample=False`), sin gramática ni reparación de salida |
| Tokens nuevos máximos | 4.096 |
| Modo thinking | desactivado (`enable_thinking=False`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA entrenado mediante PEFT sobre Qwen/Qwen3.5-9B, un transformer de 9.000 millones de parámetros. La innovación no reside en la arquitectura del modelo base, sino en el contrato de tarea: la entrada es una codificación léxica dispersa y sin pérdida del texto fuente, donde cada fragmento se representa como `start:end|JSON-string` con offsets Unicode de base cero y extremo exclusivo. Las posiciones no listadas se interpretan como espacios ASCII, y los espacios no ASCII (incluidos U+00A0 y U+202F) se listan explícitamente. La salida es un único objeto JSON `{"tree":[tag,start,end,attributes,children]}` cuyos spans indexan el texto original, no el mensaje codificado.

El prompt de sistema es fijo y debe usarse byte a byte, junto con el codificador Python distribuido en la model card. El autor indica que el prompt "clarificado" con dos ejemplos ficticios, empleado como condición de benchmark, degradó el éxito exacto de 187/256 a 64/256 en la misma cohorte, por lo que no forma parte de la interfaz entrenada. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset `thurstonpowers/xll-statutes-dataset`, ni si hubo RLHF o DPO. El conjunto de datos de entrenamiento es el citado dataset de estatutos XLL.

## Capacidades

- Conversión de texto de estatutos federales a árbol USLM con etiquetas, atributos y jerarquía de provisiones.
- Producción de spans de offsets Unicode de base cero y extremo exclusivo que indexan el texto original, lo que permite reconstruir el texto exacto a partir del árbol.
- Preservación de `num`, `heading`, `chapeau`, `content`, `continuation`, `notes`, `references`, markup inline, tablas y tipos de provisión jerárquicos.
- Manejo de alias de namespace USLM (`g`, `h`, `u`, `xml`) según la especificación indicada en el prompt.
- Generación de JSON estricto sin explicaciones, sin fences de Markdown y sin envoltorio de rol.
- No soporta tool calling ni function calling según la información disponible.
- No se documentan capacidades de agente, razonamiento multi-paso, visión, audio ni modo thinking; de hecho, el thinking se desactiva explícitamente.
- Capacidades multilingües no disponibles; el dominio es el estatuto federal estadounidense.

## Casos de uso

- Digitalización de códigos legales: el adaptador convierte secciones de estatutos en árboles USLM con spans verificables, lo que permite generar XML legislativo a partir de texto plano manteniendo la trazabilidad exacta al original.
- Publicación legislativa estructurada: integrado en un pipeline que alimenta un repositorio USLM, el modelo produce la jerarquía de provisiones necesaria para renderizar y validar documentos normativos.
- Anotación de corpus jurídicos para investigación: permite etiquetar estructuralmente grandes volúmenes de estatutos federales con un contrato determinista, facilitando estudios de evolución normativa y recuperación de referencias.
- Validación de conversiones existentes: al devolver spans que deben cubrir `[0, len(raw)]` y ser ordenados, no solapados y contenidos en el padre, sirve como generador de candidatos para comparar contra conversiones USLM previas.
- Extracción de referencias y notas: el contrato exige preservar `references` y `notes`, útil para construir grafos de citas normativas a partir de texto bruto.
- Preprocesamiento para búsqueda legal: los árboles generados permiten indexar por unidad estructural (sección, párrafo, inciso) en lugar de por documento completo, mejorando la precisión de recuperación.
- Control de calidad con revisión humana: dado que el autor exige validación del árbol y revisión humana, encaja en flujos de asistencia a editores jurídicos donde el modelo propone y el revisor confirma.

## Benchmarks y rendimiento

La información disponible incluye un único dato de evaluación: el éxito exacto de 187/256 en la cohorte evaluada con el prompt entrenado, frente a 64/256 con el prompt "clarificado" de benchmark. No se detallan la métrica exacta, el conjunto de evaluación ni comparaciones con otros modelos.

| Condición | Éxito exacto |
|---|---|
| Prompt entrenado (interfaz real) | 187/256 |
| Prompt "clarificado" con dos ejemplos ficticios (solo benchmark) | 64/256 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 0,5 GB y se suma al modelo base de 9.000 millones de parámetros. En BF16, el modelo base requiere aproximadamente 18 GB solo para pesos, más caché KV para 16.384 tokens de contexto y hasta 4.096 tokens nuevos; en la práctica se recomienda al menos 24-32 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 con contexto reducido; para el contexto completo de 16.384 tokens conviene A100 40 GB o superior.
- Cabe en GPU de consumo: sí, en RTX 4090 de 24 GB con cuantización del modelo base, aunque el autor especifica BF16 para reproducir los resultados; en ese caso el margen es ajustado.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI para servir el modelo base con el adaptador si la versión lo soporta; llama.cpp u Ollama requerirían conversión del adaptador a GGUF, no documentada.
- Latencia y throughput: no disponibles. La decodificación es greedy y determinista, lo que facilita la reproducibilidad pero no se acompaña de cifras de rendimiento.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La tarea es muy específica (texto de estatutos a árbol USLM) y el adaptador está acoplado a una revisión concreta del modelo base.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XLL Statutes Qwen3.5-9B v2 | 9.000 M (base) + LoRA | 16.384 tokens | Estatutos a árbol USLM | no disponible | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no acepta texto plano de estatutos: solo funciona con la codificación indexada dispersa descrita en la model card. Pasar texto bruto queda fuera del contrato entrenado y no reproducirá la precisión reportada.
- El prompt de sistema debe usarse byte a byte; añadir envoltorio de rol, descripción de esquema o fences de Markdown altera el comportamiento.
- No aplicar offsets de salida sobre el mensaje codificado: los spans indexan el texto original `raw`.
- El autor exige validación del árbol y revisión humana; un JSON sintácticamente válido no implica un árbol USLM válido.
- Riesgo de alucinación estructural: aunque el contrato exige copiar texto desde spans y no regenerarlo, el modelo puede producir jerarquías o atributos incorrectos que requieren verificación.
- Sesgos conocidos: no disponibles en la información proporcionada; al operar sobre estatutos federales de EE. UU., hereda las características y posibles sesgos del corpus legal de origen.
- Limitaciones de contexto: entradas que no caben en 16.384 tokens deben rechazarse, no truncarse; el truncado rompe la correspondencia de offsets.
- Licencia no disponible: no puede confirmarse el uso comercial del adaptador ni del modelo base sin consultar sus términos respectivos.
- Idiomas no disponibles: la tarea está diseñada para estatutos federales en inglés; no se documenta soporte para otras lenguas o jurisdicciones.
- La comparación con la línea v1 no es válida como métrica única, según advierte el propio autor.
- No se documentan capacidades de tool calling, agentes ni thinking; el modo thinking debe permanecer desactivado.

## Enlaces

- Hugging Face: https://huggingface.co/thurstonpowers/xll-statutes-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/thurstonpowers/xll-statutes-dataset
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
