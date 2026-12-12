# net123321ya/halogen-swift-qwen4-35b-a3b-ht4

## Resumen

Halogen-swift-qwen4-35b-a3b-ht4 es una conversión no oficial al formato `.hgn` de 4 bits del modelo Swift-Qwen4-35B-A3B, un fine-tune de UkisAI sobre el Qwen4-35B-A3B de Qwen. La conversión la firma el usuario net123321ya y está pensada exclusivamente para halogen, el motor de inferencia de peonist-ai optimizado para AMD Strix Halo (arquitectura gfx1151) bajo ROCm.

El modelo conserva la arquitectura MoE del checkpoint original, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, y se distribuye como pesos cuantizados a unos 4,08 bits por peso (161 tensores modificados de 1.687). El artefacto principal ocupa 18,4 GB, e incluye además una tabla de búsqueda n-gram, un cabezal de borrador para decodificación especulativa y una torre de visión heredados del repositorio de peonist-ai.

Su relevancia es acotada pero clara: permite ejecutar un MoE de 35B en hardware de consumo AMD con memoria unificada (Ryzen AI Max+ 395 con 128 GB), algo que los formatos estándar de Hugging Face no cubren directamente. No es un modelo nuevo ni un fine-tune adicional, sino un empaquetado de inferencia para una plataforma concreta, con validación estática superada pero sin mediciones publicadas de calidad ni velocidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según modelo base Qwen4-35B-A3B) |
| Parametros totales | 35B (aproximado, según nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (formato `.hgn`, ~4,08 bits por peso) |
| Idiomas soportados | no disponible (calibración en alemán e inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.hgn` (halogen), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con mezcla de expertos (MoE) de Qwen, afinado por UkisAI en la variante Swift-Qwen4-35B-A3B. La conversión parte de los pesos BF16 originales y aplica `halogen quant` (versión 0.23.1 del contenedor halogen-flash-server) sobre una máquina con Ryzen AI Max+ 395 y 128 GB de memoria. La calibración utilizó aproximadamente 547.000 tokens de conversaciones privadas de agentes en alemán e inglés, con las salidas de herramientas truncadas a 3.000 caracteres; ese corpus de calibración no se ha publicado.

La cuantización modificó 161 tensores de los 1.687 del archivo, lo que sugiere una estrategia selectiva que preserva la mayoría de pesos en mayor precisión. El paquete incluye un cabezal de borrador (`qwen4-35b-a3b-drafter-v2.hgn`) para decodificación especulativa y una torre de visión (`qwen4-35b-a3b-vision.hgn`), ambos sin cambios respecto al repositorio de peonist-ai. No se documentan detalles sobre el entrenamiento del fine-tune Swift ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredados del checkpoint Qwen4-35B-A3B.
- Procesamiento de visión gracias a la torre de visión incluida en el paquete.
- Decodificación especulativa mediante el cabezal de borrador incluido, que acelera la generación.
- Soporte de tabla de búsqueda n-gram (`swift-qwen4-ht4-ngram.hgn`) para acelerar la inferencia.
- Capacidades de agente y tool calling presumibles por el modelo base, aunque no verificadas en esta conversión.
- Capacidades multilingües no documentadas; la calibración se hizo en alemán e inglés.
- No se documentan modos de razonamiento extendido ni etiquetas think en la información disponible.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el formato `.hgn` y el motor halogen permiten ejecutar un MoE de 35B en un Ryzen AI Max+ 395 con 128 GB de memoria unificada, sin GPU dedicada.
- Asistente de código en el escritorio: con 3B de parámetros activos por token, la latencia por token es contenida y permite autocompletado y explicación de código en un entorno de desarrollo local.
- Procesamiento de documentos con imágenes: la torre de visión incluida permite extraer información de capturas, diagramas o PDFs escaneados en flujos de trabajo internos.
- Agentes autónomos con tool calling: la decodificación especulativa y la tabla n-gram reducen el coste por paso en bucles de agente con muchas llamadas a herramientas.
- Prototipado de pipelines de agentes en alemán e inglés: la calibración en esos idiomas sugiere un comportamiento razonable en conversaciones con salidas de herramientas, aunque no hay evaluación publicada.
- Inferencia de bajo consumo en entornos sin conexión: al ejecutarse en hardware de consumo con ROCm, encaja en escenarios de privacidad donde los datos no pueden salir de la máquina.
- Servicio de generación de texto autoalojado: el contenedor halogen expone una API local en el puerto 8731, integrable en servicios internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que solo se ejecutó la comprobación estática de `halogen verify` (con resultado PASS) y que no se midieron divergencia KL, calidad de generación ni velocidad con `--measure`.

## Requisitos de hardware

- VRAM o memoria unificada: el archivo principal ocupa 18,4 GB; con la tabla n-gram (20,5 GB), el cabezal de borrador (510 MB) y la torre de visión (893 MB), el conjunto supera los 40 GB en disco.
- GPU recomendada: AMD Ryzen AI Max+ 395 (gfx1151, Strix Halo) con 128 GB de memoria unificada, la única plataforma probada.
- No está pensado para GPU NVIDIA ni para GPUs de consumo convencionales: el formato `.hgn` es específico de halogen.
- Despliegue: contenedor `ghcr.io/peonist-ai/halogen-flash-server:0.23.1` (o superior, mínimo 0.22.1) con Podman o Docker, pasando los dispositivos `/dev/kfd` y `/dev/dri` y el grupo `keep-groups`.
- Latencia y throughput: no disponibles; no se midieron.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| halogen-swift-qwen4-35b-a3b-ht4 | 35B (3B activos) | no disponible | `.hgn` 4 bits | Apache-2.0 | AMD Strix Halo (gfx1151) |
| ukisai/Swift-Qwen4-35B-A3B | 35B (3B activos) | no disponible | BF16 (Hugging Face) | no disponible | GPU convencionales |
| peonist-ai/halogen-qwen4-35b-a3b-ht4 | 35B (3B activos) | no disponible | `.hgn` 4 bits | Apache-2.0 | AMD Strix Halo (gfx1151) |

La diferencia frente al modelo base es el formato y la cuantización; frente a la conversión de peonist-ai, el fine-tune de UkisAI y una calibración distinta. No hay datos de rendimiento que permitan comparar calidad entre las tres variantes.

## Limitaciones y advertencias

- Conversión no oficial: no está revisada por UkisAI, Qwen ni peonist-ai.
- Solo se ejecutó la verificación estática; no hay mediciones de divergencia KL, calidad ni velocidad.
- Probado únicamente de forma breve en una máquina con gfx1151; el comportamiento en otro hardware AMD no está validado.
- El corpus de calibración es privado y no reproducible, lo que impide auditar el sesgo introducido por la cuantización.
- La calibración en alemán e inglés no garantiza un buen comportamiento en castellano.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta conversión.
- El formato `.hgn` ata el modelo al motor halogen; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del fine-tune de UkisAI y del checkpoint Qwen original.

## Enlaces

- [Hugging Face: net123321ya/halogen-swift-qwen4-35b-a3b-ht4](https://huggingface.co/net123321ya/halogen-swift-qwen4-35b-a3b-ht4)
- [Modelo base: ukisai/Swift-Qwen4-35B-A3B](https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B)
- [Modelo original: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio de halogen](https://github.com/peonist-ai/halogen-flash-server)
- [Conversión de referencia: peonist-ai/halogen-qwen4-35b-a3b-ht4](https://huggingface.co/peonist-ai/halogen-qwen4-35b-a3b-ht4)
