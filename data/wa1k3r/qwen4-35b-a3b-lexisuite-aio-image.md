# Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image

## Resumen

Qwen4-35B-A3B-LexiSuite-AIO-Image es una imagen USB arrancable publicada por el autor Wa1k3r que contiene Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, cuantizado en GGUF con el motor propio LexiEngine. El objetivo es arrancar un PC desde un lápiz USB y tener el modelo funcionando sobre la GPU local sin descargar pesos ni configurar un servidor de inferencia: la imagen incluye el sistema, el panel de control (LexiPanel), el motor en Rust con backend Vulkan y, en la variante de desarrollador, herramientas offline de Rust en la partición de datos.

El repositorio no distribuye el GGUF por separado, sino una imagen `.img.xz` de 36,4 GB (44,6 GB escrita, requiere USB de 64 GB o más) con el fichero `/models/Qwen4-35B-A3B-LexiSuite-IQ4_XS-Q6-Q8.gguf` de 34,9 GB. La cuantización es propia, generada con `lexi-engine-quantize` desde el checkpoint BF16, con matrices de expertos en IQ4_XS, 36 de las 40 matrices down de expertos en Q6_K y el tronco denso, embeddings y bloque draft en Q8_0.

Es relevante porque demuestra una vía de despliegue local "todo en uno" orientada a GPU de consumo Radeon (RDNA3, RX 7900 XTX de 24 GB), con contexto de 262.144 tokens, soporte de tool calling estructurado y un modo draft-head para decodificación especulativa, todo empaquetado con Secure Boot firmado mediante certificado de desarrollo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con bloque draft-head para decodificación especulativa y tabla n-gram |
| Parámetros totales | 35B (Qwen4-35B-A3B) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 262.144 tokens (probado con contexto completo y caché `q4_0h` para claves y valores) |
| Tipos de cuantización | IQ4_XS (gate y up de expertos, tabla n-gram IQ4_NL), Q6_K (36 de 40 matrices down de expertos), Q8_0 (tronco denso, embedding de tokens, bloque draft) |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (34,9 GB), empaquetado dentro de imagen USB `.img.xz` |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen4-35B-A3B, una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamaño. La ficha no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card del modelo base y no aparecen en la información disponible.

La innovación destacable de este paquete es la cuantización mixta de LexiSuite: los expertos usan IQ4_XS en gate y up, pero 36 de las 40 matrices down se elevan a Q6_K para preservar precisión donde más impacta, mientras el tronco denso, el embedding y el bloque draft se mantienen en Q8_0. El resultado, medido como divergencia KL media frente al checkpoint BF16 sobre 12 ventanas de texto retenidas y 3.052 posiciones, es de 0,0246 (intervalo del 95 %: 0,0219 a 0,0271), frente a 0,0284 del fichero UD-IQ4_XS de Unsloth (32,04 GB); la coincidencia del token top es del 94,20 % frente al 94,46 %. El motor LexiEngine está escrito en Rust y usa Vulkan sobre RDNA3, con fallback a memoria de host desactivable.

## Capacidades

- Generación de texto y razonamiento en inglés, con ventana de contexto de hasta 262.144 tokens.
- Recuperación de información en contexto muy largo: 10 de 10 hechos recordados en prompts de 57.204, 130.591, 234.993 y 467.827 tokens.
- Tool calling y function calling estructurado: 6 de 6 llamadas devueltas como llamadas estructuradas en las pruebas del autor.
- Uso como agente con múltiples herramientas y varios turnos (tareas de codificación agéntica con 4 herramientas y hasta 12 turnos).
- Decodificación especulativa mediante bloque draft-head y tabla n-gram IQ4_NL incluidos en el GGUF.
- Capacidad multimodal declarada por el pipeline `image-text-to-text`; no se detallan en la información disponible las capacidades de visión concretas.
- Despliegue local sin nube, con panel web de control (LexiPanel) y rutas de chat, respuestas y mensajes.

## Casos de uso

- Asistente de desarrollo en estación de trabajo local: arrancando desde el USB, el modelo responde en las rutas de chat y mensajes con tool calling estructurado, útil para prototipar agentes de código sin depender de API externas ni de conexión a internet.
- Análisis de documentos extensos: con 262.144 tokens de contexto y recuperación verificada de hechos en prompts de más de 230.000 tokens, sirve para resumir o consultar repositorios, expedientes o manuales técnicos completos en una sola pasada.
- Automatización de tareas agénticas de codificación: las pruebas del autor cubren tareas con 4 herramientas y hasta 12 turnos con verificación del estado final, un patrón aplicable a refactorizaciones guiadas o ejecución de scripts con comprobaciones.
- Entorno de evaluación reproducible para investigadores: la imagen fija versión del motor (`780bccb`), fichero de modelo con SHA-256 y certificado de Secure Boot, lo que permite comparar resultados entre máquinas con hardware RDNA3.
- Puesto de trabajo aislado o air-gapped: al no requerir descarga de pesos ni servicios en la nube, encaja en entornos con restricciones de red donde se necesite un LLM local con arranque controlado.
- Formación y demostraciones sobre GPU de consumo: con 25,0 GB de VRAM ocupados en una RX 7900 XTX de 24 GB (con fallback a host desactivado), es un caso práctico para enseñar cuantización, MoE y motores Vulkan en hardware asequible.
- Integración en pipelines de CI/CD de imagen de sistema: el repositorio incluye `VM-QUALIFICATION-qwen4.json` con las nueve comprobaciones de arranque en máquina virtual, reutilizable como plantilla de verificación de imágenes firmadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos medidos por el autor son los siguientes.

| Medición | Resultado |
|---|---|
| Divergencia KL media frente a BF16 (LexiSuite, 34,93 GB) | 0,0246 (IC 95 %: 0,0219-0,0271) |
| Divergencia KL media frente a BF16 (Unsloth UD-IQ4_XS, 32,04 GB) | 0,0284 (IC 95 %: 0,0250-0,0317) |
| Coincidencia de token top con BF16 (LexiSuite) | 94,20 % |
| Coincidencia de token top con BF16 (Unsloth UD-IQ4_XS) | 94,46 % |
| Recuerdo de 10 hechos en prompt de 57.204 tokens | 10 de 10 |
| Recuerdo de 10 hechos en prompt de 130.591 tokens | 10 de 10 |
| Recuerdo de 10 hechos en prompt de 234.993 tokens | 10 de 10 |
| Recuerdo de 10 hechos en prompt de 467.827 tokens | 10 de 10 |
| Peticiones respondidas en chat, respuestas y mensajes | 62 de 62 |
| Llamadas a herramientas devueltas como estructuradas | 6 de 6 |
| Prompts respondidos de hasta | 51.244 tokens |

Las mediciones de precisión y de llamadas a herramientas se hicieron con el fichero UD-IQ4_XS de Unsloth en LexiEngine `d85535a` sobre una RX 7900 XTX limitada a 291 W, una petición a la vez. El motor `780bccb` de la imagen da las mismas respuestas (62 de 62 comparadas) con velocidades dentro del 1 %.

## Requisitos de hardware

- VRAM estimada: 25,0 GB de memoria de tarjeta tras la carga con contexto completo de 262.144 tokens y caché `q4_0h`, con el fallback a memoria de host desactivado. El fichero GGUF ocupa 34,9 GB en disco.
- GPU probada: AMD Radeon RX 7900 XTX (24 GB, RDNA3) con backend Vulkan. El autor indica que la imagen está orientada a RDNA3 y a esa tarjeta en concreto.
- GPU de NVIDIA (A100, H100, RTX 4090): no disponible; la información proporcionada no documenta soporte ni pruebas en esas tarjetas.
- Cabe en GPU de consumo: sí, en RX 7900 XTX de 24 GB, aunque el uso de 25,0 GB implica que el contexto completo exige ajustar caché o permitir el fallback a memoria de host según la configuración.
- Opciones de despliegue: imagen USB arrancable con LexiEngine (Rust + Vulkan) y panel web LexiPanel; el GGUF es compatible con el ecosistema GGUF, pero no se documentan pruebas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible; solo se indica que las velocidades entre `780bccb` y `d85535a` difieren menos de un 1 %.
- Almacenamiento: USB de 64 GB o más (imagen escrita de 44,6 GB).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LexiSuite-AIO-Image | 35B totales, 3B activos (MoE) | 262.144 tokens | GGUF IQ4_XS/Q6_K/Q8_0 dentro de imagen USB (34,9 GB) | Apache 2.0 | Hugging Face, 333 descargas, 1 like |
| unsloth/Qwen4-35B-A3B-GGUF (UD-IQ4_XS) | 35B totales, 3B activos (MoE) | No disponible en la información | GGUF UD-IQ4_XS (32,04 GB) | Apache 2.0 (según modelo base) | Hugging Face |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos (MoE) | No disponible en la información | BF16 | Apache 2.0 | Hugging Face |

La diferencia medible entre el fichero de LexiSuite y el UD-IQ4_XS de Unsloth es una KL menor en 0,0038 (2,5 veces su error estándar sobre 12 ventanas) a cambio de un 9 % más de tamaño; la coincidencia de token top no es distinguible en ese conjunto.

## Limitaciones y advertencias

- Idioma: solo inglés según la etiqueta `language: en`; el rendimiento en castellano no está documentado.
- Compilaciones de desarrollo: el autor indica explícitamente que son builds de desarrollo, no versiones cualificadas para producción.
- Hardware restringido: probado únicamente en RX 7900 XTX con Vulkan y RDNA3; el comportamiento en otras GPU o en CPU no está documentado.
- Riesgo de alucinación: no hay evaluación de veracidad ni de tasas de alucinación en la información disponible; las pruebas de contexto largo miden recuerdo, no corrección factual.
- Capacidades multimodales: el pipeline es `image-text-to-text`, pero no se detallan tareas de visión ni su calidad.
- Secure Boot: la imagen está firmada con un certificado de desarrollo (`LexiSuite-Development-SecureBoot.der`/`.pem`), por lo que requiere gestionar esa clave o desactivar la verificación en el equipo.
- Contexto efectivo: la ventana de 262.144 tokens exige 25,0 GB de VRAM con caché `q4_0h`; con menos memoria habrá que reducir contexto o habilitar el fallback a host, con la consiguiente caída de velocidad.
- Licencia: Apache 2.0 permite uso comercial, pero el paquete incluye componentes propios (LexiEngine, LexiPanel) cuyos términos no se detallan en la información disponible; conviene revisar la sección de licencias del repositorio.
- Integridad: el GGUF no se publica por separado; solo puede obtenerse leyéndolo de la imagen, verificando el SHA-256 indicado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Wa1k3r/Qwen4-35B-A3B-LexiSuite-AIO-Image
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Guía de inicio de LexiSuite: https://lexipanel.com/docs/Getting-Started.html
