# omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX

## Resumen

Qwen4-35B-A3B-AppleSilicon-24GB-MLX es una cuantización de 3 bits en formato MLX del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. La build la publica el usuario omko-ai bajo su propia licencia OOML y está orientada específicamente a ejecutar el modelo en Macs con Apple Silicon y 24 GB de memoria unificada o más, mediante el runtime oMLX.

El problema que resuelve es el de la huella de memoria: en lugar de cargar todos los pesos en RAM, la build mantiene 15,4 GB en memoria y lee 8,3 GB desde el SSD con la técnica de SSD N-gram Offload del runtime, lo que permite ejecutar un MoE de 35B en un Mac de 24 GB. El repositorio ocupa 23,7 GB y la build está recortada respecto al modelo base: admite 7.168 tokens de contexto, no incluye MTP (multi-token prediction) y no soporta visión, solo texto.

Su relevancia radica en que ofrece una alternativa práctica para inferencia local de un MoE grande en hardware de consumo, con una deriva medida respecto al modelo original (KLD medio de 0,241 y 86,1 % de coincidencia en el token top) mejor que la de otras builds públicas de tamaño comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, runtime MLX (oMLX) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 7.168 tokens en esta build |
| Tipos de cuantizacion | 3-bit (formato MLX), con SSD N-gram Offload |
| Idiomas soportados | No disponible |
| Licencia | OOML (license_name: ooml, "other") |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos: 35.000 millones de parámetros totales, de los que 3.000 millones se activan por token. La build de omko-ai no modifica la arquitectura, sino que cuantiza los pesos a 3 bits en el formato nativo de MLX para su ejecución en oMLX 0.8.5 o superior sobre macOS 15 o posterior en Apple Silicon.

Esta build concreta aplica una receta propia denominada "Omko Fit v1" y presenta un recorte funcional respecto al modelo original: contexto limitado a 7.168 tokens, sin MTP y sin capacidad de visión. La cuantización se complementa con la descarga de n-gramas desde SSD (SSD N-gram Offload), una técnica del runtime que mantiene en memoria 15,4 GB de los pesos y lee 8,3 GB bajo demanda desde el almacenamiento, asumiendo que el modelo se ejecuta con esa opción activada. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición de los datos ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat (pipeline text-generation, conversational).
- Razonamiento y matemáticas básicas (la propia model card incluye un ejemplo de aritmética en la llamada de prueba).
- Procesamiento de texto únicamente: esta build no soporta entrada de imágenes.
- Contexto de 7.168 tokens, suficiente para conversaciones y documentos de longitud media, no para contextos largos.
- Servidor compatible con la API de OpenAI en `http://localhost:8000/v1`, lo que permite conectarlo a agentes y aplicaciones existentes.
- Sin datos publicados sobre soporte de tool calling, function calling, capacidades de agente o multilingüismo en esta build.

## Casos de uso

- Asistentes locales en Mac: un desarrollador puede levantar un endpoint compatible con OpenAI en su Mac de 24 GB y conectarle un cliente de chat, aprovechando la ventana de 7.168 tokens para conversaciones multi-turno de longitud media.
- Automatización de tareas de escritura y resumen de documentos de extensión moderada: la build mantiene calidad cercana al original (KLD 0,241), suficiente para redacción y síntesis de textos de hasta unas pocas miles de palabras por consulta.
- Prototipado de agentes en local: al exponer la API de OpenAI, se puede integrar con frameworks de agentes para pruebas de desarrollo sin coste de nube ni salida de datos del equipo.
- Educación e investigación sobre cuantización MoE: el repositorio incluye métricas KLD y coincidencia de token top frente a otras builds, lo que lo convierte en un caso de estudio reproducible de degradación por cuantización.
- Procesamiento por lotes en estaciones de trabajo Apple Silicon: con 75 tokens por segundo en un M5 Pro (48 GB), es viable procesar lotes de prompts de forma desatendida durante horas.
- Inferencia offline y entornos con restricciones de privacidad: al ejecutarse completamente en local con pesos descargados, encaja en escenarios donde no se permite enviar datos a servicios en la nube.
- Evaluación comparativa en hardware de consumo: sirve para medir latencia y consumo de memoria de un MoE de 35B en un Mac, y para decidir si migrar a las builds de 36 GB (con visión, KLD 0,080) o 48 GB (KLD 0,060).

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, GSM8K) sino métricas de fidelidad de la cuantización respecto al modelo original, comparadas con otras builds públicas de tamaño similar:

| Build | Tamano (GB) | Mean KLD (menor es mejor) | Coincidencia token top |
|---|---|---|---|
| VisualInference 3bit-32GB | 22,40 | 0,277 | 84,6 % |
| Omko MLX 24GB (esta build) | 23,68 | 0,241 | 86,1 % |
| VisualInference 2bit-24GB | 24,82 | 0,498 | 78,5 % |

Rendimiento de generación medido en un Mac mini con Apple M5 Pro (48 GB) en oMLX: 75 tokens por segundo para esta build de 24 GB. Las builds hermanas alcanzan 89 tok/s (36 GB) y 84 tok/s (48 GB).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: Mac con Apple Silicon y 24 GB o más de memoria unificada. Con SSD N-gram Offload activado, oMLX mantiene unos 15 GB en memoria y lee 8,3 GB desde el SSD.
- GPU: exclusivamente Apple Silicon (M-series); no hay soporte CUDA ni ROCm para este formato.
- En Mac de 24 GB conviene cerrar otras aplicaciones; para prompts de 7k a 20k tokens la model card recomienda añadir `--no-cache` al arrancar el servidor.
- Rendimiento observado: 75 tok/s en un Mac mini con M5 Pro de 48 GB.
- Despliegue: runtime oMLX 0.8.5 o superior (macOS 15+, también hay build para macOS 26/27) con `omlx-cli serve` o la app de barra de menú; expone API compatible con OpenAI en el puerto 8000.
- Requiere activar Trust Remote Code (el tokenizador es código Python) y SSD N-gram Offload.
- Opciones de despliegue alternativas (llama.cpp, vLLM, TGI, Ollama): no disponibles para este artefacto, que está en formato MLX y depende de oMLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean KLD | Tamano | Licencia | Entrada |
|---|---|---|---|---|---|---|
| Omko MLX 24GB (esta build) | 35B totales / 3B activos | 7.168 | 0,241 | 23,7 GB | OOML | Solo texto |
| Omko MLX 36GB | 35B / 3B | No disponible | 0,080 | 30,9 GB | OOML | Texto e imagen |
| Omko MLX 48GB | 35B / 3B | No disponible | 0,060 | 34,9 GB | OOML | Texto e imagen |
| VisualInference 3bit-32GB | 35B / 3B | No disponible | 0,277 | 22,4 GB | No disponible | No disponible |
| VisualInference 2bit-24GB | 35B / 3B | No disponible | 0,498 | 24,8 GB | No disponible | No disponible |

Comparada con las builds de VisualInference, la de 24 GB de omko-ai obtiene un KLD casi la mitad que la 2bit de tamaño parecido (0,241 frente a 0,498) y ligeramente mejor que la 3bit-32GB. Frente a las builds hermanas de omko-ai, pierde visión y calidad (KLD 0,241 frente a 0,080 y 0,060) a cambio de caber en un Mac de 24 GB.

## Limitaciones y advertencias

- Contexto recortado a 7.168 tokens: no apta para tareas que requieran ventanas largas, y con prompts de 7k a 20k tokens se recomienda desactivar la caché en el servidor.
- Sin visión ni MTP en esta build; quien necesite entrada de imágenes debe usar las builds de 36 GB o 48 GB.
- Calidad degradada respecto al modelo original: KLD medio de 0,241 y 86,1 % de coincidencia en el token top; puede haber divergencias perceptibles en tareas sensibles a la precisión.
- La cuantización a 3 bits puede inducir alucinaciones y errores en razonamiento numérico o factual; conviene validar salidas antes de uso en producción.
- Dependencia fuerte del runtime oMLX y de opciones específicas (SSD N-gram Offload, Trust Remote Code): el tokenizador ejecuta código Python, lo que implica revisar su procedencia.
- Licencia OOML (license_name: ooml, "other"): las condiciones de uso comercial no están detalladas en la información disponible, por lo que debe consultarse el archivo LICENSE del repositorio antes de un uso comercial.
- Idiomas soportados no documentados; no hay datos sobre sesgos conocidos ni sobre rendimiento fuera del inglés.
- En Macs de 24 GB el margen de memoria es estrecho: con otras aplicaciones abiertas puede fallar la carga o degradarse el rendimiento.
- No se han publicado benchmarks de tareas estándar, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de 36 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-36GB-MLX
- Build de 48 GB: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-48GB-MLX
- Runtime oMLX: https://github.com/jundot/omlx
- Descarga oMLX 0.8.5 para macOS 26/27: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos26-27.dmg
- Descarga oMLX 0.8.5 para macOS 15: https://github.com/jundot/omlx/releases/download/v0.8.5/oMLX-0.8.5-macos15-sequoia.dmg
- Receta y changelog (Omko Fit v1): https://huggingface.co/spaces/omko-ai/README/blob/main/README.md#changelog
- Instalador de uv: https://docs.astral.sh/uv/
- Licencia del repositorio: https://huggingface.co/omko-ai/Qwen4-35B-A3B-AppleSilicon-24GB-MLX/blob/main/LICENSE
