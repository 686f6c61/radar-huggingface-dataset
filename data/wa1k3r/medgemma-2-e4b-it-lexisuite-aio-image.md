# Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image

## Resumen

MedGemma 2 E4B con LexiSuite AIO Image es una distribucion todo-en-uno que empaqueta el modelo multimodal medico MedGemma 2 E4B de Google (base `google/medgemma-2-E4B-it`) junto con su codificador de imagen, un motor de inferencia en Rust denominado LexiEngine, un panel web (LexiPanel) y un sistema operativo completo en una imagen de USB arrancable. El repositorio, publicado por el usuario Wa1k3r, no contiene pesos sueltos en formato estandar, sino una imagen `.img.xz` de 7,19 GB que, descomprimida, ocupa 14,0 GB y se graba en un pendrive de 16 GB o superior.

El modelo subyacente es un Gemma 4 de tipo E4B (arquitectura de mezcla de expertos con aproximadamente 4.000 millones de parametros efectivos, segun la nomenclatura de la familia), ajustado para tareas de salud y con capacidad de entrada imagen-texto. La imagen esta pensada para desarrolladores que necesiten ejecutar el modelo en local sobre GPUs AMD Radeon RDNA3 (concretamente validado en una RX 7900 XTX de 24 GB) mediante Vulkan, sin depender de CUDA ni de servicios en la nube.

Su relevancia actual reside en que ofrece un entorno reproducible y offline para prototipar aplicaciones de IA sanitaria sobre hardware de consumo AMD, algo poco habitual en el ecosistema, que suele priorizar NVIDIA. No obstante, se trata de una compilacion de desarrollo, no de una version cualificada para produccion, y el propio autor advierte de que el modelo no es apto para uso clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4, variante E4B, presumiblemente MoE; no se detalla en la informacion) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuracion de servido en las pruebas del autor) |
| Tipos de cuantizacion | Q4_K_M (GGUF); codificador de vision en BF16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | GGUF dentro de una imagen de disco arrancable (`.img.xz`); no se distribuyen safetensors sueltos |

Datos adicionales de la imagen:

| Elemento | Tamano | SHA-256 |
|---|---|---|
| `LexiSuite-d85535a-medgemma-developer.img.xz` | 7.187.999.456 bytes | `9ec5355af3022a545d3aa4036b810fe65a24d4e2c7ee9a0d83e0151003f5ebbd` |
| Imagen descomprimida | 14.041.481.216 bytes | `ab155a83c2b1dbcad9ab38a9c5e9941ce48173221f5d695713db0bd4b0ffb818` |
| `/models/medgemma-2-E4B-q4_k_m.gguf` | 5.538.381.888 bytes | `bc2f899232359b4d78103e631f1188bfcd907c52c9f57a54e30ef01dac5392c9` |
| `/models/medgemma/medgemma-2-E4B-it-vision-v2-bf16.gguf` | 338.740.128 bytes | `ee3183b73c8348c3653980435b0121f60608a33dfba6e85faa5dc3e0834a6a7f` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base `google/medgemma-2-E4B-it` mas alla de su pertenencia a la familia Gemma 4 (etiqueta `gemma4` en el repositorio) y de su pipeline `image-text-to-text`. La nomenclatura "E4B" en la familia Gemma hace referencia a modelos con aproximadamente 4.000 millones de parametros efectivos, pero el repositorio no especifica si se trata de una arquitectura de mezcla de expertos ni desglosa parametros totales frente a activos. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

El componente diferencial de esta publicacion no es el modelo en si, sino el entorno de ejecucion: LexiEngine, un motor de inferencia escrito en Rust que sirve el GGUF cuantizado a Q4_K_M sobre Vulkan en GPUs AMD RDNA3, con soporte opcional para el codificador de vision (activado mediante la variable de entorno `LEXI_GEMMA4_VISION=1` y el flag `--mmproj`). El autor incluye ademas un kit de desarrollo offline en Rust en la particion de datos de la imagen, un panel web (LexiPanel) accesible por HTTPS con certificado autofirmado y una imagen de arranque con Secure Boot gestionable mediante un certificado de desarrollo propio (`LexiSuite-Development-SecureBoot.der`).

## Capacidades

- Generacion de texto multimodal: el modelo acepta entradas de imagen y texto (PNG o JPEG, adjuntadas en el chat o como `image_url` en data URL hacia `/v1/chat/completions`).
- Razonamiento y respuesta conversacional en el dominio sanitario, orientado a desarrolladores que construyen aplicaciones de salud.
- Soporte de tool calling / function calling: las pruebas del autor reportan llamadas estructuradas devueltas correctamente en las rutas de chat, responses y messages (4 de 4).
- Capacidad de contexto largo: el servidor se probo con una ventana de 65.536 tokens y respondio a prompts de hasta 48.368 tokens.
- Capacidades de vision: el autor reporta 4 de 4 respuestas correctas a preguntas sobre imagenes (colores y una forma) con el codificador ejecutandose en la GPU.
- Idiomas: unicamente ingles segun los metadatos del repositorio.
- No se documentan en la informacion disponible capacidades de audio, modo de razonamiento explicito ni generacion de codigo especializada.

## Casos de uso

- Prototipado de asistentes clinicos para desarrolladores: el modelo puede mantener conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite incluir historiales extensos o informes largos en la ventana de contexto antes de generar una respuesta orientada a profesionales sanitarios.
- Analisis de imagenes medicas en local: al soportar entrada imagen-texto con el codificador en la GPU, es adecuado para experimentar con descripcion de imagenes, preguntas visuales y extraccion de informacion de fotografias o capturas, siempre con validacion posterior y sin uso clinico directo.
- Agentes y pipelines con tool calling: la devolucion correcta de llamadas estructuradas en las rutas de chat, responses y messages permite integrar el modelo en flujos de agentes que consulten APIs externas, bases de datos o servicios de triaje.
- Entornos aislados y offline: al distribuirse como imagen USB arrancable con sistema operativo, motor y modelo, es util en laboratorios, hospitales o entornos con restricciones de red donde no se pueden descargar pesos ni usar servicios en la nube.
- Desarrollo sobre hardware AMD de consumo: la ejecucion via Vulkan en RDNA3 (validada en RX 7900 XTX de 24 GB) ofrece una alternativa practica para equipos sin GPU NVIDIA, con un kit de desarrollo Rust incluido en la particion de datos.
- Reproducibilidad de experimentos: las sumas SHA-256 publicadas para la imagen, el GGUF y el codificador de vision permiten verificar byte a byte el entorno de ejecucion, algo relevante para auditorias de pipelines de investigacion en salud.
- Evaluacion comparativa de motores de inferencia: el autor compara LexiEngine frente a llama.cpp en el mismo modelo y contexto, por lo que la imagen sirve como banco de pruebas para medir rendimiento en GPUs AMD.

## Benchmarks y rendimiento

El autor publica resultados de pruebas funcionales, no de benchmarks academicos estandarizados (no hay MMLU, HumanEval ni GSM8K en la informacion disponible).

Pruebas funcionales sobre RX 7900 XTX (24 GB), version `d85535a`, contexto de 65.536 tokens:

| Prueba | Resultado |
|---|---|
| Solicitudes de test respondidas | 62 de 62 |
| Prompt maximo respondido | 48.368 tokens |
| Tool calls estructuradas (chat, responses, messages) | 4 de 4 |
| Preguntas sobre imagenes (colores y forma) con vision activada | 4 de 4 |
| Comprobaciones de arranque en maquina virtual | 9 de 9 (`VM-QUALIFICATION-medgemma.json`) |

El autor menciona una comparativa de tokens por segundo entre LexiEngine `ad31b74` y llama.cpp b13023 a 65.536 tokens de contexto, pero la tabla de resultados aparece truncada en la informacion proporcionada, por lo que no se incluyen cifras concretas de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 5,54 GB y el codificador de vision en BF16 unos 339 MB; con la ventana de 65.536 tokens se requiere margen adicional para la cache KV. La validacion se realizo en una GPU de 24 GB.
- GPU recomendadas: AMD Radeon RX 7900 XTX (24 GB, RDNA3) es la unica tarjeta explicitamente validada. El repositorio esta etiquetado para RDNA3 y Vulkan; no se mencionan GPUs NVIDIA ni Apple Silicon.
- Cabe en GPU de consumo: si, en tarjetas AMD RDNA3 con memoria suficiente; el autor no documenta pruebas en modelos inferiores a la RX 7900 XTX.
- Opciones de despliegue: la imagen arranca LexiEngine (Rust) con backend Vulkan y expone una API compatible con `/v1/chat/completions` a traves de LexiPanel. El GGUF tambien podria servirse con llama.cpp, ya que el propio autor lo compara con llama.cpp b13023, aunque la imagen no lo incluye configurado.
- Almacenamiento: pendrive USB de 16 GB o superior para la imagen descomprimida (14,0 GB).
- Latencia y throughput: no disponible (la tabla comparativa esta truncada en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGemma 2 E4B (este repo, via LexiSuite) | E4B (total/activos no disponibles) | 65.536 tokens (config. de servido) | Imagen-texto | Health AI Developer Foundations | Imagen USB + GGUF dentro de la imagen |
| `google/medgemma-2-E4B-it` (modelo base) | E4B | no disponible en esta ficha | Imagen-texto | Health AI Developer Foundations | Hugging Face (pesos originales) |
| Wa1k3r/LexiSuite (sin modelo) | no aplica | no aplica | no aplica | no disponible | Hugging Face |

No se dispone en la informacion proporcionada de datos de benchmarks ni de otros modelos medicos comparables para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- No apto para uso clinico: el propio autor indica que MedGemma es un modelo para desarrolladores de aplicaciones de salud y que su salida no constituye diagnostico, consejo terapeutico ni sustituto de un profesional; debe validarse antes de cualquier uso.
- Compilacion de desarrollo: el autor advierte explicitamente de que se trata de builds de desarrollo, no de releases cualificados para produccion.
- Licencia restrictiva: los archivos del modelo, incluidos los que van dentro de la imagen, estan sujetos a los Health AI Developer Foundations Terms of Use de Google; es necesario revisar las condiciones antes de cualquier uso comercial.
- Idioma: solo ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Hardware limitado: validado unicamente en AMD RDNA3 con Vulkan (RX 7900 XTX); no hay pruebas documentadas en NVIDIA, Apple Silicon ni GPUs AMD de gama inferior.
- Secure Boot: requiere matricular un certificado de desarrollo en el firmware o desactivar Secure Boot, lo que implica un riesgo de seguridad en el equipo.
- Certificado HTTPS autofirmado en LexiPanel: el navegador mostrara una advertencia y el usuario debe comparar la huella manualmente antes de aceptar.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; en dominio sanitario este riesgo es especialmente critico y exige validacion humana.
- Datos incompletos: no se publican parametros totales/activos, composicion del entrenamiento ni resultados de benchmarks estandarizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/medgemma-2-E4B-it-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- LexiSuite sin modelo: https://huggingface.co/Wa1k3r/LexiSuite
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
