# SixanAI/SixanAI-Fast-1

## Resumen

SixanAI Fast 1 es un modelo de lenguaje instruido de latencia ultrabaja desarrollado por SixanAI mediante ajuste fino de Gemma 4 E2B (en su variante cuantizada y optimizada por Unsloth). El objetivo declarado por el autor es ofrecer una inferencia de alta velocidad, flujos conversacionales rápidos y una adherencia robusta a instrucciones, manteniendo un pie de despliegue pequeño gracias a los formatos cuantizados.

El modelo se distribuye en dos formatos principales: pesos completos en safetensors (10,2 GB) para Hugging Face Transformers y una cuantización GGUF de 4 bits (3,43 GB) lista para inferencia local en CPU o GPU, además de un proyector multimodal en F16 (986 MB) y un `Modelfile` para Ollama. La ficha de model card lo marca explícitamente como obsoleto y sustituido por SixanAI Fast 1.1, que mejora IFEval y WinoGrande y corrige la compatibilidad del tokenizador con vLLM.

Su relevancia actual es limitada por ese estado de deprecación: sigue público por archivo y compatibilidad hacia atrás, pero cualquier despliegue nuevo debería evaluar la versión 1.1. Resulta útil como referencia de un flujo de ajuste fino rápido con Unsloth y de empaquetado dual transformers/GGUF con proyector multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (etiqueta `gemma4`), ajustado sobre la variante `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit` |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (bnb-4bit en el modelo base; GGUF `Q4_K_M` de 3,43 GB, cuantizaciones estaticas e imatrix de la comunidad) |
| Idiomas soportados | multilingue (etiqueta `multilingual`, sin lista detallada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 10,2 GB), GGUF (`Q4_K_M`, 3,43 GB), proyector multimodal GGUF F16 (`mmproj`, 986 MB), `Modelfile` para Ollama |

## Arquitectura y entrenamiento

No se dispone de detalles publicados sobre la arquitectura interna mas alla de su derivacion de Gemma 4 E2B, una familia multimodal etiquetada como `image-text-to-text` en el repositorio. El pipeline declarado para el modelo es `text-generation`, aunque se incluye proyector multimodal en F16 y cuantizaciones comunitarias que incorporan vision y audio (`mmproj`), lo que indica que la base conserva capacidad multimodal.

El entrenamiento consistio en un ajuste fino instruido realizado con Unsloth, que el autor describe como 2x mas rapido, sobre la variante bnb-4bit de Gemma 4 E2B-it. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni el uso de tecnicas como RLHF o DPO. La version 1.1 mencionada como sucesora aplica un *linear merging* con `alpha = 0.85`, pero ese dato corresponde al modelo nuevo, no a Fast 1.

## Capacidades

- Generacion de texto conversacional e instruido, con la etiqueta `conversational`.
- Soporte multilingue (etiqueta `multilingual`; no se detallan idiomas concretos).
- Capacidad multimodal heredada del base `image-text-to-text`, con proyector `mmproj` F16 y cuantizaciones comunitarias que cubren vision y audio.
- Inferencia de baja latencia, unico proposito declarado por el autor.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible`.
- Uso mediante plantilla de chat (`apply_chat_template`) en Transformers y mediante `Modelfile` en Ollama.
- Tool calling y function calling: no disponible (no se documenta soporte).
- Modo *thinking* / razonamiento explicito: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Asistentes conversacionales de baja latencia: el modelo esta disenado para turnos rapidos; con la cuantizacion Q4_K_M de 3,43 GB puede servir respuestas en hilos de chat locales o en entornos con presupuesto de computo reducido.
- Despliegue local en portatiles o estaciones sin GPU dedicada: la combinacion de GGUF Q4_K_M y `Modelfile` permite ejecucion en CPU con Ollama, algo adecuado para prototipado ligero y entornos de desarrollo sin servidor.
- Clasificacion y generacion de texto en pipelines de Transformers ya existentes: al publicar `model.safetensors` y seguir la libreria `transformers`, se integra con `AutoModelForCausalLM` sin conversores adicionales.
- Tareas de vision-lenguaje de caracter exploratorio: el proyector multimodal en F16 y las cuantizaciones comunitarias con `mmproj` permiten procesar entradas de imagen y audio, aunque para produccion conviene migrar a la version 1.1.
- Experimentacion con ajuste fino rápido: al estar construido sobre Unsloth, sirve como base de partida para pruebas de fine-tuning con TRL en entornos con una sola GPU de gama media.
- Compatibilidad retroactiva de integraciones: el repositorio se mantiene publico para clientes que dependen del identificador `SixanAI/SixanAI-Fast-1` o de su tokenizador previo a la correccion aplicada en la version 1.1.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para SixanAI Fast 1. La model card solo cita mejoras relativas de la version sucesora: IFEval (+6,84 % prompt strict, +5,88 % inst strict) y WinoGrande (+0,71 %) mediante *linear merging* con `alpha = 0.85`. No se ofrecen puntuaciones absolutas ni comparaciones con otros modelos.

## Requisitos de hardware

- Inferencia con pesos completos en bfloat16: el `model.safetensors` ocupa 10,2 GB, por lo que se requiere VRAM suficiente para los pesos mas la cache KV; no se publica el numero de capas ni la longitud de contexto para una estimacion exacta.
- Inferencia con GGUF Q4_K_M (3,43 GB): cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070, y tambien en CPU con memoria RAM suficiente.
- Vision-lenguaje: requiere ademas el proyector `sixanai-fast1-F16-mmproj.gguf` (986 MB), lo que suma alrededor de 4,4 GB en el caso de la cuantizacion Q4_K_M.
- Cuantizaciones comunitarias: `mradermacher/SixanAI-Fast-1-GGUF` (estaticas) y `mradermacher/SixanAI-Fast-1-i1-GGUF` (ponderadas/imatrix, mayor precision a pequeno tamano).
- Opciones de despliegue documentadas: Hugging Face Transformers, Ollama (con `Modelfile` incluido), `text-generation-inference` y endpoints compatibles. vLLM presenta un problema de compatibilidad de tokenizador que solo se corrige en la version 1.1.
- Latencia y throughput: no disponibles; el autor solo califica el modelo como de latencia ultrabaja y alto throughput, sin cifras.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Estado | Observaciones |
|---|---|---|---|---|---|---|
| SixanAI/SixanAI-Fast-1 | Gemma 4 E2B (bnb-4bit) | no disponible | no disponible | Apache 2.0 | Obsoleto, sustituido por 1.1 | Pesos safetensors 10,2 GB y GGUF Q4_K_M 3,43 GB; metricas absolutas no publicadas |
| SixanAI/SixanAI-Fast-1.1 | Gemma 4 E2B | no disponible | no disponible | Apache 2.0 | Activo | Mejora IFEval (+6,84 % prompt strict, +5,88 % inst strict) y WinoGrande (+0,71 %) con linear merging `alpha = 0.85`; corrige tokenizador de vLLM |
| SixanAI/SixanAI-Fast-1.1-CODE | Gemma 4 E2B | no disponible | no disponible | Apache 2.0 | Activo | Variante especializada en programacion, depuracion, SQL y explicaciones tecnicas; sustituye a `SixanAI-Fast-1-CODE` |
| unsloth/gemma-4-E2B-it-unsloth-bnb-4bit | Gemma 4 E2B | no disponible | no disponible | Apache 2.0 | Base de partida | Modelo base cuantizado a 4 bits sobre el que se ajusta SixanAI Fast 1 |

## Limitaciones y advertencias

- Modelo obsoleto: la propia model card lo marca como archivado y sustituido por SixanAI Fast 1.1; se conserva por compatibilidad hacia atras.
- Problema de compatibilidad con vLLM en el tokenizador, corregido solo en la version 1.1; desplegar Fast 1 en vLLM puede requerir ajustes manuales.
- Ausencia de datos de rendimiento: no hay benchmarks absolutos, numero de parametros verificado, longitud de contexto ni tamanos de entrenamiento publicados, lo que impide evaluar su calidad con rigor.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad ni tasas de alucinacion; al ser un ajuste fino sobre un modelo pequeno y cuantizado a 4 bits, debe validarse en tareas sensibles.
- Idioma: la etiqueta es generica (`multilingual`), sin lista de idiomas ni evaluaciones por idioma; no hay garantia de calidad en castellano.
- Sesgos: no se publican analisis de sesgos; hereda los del modelo base de Google.
- Cuantizacion: el modelo base ya esta cuantizado a bnb-4bit y la distribucion principal en GGUF es Q4_K_M, por lo que la degradacion respecto al modelo de referencia no esta cuantificada.
- Licencia: Apache 2.0 permite uso comercial, pero el autor pide revisar `TERMS.md` (guia de uso responsable) y el archivo `NOTICE` de atribucion a Google LLC.
- Nombre e identidad: el repositorio incluye `NOTICE` y `TERMS.md`; cualquier redistribucion debe mantener la atribucion al modelo base.

## Enlaces

- Repositorio principal: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Version sucesora: https://huggingface.co/SixanAI/SixanAI-Fast-1.1
- Variante de codigo: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Cuantizaciones GGUF estaticas: https://huggingface.co/mradermacher/SixanAI-Fast-1-GGUF
- Cuantizaciones GGUF imatrix: https://huggingface.co/mradermacher/SixanAI-Fast-1-i1-GGUF
- Unsloth: https://github.com/unslothai/unsloth
- Archivos de licencia y atribucion: `LICENSE`, `TERMS.md` y `NOTICE` en el repositorio de Hugging Face
