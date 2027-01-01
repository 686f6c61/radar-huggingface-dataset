# rubenfb23/bretema-v13a-minigolfo-s101

## Resumen

Brétema v13a es un fine-tune de tipo mixture-of-experts (MoE) publicado por rubenfb23 sobre el modelo GolfoUltra v8 de ikergarcia1996 (checkpoint posthoc-s101). Según la model card, los cinco ficheros de pesos son los originales del modelo base y la modificación se limita a una ruta adicional: un corte gradual que conserva catorce candidatos y aporta el 30 % de la probabilidad final, mientras que el resto de la probabilidad corresponde a las seis rutas originales. El resultado es un modelo orientado a generación de texto en lenguas ibéricas (español, catalán, gallego y euskera).

Su relevancia radica en que ejemplifica el ecosistema de modelos MoE pequeños y ajustados para lenguas cooficiales peninsulares, con un repositorio de 53,1 GB en safetensors y licencia Apache 2.0. La arquitectura declarada es mixture-of-experts con código personalizado (`minigolfo`, `custom_code`), aunque la información disponible no detalla el número exacto de parámetros totales ni activos, ni la longitud de contexto máxima.

El proceso de carga incluye una comprobación de integridad del dataset de entrenamiento (hash SHA-256 del primer archivo en la revisión `afaac338583a34e7437504a26f2bfb12f7424285`), por lo que su uso en producción requiere revisar el código en un entorno aislado sin red antes de instanciarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE), código personalizado (`custom_code`, `minigolfo`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se declara MoE, pero no se indica cuántos se activan por token) |
| Longitud de contexto | no disponible (evaluación con `max_length=1000` y lote 1) |
| Tipos de cuantizacion | no disponible (repo en safetensors de precisión original; evaluación en FP32) |
| Idiomas soportados | es, ca, gl, eu (español, catalán, gallego, euskera) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cinco ficheros de pesos) |

## Arquitectura y entrenamiento

Se trata de una modificación sobre GolfoUltra v8 (checkpoint `Iker/golfo-ultra-v8-posthoc-s101`). La model card indica que los cinco ficheros de pesos son los originales del modelo base y que el último corte añade una ruta gradual que conserva catorce candidatos y aporta el 30 % de la probabilidad final; el 70 % restante proviene de las seis rutas originales. La etiqueta `mixture-of-experts` confirma el paradigma MoE, y `custom_code` señala que requiere `trust_remote_code` con implementación propia incluida en el repositorio.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF, DPO o instrucción conversacional. El dataset asociado es `rubenfb23/parametro-golfo-train`, cuyas características no se describen. La evaluación declarada se realizó con transformers 4.57.6, FP32, `prefix_token_id=1`, `max_length=1000` y lote 1.

## Capacidades

- Generación de texto en español, catalán, gallego y euskera.
- Modelado autoregresivo con etiquetas de control de prefijo (`prefix_token_id=1` según la evaluación).
- Inferencia con código personalizado del repositorio (`minigolfo`), en cinco ficheros de pesos safetensors.
- Ruta adicional en el espacio de probabilidad de mezcla que preserva catorce candidatos y aporta el 30 % de la probabilidad final.
- Comprobación de integridad del prefijo del dataset mediante SHA-256 durante la carga.
- Soporte de `endpoints_compatible` declarado en las etiquetas del repositorio.
- Tool calling, agentes, visión, audio, matemáticas o razonamiento avanzado: no disponible en la información publicada.
- Modo de razonamiento con etiquetas think: no disponible.

## Casos de uso

- Generación de texto en español y lenguas cooficiales: el modelo cubre `es`, `ca`, `gl` y `eu`, por lo que puede aplicarse a redacción de avisos administrativos, cartelería o comunicaciones oficiales multilingües de una misma organización con un único checkpoint.
- Fine-tune sobre modelos de tamaño contenido en entornos con recursos moderados: al declararse MoE y acompañarse de un repo de 53,1 GB, es candidato a ajustes posteriores (SFT/DPO) por equipos que necesiten cobertura bilingüe o multilingüe peninsular.
- Evaluación e investigación de métodos de mezcla de rutas en MoE: la innovación descrita (ruta gradual con catorce candidatos y peso del 30 %) permite comparar variantes de enrutado y calibración de probabilidades sobre el mismo modelo base.
- Prototipado de entornos de generación de texto con código personalizado en transformers: útil para experimentar con `trust_remote_code` y pipelines de evaluación fijadas a versiones concretas (transformers 4.57.6, FP32, lote 1).
- Traducción y adaptación terminológica entre español y catalán, gallego o euskera: la cobertura simultánea de las cuatro lenguas permite experimentar con tareas de reescritura o explicación terminológica en una sola arquitectura.
- Investigación de reproducibilidad: la comprobación SHA-256 del prefijo del dataset oficial en una revisión concreta (`afaac338583a34e7437504a26f2bfb12f7424285`) facilita reproducir entornos de evaluación verificando la integridad de los datos de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 53,1 GB en safetensors, lo que implica al menos 54-60 GB de almacenamiento local para los pesos y la caché de carga.
- VRAM estimada en FP32: aproximadamente 106 GB (el doble del tamaño de los pesos), lo que descarta GPUs de consumo para inferencia en precisión completa.
- VRAM estimada en BF16/FP16: alrededor de 27-30 GB, ajustable en A40, L40S, A100 40/80 GB, H100 o dos RTX 4090 (24 GB) si el modelo se reparte entre GPUs.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o A40 como opciones seguras para BF16; RTX 4090 viable solo con cuantización o sharding en dos GPUs.
- Opciones de despliegue: `transformers` con `trust_remote_code` es el único camino documentado; vLLM, llama.cpp, Ollama y TGI no están confirmados en la información disponible, ya que el modelo requiere código personalizado y el plain GGUF no está publicado.
- Latencia y throughput: no disponible; la única indicación de la model card es que la evaluación se hizo en lote 1 y con `max_length=1000` sin cuantizar.

## Comparativa con modelos similares

No disponible en la información publicada; el único punto de comparación mencionado es su modelo base, `Iker/golfo-ultra-v8-posthoc-s101`.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Brétema v13a | no disponible (MoE) | no disponible | apache-2.0 | Hugging Face |
| GolfoUltra v8 (posthoc-s101) | no disponible | no disponible | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- La carga ejecuta código personalizado (`custom_code`, `minigolfo`): la propia model card recomienda revisar el código antes de cargar el corte en un entorno aislado sin red.
- La inferencia comprueba el SHA-256 del prefijo del dataset `rubenfb23/parametro-golfo-train` en la revisión `afaac338583a34e7437504a26f2bfb12f7424285`; sin ese acceso, la carga podría fallar.
- Evaluación declarada con `max_length=1000` y lote 1: no hay evidencia de comportamiento fiable en contextos más largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validación externa de la comunidad ni protocolo de evaluación independiente publicado.
- No hay resultados de benchmarks publicados, por lo que no puede compararse su calidad con el modelo base ni con alternativas de la misma categoría.
- Cobertura lingüística limitada a es/ca/gl/eu; no se declara soporte para inglés ni para lenguas con alta presencia de recursos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y su NOTICE deben revisarse por si imponen condiciones adicionales en la cadena de atribución.
- Riesgo de alucinación no evaluado; no se publican datos de filtrado, alineación ni datasets de preferencias para ninguna de las lenguas cubiertas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rubenfb23/bretema-v13a-minigolfo-s101
- Modelo base (GolfoUltra v8): https://huggingface.co/Iker/golfo-ultra-v8-posthoc-s101
- Revisión concreta del modelo base: https://huggingface.co/Iker/golfo-ultra-v8-posthoc-s101/tree/0605821d746e659a976eab897a96a9699d34849a
- Dataset de entrenamiento: https://huggingface.co/datasets/rubenfb23/parametro-golfo-train
- Paper, blog, repositorio de código y demo: no disponibles.
