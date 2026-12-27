# okayuji/Muse-Glimmer-1.5-30B-CoreAI-INT8

## Resumen

Muse-Glimmer-1.5-30B-CoreAI-INT8 es una conversión cuantizada a INT8 del modelo de texto Muse-Glimmer-1.5-30B de Meta, publicada por el usuario okayuji para su ejecución local en Apple Silicon mediante el framework Core AI. El paquete incluye el modelo, el tokenizador y un runner propio en Swift y Python que permite mantener conversaciones de texto, aplicar un perfil de desarrollador opcional y realizar tareas de edición de transcripciones en japonés.

El modelo base es un transformer denso de 52 capas y 30.000 millones de parámetros orientado a generación de texto. La conversión ocupa 29,63 GB en disco (repositorio de 29,6 GB) y está pensada para Macs de Apple Silicon con gran cantidad de memoria; el autor verificó el funcionamiento en un M4 Max con 128 GiB de RAM. Es relevante porque demuestra inferencia local de un modelo de 30B en hardware de consumo de Apple, aunque el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no cuenta con resultados de benchmarks publicados.

La licencia declarada es Apache 2.0, heredada del modelo base, y el formato de pesos es específico de Core AI (no safetensors ni GGUF estándar), lo que limita su portabilidad fuera del ecosistema Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas (modelo de texto) |
| Parametros totales | 30.000 millones (según el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 32.768 tokens en las pruebas del autor (contexto máximo oficial no disponible) |
| Tipos de cuantizacion | INT8 (cuantización propia para Core AI) |
| Idiomas soportados | No disponible (la model card menciona soporte de edición en japonés; el resto no se detalla) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario de Core AI (conversión para Apple Silicon; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 52 capas con 30.000 millones de parámetros, según indica la model card del autor. La conversión mantiene los pesos del modelo original de Meta y los transforma a INT8 para su ejecución con el motor Core AI en Apple Silicon, compilado con Swift 6.4 y ejecutado desde un runner en Python 3.11. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de la conversión no las detalla.

La innovación técnica destacable de este repositorio es el propio runner: incluye gestión de bloques de prefill de 1.024 tokens con reutilización de prefijos, un modo de edición adaptativa para transcripciones en japonés que reduce los tiempos medianos de 15,00 s a 10,24 s respecto al modo estándar, y un perfil de desarrollador opcional con instrucciones de ingeniería. El autor reporta un caso de proceso de una entrada de 32.256 tokens en 166,31 s con una ventana de 32.768 tokens (512 posiciones reservadas para la respuesta). También menciona un resultado diagnóstico con contexto de un millón de tokens, aunque sin detalles técnicos publicados.

## Capacidades

- Generación de texto conversacional en modo chat.
- Razonamiento con nivel de esfuerzo configurable (`reasoning_effort`: low en las pruebas).
- Edición de transcripciones en japonés, con modo estándar y modo adaptativo.
- Perfil de desarrollador opcional con instrucciones de ingeniería.
- Soporte de llamadas JSON ficticias (mock JSON calls) verificado en las pruebas del autor.
- Capacidad de procesar entradas largas: se probó con éxito una entrada de 32.256 tokens.
- No se menciona soporte de tool calling real, visión, audio ni capacidades de agentes multi-paso en la información disponible.

## Casos de uso

- **Edición de transcripciones en japonés**: el modelo reproduce el texto aceptado en 108 de 108 transcripciones evaluadas y en 179 de 179 peticiones válidas de una secuencia de 185 (6 rechazadas por el adaptador de entrada). Adecuado para corregir borradores de transcripciones repetitivas con baja latencia (mediana de 2,65 s en edición cálida).
- **Evaluación local de modelos de 30B en Apple Silicon**: permite a desarrolladores medir latencia, throughput y calidad de un modelo de 30B en un M4 Max sin depender de la nube, con reutilización de prefijos y bloques de prefill optimizados.
- **Conversación de texto en local con contexto largo**: soporta ventanas de 32.768 tokens, útil para resumir documentos extensos o mantener conversaciones con historial largo en una máquina de escritorio.
- **Generación de código y revisión de logs**: en las pruebas del autor, el modo de desarrollo resolvió tareas de código y logs de fallo en 8 de 8 casos con un evaluador automático (sin ejecutar los comandos generados).
- **Validación de llamadas JSON simuladas**: útil para prototipar flujos de integración donde el modelo devuelve payloads JSON sin ejecutarlos, antes de conectar herramientas reales.
- **Edición de documentos técnicos con cantidades, horas y permisos**: el conjunto de pruebas incluyó correcciones de cantidades, horas, permisos y texto entrecomillado, escenario típico en revisión de contratos o documentación operativa en japonés.
- **Desarrollo de runners/portes propios**: el repositorio proporciona un ejemplo funcional de integración de Core AI con Swift y Python que puede servir de base para otros modelos cuantizados en Mac.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de latencia y pruebas internas de regresión:

| Prueba | Modo estandar | Modo adaptativo |
|---|---:|---:|
| Edicion japonesa, 20 borradores (mediana) | 15,00 s | 10,24 s |
| Edicion japonesa, 20 borradores (p95) | 24,31 s | 20,94 s |
| Edicion japonesa, 20 borradores (total) | 661,35 s | 417,81 s |
| 16 peticiones de edicion nuevas (mediana / p95) | 17,63 / 27,39 s | 17,28 / 27,45 s |
| 8 peticiones de desarrollo nuevas (mediana / p95) | 14,24 / 16,60 s | 11,94 / 18,87 s |

Otras métricas medidas en un M4 Max de 128 GiB:

| Metrica | Valor |
|---|---|
| Entrada de ejemplo (suma 2+3, 170 tokens, 58 generados) | 5,14 s la primera solicitud tras `ready` |
| Arranque con caché de especialización existente | 17,63 s |
| Entrada de 32.256 tokens (contexto de 32.768) | 166,31 s incluyendo generación |
| Regresión con 24 tareas fijas (evaluador IA) | 21/24 inicial, 24/24 tras correcciones del runner |
| Nuevo conjunto de 24 preguntas congelado | 16/24 edición + 8/24 desarrollo en ambas configuraciones; textos finales idénticos en 19/24 |

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: el paquete en INT8 ocupa 29,63 GB en disco; se requiere memoria unificada suficiente para el modelo más el contexto y el motor. El autor lo probó en un M4 Max de 128 GiB.
- **GPU recomendadas**: Apple Silicon de gama alta con memoria unificada amplia (M4 Max con 128 GiB es el único hardware verificado). No hay datos sobre GPUs NVIDIA, ya que los pesos están en formato Core AI específico para Apple Silicon.
- **Cabe en GPU de consumo**: no en GPU NVIDIA consumer; sí en Macs de Apple Silicon con al menos 64–128 GiB de memoria unificada (no verificado por el autor por debajo de 128 GiB).
- **Opciones de despliegue**: runner propio en Swift y Python incluido en el repositorio (`runner/muse.py`, `runner/engine/build.sh`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no estar los pesos en formatos estándar.
- **Latencia y throughput estimados**: mediana de 10,24 s por edición en modo adaptativo; 166,31 s para una entrada de 32.256 tokens; 5,14 s para la primera solicitud tras `ready`. No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Muse-Glimmer-1.5-30B ni de su conversión que permitan una comparativa cuantitativa con otros modelos. Como referencia estructural:

| Modelo | Parametros | Contexto | Formato | Licencia | Despliegue |
|---|---|---:|---|---|---|
| Muse-Glimmer-1.5-30B-CoreAI-INT8 | 30.000 M | 32.768 (probado) | Core AI INT8 | Apache 2.0 | Solo runner propio en Apple Silicon |
| Muse-Glimmer-1.5-30B (base) | 30.000 M | No disponible | No disponible | Apache 2.0 | No disponible |
| Otros modelos de ~30B en formato GGUF | ~30.000 M | Diverso | GGUF | Diversa | llama.cpp, Ollama |

Cualquier comparación de rendimiento con modelos de la misma categoría queda pendiente de la publicación de benchmarks por parte del autor.

## Limitaciones y advertencias

- **Solo Apple Silicon**: los pesos están en formato Core AI específico para Apple Silicon; no se pueden cargar en vLLM, llama.cpp, Ollama ni GPUs NVIDIA.
- **Licencia e intención de uso**: aunque la licencia es Apache 2.0, la model card advierte de que Meta no pretende que el modelo sea descargado ni utilizado por menores de 18 años.
- **Idiomas**: solo se documenta soporte de edición en japonés; el resto de idiomas no se detalla en la documentación.
- **Alucinación y fiabilidad**: no hay benchmarks de calidad publicados; las pruebas internas del autor se limitan a 24 tareas fijas y pequeños conjuntos de 16–20 peticiones, por lo que no se puede extrapolar a diálogo complejo ni a tareas de edición nuevas.
- **Evaluación sin ejecución**: los JSON y comandos generados se evaluaron por sintaxis y contenido, sin ejecutar realmente las llamadas ni las herramientas.
- **Rendimiento variable**: el propio autor advierte de que cambios en la longitud de los borradores, tipos de corrección, carga del hardware o prefijos compartidos pueden alterar el ranking entre modo estándar y adaptativo. En los dos conjuntos nuevos de prueba, la solicitud más lenta del modo candidato superó a la del modo estándar.
- **Instalación inicial lenta**: el primer arranque, incluyendo verificación de assets y compilación del motor, puede tardar considerablemente más que los 17,63 s reportados con caché.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; se recomienda verificar el hash SHA256 (`SHA256SUMS`) y la procedencia antes de ejecutar, como indica el propio autor.
- **Modelo de texto**: sin visión, audio ni capacidades multimodales documentadas.

## Enlaces

- [Hugging Face: okayuji/Muse-Glimmer-1.5-30B-CoreAI-INT8](https://huggingface.co/okayuji/Muse-Glimmer-1.5-30B-CoreAI-INT8)
- Modelo base referenciado en la model card: `meta-models/Muse-Glimmer-1.5-30B` (sin enlace directo disponible en la información proporcionada)
