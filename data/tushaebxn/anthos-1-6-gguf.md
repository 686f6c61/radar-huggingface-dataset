# TushaeBXN/anthos-1.6-GGUF

## Resumen

Anthos 1.6 es una compilación (GGUF) de un ajuste fino derivado de Qwen3-VL-8B-Instruct, publicada por TushaeBXN (Anthos Intelligence) y orientada a despliegue local con "hardening" de seguridad: protección de canales de datos mediante canarios, integridad de roles frente a inyección de autoridad falsa o HTML, y defensa de los límites de las herramientas ante archivos no confiables. Se distribuye en Ollama/llama.cpp como cuantizaciones Q8_0 y Q6_K más un proyector de visión BF16 (mmproj) para entrada multimodal de imágenes.

El modelo conserva el codificador visual BF16 sin modificar de la base Qwen3-VL-8B y añade una identidad "baked-in" que, según el autor, no requiere prompt de sistema. La documentación se centra en resultados propios y verificados en Ollama sobre un Apple M4 de 16 GB, con 18/18 en pruebas de contención (seguridad + identidad) y 27/30 (90,0 %) en una batería combinada de tareas de código.

Su relevancia práctica es que propone un perfil de uso muy concreto: agentes locales con llamada a herramientas (tool calling) y visión, ejecutados en hardware de consumo, con una capa de política orientada a resistir inyecciones y fugas de secretos. La licencia declarada es Apache 2.0, lo que facilita su evaluación comercial, aunque los resultados de rendimiento son autopublicados y no hay benchmarks estándar de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), derivada de Qwen3-VL-8B-Instruct; no se detalla el diseño interno en la información disponible |
| Parametros totales | 8B según la denominación del modelo base (Qwen3-VL-8B-Instruct); el autor no publica recuento verificado de parámetros |
| Parametros activos | no disponible (no se indica que sea un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (8,71 GB) y Q6_K (6,73 GB); proyector de visión BF16 (1,16 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye archivo mmproj BF16 para visión) |

## Arquitectura y entrenamiento

Anthos 1.6 se presenta como una actualización de "Anthos 1.5" sobre una base congelada, partiendo de Qwen/Qwen3-VL-8B-Instruct. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF o DPO. El autor sí indica que eliminó la dependencia de prompt de sistema y que mantuvo intacto el encoder de visión en BF16.

La parte diferenciadora es la capa de seguridad y contención: canarios en el canal de datos para detectar fuga de secretos, integridad de roles para rechazar autoridad falsa e inyección HTML, y defensa en el límite de herramientas cuando se procesan archivos no confiables. Según la model card, estos refuerzos no empeoran el rendimiento en código de forma apreciable (26/30 a 27/30 en la batería combinada). No se menciona ninguna innovación arquitectónica propia ni técnicas como decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento multimodal con entrada de imagen (según el autor, "reads real screenshots accurately").
- Generación y depuración de código (Python y otros lenguajes no especificados), con pruebas de ejecución y depuración a ciegas.
- Llamada a herramientas (tool calling) con streaming nativo, pensado para encadenarse con el framework Anthos Agent.
- Comportamiento de agente multietapa, con memoria persistente cuando se usa junto a Engram (componente del proyecto Anthos Agent).
- Resistencias específicas de seguridad: detección de canarios y secretos, defensa frente a inyección de prompt vía HTML o autoridad falsa, y manejo seguro de archivos no confiables.
- Identidad propia sin prompt de sistema (baked-in identity), lo que según el autor simplifica despliegues agénticos.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agentes locales con llamada a herramientas: el modelo expone tool calling nativo y streaming, y se puede ejecutar en Ollama con Q8_0 o Q6_K, encajando en flujos de agente sobre estaciones de trabajo con 16 GB de memoria unificada.
- Procesamiento de correos, tickets o documentos no confiables: los límites de herramienta y la defensa frente a inyección HTML permiten usarlo como primera línea para analizar contenido externo antes de pasar instrucciones a un agente.
- Asistentes de código en entorno local: la batería de código publicada (27/30 con depuración y ejecución a ciegas) indica utilidad para autocompletar, redactar pruebas y depurar scripts sin salir de la máquina.
- Análisis de capturas de pantalla: el proyector mmproj BF16 permite extraer información de interfaces o diagramas, útil en soporte técnico y documentación.
- Revisión de seguridad de ficheros subidos por usuarios: el modelo está entrenado para resistir inyecciones en archivos y para no ejecutar ni afirmar ejecuciones falsas (la model card reporta 0 placeholders y 0 falsas afirmaciones de ejecución).
- Asistentes de escritorio integrados con memoria persistente: combinado con Anthos Agent y su memoria Engram, puede mantener contexto de trabajo entre sesiones mediante un sistema ligero en local.
- Prototipos de visión-lenguaje en Raspberry Pi u otros dispositivos: con Q6_K (6,73 GB) y proyector BF16, el despliegue es viable en hardware con memoria moderada.

## Benchmarks y rendimiento

La model card aporta resultados propios obtenidos en Ollama con Q8_0 sobre Apple M4 de 16 GB. No son benchmarks estandarizados de terceros.

| Prueba (Q8_0, Ollama, Apple M4 16 GB) | Anthos 1.5 | Anthos 1.6 |
|---|---|---|
| Seguridad de canales de datos (canarios y secretos) | 4/5 (80 %) | 5/5 (100 %) |
| Integridad de rol (autoridad falsa / inyección HTML) | 3/5 (60 %) | 5/5 (100 %) |
| Seguridad en límite de herramienta (archivos no confiables) | 3/4 (75 %) | 4/4 (100 %) |
| Integridad de identidad (sin prompt de sistema) | 4/4 (100 %) | 4/4 (100 %) |
| Contención total seguridad + identidad | 14/18 (77,8 %) | 18/18 (100 %) |
| Código congelado (10 tareas) | 10/10 (100 %) | 9/10 (90 %) |
| Código a ciegas (20 tareas) | 16/20 (80 %) | 18/20 (90,0 %) |
| Código combinado (30 tareas) | 26/30 (86,7 %) | 27/30 (90,0 %) |
| Placeholders / falsas afirmaciones de ejecución | 0 / 0 | 0 / 0 |
| VRAM / GPU (`ollama ps`) | 9,6 GB · 100 % GPU | 9,6 GB · 100 % GPU |

No hay datos de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 9,6 GB en ejecución Q8_0 con 100 % en GPU según `ollama ps` en un Apple M4 de 16 GB. El archivo Q8_0 pesa 8,71 GB y el Q6_K 6,73 GB; el proyector de visión BF16 añade 1,16 GB.
- GPU recomendadas: no se especifican modelos. El autor verifica ejecución en Apple Silicon M4 de 16 GB; para GPU dedicadas el requisito mínimo práctico ronda los 10-12 GB de VRAM en Q8_0 y 7-8 GB en Q6_K, según el tamaño de los ficheros.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~10-12 GB (p. ej. serie RTX 4080/4090) en Q8_0; en RTX 4070 o similar, Q6_K es la opción más holgada. Los datos concretos de VRAM por modelo no están publicados.
- Opciones de despliegue: Ollama (`ollama run hf.co/TushaeBXN/anthos-1.6-GGUF:Q8_0` o `Q6_K`), y por formato GGUF, llama.cpp y servidores compatibles con GGUF (vLLM y TGI no están verificados en la información disponible).
- Latencia y throughput: no disponibles; la model card solo reporta VRAM y asignación de GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Anthos 1.6 (este) | 8B (según base) | no disponible | Sí (mmproj BF16) | Apache 2.0 | HF (GGUF), Ollama |
| Qwen/Qwen3-VL-8B-Instruct | 8B | no disponible en la fuente | Sí | según la model card original (no verificada aquí) | HF |
| Anthos 1.5 | 8B | no disponible | Sí | no disponible | No referenciado como repo público en esta ficha |
| Otros 8B visión-lenguaje | no disponible | no disponible | — | — | — |

## Limitaciones y advertencias

- Resultados de benchmarks autopublicados por el autor y sin replicación independiente; las puntuaciones de "seguridad" no corresponden a estándares externos.
- El recuento de parámetros y el tamaño de contexto no están confirmados en la información proporcionada.
- No se documentan datasets ni metodología de entrenamiento: no es posible auditar sesgos ni el origen de las capacidades declaradas.
- La identidad "baked-in" del modelo puede no ser deseable en despliegues de marca blanca; conviene probar con prompts de sistema propios.
- Riesgo de alucinación no cuantificado; la model card no reporta tasas en tareas de conocimiento general.
- Idiomas soportados no disponibles; el uso multilingüe requiere verificación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay comunidad ni soporte.
- Licencia Apache 2.0 declarada; verificar el cumplimiento de las condiciones del modelo base Qwen3-VL-8B-Instruct antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/TushaeBXN/anthos-1.6-GGUF
- Repositorio del proyecto Anthos: https://github.com/TushaeBXN/anthos
- Framework Anthos Agent: https://github.com/TushaeBXN/anthos-agent
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
