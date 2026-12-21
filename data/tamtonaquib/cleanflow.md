# tamtonaquib/cleanflow

## Resumen

cleanflow es un clasificador de tráfico QUIC cifrado desarrollado por el usuario tamtonaquib y publicado en Hugging Face bajo licencia MIT. Se trata de una red neuronal convolucional unidimensional (1D-CNN) de aproximadamente 75.000 parámetros, distribuida en formato ONNX, que clasifica flujos QUIC sin utilizar el payload: solo emplea metadatos de los primeros 30 paquetes (tamaño de payload de transporte, dirección e intervalo entre paquetes).

El modelo resuelve un problema clásico de seguridad y análisis de red: identificar la aplicación de origen de tráfico cifrado sin inspección profunda de paquetes (DPI). Al no usar direcciones IP, puertos, SNI, ASN, JA3 ni marcas temporales, evita depender de identificadores que se degradan con el cifrado o la evolución de la red. Su relevancia actual radica en que sirve como línea base reproducible y honesta para estudiar deriva temporal (temporal drift) y rechazo de tráfico desconocido (open-set rejection), un área donde los modelos suelen reportar resultados poco realistas.

El modelo se entrenó sobre el conjunto CESNET-QUIC22 (tamaño XS) con 10 aplicaciones conocidas y se evaluó en semanas temporales posteriores para medir su robustez. El propio autor advierte que no es un estado del arte y que no debe usarse como único control de seguridad.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | 1D-CNN (TinyCNN) |
| Parámetros totales | ~75.000 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 30 paquetes × 4 canales (`[batch, 4, 30]`) |
| Tipos de cuantización | no disponible (formato ONNX) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La arquitectura es una CNN unidimensional pequeña (TinyCNN) que procesa un tensor float32 de forma `[batch, 4, 30]`. Los cuatro canales de entrada son: tamaño de payload normalizado como `log1p(size)/log1p(65535)`, intervalo entre paquetes normalizado como `log1p(ipt_ms)/log1p(60000)`, dirección del paquete y máscara de validez. La salida son logits para 10 clases de aplicación conocidas; un JSON de metadatos incluye la lista de clases y un umbral de confianza calibrado en validación para marcar tráfico desconocido con una cobertura del 90%.

El entrenamiento utilizó el dataset CESNET-QUIC22 (slice `XS`) accedido mediante `cesnet-datazoo`. Se fijaron 10 aplicaciones conocidas (instagram, google-play, youtube, snapchat, spotify, discord, microsoft-outlook, google-translate, google-calendar y google-docs) y las 95 aplicaciones restantes se trataron como desconocidas para evaluar open-set. La semana de entrenamiento fue `W-2022-44` con 200.000 flujos, la validación 25.000 flujos y el test temporal las semanas `W-2022-45`, `W-2022-46` y `W-2022-47` (25.000 flujos conocidos y 10.000 desconocidos en cada una). No se menciona uso de RLHF ni DPO, dado que no es un modelo generativo.

## Capacidades

- Clasificación de flujos QUIC cifrados en 10 clases de aplicación usando solo metadatos de los primeros 30 paquetes.
- Extracción de características libre de payload: no requiere bytes de aplicación, IP, puertos, SNI, ASN, JA3 ni timestamps.
- Detección de tráfico desconocido mediante umbral de confianza calibrado en validación (cobertura del 90% sobre flujos conocidos).
- Entrada fija de tensor float32 `[batch, 4, 30]` con canales normalizados de tamaño, intervalo, dirección y máscara.
- Salida de logits multiclase más metadatos JSON con la lista de clases y el umbral.
- Inferencia en formato ONNX, portable a distintos runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Análisis offline de capturas PCAP QUIC sanitizadas: el modelo procesa flujos extraídos de capturas pequeñas y clasifica la aplicación de origen sin inspeccionar el payload, lo que permite auditar tráfico en entornos donde el contenido está cifrado o es sensible.
- Línea base reproducible para investigación en clasificación de tráfico: al ser un modelo pequeño (~75k parámetros) con splits temporales documentados, sirve para comparar técnicas de deriva temporal y open-set rejection en trabajos académicos.
- Docencia en seguridad de redes: su tamaño reducido y la ausencia de dependencias de payload lo hacen adecuado para explicar cómo se construyen clasificadores de tráfico cifrado y por qué los resultados cerrados no garantizan generalización.
- Detección preliminar de aplicaciones en puntos de observación sin DPI: en despliegues donde no se puede inspeccionar contenido, el modelo puede etiquetar flujos QUIC como señal auxiliar, siempre combinado con otros controles.
- Estudio de deriva temporal: las métricas por semana (`W-2022-45` a `W-2022-47`) permiten evaluar cómo evoluciona la precisión cuando el tráfico cambia con el tiempo, útil para diseñar estrategias de reentrenamiento.
- Filtrado de tráfico desconocido en pipelines de análisis: el umbral calibrado permite separar flujos de aplicaciones conocidas (con alta precisión condicional) de flujos que conviene escalar a revisión humana o a otro clasificador.
- Integración en prototipos ONNX: al estar en formato ONNX, puede embeberse en servicios de análisis de red ligeros con runtimes como ONNX Runtime sin dependencias de frameworks pesados.

## Benchmarks y rendimiento

Precisión en mundo cerrado sobre aplicaciones conocidas:

| Semana | TinyCNN (este modelo) | LightGBM baseline | TinyTransformer |
|---|---|---|---|
| W-2022-45 | 94,76% | 94,24% | 92,16% |
| W-2022-46 | 94,18% | 91,60% | 92,90% |
| W-2022-47 | 93,86% | 90,46% | 92,40% |

Open-set (AUROC de confianza conocido vs desconocido): 0,729 / 0,726 / 0,727 en las tres semanas de test. Con un umbral de validación que busca un 90% de cobertura de conocidos, la precisión de los conocidos aceptados es del 98,7–99,0%, mientras que el rechazo de desconocidos ronda el 46%. El autor señala el rechazo open-set como una limitación conocida de esta línea base pequeña.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~75.000 parámetros en ONNX el modelo ocupa del orden de cientos de kilobytes, por lo que cabe en CPU y en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU (incluidas RTX 4090, A100 o H100) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer e incluso en dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime (CPU/GPU), y cualquier runtime compatible con ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Rendimiento (W-2022-45/46/47) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cleanflow (TinyCNN) | ~75.000 | 30 paquetes × 4 canales | 94,76% / 94,18% / 93,86% | MIT | Hugging Face (ONNX) |
| LightGBM baseline | no disponible | mismas características | 94,24% / 91,60% / 90,46% | no disponible | referencia en la model card |
| TinyTransformer | no disponible | mismas características | 92,16% / 92,90% / 92,40% | no disponible | referencia en la model card |

Los dos modelos de comparación son líneas base citadas por el propio autor en la model card; no se dispone de sus pesos ni de especificaciones adicionales.

## Limitaciones y advertencias

- Estudio a pequeña escala: slice `XS` de CESNET-QUIC22, solo las 10 aplicaciones principales y muestras limitadas; los resultados no son extrapolables a redes arbitrarias.
- Solo QUIC: no se garantiza generalización a otros protocolos ni a redes con características distintas a las del dataset de entrenamiento.
- Techo de precisión real por usar características libres de payload; se espera deriva temporal con el paso del tiempo.
- El rechazo de tráfico desconocido está calibrado sobre flujos conocidos de validación y no constituye una garantía; el rechazo de desconocidos es de aproximadamente el 46% con el umbral de 90% de cobertura.
- No debe usarse como único control de seguridad, según advierte el propio autor.
- No es un modelo de lenguaje: no tiene capacidades de generación, razonamiento, código, visión ni multilingües.
- Licencia MIT para el código; el dataset CESNET-QUIC22 tiene su propia atribución y cita obligatoria (Luxemburk et al., 2023, DOI: 10.1016/j.dib.2023.108888).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tamtonaquib/cleanflow
- Dataset CESNET-QUIC22 (cita): Luxemburk, J., Hynek, K., Cejka, T., Lukacovic, A., Siska, P. (2023). CESNET-QUIC22: A large one-month QUIC network traffic dataset from backbone lines. Data in Brief. DOI: 10.1016/j.dib.2023.108888
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
