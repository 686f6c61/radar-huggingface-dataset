# Shunya-server/shunya-models

## Resumen

Shunya-server/shunya-models es un repositorio de archivos GGUF que constituye la base de modelos de **ambarQ**, un asistente de IA para Android que se ejecuta íntegramente en el dispositivo. El repositorio no contiene un modelo propio entrenado desde cero, sino un catálogo curado de modelos abiertos de terceros (Qwen3.5, Qwen3, Qwen2.5, Qwen2.5-Coder, Gemma 4, Gemma 3 y Phi-4-mini) convertidos a GGUF para su uso con llama.cpp en telefonos moviles. El autor es Shunya-server y la licencia se declara como "per-file-see-license-md" (por archivo, segun LICENSE.md).

El problema que resuelve es la inferencia local, privada y sin conexion en dispositivos de gama media y baja: el catalogo cubre modelos desde aproximadamente 0,3 GB hasta 5 GB, clasificados por clase de telefono (de S, mas capaz, a D, mas basico). La relevancia actual radica en el auge de la IA en el borde (edge AI) y la demanda de asistentes que no envian datos a la nube, con soporte de documentos (PDF, Word, diapositivas, fotos de texto), recordatorios, memoria persistente cifrada y busqueda web opcional.

El repositorio incluye tambien componentes auxiliares: un planificador de turnos fine-tuneado por ambarQ (Nomad Core, basado en Qwen3 0.6B / Qwen2.5 0.5B), un modelo de embeddings para busqueda en memoria (EmbeddingGemma 300M) y un reranker (bge-reranker-base). El tamano total del repositorio es de 34,7 GB y acumula 4006 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelos base de terceros: Qwen, Gemma, Phi); no disponible la arquitectura especifica de cada archivo en la informacion proporcionada |
| Parametros totales | Variable por archivo: desde 0,5B (Qwen2.5-0.5B, Qwen2.5-Coder-0.5B) hasta 4B (Qwen3.5-4B, Qwen3-4B, Gemma 4 E4B, Phi-4-mini). No disponible el recuento verificado |
| Parametros activos | No disponible (los modelos base no son MoE segun la informacion proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 (segun los nombres de archivo listados) |
| Idiomas soportados | Ingles (segun el campo `language: en` de la model card) |
| Licencia | "per-file-see-license-md" (por archivo, ver LICENSE.md); los modelos base listados son Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena modelos desde cero: agrupa conversiones GGUF de modelos abiertos existentes. Segun la tabla de archivos de la model card, los modelos base son Qwen3.5-4B, Qwen3.5-2B, Qwen3.5-0.8B, Qwen3-4B, Qwen3-1.7B, Qwen3-0.6B, Qwen2.5-1.5B-Instruct, Qwen2.5-0.5B-Instruct, Qwen2.5-Coder-1.5B-Instruct, Qwen2.5-Coder-0.5B-Instruct, Gemma 4 E4B-it, Gemma 4 E2B-it, Gemma 3 270M y Phi-4-mini. Las conversiones GGUF proceden de Unsloth o de los repositorios oficiales de Qwen, y el autor declara verificar cada archivo mediante SHA-256 o el nombre del conversor registrado en el propio archivo.

La unica innovacion propia declarada es **Nomad Core**, un componente fine-tuneado por ambarQ sobre Qwen3 0.6B (clases S y A) y Qwen2.5 0.5B (clases B), que planifica cada turno, mantiene notas de chat y construye memoria en el dispositivo. No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. Tampoco se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en ingles con modelos instruct de 0,5B a 4B parametros.
- Razonamiento general (Nomad Max, Lok Max, Anant) y razonamiento de codigo (Nirvan, Nirvan Mini basados en Qwen2.5-Coder).
- Consulta de documentos: PDF, Word, diapositivas y fotos de texto (OCR), segun la model card.
- Recordatorios por lenguaje natural.
- Memoria persistente cifrada en el dispositivo, con busqueda semantica (EmbeddingGemma 300M) y reranking (bge-reranker-base), editable y desactivable por el usuario.
- Busqueda web opcional bajo demanda.
- "Shunya chat": modo de chat privado sin historial, sin memoria, con capturas de pantalla bloqueadas y borrado al cerrar.
- Ejecucion offline en modo avion tras la descarga inicial del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo de razonamiento tipo "thinking": no disponible en la informacion proporcionada.

## Casos de uso

- **Asistente personal offline en Android**: el usuario descarga un modelo GGUF una vez por Wi-Fi y a partir de ahi todas las conversaciones se ejecutan en el telefono, incluso en modo avion. Adecuado para modelos de 0,5B a 2B en telefonos de clase B y C.
- **Consulta de documentos confidenciales**: la app procesa PDF, Word, diapositivas y fotos de texto sin enviar el contenido a la nube, lo que encaja en entornos con requisitos de privacidad (sanidad, legal, finanzas personales).
- **Memoria personal con busqueda semantica**: EmbeddingGemma 300M recupera recuerdos relevantes y bge-reranker-base los ordena, permitiendo un asistente que recuerda preferencias del usuario entre sesiones sin almacenar datos fuera del dispositivo.
- **Chat efimero para temas sensibles**: el modo Shunya chat, sin historial ni memoria y con capturas bloqueadas, sirve para consultas puntuales que el usuario no quiere que persistan.
- **Asistencia de programacion ligera**: Nirvan y Nirvan Mini (Qwen2.5-Coder 1.5B y 0.5B) permiten autocompletado y explicacion de fragmentos de codigo en el telefono, util para consultas rapidas sin conexion.
- **Recordatorios y automatizacion basica**: el planificador Nomad Core interpreta peticiones en lenguaje natural y las convierte en recordatorios, reduciendo la dependencia de servicios en la nube.
- **Despliegue en dispositivos de gama baja**: Ikka (Gemma 3 270M) y Nirvan Mini (Qwen2.5-Coder 0.5B) cubren las clases C y D, con archivos desde aproximadamente 0,3 GB, para telefonos con poca RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM/RAM estimada**: segun el tamano de archivo listado, desde 491 MB (Qwen2.5-0.5B Q4_K_M) hasta 4,98 GB (Gemma 4 E4B-it Q4_K_M). La app recomienda modelos de 0,3 GB a 5 GB segun la capacidad del telefono.
- **GPU recomendadas**: el objetivo principal son SoC moviles Android con aceleracion por CPU/GPU/NPU via llama.cpp; no se especifican modelos de GPU de escritorio en la informacion proporcionada.
- **Consumer GPU**: los archivos de menor tamano (0,5B a 2B en Q4_K_M) caben en GPUs de consumo con 4-8 GB de VRAM; los de 4B en Q4_K_M (2,5-2,7 GB) y Gemma 4 E4B (4,98 GB) requieren al menos 6-8 GB de VRAM.
- **Opciones de despliegue**: llama.cpp (libreria declarada), GGUF; compatible con endpoints (`endpoints_compatible` en los tags). No se confirma soporte de vLLM, Ollama o TGI en la informacion proporcionada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| shunya-models (catalogo ambarQ) | 0,5B a 4B (por archivo) | No disponible | Por archivo (ver LICENSE.md); bases Apache-2.0 | Hugging Face, GGUF |
| Qwen3.5-4B (Unsloth GGUF) | 4B | No disponible | Apache-2.0 | Hugging Face |
| Gemma 4 E4B-it (Unsloth GGUF) | 4B | No disponible | Apache-2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | No disponible | Apache-2.0 | Hugging Face |

La diferencia principal frente a los modelos base es que shunya-models empaqueta conversiones verificadas por SHA-256 junto con componentes de memoria y planificacion (Nomad Core, EmbeddingGemma, bge-reranker-base) orientados a un asistente movil completo, no solo a un modelo aislado.

## Limitaciones y advertencias

- **Idioma**: la model card declara unicamente ingles (`language: en`); el rendimiento en castellano no esta garantizado.
- **Licencia**: la licencia es "per-file-see-license-md", lo que obliga a revisar LICENSE.md archivo por archivo antes de uso comercial; aunque las bases listadas son Apache-2.0, la licencia del repositorio no es uniforme.
- **Estado del producto**: ambarQ para Android esta en pruebas segun la model card; no hay garantia de estabilidad en produccion.
- **Riesgo de alucinacion**: los modelos de 0,5B a 2B tienen capacidad limitada de razonamiento y mayor propension a errores factuales; los de 4B mejoran pero no eliminan el riesgo.
- **Contexto**: no se especifica la longitud de contexto, lo que impide garantizar el manejo de documentos largos.
- **Benchmarks**: no hay resultados publicados que permitan comparar el rendimiento real del catalogo.
- **Cuantizacion**: las versiones Q4_K_M y Q5_K_M introducen perdida de precision frente a los pesos originales.
- **Recuento de parametros**: el propio autor advierte que el recuento de parametros no esta verificado; no debe inferirse VRAM a partir de el.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shunya-server/shunya-models
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Qwen3-4B GGUF: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Qwen3-1.7B GGUF: https://huggingface.co/Qwen/Qwen3-1.7B-GGUF
- Qwen3-0.6B GGUF: https://huggingface.co/Qwen/Qwen3-0.6B-GGUF
- Qwen2.5-1.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct-GGUF
- Qwen2.5-0.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct-GGUF
- Qwen2.5-Coder-1.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct-GGUF
- Qwen2.5-Coder-0.5B-Instruct GGUF: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct-GGUF
- Gemma 4 E4B-it: https://huggingface.co/google/gemma-4-E4B-it
- Gemma 4 E4B-it GGUF (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Qwen3.5-4B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Qwen3.5-2B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
- Qwen3.5-0.8B GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.5-0.8B-GGUF
