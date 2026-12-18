# SectileLabs/qwen38_27b_int

## Resumen

Qwen3.8-27B es un modelo de lenguaje de 27.000 millones de parámetros desarrollado por Qwen (Alibaba) y distribuido bajo licencia Apache 2.0. Este repositorio, publicado por SectileLabs, no contiene los pesos en formato estándar, sino una conversión cuantizada en INT (pesos enteros con cuantización por grupos, basada en AutoRound) empaquetada en el formato propietario `.ginfer` para el motor de inferencia GInfer y su capa superior GChat. Los paquetes están diseñados para inferencia de alta concurrencia y contexto largo sobre GPU NVIDIA, e incluyen un modelo drafter Q4 DFlash2 para decodificación especulativa.

La relevancia de esta publicación es logística más que algorítmica: ofrece una alternativa de despliegue optimizada (18,4 GB por paquete, frente a los 55,3 GB del repositorio completo) para quienes ya operan GInfer. La contrapartida es que el formato es cerrado: no es safetensors ni GGUF, y ningún otro runtime (llama.cpp, vLLM, Ollama, TGI) puede cargarlo. El modelo base Qwen3.8-27B no aparece documentado en la información disponible con detalles de arquitectura, contexto o datos de entrenamiento, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.8-27B; familia Qwen, detalles no documentados en la información proporcionada) |
| Parametros totales | 27.000 millones (según el nombre del modelo) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT groupwise (basada en AutoRound); drafter en Q4 DFlash2 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ginfer` (paquete propietario de GInfer; no es safetensors ni GGUF) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| Tamano del repo | 55,3 GB |
| Tamano por paquete | 18.424.985.856 bytes (TP1), 18.428.540.928 bytes (TP2), 18.439.323.136 bytes (TP4) |
| Libreria | ginfer |
| GPUs soportadas | NVIDIA Ampere, Ada y Blackwell |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-10-20 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen3.8-27B en los datos proporcionados: no se especifica si es un transformer denso, MoE o híbrido, ni el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO. Tampoco se documenta ninguna innovación técnica del modelo base.

Lo que sí documenta la model card es el proceso de conversión aplicado por Sectile Labs: los pesos oficiales en BF16 de Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`) se cuantizan a INT groupwise mediante un procedimiento basado en AutoRound y se convierten al formato `.ginfer`. Cada paquete incorpora además un drafter Q4 DFlash2 procedente de incoai/Qwen3.8-27B-DFlash2 (revisión `dedf8df68adfb1afeaf7b7480c0a0243108177b4`), que habilita decodificación especulativa dentro de GInfer. Se ofrecen tres variantes según el tamaño de tensor-parallel: TP1 (una GPU), TP2 (dos GPU) y TP4 (cuatro GPU); para TP2 y TP4 se exige usar tarjetas idénticas y fijar el tamaño de tensor-parallel al número de GPU.

## Capacidades

- Generación de texto en el motor GInfer y en GChat.
- Decodificación especulativa mediante el drafter Q4 DFlash2 incluido en cada paquete.
- Capacidades multimodales (visión): la model card indica que el catálogo TP4 lista solo herramientas y que debe usarse TP1 para visión, lo que implica soporte de visión en la variante TP1.
- Soporte de herramientas (tool calling): mencionado explícitamente para el catálogo TP4 ("lists tools only").
- Inferencia de alta concurrencia y contexto largo, según la descripción del motor GInfer.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue de alto rendimiento en infraestructura NVIDIA existente: equipos que ya operan GInfer pueden servir Qwen3.8-27B en 18,4 GB por paquete, reduciendo el consumo de VRAM frente a los pesos BF16 y aprovechando la decodificación especulativa del drafter DFlash2.
- Escalado horizontal con tensor-parallel: la variante TP2 permite repartir el modelo entre dos GPU idénticas y la TP4 entre cuatro, útil para servir cargas concurrentes en nodos multi-GPU con Ampere, Ada o Blackwell.
- Atención al cliente automatizada: el motor está orientado a alta concurrencia y contexto largo, lo que encaja con conversaciones multi-turno sostenidas; la longitud exacta de contexto no está documentada.
- Asistentes con uso de herramientas: el paquete TP4 está orientado a flujos de tool calling, adecuado para agentes que invocan APIs externas desde GChat.
- Procesamiento de documentos con visión: la variante TP1 soporta visión, por lo que puede emplearse para tareas de comprensión de imágenes o documentos escaneados en un único GPU.
- Evaluación comparativa de cuantización: investigadores pueden medir el impacto de la cuantización INT groupwise (AutoRound) frente a los pesos BF16 oficiales ejecutando ambos en GInfer sobre el mismo hardware.
- Integración en GChat: al estar construido sobre GInfer, el paquete se carga directamente en GChat sin conversión adicional, lo que simplifica prototipos de chat internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18,4 GB de pesos por paquete (TP1, TP2 o TP4), más overhead de activaciones y KV cache no cuantificado en la documentación. Con cuantización INT de 4 bits efectivos sobre 27.000 millones de parámetros, el peso en memoria ronda los 18 GB.
- GPU recomendadas: NVIDIA Ampere, Ada y Blackwell. La model card cita pruebas de generación de texto en cuatro tarjetas CMP 170HX.
- Cabe en GPU de consumo: no confirmado. Con 18,4 GB de pesos, una RTX 4090 (24 GB) podría alojar la variante TP1, pero la model card no lo valida ni menciona GPUs de consumo; el soporte declarado es Ampere, Ada y Blackwell profesionales.
- Opciones de despliegue: exclusivamente GInfer y GChat. No es compatible con vLLM, llama.cpp, Ollama, TGI ni otros runtimes, porque el formato `.ginfer` es propietario.
- Latencia y throughput: no disponibles. La decodificación especulativa con drafter Q4 DFlash2 debería reducir la latencia de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B (SectileLabs INT, este repo) | 27B | No disponible | `.ginfer` (solo GInfer/GChat) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.8-27B (base BF16) | 27B | No disponible | safetensors | Apache 2.0 | Hugging Face (upstream) |
| incoai/Qwen3.8-27B-DFlash2 (drafter) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (upstream) |

No se dispone de datos de benchmarks ni de especificaciones de contexto para establecer una comparación de rendimiento con alternativas de la misma categoría. La diferencia principal frente al modelo base es el formato y el tamaño: el paquete INT ocupa 18,4 GB frente a los 55,3 GB del repositorio completo, a cambio de quedar atado al runtime GInfer.

## Limitaciones y advertencias

- Formato cerrado: los archivos `.ginfer` solo se cargan en GInfer y GChat. No son safetensors ni GGUF y ningún otro runtime puede leerlos, lo que impide migrar a vLLM, llama.cpp, Ollama o TGI.
- Dependencia de proveedor: el uso en producción queda ligado a Sectile Labs y a su motor de inferencia.
- Sin benchmarks publicados: no hay evidencia en la información disponible sobre la degradación de calidad introducida por la cuantización INT groupwise frente a los pesos BF16.
- Contexto e idiomas no documentados: no se puede planificar una integración que dependa de una ventana de contexto concreta o de cobertura multilingüe.
- Visión limitada a TP1: la model card indica explícitamente que debe usarse TP1 para visión; TP4 solo lista herramientas.
- Requisito de hardware homogéneo en TP2/TP4: las GPU deben ser idénticas y el tamaño de tensor-parallel debe coincidir con el número de tarjetas.
- Verificación de integridad manual: el autor recomienda ejecutar `sha256sum` sobre el archivo descargado y compararlo con la tabla de hashes; no hay verificación automática.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin señales de mantenimiento comunitario.
- Sesgos y alucinaciones: no disponibles en la información proporcionada; deben evaluarse contra el modelo base Qwen3.8-27B.
- Licencia: Apache 2.0 permite uso comercial, pero la conversión no altera la licencia upstream; el texto completo está en el archivo `LICENSE` del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SectileLabs/qwen38_27b_int
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B (revisión `1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0`)
- Drafter: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2 (revisión `dedf8df68adfb1afeaf7b7480c0a0243108177b4`)
- Papers, blogs, repositorios de código y demos: no disponibles en la información proporcionada.
