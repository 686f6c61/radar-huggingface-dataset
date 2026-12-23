# OpenDeaf/OpenDeaf1-0.8B

## Resumen

OpenDeaf1-0.8B es el planificador semántico offline de la familia OpenDeaf1, orientada a modelos 3D de lengua de signos, desarrollada por OpenDeaf. Se trata de un modelo de 0,8B parámetros obtenido por destilación de profesores mayores (OpenDeaf1-4B en la versión v1 y OpenDeaf1-35B-A3B-Pro en la v2) sobre un backbone Qwen/Qwen3.5-0.8B sin visión, con un vocabulario compartido de 248.077 tokens. Su función principal es clasificar el estado gramatical de enunciados en cantonés y en 60 idiomas, además de extraer eventos dirigidos para alimentar la generación de movimiento de signos.

La relevancia del modelo reside en su empaquetado para Apple Silicon: junto con OpenDeaf1-Motion-32M-Fast (CoreML FP16) y OpenDeaf1-VAE-10M (CoreML FP32), el paquete completo de 588,11 MB se ejecuta 100 % offline en modo avión con una latencia extremo a extremo de aproximadamente 85 ms, con el planificador en unos 77 ms. Está cuantizado en 4 bits y usa la librería MLX, por lo que está pensado para inferencia local en dispositivos Apple.

El autor declara explícitamente que no existe validación por parte de personas sordas nativas ni intérpretes certificados de HKSL, y que el modelo es una vista previa de investigación y asistencia, nunca un sustituto de intérpretes humanos cualificados en contextos médicos, legales o de emergencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-0.8B sin visión, destilado) |
| Parametros totales | 0,8B (recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | Cantonés (yue), chino (zh), inglés (en), multilingüe (sonda de 60 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors, MLX, CoreML (paquete .opendeaf) |

## Arquitectura y entrenamiento

El modelo parte de un backbone Qwen3.5-0.8B al que se ha eliminado la componente de visión y se ha alineado con el vocabulario de 248.077 tokens de la familia OpenDeaf1. El entrenamiento combina destilación desde profesores de mayor tamaño con SimPO contrafactual (744 pares) y una supervisión basada en los 32 logits principales. El planificador expone estados ocultos de la capa 24 y un estado de discurso de 128 dimensiones que se pasan al módulo de generación de movimiento.

La versión v2 (la publicada) destila directamente desde el profesor de 35B-A3B-Pro, mientras que la v1 lo hacía desde el de 4B y la v3 (ablación) probó destilación en dos saltos (35B → 4B v2 → 0.8B). La destilación directa desde el profesor de 35B mejoró la v2 en +20 puntos en la métrica de cantonés "Both", +9 puntos en la sonda de 60 idiomas y +1,10 F1 en extracción de eventos dirigidos respecto a la v1. El modelo produce etiquetas think para el razonamiento interno y clasifica estados gramaticales en seis categorías: AFFIRMED, NEGATED, NOT_YET, PROHIBITED, UNSPECIFIED y NOT_REQUIRED.

## Capacidades

- Clasificación de estado gramatical en seis categorías (AFFIRMED, NEGATED, NOT_YET, PROHIBITED, UNSPECIFIED, NOT_REQUIRED) para cantonés y una sonda de 60 idiomas.
- Extracción de eventos dirigidos en formato estructurado (F1 estricto de 0,7383 en el benchmark de 833 frases).
- Generación de texto conversacional con etiquetas think para razonamiento interno.
- Planificación semántica para la generación de movimiento 3D de lengua de signos (latentes de movimiento de 112 dimensiones, 55 huesos rot6d y 52 blendshapes ARKit).
- Capacidad multilingüe: cantonés, chino, inglés y sonda de 60 idiomas.
- Ejecución 100 % offline en Apple Silicon mediante MLX y CoreML.
- Integración con el léxico cívico HKSL de 4.234 signos (63,2 MB) dentro del paquete .opendeaf.
- No dispone de visión, audio ni tool calling declarados en la información disponible.

## Casos de uso

- Reconocimiento de polaridad y estado gramatical en cantonés: el modelo clasifica enunciados en las seis categorías de estado con una precisión del 90 % en el conjunto original y del 87,22 % en ambas formulaciones, lo que lo hace adecuado para preprocesar texto de entrada en aplicaciones de asistencia a personas sordas en Hong Kong.
- Generación asistida de lengua de signos en dispositivos Apple: integrado con OpenDeaf1-Motion-32M-Fast y OpenDeaf1-VAE-10M, el planificador convierte texto en latentes de movimiento que se decodifican a 55 huesos y 52 blendshapes ARKit en unos 23,4 ms adicionales, permitiendo animación 3D de signos a 30 FPS en un portátil o iPad con Apple Silicon sin conexión.
- Extracción de eventos dirigidos para subtitulado estructurado: con un F1 estricto de 0,7383 en 833 frases, el modelo puede transformar enunciados en eventos con sujeto, acción y objeto para alimentar sistemas de transcripción semántica en contextos cívicos.
- Aplicaciones de accesibilidad offline en modo avión: el paquete completo de 588,11 MB se ejecuta sin red, lo que permite desplegar asistencia de comunicación en escuelas, oficinas públicas o entornos sin cobertura.
- Investigación en destilación de modelos pequeños: la ablación publicada (v1, v2 y v3 con destilación directa frente a dos saltos) sirve como referencia reproducible para estudiar cómo transferir capacidades de clasificación fina desde profesores de 35B a modelos de 0,8B.
- Clasificación multilingüe de estado gramatical: la sonda de 60 idiomas con 85 % de precisión permite usar el modelo como filtro previo en pipelines de procesamiento de lenguaje natural que necesitan detectar negación, prohibición o estado no especificado en textos multilingües.
- Prototipado de interfaces de comunicación aumentativa: el modelo puede actuar como planificador semántico en aplicaciones de comunicación aumentativa y alternativa (AAC) que traducen texto a secuencias de signos HKSL mediante el léxico cívico incluido.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Modelo | Cantonés Orig /360 | Cantonés Hablado /360 | Cantonés Ambos /360 | 60 idiomas /360 (NOT_YET) | Natural /178 | F1 hablado (107) | F1 eventos dirigidos (833) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B (base) | 137 | 133 | 118 | 127 (11) | 123 | 0,0000 | 0,0000 |
| OpenDeaf1-0.8B v1 (profesor 4B) | 316 | 306 | 294 | 297 (50) | 136 | 0,6575 | 0,7273 |
| OpenDeaf1-0.8B v2 (profesor 35B, publicada) | 324 | 322 | 314 | 306 (54) | 139 | 0,5833 | 0,7383 |
| OpenDeaf1-0.8B v3 (dos saltos, ablación) | 317 | 306 | 291 | 304 (49) | 140 | 0,6176 | 0,6768 |
| Qwen3.5-4B (base, 5 veces mayor) | 323 | 327 | 291 | 275 (15) | 161 | 0,0000 | — |

Métricas adicionales declaradas: precisión del 90 % en estado de cantonés original, 89,44 % en hablado, 87,22 % en ambas formulaciones y 85 % en la sonda de 60 idiomas. En el benchmark de eventos dirigidos, F1 estricto de 0,7383 con solo 3 inversiones de pares incorrectas.

## Requisitos de hardware

- El planificador cuantizado en 4 bits ocupa 423,5 MB en MLX; el paquete completo .opendeaf (planificador + Motion-32M-Fast + VAE-10M + léxico HKSL) ocupa 588,11 MB.
- Diseñado para Apple Silicon con Metal y CoreML; no se declaran requisitos para GPU NVIDIA.
- Carga en 0,81 s y latencia estable del planificador de aproximadamente 77 ms; el módulo CFM añade 17,25 ms y la decodificación VAE 6,17 ms, con 21,5-26,5 ms extremo a extremo en Swift CoreML para 3,0 segundos de signos 3D a 30 FPS.
- Despliegue mediante MLX y CoreML en macOS/iOS; el autor no menciona vLLM, llama.cpp, Ollama ni TGI.
- El modelo base Qwen3.5-0.8B no se ha probado en GPU de consumo NVIDIA según la información disponible; no hay datos de throughput en esos entornos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cantonés Ambos /360 | 60 idiomas /360 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenDeaf1-0.8B v2 | 0,8B | No disponible | 314 | 306 | Apache 2.0 | Hugging Face (MLX/CoreML) |
| Qwen3.5-0.8B (base) | 0,8B | No disponible | 118 | 127 | No disponible en la información | Hugging Face |
| Qwen3.5-4B (base) | 4B | No disponible | 291 | 275 | No disponible en la información | Hugging Face |
| OpenDeaf1-0.8B v1 | 0,8B | No disponible | 294 | 297 | Apache 2.0 | Hugging Face (versión previa) |

El modelo supera a su base Qwen3.5-0.8B en más de 190 puntos en la métrica de cantonés "Ambos" y en más de 175 puntos en la sonda de 60 idiomas, y también supera a Qwen3.5-4B (cinco veces mayor) en ambas métricas, aunque el 4B base obtiene mejor puntuación en la métrica "Natural" (161 frente a 139).

## Limitaciones y advertencias

- El autor declara `"human_or_deaf_validation": false`: no hay validación formal por parte de signantes sordos nativos de Hong Kong ni de intérpretes certificados de HKSL.
- Es una vista previa de investigación y asistencia; no debe usarse como sustituto de intérpretes humanos cualificados en contextos médicos, legales o de emergencia.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El modelo está orientado a clasificación de estado gramatical y extracción de eventos; no se declaran capacidades de visión, audio ni tool calling.
- La longitud de contexto no está documentada, lo que limita su uso en conversaciones o documentos largos sin validación previa.
- El despliegue está optimizado para Apple Silicon (MLX/CoreML); no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- El alcance de idiomas es limitado en la práctica: cantonés, chino, inglés y una sonda de 60 idiomas con precisión del 85 %, sin garantías en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el aviso del autor restringe el uso en contextos críticos sin supervisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-0.8B
- OpenDeaf1-Motion-32M-Fast: https://huggingface.co/OpenDeaf/OpenDeaf1-Motion-32M-Fast
- OpenDeaf1-VAE-10M: https://huggingface.co/OpenDeaf/OpenDeaf1-VAE-10M
- Evaluación abierta: https://opendeaf.ai/eval/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
