# thetrung/bonsai-2.5-27b-basalt-mtp

## Resumen

Bonsai 2.5 27B basalt packs es una conversión de los pesos ternarios de 2 bits del modelo Ternary Bonsai 2.5 27B (derivado de Qwen/Qwen3.8-27B) al formato de paquetes `.basalt`, realizada por el autor thetrung para el runtime basalt. Se publican dos variantes: una entrenada por el autor con datos privados adicionales (`bonsai-2.5-trained-mtp.basalt`) y un control sin entrenamiento adicional (`bonsai-2.5-base-mtp.basalt`) convertido tal cual desde el GGUF oficial. Ambas incluyen pesos de borrador MTP (multi-token prediction) para decodificación especulativa.

El interés de esta ficha radica en la combinación de cuantización ternaria (2 bits), arquitectura híbrida de atención heredada de Qwen3.8 y decodificación especulativa MTP, que permite ejecutar un modelo de 27B parámetros con unos 7,2 GiB de VRAM y alcanzar aproximadamente 60 tok/s en una GPU de consumo RTX 5060 Ti de 16 GB. Está orientado a cargas agénticas y tool calling, y se distribuye bajo licencia Apache-2.0.

El modelo no es un entrenamiento desde cero, sino una adaptación de formato y, en una de las variantes, un ajuste adicional sobre los pesos oficiales. La información pública disponible es escasa: no se detallan idiomas, dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (atención híbrida heredada de Qwen3.8), con cabezas MTP para decodificación especulativa |
| Parametros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (configurable en runtime mediante `--max-context`) |
| Tipos de cuantizacion | Ternaria de 2 bits (Q2_0) en los pesos publicados; el runtime admite opciones de tipo de KV cache (`--kv`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | basalt pack (`.basalt`), ~8 GB por pack; convertido desde GGUF (`Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf`) |
| Modelo base | Qwen/Qwen3.8-27B |
| Libreria | basalt |
| Tamano del repo | 16,2 GB |
| Descargas / likes | 99 descargas, 1 like |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.8-27B, descrita en la model card como de atención híbrida, cuantizada a pesos ternarios de 2 bits (Q2_0). Sobre esa base se añaden cabezas MTP (multi-token prediction) que actúan como borrador para decodificación especulativa, lo que según el autor duplica el throughput (de ~30 tok/s a ~60 tok/s en una RTX 5060 Ti 16 GB).

Se publican dos variantes con distinto grado de entrenamiento. La variante `trained-mtp` incorpora entrenamiento privado adicional aplicado sobre los pesos oficiales y es la que se usó para desarrollar y verificar la ruta ternaria qwen35 del fork de basalt. La variante `base-mtp` es el control oficial sin entrenamiento adicional, convertido directamente desde el GGUF `Ternary-Bonsai-2.5-27B-Q2_0-mtp.gguf` mediante el conversor de basalt. No se dispone de información sobre número de tokens de entrenamiento, composición del dataset, ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en formato compatible con OpenAI API a través del servidor `basalt serve`.
- Soporte de tool calling y function calling (etiquetado explícitamente en los tags del modelo).
- Orientado a cargas agénticas y razonamiento multi-paso (tags `agentic`).
- Decodificación especulativa mediante pesos MTP incluidos en el pack.
- Capacidades multilingües: no disponible.
- Capacidades de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Agentes autónomos con tool calling: el modelo está etiquetado como `agentic` y `tool-calling`, y su servidor expone una API compatible con OpenAI en `:8080`, lo que permite conectarlo a frameworks de agentes existentes sin adaptadores personalizados.
- Asistentes de código en local: con ~7,2 GiB de VRAM y decodificación especulativa MTP, es viable ejecutar un modelo de 27B en una GPU de consumo (RTX 5060 Ti 16 GB) para autocompletado y generación de código en entornos de desarrollo sin conexión.
- Experimentación con cuantización ternaria: la pareja trained/base permite comparar el efecto del entrenamiento adicional sobre pesos ternarios de 2 bits en condiciones controladas, útil para investigación en compresión de modelos.
- Servicio de inferencia de bajo coste: el formato `.basalt` de ~8 GB y el runtime basalt permiten desplegar el modelo en una única GPU de gama media con latencia aceptable (~60 tok/s con MTP).
- Evaluación de decodificación especulativa: los pesos MTP incluidos permiten medir el impacto de la especulación en throughput y calidad frente a la decodificación estándar (~30 tok/s sin MTP).
- Integración en pipelines con cliente OpenAI: cualquier cliente compatible con la API de OpenAI puede apuntar a `http://127.0.0.1:8080/v1`, facilitando pruebas A/B entre la variante entrenada y el control base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento proporcionado es el throughput en una RTX 5060 Ti 16 GB:

| Metrica | Valor |
|---|---|
| Throughput sin MTP (trained-mtp, RTX 5060 Ti 16 GB) | ~30 tok/s |
| Throughput con MTP especulativo (trained-mtp, RTX 5060 Ti 16 GB) | ~60 tok/s |
| VRAM de pesos | ~7,2 GiB |

## Requisitos de hardware

- VRAM estimada: ~7,2 GiB solo para los pesos; hay que sumar la KV cache según la longitud de contexto y el tipo de KV configurado (`--kv`, `--max-context`).
- GPU recomendadas: RTX 5060 Ti 16 GB verificada por el autor; cualquier GPU con al menos ~8-10 GB de VRAM debería poder cargar los pesos, aunque no hay datos de otras GPU.
- Cabe en GPU de consumo: sí, en la RTX 5060 Ti 16 GB con margen para KV cache.
- Opciones de despliegue: exclusivamente el runtime basalt (fork de thetrung, compilado con `make`), que expone una API compatible con OpenAI mediante `basalt serve`. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~30 tok/s sin MTP y ~60 tok/s con MTP en RTX 5060 Ti 16 GB (variante trained-mtp).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bonsai 2.5 27B basalt (este) | 27B | no disponible | Ternaria 2-bit (Q2_0) | Apache-2.0 | Hugging Face, runtime basalt |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Pesos completos (según modelo base) | no disponible | Hugging Face |
| Ternary-Bonsai-2.5-27B-Q2_0-mtp (GGUF oficial) | 27B | no disponible | Ternaria 2-bit (Q2_0) | Apache-2.0 (según la model card) | GGUF oficial |

No se dispone de datos de benchmarks ni de contexto para establecer comparaciones de rendimiento con alternativas. La diferencia principal frente al GGUF oficial es el formato de empaquetado (`.basalt`) y, en la variante trained, el entrenamiento adicional privado.

## Limitaciones y advertencias

- La información pública es muy escasa: no se documentan idiomas, longitud de contexto, dataset de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad frente a alternativas.
- La variante `trained-mtp` incorpora entrenamiento privado no documentado; su comportamiento puede diferir del modelo oficial de formas no caracterizadas.
- El modelo depende de un runtime específico (fork de basalt de thetrung) y no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita su portabilidad.
- La cuantización ternaria de 2 bits implica una pérdida de precisión frente a los pesos completos del modelo base; no hay datos publicados sobre el impacto en calidad.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.8-27B, cuya licencia no se detalla en la información disponible.
- El número de descargas (99) y likes (1) indica un modelo con adopción muy limitada y poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetrung/bonsai-2.5-27b-basalt-mtp
- Repositorio del runtime basalt (fork): https://github.com/thetrung/basalt
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
