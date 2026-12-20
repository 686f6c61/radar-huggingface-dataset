# wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-Infernix es un artefacto de inferencia empaquetado por el usuario wallawalla47 para el motor Infernix, un runtime C++/CUDA orientado a GPU Blackwell. Contiene una conversión del modelo multimodal Muse-Glimmer 1.5 30B en cuantización NVFP4 de Meta, junto con el codificador de visión y el drafter DFlash2 para decodificación especulativa, todo en un único fichero de 19,3 GB. El modelo base es `meta-models/Muse-Glimmer-1.5-30B-NVFP4`, y el artefacto no recuantiza los pesos: conserva los códigos y escalas NVFP4 originales de Meta, entrenados con destilación consciente de cuantización, y solo los reorganiza en los layouts que lee Infernix.

El objetivo del artefacto es ejecutar el modelo completo, incluido el codificador de visión y el drafter, en una única RTX 5090 de 32 GB con todos los pesos en VRAM. Según la model card, los pesos ocupan 16,3 GiB con el drafter y 17,9 GiB añadiendo visión, lo que permite alcanzar el contexto máximo declarado de 1.048.576 tokens en una petición. La relevancia práctica es que demuestra inferencia multimodal de un modelo de 30B en cuantización de 4 bits con decodificación especulativa a velocidades de 331-386 tok/s en prompts cortos y medios.

Es un proyecto de aficionado, según advierte el propio autor, con conversión no revisada por Meta y soporte limitado a Windows y a la versión concreta del motor Infernix indicada en la card. No hay datos publicados sobre idiomas soportados ni sobre benchmarks de calidad estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con drafter DFlash2 para decodificación especulativa; detalles internos no disponibles |
| Parametros totales | 30B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (máximo declarado; el servidor usa 8.192 por defecto si no se indica `--max-context auto`) |
| Tipos de cuantizacion | NVFP4 (attention, MLP, embeddings, output head y drafter); MXFP8 + NVFP4 en el codificador de visión; KV cache en INT8 por defecto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con USAGE_POLICY.md adicional de Meta) |
| Formato de pesos | `.infernix` (fichero único propietario del motor Infernix); `config.json` presente solo para el conteo de descargas del Hub |
| Pipeline | image-text-to-text |
| Librería | infernix |
| Tamaño del repo | 19,3 GB |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-NVFP4 |
| Relación con el base | quantized |
| Motor requerido | Infernix desde GitHub `main` commit `2b65fa6ea` o posterior, o release Windows posterior a `windows-2026.12.15` |
| GPU objetivo | NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB); otras tarjetas no probadas |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del transformer (número de capas, cabezas, dimensión oculta ni si emplea mecanismos de atención lineal o híbridos). Lo que sí se documenta es la composición del artefacto: un modelo de texto de 30B en NVFP4, un codificador de visión cuantizado en MXFP8 con NVFP4 en la primera matriz de cada MLP, y un drafter DFlash2 de Meta en NVFP4 que reutiliza el embedding y el output head del modelo principal. La cuantización NVFP4 de Meta fue entrenada con destilación consciente de cuantización, de modo que los códigos y escalas almacenados no se han modificado en esta conversión.

El proceso de conversión verificó cada fichero fuente contra su SHA-256 fijado y una auditoría comparó muestras de los pesos almacenados con los checkpoints originales. La release no incluye cabezas MTP. El autor indica que la conversión, la receta y la mayor parte de la model card se hicieron con asistencia de IA (principalmente Claude Opus 5.5) y que es trabajo de aficionado, probablemente incompleto o no del todo preciso. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multimodal (pipeline image-text-to-text).
- Procesamiento de imágenes y vídeo mediante el codificador de visión, activado con `--vision` en el servidor.
- Razonamiento siempre activo con niveles de esfuerzo `low`, `medium`, `high` y `xhigh`; la opción `--no-thinking` equivale a `low` salvo que la petición indique otro esfuerzo.
- Decodificación especulativa con el drafter DFlash2, con verificación de cada token por el modelo completo (no altera la salida, sea greedy o con muestreo).
- Servicio mediante las APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Concurrencia de hasta 8 peticiones simultáneas con `--max-concurrency`.
- Muestreo por defecto de Meta: temperature 1.0, top-p 0.95, top-k 64.
- Soporte de adaptadores LoRA según la guía de Infernix.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional multimodal en local sobre una RTX 5090: el servidor expone las APIs de OpenAI y Anthropic, de modo que puede conectarse a clientes existentes sin adaptadores y atender peticiones con imágenes usando `--vision`.
- Análisis de documentos con imágenes y texto largo: con contexto de hasta 1.048.576 tokens y codificación de una imagen de 4.096 tokens en 0,8 s, es adecuado para procesar informes extensos con figuras o capturas en una sola petición.
- Generación de texto interactiva de baja latencia: con DFlash2 alcanza 386 tok/s de decodificación en prompts de 256 tokens y 331 tok/s en prompts de 4.096, lo que permite respuestas casi instantáneas en aplicaciones de chat.
- Procesamiento por lotes de varios textos: con `--max-concurrency` y 8 peticiones de 1.024 tokens se obtienen 912 tok/s agregados, útil para tareas de resumen o clasificación en lote.
- Investigación sobre cuantización NVFP4 y decodificación especulativa: el artefacto permite medir el impacto de rutas aritméticas de baja precisión frente a `--reproducible` con activaciones de 16 bits (perplejidad 4,8273 frente a 4,8260 en contexto de 4.096).
- Evaluación comparativa de motores de inferencia: sirve como banco de pruebas de un runtime C++/CUDA propio frente a alternativas como vLLM o llama.cpp, aunque solo en el ecosistema Infernix y Windows.
- Prototipado de aplicaciones con razonamiento configurable: los niveles `low` a `xhigh` permiten ajustar el coste de razonamiento por petición en escenarios de agentes o resolución de problemas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye mediciones de rendimiento y de perplejidad del motor en RTX 5090 (PCIe Gen5 x8, Windows 11, una petición, KV INT8, greedy, 19 y 20 de diciembre de 2026):

| Prompt (tokens) | Primer token | Decodificación sin drafter | Decodificación con DFlash2 |
|---:|---:|---:|---:|
| 256 | 20,5 ms | 96 tok/s | 386 tok/s |
| 1.024 | 66 ms | 96 tok/s | 369 tok/s |
| 4.096 | 261 ms | 95 tok/s | 331 tok/s |
| 32.768 | 2,6 s | 91 tok/s | no disponible |
| 131.072 (una ejecución) | 15,4 s | 81 tok/s | no disponible |

Las tasas con drafter son medias sobre 24 fragmentos de un texto largo en inglés, con 256 tokens nuevos cada uno; dependen del texto (un relato breve generado desde un prompt de una línea decodificó a 191 tok/s). Con 8 peticiones de 1.024 tokens se alcanzaron 912 tok/s agregados. La codificación de una imagen de 4.096 tokens tarda 0,8 s.

Calidad medida en perplejidad sobre 250.718 tokens de texto mixto:

| Ruta | Contexto 4.096 | Contexto 32.768 |
|---|---:|---:|
| Por defecto | 4,8273 | 4,2997 |
| `--reproducible` | 4,8260 | 4,2996 |
| `--reproducible`, KV BF16 | 4,8226 | 4,3004 |

Frente al modelo BF16 sin cuantizar de Meta, la ruta por defecto presenta una KL media de 0,088 (mediana 0,011) sobre solo 224 posiciones, según la card (el texto se corta en ese punto).

## Requisitos de hardware

- VRAM: 16,3 GiB para los pesos con el drafter; 17,9 GiB añadiendo `--vision`. Con una petición se alcanza el contexto completo de 1.048.576 tokens; cuatro peticiones comparten espacio para unos 1,6 millones de tokens.
- GPU recomendada: NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB), única tarjeta probada y para la que está compilado y ajustado el artefacto. Otras GPU no han sido testadas.
- GPU de consumo: cabe en una RTX 5090; no hay datos de compatibilidad con otras tarjetas consumer.
- Disco: 19,3 GB.
- Sistema operativo: Windows; el autor no ha ejecutado el modelo en Linux.
- Motor: Infernix en la versión indicada (commit `2b65fa6ea` o posterior, o release posterior a `windows-2026.12.15`).
- Opciones de despliegue: servidor `infernix-serve.exe` con APIs OpenAI Chat Completions, OpenAI Responses y Anthropic Messages; lanzador con interfaz web. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: primer token de 20,5 ms a 15,4 s según longitud del prompt; decodificación de 81 a 96 tok/s sin drafter y de 331 a 386 tok/s con DFlash2 en prompts de hasta 4.096 tokens; 912 tok/s agregados con 8 peticiones concurrentes.
- Planificación de memoria: `infernix-serve --plan plan.json` informa de lo que cabe en la máquina del usuario.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas (por ejemplo, otros modelos de 30B en cuantización de 4 bits o multimodal). La única referencia directa es el modelo base de Meta:

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-Infernix | 30B | 1.048.576 tokens | NVFP4 + MXFP8 (visión) | Apache 2.0 | Hugging Face, formato `.infernix`, motor Infernix en Windows |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 (base) | 30B | no disponible | NVFP4 | Apache 2.0 (según el artefacto derivado) | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant (drafter) | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |

Para el resto de alternativas de la misma categoría, no disponible.

## Limitaciones y advertencias

- Es trabajo de aficionado con asistencia de IA, según el propio autor; la conversión no ha sido revisada por Meta y puede ser incompleta o inexacta.
- Requiere una versión muy concreta del motor Infernix; compilaciones anteriores no soportan el modelo.
- Solo está probado en Windows y en una RTX 5090; no hay garantías en Linux ni en otras GPU.
- El formato `.infernix` es propietario del motor Infernix y no es directamente utilizable en vLLM, llama.cpp, Ollama u otros runtimes.
- La licencia Apache 2.0 del artefacto convive con el USAGE_POLICY.md de Meta incluido en el repo; conviene revisar ese documento antes de uso comercial.
- Riesgo de alucinación: no hay evaluación publicada de calidad generativa; solo perplejidad y KL frente al modelo BF16.
- Idiomas soportados no declarados; las mediciones de rendimiento se hicieron sobre texto en inglés.
- La ruta aritmética por defecto introduce pequeñas diferencias numéricas frente a `--reproducible` (perplejidad 4,8273 frente a 4,8260 en contexto de 4.096); para reproducibilidad exacta debe usarse `--reproducible`.
- La medición de KL frente al modelo BF16 se hizo sobre solo 224 posiciones, por lo que es una muestra muy limitada.
- El modelo siempre razona; no es posible desactivar el razonamiento por completo, solo reducirlo a `low`.
- Sin datos de sesgos conocidos ni de comportamiento en dominios sensibles.

## Enlaces

- Artefacto en Hugging Face: https://huggingface.co/wallawalla47/Muse-Glimmer-1.5-30B-NVFP4-Infernix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Repositorio del motor Infernix: https://github.com/Wallawalla47/Infernix
- Guía de Muse Glimmer 1.5 en Infernix: https://github.com/Wallawalla47/Infernix/blob/main/docs/muse-glimmer.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
