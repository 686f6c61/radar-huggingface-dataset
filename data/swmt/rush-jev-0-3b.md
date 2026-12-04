# swmt/Rush-Jev-0.3B

## Resumen

Rush-Jev-0.3B es un modelo de 0,3 mil millones de parámetros especializado en convertir audio de voz en una decisión discreta de 10 clases (speech-to-decision), desarrollado por el usuario swmt como parte de la familia Rush. No es un modelo de diálogo hablado: su función es mapear una entrada de audio a una de diez decisiones, lo que lo orienta a tareas de enrutamiento, clasificación de intención o control en entornos de baja latencia. Emplea una variante arquitectónica denominada DualFFN residual sobre el backbone de texto MNN-Pocket-0.3B de Alibaba (equipo MNN, Taobao y Tmall Group).

El modelo es relevante por su orientación a edge computing: el autor reporta una latencia P50 de 110,4 ms para las diez decisiones en una RTX 4090 de consumo, con una precisión del 96,00 % y un consumo de 1,17 GB de VRAM. Estas cifras, que el propio autor indica que deben reproducirse de forma independiente, sitúan al modelo en un rango de latencia comparable a las cifras de GPU de centro de datos de DuplexJev, pero con requisitos de memoria mucho menores.

Es importante señalar que la página de Hugging Face reserva el nombre público del modelo dentro de la familia Rush v0.1 y que los pesos entrenados no están subidos todavía. El código del proyecto está disponible en el repositorio de GitHub del autor. La licencia es Apache 2.0, tanto para este modelo como para el backbone base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con DualFFN residual (speech-to-decision) sobre backbone MNN-Pocket-0.3B |
| Parametros totales | 0,3B (aproximadamente 300 millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos no publicados) |

## Arquitectura y entrenamiento

Rush-Jev-0.3B se construye sobre el backbone de texto MNN-Pocket-0.3B del equipo MNN de Alibaba, un modelo de 0,3B parámetros con licencia Apache 2.0 y documentado en el informe técnico arXiv:2611.12311. Sobre esa base, el autor aplica una arquitectura denominada DualFFN residual para mapear representaciones de audio a una salida de decisión de 10 vías. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacada es la propia formulación speech-to-decision: en lugar de generar texto o diálogo, el modelo produce directamente una de diez decisiones a partir de la señal de voz, lo que reduce la latencia de extremo a extremo. El autor menciona que la familia Rush incluye también modelos de diálogo hablado full-duplex (Rush-0.3B y Rush-0.8B) y una variante de 0,8B de este mismo modelo de decisión, aunque ninguno de ellos tiene pesos publicados en el momento de redactar esta ficha. No se dispone de información sobre el esquema de decodificación, la estrategia de atención ni los detalles del preprocesado de audio.

## Capacidades

- Clasificación de voz en 10 decisiones discretas (speech-to-decision) a partir de audio de entrada.
- Inferencia de baja latencia orientada a entornos edge y de consumo.
- Soporte de los idiomas inglés (en) y chino (zh) según los metadatos de la model card.
- No es un modelo de diálogo hablado ni un sustituto directo de Rush-0.3B, según advierte explícitamente el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión, audio generativo o modo thinking: no disponibles.

## Casos de uso

- Enrutamiento de intenciones en asistentes de voz: el modelo puede clasificar una locución corta en una de diez categorías de intención para derivar la petición al servicio adecuado, con una latencia P50 reportada de 110,4 ms que permite respuestas casi interactivas.
- Detección de comandos de voz en dispositivos edge: al requerir 1,17 GB de VRAM en una RTX 4090, el modelo es candidato para integrarse en equipos con GPU de consumo o en estaciones locales que necesiten clasificar comandos sin enviar audio a la nube.
- Moderación o triaje de audio en tiempo real: la salida de 10 clases permite etiquetar flujos de audio entrantes (por ejemplo, para separar consultas válidas de ruido o contenido no deseado) antes de pasarlos a un modelo mayor.
- Control por voz en interfaces de usuario: mapear una locución a una de diez acciones discretas (navegación, confirmación, cancelación, etc.) en aplicaciones de manos libres.
- Prefiltrado en pipelines de diálogo full-duplex: usar la decisión rápida del modelo como etapa previa que active o descarte el modelo de diálogo completo (Rush-0.3B) según la clase detectada, reduciendo el coste computacional.
- Investigación en modelos de decisión sobre audio: servir como punto de partida reproducible (código abierto en GitHub) para experimentar con la arquitectura DualFFN residual en tareas de clasificación de voz.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son mediciones del verificador del proyecto, que el autor indica que deben reproducirse de forma independiente:

| Metrica | Valor | Entorno |
|---|---|---|
| Precision (10 clases) | 96,00 % | Verificador del proyecto |
| Latencia P50 (10 decisiones) | 110,4 ms | RTX 4090 de consumo |
| VRAM utilizada | 1,17 GB | RTX 4090 de consumo |

El autor compara cualitativamente estas cifras con las de DuplexJev en GPU de centro de datos (incluida una línea de "10 decisiones en 92 ms" en una H200), pero aclara que no es una afirmación de superar a la H200. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,17 GB según la medición del autor en una RTX 4090.
- GPU recomendadas: RTX 4090 de consumo según la medición publicada; no hay datos para A100, H100 u otras GPU.
- Cabe en GPU de consumo: sí, según la cifra de 1,17 GB reportada (compatible con tarjetas de gama media con suficiente memoria).
- Opciones de despliegue: no disponible; el código del proyecto está en el repositorio de GitHub del autor.
- Latencia y throughput: latencia P50 de 110,4 ms para las diez decisiones en RTX 4090; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rush-Jev-0.3B | 0,3B | no disponible | 96,00 % de precisión, P50 110,4 ms en RTX 4090 (medición del autor) | Apache 2.0 | Pesos no publicados; código en GitHub |
| Rush-0.3B | 0,3B | no disponible | no disponible | no disponible | Modelo de diálogo full-duplex de la misma familia; pesos no confirmados |
| DuplexJev | no disponible | no disponible | 10 decisiones en 92 ms en H200 (cifra oficial citada por el autor) | no disponible | Referencia externa citada en la model card |
| MNN-Pocket-0.3B | 0,3B | no disponible | no disponible | Apache 2.0 | Backbone base, disponible en Hugging Face |

La comparación con DuplexJev es únicamente cualitativa y procede de la propia model card; no se dispone de una evaluación independiente que permita equiparar ambos modelos.

## Limitaciones y advertencias

- Los pesos entrenados no están subidos a Hugging Face; la página solo reserva el nombre público del modelo. No es utilizable en producción en el momento de redactar esta ficha.
- Las métricas de latencia y precisión proceden del verificador del propio proyecto y no han sido reproducidas de forma independiente.
- El modelo no es un sustituto directo de Rush-0.3B ni un modelo de diálogo hablado; usarlo como tal produciría resultados incorrectos.
- Idiomas limitados a inglés y chino según los metadatos; no hay información sobre otros idiomas.
- No se detallan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados no es posible ejercer ese derecho todavía.
- No hay información sobre cuantizaciones, formatos de pesos ni herramientas de despliegue, lo que dificulta planificar una integración en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/swmt/Rush-Jev-0.3B
- Colección de la familia Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-0.3B (diálogo full-duplex): https://huggingface.co/swmt/Rush-0.3B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-Jev-0.8B: https://huggingface.co/swmt/Rush-Jev-0.8B
- Modelo base MNN-Pocket-0.3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B
- Informe técnico de MNN-Pocket-0.3B: https://arxiv.org/abs/2611.12311
- Repositorio de código: https://github.com/Shiyao-Huang/rush
