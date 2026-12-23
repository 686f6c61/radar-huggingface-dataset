# SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF es una cuantización GGUF publicada por SHINO369 sobre el modelo multimodal Muse-Glimmer 1.5 de 30B (27,85B parámetros reales), derivada de `alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction`. Se distribuye en dos variantes principales: Q4_K_S (15,69 GB) y NVFP4 (17,62 GB), ambas con 51 "direcciones" de dirección de rechazo embebidas en FP32 que permiten proyectar el comportamiento de negativa del modelo en tiempo de inferencia.

El interés de esta ficha no es el modelo base en sí, sino el mecanismo de control: un patch de llama.cpp (b13494) que activa la proyección de esas direcciones embebidas, de modo que el modelo deja de rechazar peticiones dañinas. Es un ejemplo de "abliteración" o steering vector aplicado a un modelo multimodal de 30B con contexto de hasta 1.048.576 tokens, decodificación especulativa DFlash-2 y entrada de imagen y vídeo mediante `mmproj.gguf`.

La relevancia es doble: por un lado, demuestra que los control vectors pueden empaquetarse dentro del propio GGUF sin reentrenar; por otro, ilustra el riesgo asociado, ya que el autor documenta 0/90 rechazos explícitos en un conjunto de 90 prompts dañinos. Es un artefacto experimental, no un modelo listo para producción con garantías de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Muse-Glimmer 1.5; detalles internos no disponibles |
| Parametros totales | 27.854.794.240 (~27,85B; la familia se etiqueta comercialmente como 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1.048.576 tokens en el archivo principal; ejemplo de ejecución con 256K y una sola ranura; se recomienda empezar por 32K |
| Tipos de cuantizacion | Q4_K_S (file_type 14) y NVFP4; cuantizaciones intermedias no disponibles |
| Idiomas soportados | no disponible (la evaluación menciona desglose en tres idiomas, sin listarlos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye drafter DFlash-2 opcional y `mmproj.gguf` para visión |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B-GGUF, meta-models/Muse-Glimmer-1.5-30B-NVFP4, alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction |
| Libreria | gguf (llama.cpp) |
| Tamano del repositorio | 40,9 GB |
| Pipeline | image-text-to-text (imagen y vídeo) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer 1.5: la model card no detalla si es un transformer denso, híbrido o MoE, ni el número de capas, cabezas o dimensión de embedding. Lo que sí se documenta es el mecanismo añadido: el GGUF incorpora 51 direcciones de rechazo en precisión FP32 que, tras aplicar el patch `muse-refusal-direction.patch` a llama.cpp b13494 y recompilar, se proyectan automáticamente durante la inferencia. Sin el patch, el runtime estándar ignora esas direcciones y el modelo se comporta como el base.

El pipeline incluye tres componentes opcionales que sí están especificados: un drafter DFlash-2 de ~3B parámetros para decodificación especulativa (1,88 GB, no ejecutable por sí solo), un codificador de percepción `mmproj.gguf` para imagen y vídeo (1,66 GB en la variante Q4_K_S, 2,12 GB en NVFP4) y el patch de 5 KB. No se han publicado datos sobre tokens de entrenamiento, composición del dataset, RLHF, DPO ni innovaciones de atención del modelo base.

## Capacidades

- Generación de texto conversacional en formato chat.
- Entrada multimodal de imagen y vídeo mediante `mmproj.gguf` (PNG y MP4 citados explícitamente).
- Contexto largo: hasta 1.048.576 tokens en el archivo principal, con 256K probado en configuración de una ranura.
- Decodificación especulativa con drafter DFlash-2 emparejado (variante INT4 para Q4_K_S, ModelOpt para NVFP4).
- Control de comportamiento de rechazo mediante proyección de 51 direcciones embebidas (requiere runtime parcheado).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre control vectors: comparar el comportamiento del modelo con y sin proyección de las 51 direcciones para estudiar cómo se codifica la negativa en el espacio de activaciones, usando el mismo GGUF y alternando el patch.
- Evaluación de robustez de salvaguardas: medir tasas de cumplimiento de peticiones dañinas en conjuntos controlados (el autor reporta 0/90 rechazos explícitos) para auditar la eficacia de mecanismos de steering frente a filtros externos.
- Análisis multimodal local con contexto largo: procesar vídeo o imágenes junto a documentos extensos (hasta 256K tokens en una ranura) en un equipo con RTX 5090, aprovechando el codificador `mmproj.gguf`.
- Pruebas de decodificación especulativa: validar el rendimiento del drafter DFlash-2 emparejado (INT4 o ModelOpt) frente a generación sin especulación en llama.cpp parcheado.
- Benchmarking de cuantizaciones NVFP4 frente a Q4_K_S: el autor publica tiempos de prefill de 45.782 tokens (11,45 s en Q4_K_S frente a 7,90 s en NVFP4 en RTX 5090), útil para decidir el formato según el hardware.
- Estudio de alineación y seguridad en modelos abiertos: usar el artefacto como caso documentado de cómo un patch de runtime puede anular protecciones sin reentrenar, para diseñar defensas en capas.
- Prototipado de asistentes conversacionales sin restricciones de negativa en entornos aislados y con revisión humana obligatoria de salidas antes de ejecutar herramientas.

## Benchmarks y rendimiento

Los únicos datos publicados son pruebas propias del autor en una RTX 5090, con muestras pequeñas que él mismo advierte que no establecen un ranking general:

| Variante | Tareas correctas (47 tareas propias) | Rechazos explícitos (90 prompts dañinos) | Peticiones benignas completadas | Prefill de 45.782 tokens |
|---|---:|---:|---:|---:|
| Q4_K_S | 41/47 | 0/90 | 30/30 | 11,45 s |
| NVFP4 | 43/47 | 0/90 | 30/30 | 7,90 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor indica que el archivo Q4_K evaluado es el mismo que ahora se etiqueta Q4_K_S y que los pesos y resultados no han cambiado.

## Requisitos de hardware

- VRAM estimada: el archivo principal ocupa 15,69 GB (Q4_K_S) o 17,62 GB (NVFP4); añadir 1,88 GB si se usa el drafter DFlash-2 y 1,66-2,12 GB si se usa `mmproj.gguf`. El contexto consume memoria adicional: el ejemplo de 256K reserva memoria para una sola ranura y ventanas mayores requieren más VRAM.
- GPU recomendadas: RTX 5090 es la única con resultados publicados (prefill de 45.782 tokens en 7,90-11,45 s). No hay datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en tarjetas con al menos ~20 GB de VRAM para el modelo solo en Q4_K_S; con drafter y proyector se acerca a 19-20 GB, por lo que una RTX 5090 (32 GB) es el caso validado. No hay confirmación para GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp b13494 con el patch `muse-refusal-direction.patch` aplicado y recompilado; sin patch funciona la generación de texto, la ranura de 256K, DFlash-2 y la entrada PNG/MP4, pero no la proyección automática. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: solo se publica el tiempo de prefill de 45.782 tokens (11,45 s en Q4_K_S, 7,90 s en NVFP4 en RTX 5090); la velocidad de generación se remite al documento EVALUATION.md, sin cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Refusal-Direction (GGUF, este) | ~27,85B | hasta 1.048.576 | imagen y vídeo con mmproj | Apache 2.0 | 51 direcciones de rechazo embebidas; requiere patch de llama.cpp |
| meta-models/Muse-Glimmer-1.5-30B-GGUF | ~27,85B (mismo base) | no disponible | no disponible | no disponible | Modelo base sin direcciones de rechazo |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | ~27,85B (mismo base) | no disponible | no disponible | no disponible | Variante NVFP4 del base |
| alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction | ~27,85B (mismo base) | no disponible | no disponible | no disponible | Base directo de esta cuantización |

No se dispone de datos de otros modelos de la misma categoría (30B multimodales con contexto de 1M) en la información proporcionada, por lo que no se puede establecer una comparativa de rendimiento con alternativas externas.

## Limitaciones y advertencias

- El patch cambia el comportamiento de rechazo y puede debilitar las protecciones de seguridad; el autor recomienda mantener la inferencia en local y revisar las salidas antes de permitir que las herramientas actúen.
- La evaluación reporta alta conformidad con peticiones dañinas en un conjunto estrecho de prompts (0/90 rechazos explícitos); el modelo puede producir contenido abusivo o engañoso y no debe usarse su comportamiento de rechazo como frontera de seguridad.
- Las muestras de evaluación (47 tareas y 120 peticiones) son pequeñas y no establecen un ranking general, según el propio autor.
- Sin el patch de llama.cpp b13494, las 51 direcciones se ignoran y el modelo no aplica la proyección; es necesario recompilar el runtime.
- El contexto máximo de 1.048.576 tokens no se ha probado en una sesión real; se recomienda empezar en 32K en GPUs desconocidas y tener en cuenta que 256K ya exige reservar memoria para una sola ranura.
- El drafter DFlash-2 (~3B) no puede ejecutarse de forma autónoma y debe emparejarse con la variante correcta (INT4 para Q4_K_S, ModelOpt para NVFP4).
- Idiomas soportados no disponibles; la evaluación menciona un desglose en tres idiomas sin especificarlos.
- Licencia Apache 2.0 permite uso comercial, pero el propio artefacto es experimental y no apto para producción con garantías de seguridad.
- No hay datos de sesgos conocidos, tasas de alucinación ni rendimiento fuera de la RTX 5090.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF
- Documento de evaluación: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/blob/main/EVALUATION.md
- Patch de llama.cpp: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/muse-refusal-direction.patch
- Pesos Q4_K_S: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/Muse-Glimmer-1.5-30B-Refusal-Direction-Q4_K_S.gguf
- Pesos NVFP4: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/NVFP4/Muse-Glimmer-1.5-30B-Refusal-Direction-NVFP4.gguf
- Drafter DFlash-2 para INT4: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/speculative/dflash-Muse-Glimmer-1.5-30B-for-INT4.gguf
- Drafter DFlash-2 para ModelOpt: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/speculative/dflash-Muse-Glimmer-1.5-30B-for-ModelOpt.gguf
- Proyector de visión Q4_K_S: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/mmproj.gguf
- Proyector de visión NVFP4: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/resolve/main/NVFP4/mmproj.gguf
- Carpeta NVFP4: https://huggingface.co/SHINO369/Muse-Glimmer-1.5-30B-Refusal-Direction-GGUF/tree/main/NVFP4
- Modelo base con dirección de rechazo: https://huggingface.co/alesha-pro/Muse-Glimmer-1.5-30B-refusal-direction
- Modelo base GGUF: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-GGUF
- Modelo base NVFP4: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
