# oaica/oaica-35b-a3b-kat-coder-oqm

## Resumen

OAICA 35B-A3B KAT-Coder es un modelo de lenguaje de tipo mezcla de expertos (MoE) con 34.083.611.296 bytes de pesos, derivado de KAT-Coder-V2.5-Dev sobre una base Qwen3.6-35B-A3B y fusionado con un LoRA de tool calling. Lo publica el usuario oaica en Hugging Face y se distribuye cifrado en un contenedor propietario `.oqm` (clave id 10, con control de licencia o *lease-gated*) repartido en nueve ficheros de 4 GiB que deben reensamblarse antes de su uso.

El modelo destaca por su ventana de contexto nativa de 262.144 tokens, ampliable a 1.048.576 tokens mediante YaRN x4 en tiempo de ejecución sin cambiar los bytes de los pesos. Incorpora además una torre de visión Qwen3.6 embebida y un tokenizador TOK1, y está orientado explícitamente a tool calling y a tareas de codificación.

Su relevancia es limitada por la naturaleza del empaquetado: no se publican pesos en formatos estándar (safetensors, GGUF), sino un contenedor cifrado que exige una clave de arranque y un servidor propietario (`oaica_server`). La licencia es `other`, atribuida a BizTransit Sdn Bhd, y no se declaran idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen3.6-35B-A3B) con torre de vision Qwen3.6 embebida |
| Parametros totales | 35B (34.083.611.296 bytes en disco) |
| Parametros activos | 3B (denominacion A3B) |
| Longitud de contexto | 262.144 nativa; 1.048.576 con YaRN x4 |
| Tipos de cuantizacion | no disponible (contenedor cifrado `.oqm`; flags de KV cache FP4/FP16/I8) |
| Idiomas soportados | no disponible |
| Licencia | other (BizTransit Sdn Bhd, 891234-X) |
| Formato de pesos | `.oqm` cifrado, nueve particiones de 4 GiB (`kat-coder-i-compact-prod.enc.oqm.part-000` a `part-008`) |

## Arquitectura y entrenamiento

El modelo parte de KAT-Coder-V2.5-Dev, construido sobre Qwen3.6-35B-A3B, una arquitectura MoE con 35B parámetros totales y 3B activos por token. Sobre esa base se ha fusionado un LoRA específico de tool calling. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

Las innovaciones declaradas son tres: una torre de visión Qwen3.6 embebida en el mismo contenedor (verificada según el autor con una transcripción "OAICA VISION 42"), un tokenizador propio denominado TOK1 y la extensión de contexto mediante YaRN x4 aplicada en tiempo de ejecución con las variables `OAICA_ROPE_YARN`, `OAICA_ROPE_YARN_FACTOR` y `OAICA_ROPE_YARN_ORIG_CTX`. El autor reporta una prueba de recuperación de aguja en contexto largo: 948.915 tokens recuperados en 626 s y 336.916 tokens en 113 s.

## Capacidades

- Generación de texto y razonamiento sobre contextos muy largos (hasta 262k nativos, 1M con YaRN).
- Tool calling / function calling: la model card muestra el ejemplo `get_weather({"city":"Kuala Lumpur"})` con `finish_reason=tool_calls`.
- Capacidades de visión mediante la torre Qwen3.6 embebida.
- Enfoque declarado en tareas de codificación (herencia de KAT-Coder).
- Tokenizador TOK1 propio.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido: no disponible.

## Casos de uso

- Asistentes de código con contexto de repositorio completo: la ventana nativa de 262.144 tokens permite cargar varios ficheros fuente y documentación en un mismo prompt sin trocear, y la extensión YaRN a 1M habilita análisis de monorepos grandes.
- Agentes con tool calling: el LoRA fusionado de tool calling y el formato de respuesta `finish_reason=tool_calls` lo hacen adecuado para orquestar llamadas a APIs externas en pipelines de automatización.
- Revisión de código en CI/CD: integrado mediante `oaica_server`, puede analizar diffs extensos y devolver sugerencias estructuradas como parte de un pipeline de integración continua.
- Procesamiento de documentos largos con visión: la torre Qwen3.6 embebida permite extraer información de capturas, diagramas o páginas escaneadas junto con texto de referencia extenso.
- Análisis forense o de logs masivos: la ventana de 1M tokens con recuperación verificada de aguja a 948.915 tokens sirve para localizar información concreta en volúmenes de registro muy grandes.
- Generación asistida de tests y documentación técnica: el sesgo hacia código del modelo base y el soporte de tool calling permiten generar y ejecutar pruebas de forma iterativa.
- Despliegue en servidor propio con control de licencia: el esquema *lease-gated* encaja en entornos corporativos que requieren control de acceso al modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento aportado por el autor es la prueba de aguja en contexto largo (948.915 tokens recuperados en 626 s; 336.916 tokens en 113 s) y el requisito de al menos 80 GB de memoria GPU para el modo de 1M tokens.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el contenedor ocupa 21,5 GB en el repositorio (34.083.611.296 bytes reensamblados). El modo de 1M tokens con YaRN requiere, según el autor, al menos 80 GB.
- GPU recomendadas: para el modo 1M, GPU con 80 GB o más (A100 80GB, H100). Para el modo 262k no se especifica.
- GPU de consumo: no disponible; no hay confirmación de que quepa en RTX 4090 u otras tarjetas consumer.
- Opciones de despliegue: exclusivamente `oaica_server` con el contenedor `.oqm` y variables de entorno `OAICA_OQM`, `OAICA_OQM_STANDALONE`, `OAICA_LICENSE_KEY`, `OAICA_KV_FP4`, `OAICA_KV_F16`, `OAICA_KV_I8`, `OAICA_ROPE_YARN*`. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, salvo los tiempos de la prueba de aguja mencionados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| OAICA 35B-A3B KAT-Coder | 35B totales / 3B activos (MoE) | 262k nativo, 1M con YaRN | other (BizTransit Sdn Bhd) | Contenedor `.oqm` cifrado, requiere clave |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos (MoE) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |
| KAT-Coder-V2.5-Dev | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo se distribuye cifrado en un contenedor propietario `.oqm` que exige una clave de licencia para arrancar; sin clave no es utilizable.
- No hay pesos en formatos estándar (safetensors, GGUF), lo que impide su uso con los runners habituales (vLLM, llama.cpp, Ollama, TGI).
- La licencia `other` con titularidad de BizTransit Sdn Bhd no detalla condiciones de uso comercial; debe revisarse antes de cualquier despliegue en producción.
- El repositorio muestra 0 descargas y 0 likes, y no hay información sobre validación independiente del modelo.
- No se declaran idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- No hay benchmarks publicados; las únicas métricas son las aportadas por el propio autor.
- Riesgo de alucinación y sesgos: no disponible.
- El modo de 1M tokens requiere al menos 80 GB de VRAM y latencias altas (626 s para la recuperación de aguja a 948.915 tokens).
- La fusión de un LoRA de tool calling sobre la base puede degradar capacidades generales no evaluadas; no hay datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-kat-coder-oqm
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
