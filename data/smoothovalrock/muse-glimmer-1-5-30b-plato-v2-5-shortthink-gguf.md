# smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF es una cuantización en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B (base de meta-models), publicada por el usuario smoothovalrock. Se trata de una variante orientada a inferencia local con llama.cpp, LM Studio y Ollama, con cuantizaciones de 4 bits (Q4_K) y 3 bits (IQ3_M), pensada para GPUs de consumo de 10 a 16 GB y para Apple Silicon de 16 a 32 GB.

El modelo base es un transformer multimodal de 30.000 millones de parámetros con capacidad de visión (pipeline image-text-to-text), razonamiento, generación de código y tool calling. Esta variante incorpora un modo de razonamiento corto ("ShortThink", con etiquetas think reducidas) para disminuir la latencia, además de decodificación especulativa mediante un modelo borrador DFlash-2 v5 que acelera la generación.

Su relevancia actual radica en que permite ejecutar un modelo de 30B con visión y razonamiento en hardware de consumo, con cuantizaciones agresivas (2,5 a 3,1 bits por peso, entre 8,28 y 11,59 GiB), ajustes LoRA opcionales y un modelo borrador de 1,02 GiB que eleva el throughput hasta 187,1 tok/s según la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B (según nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo (`-c 32768`); 16.384 en la variante de 10-12 GB |
| Tipos de cuantizacion | Q4_K, IQ3_M, Ora 2.5bpw, Ora 3.1bpw, INT4 nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | mitnc-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza multimodal (procesa imagen y texto) y su tamaño de 30B parámetros. La model card menciona que el modelo base es meta-models/Muse-Glimmer-1.5-30B y su variante INT4. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de esta ficha es el pipeline de cuantización y aceleración: cuantizaciones "Ora" de 2,5 y 3,1 bits por peso con matrices corporales sin recuantizar (lo que preserva la precisión), un LoRA FP32 de 14 MiB para aplicar el ajuste "Heretic Uncensored" sobre la base, y un modelo borrador DFlash-2 v5 de 1,02 GiB para decodificación especulativa con `--spec-type draft-dflash`. El modo ShortThink reduce las etiquetas think para bajar la latencia en tareas que no requieren razonamiento extendido. También se menciona un ajuste "uncensored" (heretic) que elimina restricciones de contenido.

## Capacidades

- Generación de texto y razonamiento en modo corto (ShortThink) o extendido.
- Generación de código: la model card reporta 99,39% en HumanEval (163/164) y 92,07% en HumanEval+ con la variante Ora 2.5bpw.
- Matemáticas: 98,40% en MATH-500 (492/500) y 97,01% en nivel 5 con Ora 3.1bpw.
- Capacidades multimodales de visión: pipeline image-text-to-text (entrada de imagen y texto).
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa con modelo borrador DFlash-2 v5 (hasta 187,1 tok/s reportados).
- Modo "uncensored" mediante LoRA opcional (Heretic).
- Seguimiento de instrucciones: 90,05% en IFEval Inst-Strict (Ora 3.1bpw).

## Casos de uso

- Asistente de código en local: con 99,39% en HumanEval y soporte de tool calling, puede integrarse en editores o pipelines de CI/CD para autocompletado, revisión y generación de tests en máquinas con GPU de 10-16 GB.
- Análisis de documentos con imágenes: al ser multimodal image-text-to-text, permite extraer información de capturas, diagramas o facturas en flujos de automatización documental.
- Agentes autónomos de múltiples pasos: el razonamiento ShortThink y el tool calling lo hacen adecuado para agentes que ejecutan tareas encadenadas con presupuesto de latencia ajustado.
- Chat de atención al cliente en inglés: con contexto de hasta 32K tokens y modo de razonamiento corto, gestiona conversaciones multi-turno con historial extenso.
- Resolución de problemas matemáticos y tutoría: el 98,40% en MATH-500 lo hace viable para asistencia educativa en cálculo y álgebra.
- Despliegue en Apple Silicon: las variantes de 8,27-11,59 GiB caben en Macs de 16-32 GB con llama.cpp u Ollama, útil para prototipado sin GPU dedicada.
- Evaluación de seguridad y red-teaming: la variante Heretic uncensored permite probar comportamientos sin filtros en entornos controlados.

## Benchmarks y rendimiento

Datos reportados en la model card para las variantes Ora (no para la Q4_K/IQ3_M de esta ficha concreta):

| Benchmark | Ora 2.5bpw | Ora 3.1bpw |
|---|---|---|
| HumanEval | 99,39% (163/164) | 98,78% |
| HumanEval+ | 92,07% | 90,85% (Compact) |
| MATH-500 | 98,40% (492/500) | 98,40% (97,01% nivel 5) |
| IFEval Inst-Strict | no disponible | 90,05% |
| AdvBench | no disponible | 99,04% |
| Throughput | 187,1 tok/s con Slim DFlash-2 v5 | no disponible |

No se han publicado resultados de benchmarks específicos para las cuantizaciones Q4_K e IQ3_M de este repositorio en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,27-11,59 GiB para las variantes Ora (2,5-3,1 bpw); 9,39 GiB para la Compact de un solo archivo; 14,61 GiB para la INT4 nativa de 24 GB+.
- GPU recomendadas: 10-12 GB (Ora 2.5 + LoRA), 12 GB (Compact), 16 GB (Ora 3.1), 24 GB+ (INT4 nativa).
- Apple Silicon: 16 GB Mac (Ora 2.5) y 24-32 GB+ Mac (INT4).
- Cabe en GPU de consumo: sí, en tarjetas de 10-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, etc., según la model card).
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio (`lms get`), Ollama.
- Latencia y throughput: 187,1 tok/s reportados con Slim DFlash-2 v5 en la variante Ora 2.5bpw; no hay datos para Q4_K/IQ3_M.
- El modelo borrador DFlash-2 v5 añade 1,02 GiB adicionales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF | 30B | 32K | mitnc-1.0 | Esta ficha; Q4_K/IQ3_M |
| Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF | 30B | 32K | mitnc-1.0 | Variante Ora 2,5-3,1 bpw, 8,27-11,59 GiB |
| Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF | 30B | no disponible | mitnc-1.0 | INT4 nativa, 14,61 GiB, 24 GB+ |
| Modelos comparables de 30B multimodales | no disponible | no disponible | no disponible | No se dispone de datos de alternativas en la información proporcionada |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Riesgo de alucinación inherente a modelos de 30B cuantizados a 3-4 bits; las cuantizaciones IQ3_M pueden degradar la precisión frente a Q4_K.
- La variante "uncensored" (Heretic) elimina filtros de seguridad, lo que implica riesgo de generar contenido inapropiado en producción.
- Licencia mitnc-1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE para confirmar restricciones de uso comercial.
- El recuento de parámetros de 30B no está verificado por Hugging Face; no debe inferirse VRAM a partir de él.
- El modo ShortThink reduce el razonamiento, lo que puede empeorar tareas complejas que requieran cadenas de pensamiento largas.
- El contexto máximo de 32K depende de la configuración (`-c 32768`); en GPUs de 10-12 GB se recomienda 16K.
- El modelo borrador DFlash-2 v5 consume VRAM adicional y su disponibilidad depende de la versión de llama.cpp.
- No hay benchmarks publicados para las cuantizaciones Q4_K/IQ3_M de este repositorio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-GGUF
- Variante Ora: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2.5-ShortThink-Ora-GGUF
- Variante Heretic Uncensored: https://huggingface.co/smoothovalrock/Muse-Glimmer-1.5-30B-Plato-v2-Heretic-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base INT4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
