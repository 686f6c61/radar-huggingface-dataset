# wearewaiv/phaet

## Resumen

PHAET es un encoder de visión especializado en imagen patológica, desarrollado por el equipo de wearewaiv como un ajuste fino (finetune) del modelo base `owkin/phikon-v2`. Se distribuye a través de Hugging Face bajo acceso restringido y está diseñado para la extracción de características de imágenes histopatológicas, una tarea fundamental en pipelines de análisis computacional de patología digital.

El modelo cuenta con aproximadamente 303 millones de parámetros y se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que su arquitectura requiere módulos adicionales para su carga en `transformers`. Su relevancia radica en que reutiliza un encoder de patología ya validado (Phikon-v2 de Owkin) y lo adapta a un caso de uso concreto, lo que reduce el coste de entrenamiento frente a un modelo desde cero.

La información pública disponible es limitada: no se detallan los datos de entrenamiento, los idiomas soportados ni los resultados de benchmarks. Esta ficha recoge únicamente lo que consta en los metadatos del Hub y marca explícitamente como "no disponible" todo aquello que no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión (finetuned_encoder), basado en `owkin/phikon-v2`; requiere `custom_code` |
| Parametros totales | 303.351.808 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PHAET es un encoder de visión ajustado a partir de `owkin/phikon-v2`, un modelo de la familia Phikon desarrollado por Owkin para representación de imágenes de patología. La etiqueta `finetuned_encoder` y el pipeline `image-feature-extraction` indican que su función principal es transformar imágenes histopatológicas en vectores de características (embeddings) de alta dimensión, no generar texto ni realizar clasificación directa.

No se ha publicado información sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, el régimen de ajuste (supervisado, contrastivo, etc.) ni si se emplearon técnicas de alineación como RLHF o DPO, que por otra parte no son habituales en encoders de visión. Tampoco consta ninguna innovación técnica destacable más allá de la herencia del backbone Phikon-v2. El uso de `custom_code` sugiere que la arquitectura o la cabeza de extracción de características no son estándar y requieren cargar código remoto con `trust_remote_code=True`.

## Capacidades

- Extracción de características (embeddings) de imágenes de patología para tareas downstream como recuperación, clustering o clasificación.
- Representación de imágenes histopatológicas en el espacio latente aprendido por el backbone Phikon-v2.
- Integración en pipelines de `transformers` mediante `custom_code`.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado capacidad multilingüe (es un modelo de visión sin componente de lenguaje).
- No se ha documentado modo de razonamiento (thinking), visión generalista, audio ni otras modalidades.

## Casos de uso

- Recuperación de imágenes patológicas similares: los embeddings generados permiten construir índices vectoriales para buscar casos histológicamente parecidos en un archivo hospitalario, útil para segundas opiniones o docencia.
- Clasificación débilmente supervisada de tejidos: los vectores de características pueden alimentar un clasificador ligero (regresión logística, MLP) entrenado con etiquetas a nivel de diapositiva, reduciendo la necesidad de anotación a nivel de píxel.
- Agrupamiento no supervisado de diapositivas: el clustering sobre los embeddings permite descubrir subtipos morfológicos o detectar lotes con deriva de coloración en control de calidad.
- Búsqueda de casos índice en estudios de cohorte: para investigación retrospectiva, los embeddings permiten seleccionar diapositivas candidatas antes de una revisión manual costosa.
- Preprocesado para modelos de múltiples instancias (MIL): PHAET actúa como extractor de parches que alimenta una cabeza MIL para predicción de biomarcadores o pronóstico.
- Detección de artefactos y control de calidad: la distancia entre embeddings de una misma muestra puede señalar diapositivas mal escaneadas o teñidas de forma anómala antes de entrar en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB solo de pesos, más activaciones y memoria de trabajo; en torno a 2-3 GB para lotes pequeños de parches.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB de pesos, con margen para activaciones según el tamaño de lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; A100, H100 o L4 para procesamiento por lotes a gran escala de diapositivas completas.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, siempre que se use fp16 o cuantización.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requisito por el `custom_code`); no consta soporte verificado en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo de lenguaje.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wearewaiv/phaet | 303 M | No disponible | Extracción de características de patología | other (acceso restringido) | Hugging Face, gated |
| owkin/phikon-v2 | No disponible en esta ficha | No disponible | Extracción de características de patología | No disponible en esta ficha | Hugging Face |
| Otros encoders de patología (p. ej. UNI, CONCH) | No disponible en esta ficha | No disponible | Extracción de características de patología | No disponible en esta ficha | No disponible en esta ficha |

La comparativa se limita al modelo base declarado (`owkin/phikon-v2`), del que PHAET es un ajuste fino. No se dispone de datos verificados de los demás encoders de patología en la información proporcionada, por lo que no se incluyen cifras que no consten.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste fino de un encoder de patología, hereda los sesgos del dataset de entrenamiento de Phikon-v2, que no se detalla.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir representaciones poco fiables en dominios histológicos alejados de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no hay ventana de contexto ni componente lingüístico; la limitación real es la resolución y el tipo de tinción de las imágenes de entrada, no documentada.
- Restricciones de licencia: licencia `other` con acceso restringido (gated); es obligatorio aceptar las condiciones en Hugging Face antes de descargar, y el uso comercial debe verificarse en los términos del autor.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código remoto y debe revisarse por seguridad; no consta soporte en servidores de inferencia estándar para modelos de lenguaje; el número de descargas (83) y likes (2) es bajo, por lo que la validación comunitaria es escasa.
- No se han publicado métricas de rendimiento ni comparativas, lo que dificulta justificar su elección frente al modelo base en un entorno clínico o regulado.

## Enlaces

- Hugging Face: https://huggingface.co/wearewaiv/phaet
- Modelo base: https://huggingface.co/owkin/phikon-v2
- Paper referenciado en los tags (arXiv:2607.22861): https://arxiv.org/abs/2607.22861
