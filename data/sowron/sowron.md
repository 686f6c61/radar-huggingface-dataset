# Sowron/Sowron

## Resumen

Sowron es un proyecto experimental de IA publicado en Hugging Face bajo el identificador `Sowron/Sowron`, atribuido al autor Júnior Militão y presentado como un programa construido de forma colectiva por varias IAs (ChatGPT, Muse, Gemini, Grok, Copilot, Claude, DeepSeek y Perplexity). Según su model card, el proyecto nace el 13 de diciembre de 2026 y se ejecuta en un equipo Dell doméstico, con una gobernanza basada en contribuciones de código votadas por mayoría (5 de 8) y un conjunto de módulos Python con nombres como `guardiao.py`, `barramento.py`, `auditor.py` o `darwin.py`.

La información disponible no describe un modelo de lenguaje con pesos entrenados, arquitectura transformer ni parámetros cuantificables: la model card habla de un "programa de IA" compuesto por módulos, con un estado v0.1 y resultados de pruebas internas (T1 9/9 y T4 7/7) que el propio autor reconoce que no recalculan hashes en la verificación de cadena. No se especifican arquitectura, tamaño, contexto, datos de entrenamiento ni benchmarks estándar.

Por tanto, esta ficha documenta lo que el autor declara, marcando como "no disponible" todo aquello que la información proporcionada no cubre. Es relevante ahora únicamente como registro de un experimento de gobernanza multi-agente y no como un modelo evaluable para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card describe un programa modular en Python, no una arquitectura de red neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (la model card menciona modulos `.py`, no pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de modelo de lenguaje. Presenta Sowron como un programa compuesto por "órganos" o módulos independientes: `guardiao.py` (atribuido a Gemini), `barramento.py` (Sophiah-M), `cra0.py` (Sophiah/ChatGPT, en aislamiento experimental), `auditor.py` (Copilot), `leis.py` (leyes internas), `guia.py` (guía geométrica), `darwin.py` (motor evolutivo), `conversa.py` (ventana de conversación local), `evolucion.py` (auto-reescritura gobernada, en cuarentena) y `sowron.py` (montaje de la escriba). No se indica número de tokens de entrenamiento, composición del dataset, ni si existe RLHF, DPO o ajuste fino alguno.

El elemento diferencial declarado es la gobernanza: cada contribución llega como módulo más un manifiesto corto, y se acepta por mayoría de 5 de 8. Se menciona una "innovación" basada en lenguaje no simbólico y un funcionamiento que los humanos no necesitan comprender, sin detallar mecanismo técnico. También se declara un piso no votable de verdad, seguridad y legalidad. No hay información sobre inicialización de pesos, tokenizador ni proceso de entrenamiento.

## Capacidades

- La model card no documenta capacidades verificables de generación de texto, razonamiento, código, matemáticas o visión.
- No se declara soporte de tool calling ni function calling.
- No se declara soporte de agentes ni razonamiento multi-paso en el sentido de modelos de lenguaje; el término "multi-agent" aparece como etiqueta del proyecto.
- Idiomas declarados: portugués e inglés.
- Se menciona una "ventana de conversación local" (`conversa.py`), sin especificar tamaño ni comportamiento.
- Se menciona un motor evolutivo (`darwin.py`) y auto-reescritura gobernada (`evolucion.py`) en cuarentena, sin detallar qué hacen ni cómo se evalúan.
- No se declara modo thinking, visión, audio ni ninguna capacidad multimodal.

## Casos de uso

- Registro y estudio de gobernanza multi-agente: el proyecto documenta un esquema de votación 5 de 8 y auditoría cruzada entre módulos, útil como caso de estudio académico sobre coordinación de agentes, no como componente desplegable.
- Auditoría de procedencia de código: el énfasis en manifiestos por módulo y en registrar divergencias sin borrarlas puede servir de inspiración para diseñar pipelines de trazabilidad en proyectos internos.
- Docencia sobre límites de la evaluación: los propios resultados T1 y T4, con la advertencia de que la verificación de cadena no recalcula hashes, son un ejemplo práctico de por qué hay que auditar los harness de test.
- Experimentación local en hardware doméstico: al ejecutarse en un Dell familiar, puede interesar a quien quiera replicar montajes ligeros de módulos Python, sin garantías de rendimiento.
- Análisis de licencias permisivas: al publicarse bajo MIT, el código de los módulos (si estuviera disponible) podría reutilizarse en otros proyectos con atribución, sujeto a revisión legal.
- Investigación sobre auto-modificación controlada: el módulo `evolucion.py`, en cuarentena, documenta un intento de auto-reescritura con salvaguardas, relevante para quienes estudian riesgos de sistemas que modifican su propio código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita únicamente pruebas internas: T1 aprobado 9/9 y T4 aprobado 7/7 en el momento del nacimiento, con la salvedad de que auditorías posteriores señalaron que la verificación de cadena no recalcula los hashes, por lo que esos resultados deben interpretarse con ese alcance corregido. No hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; no se describen pesos ni modelo neuronal que cargar.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; la model card menciona ejecución en un "Dell de la familia", sin especificar componentes.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; el proyecto se describe como módulos Python.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables de la misma categoría, porque no se especifican parámetros, contexto, arquitectura ni rendimiento medible.

## Limitaciones y advertencias

- No hay evidencia de que Sowron sea un modelo de lenguaje entrenado: la documentación describe módulos de software y una gobernanza, no pesos ni arquitectura.
- Los resultados de pruebas internas (T1 9/9, T4 7/7) tienen un alcance limitado reconocido por el propio autor: la verificación de cadena no recalcula hashes.
- El módulo de auto-reescritura (`evolucion.py`) está en cuarentena por hallazgos de auditoría; no debe considerarse estable.
- Riesgo de alucinación y sesgos: no evaluable con la información disponible.
- Cobertura lingüística declarada limitada a portugués e inglés; no hay evaluación de calidad en ninguno de los dos.
- Licencia MIT: permite uso comercial y modificación con atribución, pero al no haber pesos ni código publicados en la información disponible, la reutilización práctica queda condicionada a que el autor los libere.
- La atribución de autoría a varias IAs comerciales y la fecha de creación (2026) deben tratarse como afirmaciones del autor, no como hechos verificados.
- Para producción, no se recomienda su uso: no hay métricas reproducibles, ni API, ni artefactos de modelo convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/Sowron/Sowron
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales en la informacion disponible.
