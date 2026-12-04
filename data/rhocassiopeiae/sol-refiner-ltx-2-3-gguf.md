# RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF

## Resumen

SoL-Refiner LTX-2.3 GGUF es una cuantización comunitaria del modelo NVIDIA SoL-Refiner LTX-2.3 One-Step, un refiner de vídeo de un solo paso construido sobre la arquitectura del transformer audiovisual Lightricks LTX-2.3. El modelo original lo desarrolla NVIDIA (proyecto SoL-Refiner, NVlabs) y parte de los pesos base de Lightricks; esta versión la publica el usuario RhoCassiopeiae en Hugging Face con pesos en formato GGUF. Resuelve la tarea de video-to-video refinement: tomar un vídeo de entrada y mejorar su calidad visual en una única pasada de inferencia, sin necesidad de muestreo iterativo.

El modelo cuenta con 13.850.422.513 parámetros en el checkpoint original en safetensors, y esta versión ofrece seis variantes cuantizadas: tres completas (audio + vídeo) en Q4_K, Q6_K y Q8_0, y tres solo de vídeo (tensores de audio eliminados) en los mismos niveles. La variante solo de vídeo en Q4_K ocupa 8,46 GB, lo que la hace viable en GPUs de consumo con suficiente VRAM. El repositorio completo pesa 117,3 GB.

Es relevante ahora porque permite desplegar un refiner de vídeo de alta calidad en hardware asequible mediante cuantización GGUF, algo impracticable con los pesos originales en bf16. La licencia es la LTX-2 Community License Agreement, con restricciones de uso y redistribución que conviene revisar antes de integrarlo en producción. No se dispone de información sobre idiomas soportados ni sobre la longitud de contexto, ya que no es un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer audiovisual (LTX-2.3), refiner de un solo paso |
| Parametros totales | 13.850.422.513 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (variantes completas y solo vídeo) |
| Idiomas soportados | no disponible |
| Licencia | LTX-2 Community License Agreement (other) |
| Formato de pesos | GGUF (origen en safetensors) |

Tamaños de archivo por variante:

| Variante | Q4_K | Q6_K | Q8_0 |
|---|---:|---:|---:|
| Completa (audio + vídeo) | 12,4 GB | 17,2 GB | 21,6 GB |
| Solo vídeo | 8,46 GB | 11,5 GB | 14,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer audiovisual derivado de Lightricks LTX-2.3, adaptado por NVIDIA como refiner de un solo paso (One-Step) dentro del proyecto SoL-Refiner. La arquitectura original procesa conjuntamente flujos de vídeo y audio mediante mecanismos de atención cruzada audio-vídeo; las variantes solo de vídeo de esta cuantización eliminan los tensores específicos de audio y los componentes de atención cruzada no utilizados, conservando intactos los pesos de procesamiento de vídeo en su nivel de cuantización correspondiente.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El rasgo técnico destacable es el refinamiento en un solo paso: en lugar de un proceso de difusión iterativo, el modelo genera la salida refinada en una única pasada, lo que reduce drásticamente la latencia frente a pipelines multi-paso. La cuantización GGUF se aplicó sobre los pesos originales; según la model card, eliminar los tensores de audio no introduce pérdida de cuantización adicional, aunque la equivalencia numérica con las versiones completas depende de la implementación de inferencia.

## Capacidades

- Refinamiento de vídeo video-to-video en un solo paso de inferencia.
- Mejora de calidad visual de secuencias de vídeo existentes.
- Variante completa con soporte de procesamiento audiovisual conjunto (audio + vídeo).
- Variante solo de vídeo optimizada para flujos que no requieren audio.
- No es un modelo de generación de texto, razonamiento, código ni matemáticas.
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM.
- Capacidades multilingües: no aplicable (modelo de vídeo).
- No dispone de modo thinking, visión general ni audio como modelo de lenguaje.

## Casos de uso

- Restauración y mejora de metraje archivístico: aplicar el refiner sobre vídeo antiguo o comprimido para recuperar detalle y reducir artefactos, usando la variante solo de vídeo Q4_K (8,46 GB) en una GPU de consumo.
- Preprocesado en pipelines de encoding: integrar el refiner antes de la codificación final para mejorar la calidad perceptual antes de aplicar códecs como H.265 o AV1, tal como propone la aplicación Chromastering.
- Upcycling de contenido generado por IA: refinar la salida de modelos de generación de vídeo que producen resultados con ruido o inconsistencias temporales.
- Limpieza de grabaciones de producción: reducir ruido y artefactos de compresión en material rodado antes de la edición final.
- Análisis de calidad perceptual: combinar el refiner con herramientas de evaluación de calidad para comparar versiones de un mismo vídeo.
- Flujos de trabajo en local con privacidad: procesar vídeo sensible sin enviarlo a servicios en la nube, gracias a la disponibilidad de pesos GGUF ejecutables en hardware propio.
- Prototipado rápido de efectos de mejora: usar la variante Q8_0 solo de vídeo (14,3 GB) para evaluar la calidad máxima antes de decidir el nivel de cuantización definitivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más overhead de activaciones y del motor de inferencia. Para Q4_K solo de vídeo, unos 9-10 GB; para Q8_0 completo, unos 22-24 GB.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) para Q8_0 completo o Q6_K completo; RTX 4080/4070 Ti (16 GB) para Q6_K solo de vídeo o Q4_K completo; RTX 4060 Ti 16 GB para Q4_K solo de vídeo.
- Cabe en GPU de consumo: sí, especialmente las variantes solo de vídeo en Q4_K y Q6_K.
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto reducido de tensores para las variantes solo de vídeo. No se especifica en la información disponible qué motores concretos (llama.cpp, ComfyUI, etc.) soportan esta arquitectura.
- Latencia y throughput: no disponibles. El diseño de un solo paso reduce la latencia frente a pipelines de difusión multi-paso, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de refinadores de vídeo basados en difusión de un solo paso, frente a alternativas multi-paso como los pipelines de difusión estándar de LTX-2.3. La comparación cuantitativa con esos modelos no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| SoL-Refiner LTX-2.3 GGUF (este) | 13,85 B | no aplicable | LTX-2 Community License | GGUF |
| SoL-Refiner LTX-2.3 One-Step (original) | 13,85 B | no aplicable | LTX-2 Community License | safetensors |
| LTX-2.3 (base) | no disponible | no aplicable | LTX-2 Community License | no disponible |

## Limitaciones y advertencias

- Es una modificación comunitaria, no una versión oficial de NVIDIA ni de Lightricks; la calidad y compatibilidad no están garantizadas por los autores originales.
- La cuantización puede alterar la precisión numérica y la calidad de salida; los niveles Q4_K son los más agresivos y pueden degradar el resultado frente a Q8_0.
- Las variantes solo de vídeo requieren un motor de inferencia capaz de cargar el conjunto reducido de tensores; no funcionan en motores que esperan la arquitectura completa.
- Las variantes solo de vídeo no pueden generar ni procesar audio.
- La licencia LTX-2 Community License Agreement impone restricciones de uso y redistribución; es obligatorio revisar el texto completo antes de cualquier uso comercial.
- Si el checkpoint distribuye pesos de Gemma 3 o derivados, se aplican adicionalmente los Términos de uso y la Política de uso prohibido de Google Gemma.
- No se dispone de información sobre sesgos, tasas de alucinación ni limitaciones de idioma, al no ser un modelo de lenguaje.
- El repositorio no incluye la implementación privada de cuantización ni su flujo de trabajo, lo que limita la reproducibilidad del proceso.
- Riesgo de artefactos temporales o inconsistencias entre fotogramas en secuencias con movimiento complejo; no se aportan datos cuantitativos al respecto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo original NVIDIA SoL-Refiner: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicación Chromastering: https://www.chromastering.app
