# RetentionLabs/PolyPlex-16B-Base-Duplex-KE

## Resumen

PolyPlex-16B-Base-Duplex-KE es un checkpoint de entrenamiento desarrollado por RetentionLabs que adapta el modelo Moshi (de Kyutai) para conversacion full-duplex en coreano e ingles. Parte del modelo base PolyPlex-16B-Base-Dense en su etapa densa (paso 5.000) y aplica un ajuste fino de 500 pasos para ensenar al modelo a gestionar turnos de conversacion en coreano (turn-taking) manteniendo el comportamiento en ingles anclado al Moshi original.

La relevancia tecnica reside en que el modelo aprende la dinamica de turnos en coreano a partir de datos de dialogo textual dispuestos como frames duplex con audio silencioso, reservando 64 neuronas por capa para el coreano y aplicando una correccion en ingles mediante divergencia KL frente al Moshi original. Esto permite ampliar el soporte linguistico de un modelo full-duplex sin degradar el rendimiento en el idioma original.

Es importante senalar que se trata de un checkpoint de entrenamiento (carpeta `checkpoint-500/`), no de un modelo empaquetado: contiene parametros entrenados y estado del optimizador, y no puede cargarse con `from_pretrained` sin el codigo de entrenamiento de PolyPlex y el modelo base ensamblado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Moshi (full-duplex, basada en Qwen3) |
| Parametros totales | 16B (segun nombre del modelo) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | polyplex-components (componentes: moshika CC-BY-4.0, Qwen3-8B Apache-2.0) |
| Formato de pesos | Checkpoint de entrenamiento (no compatible con `from_pretrained`) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Moshi de Kyutai, un modelo full-duplex disenado para conversacion simultanea en tiempo real, construido sobre Qwen3. PolyPlex-16B-Base-Duplex-KE parte de la etapa densa del modelo PolyPlex-16B-Base-Dense en el paso 5.000 y aplica un ajuste fino de 500 pasos.

Los datos de entrenamiento consisten en 56.000 filas de dialogo textual en coreano dispuestas como frames duplex con silencio en ambos flujos de audio, junto con 5.008 filas del dataset `polyplex-moshi-pairs` en ingles. Cada paso de entrenamiento utiliza 112 filas coreanas y 8 filas inglesas. La innovacion tecnica principal es la reserva de 64 neuronas por capa dedicadas al coreano, acompanada de una correccion en ingles mediante divergencia KL frente al Moshi original (tanto en texto como en audio), lo que permite aprender el turn-taking coreano sin degradar la capacidad en ingles.

## Capacidades

- Conversacion full-duplex: gestion de turnos (turn-taking) en tiempo real, aprendida para coreano y mantenida para ingles.
- Generacion de texto en coreano e ingles.
- Procesamiento de audio (flujos de audio duplex), aunque el coreano se entreno solo con audio silencioso.
- Control de silencio y timing de habla: probabilidad de permanecer en silencio (`PAD`) y proporcion de frames de palabra calibradas frente al Moshi original.
- Capacidad de correccion linguistica: el ajuste KL mantiene el comportamiento en ingles proximo al modelo original.
- No se documentan capacidades de tool calling, function calling, agentes, vision, matemeticas avanzadas ni modo de razonamiento (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes de voz full-duplex en coreano: el modelo puede gestionar conversaciones simultaneas con deteccion de turnos, aunque requiere entrenamiento adicional con audio real coreano antes de uso en produccion.
- Investigacion en adaptacion linguistica de modelos duplex: sirve como referencia metodologica para anadir idiomas a modelos Moshi mediante reserva de neuronas y correccion KL.
- Sistemas de atencion al cliente bilingues coreano-ingles: una vez empaquetado y con datos de voz coreana, podria gestionar conversaciones multi-turno en ambos idiomas.
- Desarrollo de pipelines de conversacion en tiempo real: integrable en arquitecturas de agentes conversacionales que requieren baja latencia y manejo de silencios.
- Evaluacion comparativa de tecnicas de adaptacion: util para investigadores que comparan estrategias de ajuste fino (reserva de neuronas, KL distillation) en modelos full-duplex.
- Prototipado de interfaces de voz interactivas: como punto de partida para sistemas de dialogo hablado en coreano e ingles.
- Base para fine-tuning posterior: el checkpoint puede servir como inicializacion para modelos especializados en dominios concretos en coreano.

## Benchmarks y rendimiento

Resultados registrados por el entrenamiento en filas de validacion (256 coreanas y 64 inglesas). Menor es mejor.

| Paso | Perdida coreano | Perplejidad coreano | Perplejidad word-frame | KL texto ingles | KL audio ingles |
|---:|---:|---:|---:|---:|---:|
| 0 | 8.989 | 8.014 | 7.886 | 7.947 | 3.403 |
| 250 | 2.473 | 11.86 | 35.04 | 0.093 | 0.206 |
| 500 (este checkpoint) | 2.249 | 9.48 | 25.03 | 0.054 | 0.129 |

Comportamiento de turn-taking en las mismas filas inglesas en el paso 500:

| Metrica | Este modelo | Moshi original |
|---|---:|---:|
| Probabilidad media de permanecer en silencio (`PAD`) | 0.786 | 0.786 |
| Proporcion de frames de palabra | 12.1% | 12.2% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (16B) se estima que en precision completa (FP16/BF16) requeriria aproximadamente 32 GB de VRAM, aunque este dato no esta confirmado por el autor.
- GPU recomendadas: no disponible. Por tamano, probablemente A100 40GB/80GB o H100 para precision completa.
- Cabe en GPU consumer: no disponible; en cuantizacion 4-bit podria caber en GPUs de 24 GB (RTX 4090), pero no hay datos confirmados.
- Opciones de despliegue: el modelo no puede cargarse con `from_pretrained`; requiere el codigo de entrenamiento de PolyPlex y el modelo base ensamblado. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Full-duplex | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PolyPlex-16B-Base-Duplex-KE | 16B | no disponible | Si | ko, en | polyplex-components | Checkpoint de entrenamiento |
| Moshi original (Kyutai) | no disponible | no disponible | Si | en | CC-BY-4.0 (moshika) | Modelo empaquetado |
| PolyPlex-16B-Base-Dense | 16B | no disponible | no disponible | no disponible | no disponible | Modelo base |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El coreano se aprendio a partir de texto con audio silencioso; el modelo no ha sido entrenado con voz coreana.
- Las conversaciones generadas no han sido evaluadas.
- Es un checkpoint de entrenamiento, no un modelo empaquetado: `checkpoint-500/` contiene parametros y estado del optimizador, y no puede cargarse con `from_pretrained`.
- Requiere el codigo de entrenamiento de PolyPlex y el modelo base ensamblado para su uso.
- Licencia `polyplex-components` (other) con componentes bajo CC-BY-4.0 (moshika) y Apache-2.0 (Qwen3-8B); es necesario revisar las restricciones de uso comercial de cada componente.
- El soporte multilingue se limita a coreano e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Duplex-KE
- Modelo base: https://huggingface.co/RetentionLabs/PolyPlex-16B-Base-Dense
- Dataset de pares ingleses: https://huggingface.co/datasets/RetentionLabs/polyplex-moshi-pairs
