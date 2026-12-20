# wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix

## Resumen

Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix es un artefacto de cuantizacion y empaquetado del modelo multimodal Qwen4-35B-A3B de Qwen, en la version NVFP4 que publico NVIDIA con NVIDIA Model Optimizer el 14 de diciembre de 2026, preparado por el usuario wallawalla47 para el motor de inferencia Infernix, un motor C++/CUDA orientado a GPUs Blackwell. El modelo base es un transformer MoE (Mixture of Experts) de 35.000 millones de parametros totales con unos 3.000 millones activos por token, con capacidad image-text-to-text, y el artefacto anade un drafter MTP de Qwen, un drafter DFlash2 de RadixArk, la torre de vision y cabezas auxiliares en un unico fichero de 24,0 GB.

La relevancia principal es de despliegue: el artefacto esta disenado para ejecutarse integramente en una unica RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM, empleando decodificacion especulativa y kernels NVFP4 nativos de Blackwell. La variante "Dense8" mantiene los expertos NVFP4 de NVIDIA bit a bit y comprime a 8 bits las proyecciones densas que el checkpoint original guarda en BF16, lo que reduce el tamano y aumenta el rendimiento (340 tok/s en decodificacion simple frente a 235 tok/s de la variante bit-exacta) a cambio de una pequena degradacion de calidad medida en KL (+1,9 % en prompts y +2,5 % en decode).

Se trata de trabajo de aficionado, generado en gran parte con asistencia de IA segun el propio autor, y no de un lanzamiento oficial. La tabla de n-gramas PLE del modelo no esta incluida en el repositorio y debe descargarse por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP y drafter DFlash2 para decodificacion especulativa |
| Parametros totales | 35B (denominacion del modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, bit-exactos respecto a NVIDIA), 8 bits en proyecciones densas (Dense8), cabezas en 2 bits, tabla PLE n-gram en FP8 (volumen separado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.infernix` (formato propietario del motor Infernix); no safetensors ni GGUF |
| Tamano del artefacto | 24.018.005.248 bytes (24,0 GB) |
| Volumen PLE n-gram | `Qwen4-35B-A3B-NVFP4-Infernix.ngram`, 20.480.462.848 bytes (FP8, externo al repo) |
| Modelo base | nvidia/Qwen4-35B-NVFP4 (cuantizado) |
| Libreria / motor | infernix |
| Hardware objetivo | NVIDIA Blackwell, RTX 5090 (32 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de arquitectura MoE con atencion estandar y embeddings por capa (PLE, per-layer embeddings) que consultan una tabla de n-gramas de 160.003.584 filas. Los parametros totales son 35.000 millones y los activos por token del orden de 3.000 millones, lo que permite latencias de modelo pequeno con capacidad de modelo grande. El checkpoint de NVIDIA aplica cuantizacion NVFP4 (4 bits de punto flotante con escalas de bloque) a los expertos enrutados mediante NVIDIA Model Optimizer, mientras que las proyecciones densas permanecen en BF16 en el original.

Esta conversion "Dense8" conserva los expertos NVFP4 de NVIDIA sin modificacion y recomprime las proyecciones densas a 8 bits; el autor indica que los tensores son identicos a los del artefacto Dense8 de RadixArk salvo los expertos enrutados, que cada uno calibro por su cuenta. El artefacto incluye en un unico fichero el modelo de texto, el drafter MTP de Qwen, el drafter DFlash2 de RadixArk, la torre de vision, una cabeza de propuesta para `--lm-head-draft` y copias de las cabezas en 2 bits. La decodificacion especulativa se apoya en esos drafters y en el motor Infernix; la tabla PLE n-gram se carga como volumen externo (`--ngram-volume`), opcionalmente residente en RAM (`--ngram-residency`), y el autor verifica que la tabla FP8 de NVIDIA es byte a byte identica a la de RadixArk y a la tabla BF16 de Qwen cuantizada por tensor con escala 0,005126953125.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineamiento (RLHF/DPO) del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes y texto combinados mediante torre de vision integrada en el artefacto.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, no detalladas en la model card.
- Decodificacion especulativa con dos drafters (MTP de Qwen y DFlash2 de RadixArk) para acelerar la generacion.
- Soporte de modo "thinking" o razonamiento extendido: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible (el campo de idiomas del repo esta vacio).
- Ejecucion en una sola GPU Blackwell de consumo con todos los expertos en VRAM.

## Casos de uso

- Asistente multimodal local en estacion de trabajo: el modelo procesa imagenes y texto en una unica RTX 5090 de 32 GB, lo que permite desplegar un asistente conversacional con vision sin depender de la nube ni de GPUs de datacenter.
- Analisis de documentos e imagenes en entornos con requisitos de privacidad: al ejecutarse en local con pesos Apache 2.0, es adecuado para extraer informacion de capturas, diagramas o documentos escaneados en entornos donde no se pueden enviar datos a terceros.
- Prototipado rapido de aplicaciones MoE con decodificacion especulativa: los dos drafters incluidos (MTP y DFlash2) permiten medir el impacto de la decodificacion especulativa en latencia y throughput sobre un modelo de 35B con 3B activos.
- Investigacion sobre cuantizacion NVFP4 en Blackwell: el artefacto permite comparar la calidad de los expertos NVFP4 de NVIDIA frente a los de RadixArk (el autor reporta KL +1,9 % en prompts y +2,5 % en decode) y frente a la variante bit-exacta.
- Evaluacion de motores de inferencia C++/CUDA: sirve como banco de pruebas para el motor Infernix, con metricas de 340 tok/s en decodificacion simple frente a 235 tok/s de la variante bit-exacta.
- Generacion de codigo asistida en local: si se confirman las capacidades de codigo del modelo base, el artefacto permite ejecutar un modelo de 35B en una GPU de consumo para autocompletado y generacion de codigo sin coste por token.
- Demostraciones de inferencia multimodal de bajo coste: con 24 GB de artefacto y un volumen n-gram de 20,5 GB en NVMe, es viable montar demos reproducibles en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta metricas de calidad relativa (divergencia KL frente a Qwen oficial: +1,9 % en prompts y +2,5 % en decode para los expertos de NVIDIA frente a los de RadixArk) y de velocidad (340 tok/s en decodificacion simple frente a 235 tok/s de la variante bit-exacta).

## Requisitos de hardware

- VRAM estimada: el artefacto ocupa 24,0 GB y esta disenado para caber en una RTX 5090 de 32 GB con todos los expertos enrutados residentes en VRAM; la tabla n-gram PLE (20,5 GB en FP8) se lee desde NVMe y puede residir en RAM si hay espacio.
- GPU recomendadas: RTX 5090 (32 GB) como objetivo principal; cualquier GPU Blackwell con al menos 24-32 GB de VRAM. No se indica compatibilidad con Ampere, Ada ni Hopper, ya que los kernels NVFP4 son especificos de Blackwell.
- Cabe en GPU de consumo: si, en RTX 5090; no hay datos para otras GPUs de consumo.
- Opciones de despliegue: exclusivamente el motor Infernix (C++/CUDA, repositorio github.com/Wallawalla47/Infernix, version `main` en `755e91aa7`); no hay soporte de vLLM, llama.cpp, Ollama ni TGI porque el formato `.infernix` es propietario.
- Almacenamiento: se recomienda NVMe para el artefacto y para el volumen n-gram; el volumen adicional ocupa 20,5 GB (FP8) o 34,5 GB (BF16 P12).
- Latencia y throughput: 340 tok/s en decodificacion simple segun el autor; el rendimiento con drafters depende de cuantos borradores acepte cada prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix (este) | 35B totales / ~3B activos | no disponible | 340 tok/s simple; KL +1,9 %/+2,5 % frente a Qwen | Apache 2.0 | Hugging Face, formato `.infernix` |
| Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix (bit-exacto) | 35B / ~3B | no disponible | 235 tok/s simple; pesos identicos a NVIDIA | Apache 2.0 | Hugging Face, 2,0 GB mayor |
| Qwen4-35B-A3B-NVFP4-Dense8-Infernix (RadixArk) | 35B / ~3B | no disponible | Misma velocidad simple; expertos RadixArk con mejor KL | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8-Infernix | 35B / ~3B | no disponible | Expertos en RAM, mas lento | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de modelos de otros fabricantes con los que comparar.

## Limitaciones y advertencias

- Trabajo de aficionado: el autor declara que el artefacto, la receta de conversion, el motor y la model card se hicieron en gran parte con IA (Claude Opus 5.5) y que es probable que no este completo ni sea totalmente exacto.
- Dependencia de un motor propietario: solo funciona con Infernix; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integracion en produccion.
- Requiere hardware Blackwell: los kernels NVFP4 no funcionan en GPUs Ampere, Ada ni Hopper.
- Volumen n-gram externo obligatorio: el artefacto no incluye la tabla PLE y esta ligado al volumen `Qwen4-35B-A3B-NVFP4-Infernix.ngram`; sin el no funciona.
- Perdida de calidad por cuantizacion: las proyecciones densas pasan de BF16 a 8 bits y las cabezas a 2 bits; el autor mide KL +1,9 % en prompts y +2,5 % en decode respecto a Qwen oficial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no hay evaluaciones de fidelidad publicadas para este artefacto.
- Sesgos conocidos: no disponibles; no se han publicado analisis de sesgo del modelo base ni de la cuantizacion.
- Idiomas: no disponible; el campo de idiomas esta vacio, por lo que no se puede garantizar cobertura multilingue.
- Longitud de contexto: no disponible; no se indica la ventana de contexto del modelo base ni del artefacto.
- Licencia Apache 2.0: permite uso comercial, pero el formato y el motor condicionan la viabilidad en produccion.
- Fecha de creacion del repositorio: 15 de diciembre de 2026, con 64 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Dense8-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen4-35B-NVFP4
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Variante RadixArk Dense8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix
- Variante bit-exacta: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVIDIA-NVFP4-Infernix
- Variante FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-FP8-Infernix
- Volumen n-gram FP8: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Dense8-Infernix/blob/main/Qwen4-35B-A3B-NVFP4-Infernix.ngram
- Volumen n-gram BF16 P12: https://huggingface.co/Wallawalla47/Qwen4-35B-A3B-NVFP4-Infernix/blob/main/Qwen4-35B-A3B-BF16-P12.ngram
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
