# orcarouter/OrcaCyber-Nano-1.0

## Resumen

OrcaCyber Nano 1.0 es un modelo de lenguaje y visión de 27B parámetros publicado por orcarouter (OrcaRouter) y especializado en ciberseguridad defensiva: ingeniería inversa, análisis de vulnerabilidades, revisión de código seguro, triaje e respuesta a incidentes. Se distribuye empaquetado en formato GGUF para su ejecución local con llama.cpp, de modo que binarios propietarios, logs de clientes y código interno no salgan nunca de la máquina del analista, incluso en entornos aislados (air-gapped).

El modelo deriva del Qwen/Qwen3.8-27B, sobre el que se ha realizado un post-entrenamiento orientado a tareas de seguridad, conservando a la vez capacidades generales de razonamiento y programación. Incorpora visión (pipeline image-text-to-text), razonamiento multi-paso, function calling y una ventana de contexto de 262K tokens, lo que permite pegar desensamblados extensos, capturas de Ghidra/IDA o volcados de logs completos en una sola interacción.

Es relevante ahora porque cubre un nicho poco atendido por los modelos abiertos: herramientas de seguridad que funcionan sin conexión y con licencia basada en Qwen. El repo ocupa 31,7 GB, acumula 14.717 descargas y 400 likes, y el acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B), vision-language, con soporte MTP; no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 1.924.404.480 (dato real de safetensors); la model card lo describe como 27B |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262K tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones concretas no disponibles) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other / qwen (license_name: qwen) |
| Formato de pesos | GGUF (libreria gguf, llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible indica que OrcaCyber Nano 1.0 es un modelo vision-language construido sobre Qwen/Qwen3.8-27B mediante cuantizacion y post-entrenamiento especifico para ciberseguridad (relacion `quantized` respecto al modelo base). La model card menciona soporte de MTP (multi-token prediction) y function calling, pero no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El enfasis del post-entrenamiento esta en tareas defensivas: ingenieria inversa y descompilacion, analisis de explotabilidad de vulnerabilidades, revision de codigo seguro, triaje de logs y alertas, y respuesta a incidentes. El modelo se identifica como "OrcaCyber Nano 1.0 AI Defense Model" y conserva el razonamiento generalista del modelo base, por lo que tambien funciona como asistente local de codigo y razonamiento. No se dispone de mas detalle tecnico sobre el proceso de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento orientado a analisis de seguridad.
- Ingenieria inversa: interpretacion de desensamblado y salida de descompiladores, recuperacion de la funcion de funciones strippeadas, nombrado de variables y explicacion de flujo de control.
- Analisis de vulnerabilidades: razonamiento sobre explotabilidad, identificacion de rutas inseguras y propuesta de parches.
- Revision de codigo seguro: auditoria de diffs y ficheros en busca de inyeccion, fallos de seguridad de memoria y errores de logica.
- Triaje: lectura de logs, alertas y capturas de paquetes para separar senal de ruido.
- Vision: procesamiento de capturas de pantalla, imagenes de Ghidra/IDA y diagramas de red (pipeline image-text-to-text).
- Function calling / tool calling.
- Capacidades de programacion y matematicas: HumanEval+, LiveCodeBench, SWE-bench y Terminal-Bench reportados en la model card.
- Multilingue limitado a ingles y chino.
- Ejecucion local y offline mediante llama.cpp.

## Casos de uso

- Ingenieria inversa de binarios: el analista pega el desensamblado o la salida de un descompilador y el modelo reconstruye la logica de una funcion strippeada, nombra variables y explica el flujo de control; al ejecutarse en local, el binario propietario no sale de la maquina.
- Analisis de vulnerabilidades: dada una ruta de codigo sospechosa, el modelo razona sobre su explotabilidad, localiza la ruta insegura y propone un parche concreto, apoyandose en su contexto de 262K tokens para incluir ficheros completos.
- Revision de codigo seguro en CI/CD: integrado como paso de auditoria sobre diffs y ficheros, detecta inyeccion, fallos de memoria y errores de logica antes del merge; su soporte de function calling permite conectarlo a pipelines automatizados.
- Triaje de alertas e incidentes: el modelo lee logs, alertas y capturas de paquetes, correlaciona eventos y separa senal de ruido, aprovechando la ventana larga para procesar volcados completos sin trocear.
- Analisis de capturas de herramientas de reversing: con capacidad de vision, se le pueden pasar pantallazos de Ghidra o IDA y diagramas de red para que interprete la estructura del binario o de la infraestructura.
- Asistente local de programacion y razonamiento: fuera del ambito estricto de seguridad, sirve como asistente de codigo y matematicas en estaciones de trabajo sin conexion, con resultados reportados de 93,29% en HumanEval+ y 78,4% en SWE-bench.
- Despliegue en entornos air-gapped: en instalaciones con requisitos de confidencialidad, el formato GGUF y llama.cpp permiten ejecutar el modelo en el mismo equipo que las herramientas de analisis, sin endpoint en la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor:

| Benchmark | Resultado |
|---|---:|
| MATH-500 | 98,60% |
| GSM8K | 97,50% |
| AIME 2025 | 96,23% |
| HumanEval+ | 93,29% |
| LiveCodeBench | 92,23% |
| GPQA Diamond | 88,28% |
| MBPP+ | 84,66% |
| IFEval | 82,81% |
| SWE-bench | 78,4% |
| Terminal-Bench 2.1 | 72,5% |
| IFBench | 56,33% |
| BigCodeBench | 49,82% |

La model card indica que el harness y los ajustes de evaluacion estan documentados, pero esa seccion no aparece completa en la informacion disponible. No se incluyen resultados de benchmarks especificos de ciberseguridad (por ejemplo, CyberGym) para este modelo.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repo GGUF ocupa 31,7 GB, lo que sugiere que las cuantizaciones de menor tamano pueden caber en GPUs de consumo con 24 GB (por ejemplo, RTX 4090) y las de mayor calidad requeriran 32-48 GB o mas.
- GPU recomendadas: no especificadas por el autor; por tamano, orientativas A100 40/80 GB, H100 o RTX 4090 para cuantizaciones agresivas.
- Cabe en GPU de consumo: probable en cuantizaciones reducidas (no confirmado por el autor).
- Opciones de despliegue: llama.cpp (soporte nativo por el formato GGUF); otras opciones como vLLM, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrcaCyber Nano 1.0 | 27B (segun model card) | 262K | Ciberseguridad defensiva + vision | other/qwen | GGUF, acceso gated |
| OrcaCyber Zero 1.5 | No disponible | 1M | Ciberseguridad (vulnerabilidades, red teaming) | No disponible | API OpenAI-compatible en OrcaRouter |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Generalista | qwen | Pesos abiertos en Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente critico en analisis de vulnerabilidades: las conclusiones deben verificarse manualmente.
- No se detallan sesgos conocidos ni la composicion del dataset de entrenamiento, lo que dificulta evaluar sesgos.
- Licencia "other" con license_name "qwen": es necesario revisar los terminos de la licencia Qwen para uso comercial antes de desplegarlo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face.
- Discrepancia entre el dato real de parametros en safetensors (1.924.404.480) y la descripcion de 27B de la model card; conviene verificar el tamano efectivo antes de planificar el hardware.
- La seccion de evaluacion de la model card esta incompleta en la informacion disponible (harness y ajustes no visibles), lo que limita la reproducibilidad de los benchmarks.
- El uso esta orientado a seguridad defensiva; un uso ofensivo puede contravenir las condiciones de la licencia y la legislacion aplicable.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/OrcaCyber-Nano-1.0
- OrcaRouter: https://www.orcarouter.ai
- OrcaPod: https://www.orcarouter.ai/pod
- OrcaCyber Zero 1.5: https://www.orcarouter.ai/models/orca/orcacyber-zero-1.5
- Catalogo de modelos: https://www.orcarouter.ai/models
- X: https://x.com/OrcaRouter
- Discord: https://discord.gg/yAh6Tex6kx
- GitHub: https://github.com/Continuum-AI-Corp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
