# yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, desarrollado por el equipo Qwen. Esta ficha documenta la variante publicada por el usuario yangyang686 en Hugging Face: una cuantizacion GGUF de 3,25 bits (etiquetada IQ3_XXS) del modelo base SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF, distribuida junto con un motor de inferencia precompilado (Splash 1.8.2 con parches) y un borrador para decodificacion especulativa, todo empaquetado para ejecutarse en Macs con Apple Silicon.

El paquete resuelve un problema practico: ejecutar un MoE de 35B con contexto de hasta 256K en un Mac de 24 GB de RAM unificada sin compilar nada. Incluye entrada de imagenes (pipeline image-text-to-text), decodificacion especulativa con un borrador afinado para vietnamita e ingles, y cache de prompts de hasta 16 GB. La variante "abliterated" elimina parcialmente los mecanismos de rechazo del modelo base, lo que la hace atractiva para investigacion sobre alineacion, pero inadecuada para despliegues que requieran filtros de seguridad estandar.

Es relevante ahora porque la cuantizacion de 3,25 bits reduce el peso del modelo a unos 27 GB (dos ficheros GGUF), lo que permite inferencia local en hardware de consumo con velocidades de 130-226 tokens por segundo en un M4 Pro, un rendimiento inusual para un modelo de esta escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); 35B nominales en la denominacion |
| Parametros activos | Aproximadamente 3B (segun la denominacion A3B) |
| Longitud de contexto | Hasta 256K tokens (el motor arranca a 17 GiB de VRAM con 256K; opcion --max-context 128K o 60K) |
| Tipos de cuantizacion | GGUF IQ3_XXS (3,25 bits), precision mixta GSQ-RCO con cabecera Q5K; KV cache en 8 bits por defecto o nvfp4 opcional |
| Idiomas soportados | Ingles, vietnamita, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros shard: 15,47 GB + 11,52 GB), mmproj BF16 (0,90 GB) para vision |
| Tamano del repositorio | 30,6 GB |
| Descargas / likes | 5.305 descargas, 2 likes |
| Fecha de creacion | 25 de diciembre de 2026 |
| Ultima actualizacion | 27 de diciembre de 2026 |
| Modelo base | SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture of Experts con 35.000 millones de parametros totales y unos 3.000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de 3B pese a la capacidad de representacion de un 35B. La cuantizacion GGUF aplicada es de precision mixta GSQ-RCO (3,25 bits) con cabecera en Q5K, resultado de un proceso de cuantizacion con imatrix (matriz de importancia) que preserva las capas mas sensibles a mayor precision.

El paquete integra decodificacion especulativa mediante un borrador (draft) de tabla de n-gramas: el segundo fichero GGUF de 11,52 GB contiene una tabla de n-gramas byte-identica a la publicada por AtomicChat, que permanece en SSD y propone tokens candidatos que el modelo principal verifica en paralelo. El motor Splash 1.8.2 (con parches no oficiales) implementa atencion acelerada para pasos de hasta 16 palabras y soporta KV cache en 8 bits (11,0 KB/token) o en nvfp4 (6,4 KB/token), con una perdida de calidad documentada en contextos muy largos: a 125.000 tokens, con pensamiento desactivado y tarea de rastreo de funciones en codigo, 139 aciertos de 273 con nvfp4 frente a 164 con 8 bits; a 33.000 tokens no hay diferencia. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO; la informacion disponible solo indica que la variante "abliterated" reduce parcialmente los rechazos del modelo original.

## Capacidades

- Generacion de texto conversacional con soporte de etiquetas think para modo de razonamiento (desactivable).
- Razonamiento matemático y de sentido comun: la model card reporta 142-210 tokens/s en tareas de matematicas y razonamiento en M4 Pro.
- Generacion de codigo: modulos Python y paginas HTML, con velocidades de 196-247 tokens/s.
- Entrada de imagenes (pipeline image-text-to-text) mediante el proyector mmproj BF16 de 0,90 GB; se puede desactivar con IMAGES=0.
- Decodificacion especulativa con borrador de n-gramas, afinado para vietnamita (131.072 palabras de vocabulario frente a 101.088) e ingles.
- Soporte de servidor compatible con la API de OpenAI en http://127.0.0.1:8000/v1, lo que habilita tool calling y function calling si la aplicacion cliente lo implementa.
- Capacidad multilingue en ingles, vietnamita y chino.
- Reutilizacion de cache de prompts entre turnos de conversacion, con hasta 16 GB en disco y reutilizacion directa de la respuesta anterior.
- Inferencia en Apple Silicon mediante el motor Splash, o en llama.cpp a la velocidad nativa de este.

## Casos de uso

- Programacion asistida en local: generar y revisar modulos Python o HTML completos en un Mac de 24 GB, con 196-247 tokens/s en codigo, sin enviar codigo propietario a servicios en la nube. Adecuado por la velocidad con decodificacion especulativa y la posibilidad de desactivar la entrada de imagenes para ahorrar memoria.
- Analisis de imagenes por API compatible con OpenAI: el proyector mmproj permite pasar capturas o diagramas junto a una pregunta. Recomendado para prototipado local de aplicaciones de vision-lenguaje donde la latencia no es critica y no se requiere precision de frontera.
- Investigacion sobre alineacion y rechazos: la variante "abliterated" elimina parcialmente los mecanismos de rechazo del modelo base, lo que la convierte en un instrumento para estudiar seguridad en LLM y comportamientos de rechazo bajo distintas cuantizaciones.
- Chat de contexto largo en investigacion documental: con 256K tokens de ventana (o 128K con --max-context) y cache de prompts de hasta 16 GB, el modelo mantiene conversaciones largas; la documentacion advierte que el KV cache de 8 bits rinde mejor que nvfp4 por encima de 33.000 tokens (164 frente a 139 aciertos en una tarea de rastreo de codigo a 125.000 tokens).
- Servidor local multilingue para aplicaciones en vietnamita e ingles: el borrador de 131.072 palabras cubre vocabulario vietnamita comun ausente en versiones previas, con velocidades de 82-118 tokens/s en prosa.
- Despliegue embebido en macOS con llama.cpp: los mismos ficheros GGUF funcionan en llama.cpp a su velocidad nativa, lo que permite integrar el modelo en pipelines existentes sin el motor Splash.
- Generacion de documentacion tecnica y texto en ingles: velocidad de prosa de 82-118 tokens/s en M4 Pro frio, 63-104 tokens/s en caliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta mediciones de velocidad en un M4 Pro con 16 nucleos GPU y 24 GB de RAM, una peticion a la vez:

| Tarea | Mac frio (tokens/s) | Mac caliente (tokens/s) |
|---|---|---|
| Codigo HTML | 226 (rango 196-247) | 139-192 |
| Matematicas y razonamiento | 176 (rango 142-210) | 139-200 |
| Prosa en vietnamita o ingles | 97 (rango 82-118) | 63-104 |

Mediciones adicionales: 132 tokens/s de media en 50 problemas de razonamiento largos consecutivos en Mac caliente; 189 tokens/s en codigo con limite de memoria GPU al valor por defecto de un Mac de 24 GB (simulado con --max-memory 17.5G); 185 tokens/s en 24 preguntas a 125.000 tokens tras la mejora de atencion (frente a 174 en la version anterior); 121 y 91 tokens/s en codigo y razonamiento respectivamente con 15,5 GiB y parte del modelo en SSD. Tambien se reporta una tarea de rastreo de funciones en codigo a 125.000 tokens: 164 aciertos de 273 con KV 8 bits frente a 139 con nvfp4. No hay datos de MMLU, HumanEval, GSM8K ni equivalentes.

## Requisitos de hardware

- Mac con Apple Silicon y 24 GB de memoria unificada o mas, macOS 26.4 o superior, y unos 35 GB de disco libre mas hasta 16 GB de cache.
- VRAM estimada (memoria unificada asignada a la GPU): 17 GiB al arrancar con contexto completo de 256K; 16,5 GiB con --max-context 60K; con 15,5 GiB y --expert-memory auto el modelo deja parte de pesos en SSD (121 tokens/s en codigo, 91 en razonamiento).
- GPU objetivo: M4 Pro con 16 nucleos GPU (unico hardware probado por el autor). Los Mac con M3, M5 y otras capacidades de memoria no han sido probados.
- No hay datos de ejecucion en GPU NVIDIA (A100, H100, RTX 4090) ni sobre consumer GPU x86; la cuantizacion GGUF deberia ser compatible con llama.cpp en CUDA pero el autor no lo documenta.
- Opciones de despliegue: motor Splash 1.8.2 (incluido en el tarball splash-turbo-macos-arm64.tar.gz, 1,35 GB) con servidor OpenAI-compatible en http://127.0.0.1:8000/v1, o llama.cpp a su velocidad nativa. No hay datos de vLLM, Ollama ni TGI.
- Throughput: ver tabla de benchmarks; con IMAGES=0 se libera memoria y con --kv-format nvfp4 se reduce a 6,4 KB/token frente a 11,0 KB/token del KV 8 bits.
- Latencia: no disponible de forma explicita; se infiere la tasa de generacion por token de las mediciones anteriores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF | 35B-A3B MoE (56,4B en metadatos) | 256K | 139-226 tokens/s en M4 Pro | Apache 2.0 | GGUF, 5.305 descargas |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | 35B-A3B MoE | no disponible | no disponible | Apache 2.0 | GGUF, modelo base |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B-A3B MoE | no disponible | no disponible | no disponible | GGUF; tabla de n-gramas byte-identica a la de este repo |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B-A3B MoE | no disponible | no disponible | no disponible | GGUF; proyector mmproj BF16 byte-identico |

No se dispone de benchmarks estandarizados que permitan comparar calidad frente a estos u otros modelos de la misma categoria.

## Limitaciones y advertencias

- La variante "abliterated" elimina parcialmente los mecanismos de rechazo; no es apta para despliegues sujetos a politicas de contenido estandar y puede producir respuestas no filtradas en contextos sensibles.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados para medirlo, y la cuantizacion de 3,25 bits puede degradar la precision frente a BF16 o 8 bits, aunque el autor no reporta comparativas de calidad.
- Perdida de calidad documentada con KV cache nvfp4 en contextos muy largos: 139 de 273 aciertos frente a 164 con 8 bits a 125.000 tokens. Si importa el recuerdo en contextos largos, usar el formato de 8 bits por defecto.
- Cobertura idiomatica limitada a ingles, vietnamita y chino; no se documenta rendimiento en castellano.
- El motor Splash 1.8.2 incluye "cambios no oficiales" y el tarball no esta auditado en la informacion disponible; la confianza en la integridad del binario recae en el archivo SHA256SUMS.txt.
- Solo probado en M4 Pro con 24 GB; M3, M5 y otras capacidades de memoria no han sido verificadas. El arranque a 17 GiB con 256K de contexto queda cerca del limite por defecto de 17,8 GiB de un Mac de 24 GB, por lo que conviene cerrar aplicaciones pesadas.
- La cache de prompts se almacena en disco (hasta 16 GB en ~/Library/Caches/Splash-qwen4-turbo) y puede contener contenido de conversaciones; borrarla elimina esos datos.
- El servidor escucha solo en localhost; no hay documentacion de seguridad para exposicion en red.
- Aunque la licencia es Apache 2.0, el modelo deriva de pesos modificados; no se documentan terminos adicionales del autor original.
- No hay datos de latencia ni throughput en hardware x86 o GPU NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/yangyang686/Qwen4-35B-A3B-abliterated-GSQ-RCO-IQ3_XXS-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Tabla de n-gramas original: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Proyector mmproj original: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Motor Splash: https://github.com/incoai/splash
- Guia en vietnamita: seccion "Hướng dẫn tiếng Việt" dentro de la model card del repositorio.
