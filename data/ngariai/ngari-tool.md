# NGARiAI/ngari-tool

## Resumen

NGARi Tool es un modelo de 1.500 millones de parámetros especializado en tool calling (function calling), desarrollado por NGARiAI como parte de su sistema operativo empresarial soberano. Se construye sobre Qwen2.5-1.5B-Instruct mediante un adaptador LoRA de rango 32 y alfa 64 aplicado sobre todas las proyecciones lineales, y su propósito es actuar como enrutador ligero que permite a agentes en dispositivo invocar herramientas, formatear llamadas a funciones y estructurar JSON sin dependencia de la nube.

El modelo aborda un problema concreto: los modelos pequeños fallan de forma sistemática en la sintaxis rígida del function calling. NGARi resuelve esto con un pipeline profesor→alumno en el que un modelo mayor genera escenarios de tool calling multiturno (esquemas JSON simulados, consultas de usuario y llamadas API correctas) y el modelo de 1.5B se afina sobre esos ejemplos perfectamente estructurados. El resultado declarado es una precisión del 100 % en formato de herramienta a velocidad de borde, con ejecución validada en 8 GB de RAM sobre NVIDIA Jetson AGX Orin en entorno air-gap.

La relevancia actual radica en su orientación a despliegue local y soberanía de datos: licencia Apache 2.0 en todos los artefactos, pesos en safetensors y GGUF, y compatibilidad con Ollama y llama.cpp. No es un modelo de chat general, sino una pieza de infraestructura para agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino mediante LoRA |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct, no declarada en la model card) |
| Tipos de cuantizacion | GGUF q4_K_M y f16; safetensors en precision completa |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo fusionado y adaptador PEFT), GGUF (Ollama / llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y le aplica un adaptador LoRA de rango 32, alfa 64 y dropout 0.05 sobre todas las proyecciones lineales. El repositorio incluye tanto el modelo fusionado (pesos completos en safetensors) como el adaptador PEFT independiente, de modo que puede aplicarse sobre el modelo base original sin modificarlo.

El entrenamiento se basa en datos sintéticos generados por un profesor: la model card indica `qwen3:8b` como profesor en la versión 1, con un profesor de clase 27B planificado para la versión 2. El conjunto de datos se publica en NGARiAI/ngari-datasets e incluye esquemas JSON simulados, consultas de usuario y llamadas API correctas en escenarios multiturno. No se especifica el número de tokens de entrenamiento ni si hubo RLHF o DPO. El ajuste se validó en hardware aarch64 (NVIDIA Jetson AGX Orin) con 8 GB de RAM y verificación de air-gap mediante monitorización de `/proc/net/dev`.

## Capacidades

- Detección de intención de herramienta: identifica cuándo una consulta requiere invocar una función.
- Selección de nombre de herramienta: elige la función correcta entre un conjunto de esquemas disponibles.
- Generación de parámetros válidos: produce argumentos que cumplen el esquema JSON de la función.
- Formateo estructurado de llamadas a funciones y salida JSON.
- Soporte de conversación multiturno con contexto de herramientas (heredado del modelo base).
- Capacidades generales de generación de texto y razonamiento básico del modelo base Qwen2.5-1.5B-Instruct.
- Ejecución en dispositivo (edge) sin conexión a la nube, incluido entorno air-gap.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutador de herramientas en agentes locales: el modelo recibe la consulta del usuario y el catálogo de funciones disponibles, y devuelve la llamada correcta en JSON. Es adecuado porque su entrenamiento se centra exactamente en esa tarea y cabe en 8 GB de RAM.
- Asistentes de voz o chat en dispositivo: integrado en aplicaciones de escritorio o móviles que necesitan invocar APIs locales (calendario, clima, búsqueda) sin enviar datos a la nube, gracias a su licencia Apache 2.0 y su huella reducida.
- Automatización de flujos empresariales en intranet: en entornos con air-gap, el modelo puede traducir peticiones en lenguaje natural a llamadas a APIs internas, manteniendo los datos dentro de la organización.
- Pasarela de function calling en pipelines de CI/CD: como paso previo ligero que valida y estructura las peticiones antes de enviarlas a un modelo mayor o a un servicio backend, reduciendo coste y latencia.
- Prototipado rápido de agentes con Ollama: el GGUF q4_K_M permite levantar un agente funcional en un portátil o en una Jetson con un solo comando, útil para pruebas de concepto.
- Filtrado y preprocesado de consultas: clasificar si una consulta requiere herramienta antes de derivarla a un modelo de mayor tamaño, actuando como router de bajo coste.
- Educación y demostraciones de tool calling: servir de ejemplo reproducible de pipeline profesor→alumno con datos y evaluación publicados en el mismo repositorio.

## Benchmarks y rendimiento

La model card publica una evaluación propia de formato de herramienta sobre 20 ejemplos (`ngari-tool-stable_tool_eval.json`):

| Metrica | Valor |
|---|---|
| Ejemplos evaluados | 20 |
| Tasa de deteccion de herramienta | 1.0 (20/20) |
| Precision de nombre de herramienta | 1.0 (20/20) |
| Tasa de validez de parametros | 1.0 (20/20) |
| Latencia media por ejemplo | 3,17 s |
| Tiempo total | 63,4 s |

El propio autor advierte que 20 ejemplos constituyen una prueba de humo, no un benchmark. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de evaluaciones estándar de function calling en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB en f16 para los 1.543 millones de parámetros; en torno a 1 GB con cuantización q4_K_M.
- Hardware validado por el autor: NVIDIA Jetson AGX Orin (aarch64) con 8 GB de RAM en entorno air-gap.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más de VRAM puede ejecutar la versión cuantizada; la versión f16 requiere alrededor de 4 GB.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, RTX 3060/4060 en adelante son suficientes, y A100/H100 no aportan ventaja relevante para este tamaño.
- Opciones de despliegue: Transformers (modelo fusionado), PEFT (adaptador sobre el base), Ollama y llama.cpp (GGUF), y text-generation-inference según las etiquetas del repositorio.
- Latencia: 3,17 s de media por ejemplo en la evaluación del autor, sobre hardware no especificado en detalle. No se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NGARi Tool | 1,5B | no disponible | Tool calling especializado | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (modelo base) | Chat general | Apache 2.0 | Hugging Face |
| Hermes-2-Pro (variantes pequeñas) | 2,7B | no disponible | Function calling | Apache 2.0 | Hugging Face |
| Functionary (variantes pequeñas) | ~7B | no disponible | Function calling | segun variante | Hugging Face |

La comparación con Hermes-2-Pro y Functionary se ofrece como referencia de categoría; no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de 100 % se basa en solo 20 ejemplos; no debe interpretarse como un benchmark representativo.
- No es un modelo de chat general: la conversación abierta corresponde al modelo hermano ngari-ft-distilled.
- Solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Riesgo de alucinación en la selección de herramientas o en la generación de parámetros cuando el esquema es ambiguo o el catálogo es grande; no se documenta el comportamiento fuera de distribución.
- La longitud de contexto efectiva no se declara en la model card; conviene verificar la del modelo base antes de usarlo con contextos largos.
- Sesgos: no se documentan sesgos específicos; al derivar de Qwen2.5-1.5B-Instruct, hereda los del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe cumplir también las condiciones del modelo base.
- El pipeline profesor→alumno con datos sintéticos puede introducir artefactos de formato del profesor; la versión 2 con profesor de 27B está anunciada pero no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NGARiAI/ngari-tool
- Modelo hermano (QA y seguridad): https://huggingface.co/NGARiAI/ngari-ft-distilled
- Conjunto de datos: https://huggingface.co/datasets/NGARiAI/ngari-datasets
- Repositorio del kernel: https://github.com/NGARiAI/ns-bos-kernel
- Open Source Saturday: https://ngari.ai/open-source-saturday
- Colección Open Source Saturday: https://huggingface.co/collections/NGARiAI/open-source-saturday-6b0a5e2732568212b40439a4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
