# Outsider69/zils-lite-v2

## Resumen

Zils-lite-v2 (etiquetado internamente como «Zils d3-lite Soup Body v2») es un fine-tune de tipo *soup* derivado del modelo base `zils-ai/z3-lite-weekly` (versión `2026-w53`), publicado por el usuario Outsider69 en Hugging Face. Se trata de un modelo de aproximadamente 853 millones de parámetros (según los metadatos del Hub) almacenado en formato safetensors, con un repositorio de 1,7 GB, lo que concuerda con pesos en precisión bf16/fp16.

Su propósito declarado es servir como «soup body» dentro del pool `d3-lite` de la competición/subred SN127 Zils, es decir, un checkpoint candidato para ser mezclado o evaluado en dicho entorno. La etiqueta `qwen3_5` sugiere que la arquitectura subyacente es una variante de la familia Qwen, aunque la model card no lo detalla, y el tag `custom_code` implica que la carga requiere código personalizado (no basta con `transformers` estándar).

Es relevante ahora únicamente como artefacto experimental recién publicado (31 de diciembre de 2026), con cero descargas y cero likes, y sin documentación técnica sustantiva. Para un desarrollador o investigador, la ficha debe leerse como un registro de disponibilidad y licencia más que como una evaluación de capacidades, ya que no existe información verificable sobre entrenamiento, benchmarks o rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; etiqueta de familia `qwen3_5` y `custom_code` |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura más allá de las etiquetas `qwen3_5`, `zils` y `d3-lite`, y de la indicación de que se requiere `custom_code` para su carga. Por la convención de nombres y el tamaño de ~853 M de parámetros, es plausible que se trate de un transformer decodificador similar a un Qwen de escala pequeña, pero no hay confirmación documental. El origen es un fine-tune de `zils-ai/z3-lite-weekly` (marcado como `2026-w53`), y el término «soup» indica que el checkpoint probablemente se ha producido mediante *model souping* o mezcla de pesos de variantes del modelo base, práctica habitual en pools de competición.

No se aportan datos sobre número de tokens de entrenamiento, composición del dataset, métodos de alineamiento (RLHF, DPO, etc.), ni innovaciones técnicas como decodificación especulativa o atención lineal. Cualquier afirmación al respecto sería especulativa y no debe asumirse en producción.

## Capacidades

- Generación de texto: capacidad esperable por ser un modelo de lenguaje causal, pero no documentada por el autor.
- Razonamiento, código, matemáticas o multilingüismo: no disponibles como capacidades verificadas; no hay información en la model card.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles (sin etiquetas ni mención).
- Modo de razonamiento con etiquetas think: no se menciona en la información disponible.

## Casos de uso

- Evaluación en el pool SN127 Zils `d3-lite`: el modelo se publica explícitamente como miembro del pool de *soup*, por lo que su uso principal es someterse a las métricas de dicha competición y comparar su comportamiento con el checkpoint base `z3-lite-weekly`.
- Mezcla de pesos (*model soup*) experimental: al ser un fine-tune del modelo base, puede servir como componente en pipelines de promediado de checkpoints para explorar variantes de la familia Zils.
- Pruebas de integración de `custom_code` en `transformers`: útil para validar que el código personalizado del repositorio carga correctamente antes de integrarlo en un entorno de inferencia.
- Reproducción de experimentos de la comunidad: el checkpoint permite replicar el estado exacto (`2026-w53`) del pool y auditar diferencias frente al modelo base.
- Inferencia local de bajo coste: con ~853 M de parámetros en safetensors ocupa ~1,7 GB, por lo que puede cargarse en GPUs de consumo si el código personalizado lo permite; su uso sería tareas generativas simples no críticas.
- Prototipado docente o de investigación sobre fine-tuning ligero: adecuado como ejemplo de modelo pequeño con licencia permisiva para estudiar la cadena de derivación (modelo base → fine-tune → soup).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB para pesos en bf16/fp16 (tamaño del repo). En cuantización de 8 bits rondaría ~0,9 GB y en 4 bits ~0,5 GB, aunque no se distribuyen cuantizaciones oficiales; la estimación es orientativa según el número de parámetros.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM efectiva (RTX 3060, RTX 4090, A10, A100, H100) podría alojarlo por tamaño; la compatibilidad real depende del `custom_code` del modelo, no del tamaño.
- Cabe en GPU de consumo: sí, por tamaño (por ejemplo RTX 3050, 3060, 4060 u similar con ≥4 GB), siempre que se resuelva la carga con código personalizado.
- Opciones de despliegue: no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no se publican pesos GGUF y se requiere `custom_code`. La vía esperada es `transformers` con `trust_remote_code=True` y el código del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Outsider69/zils-lite-v2 | ~853 M | No disponible | Sin benchmarks | Apache-2.0 | Hugging Face, 0 descargas, requiere `custom_code` |
| zils-ai/z3-lite-weekly | No disponible | No disponible | No disponible | No disponible en esta ficha | Modelo base referenciado; disponible en el Hub |
| Modelos Qwen de ~0,5-1,5 B | Variable | Variable | Benchmarks publicados por terceros | Apche-2.0 en varias variantes | Ampliamente disponibles; comparación indicativa |

La única comparación sólida aportada es frente al modelo base `zils-ai/z3-lite-weekly`, del que este checkpoint deriva. No hay información suficiente para comparar rendimiento, contexto o idiomas con alternativas. Cualquier comparativa numérica con modelos Qwen pequeños sería no verificada y no se incluye.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: sin benchmarks, sin datos de entrenamiento ni de idiomas, lo que impide validar calidad o comportamientos esperados.
- Riesgo de alucinación no evaluado: no hay mediciones de fiabilidad; en un modelo de ~853 M este riesgo puede ser alto en tareas de razonamiento complejo.
- Licencia Apache-2.0: permisiva para uso comercial, pero conviene revisar la licencia y condiciones del modelo base `zils-ai/z3-lite-weekly` por si impone restricciones adicionales derivadas.
- Dependencia de `custom_code`: obliga a ejecutar código del repositorio (`trust_remote_code`), lo que implica un riesgo de seguridad y compatibilidad en producción.
- Contexto máximo desconocido: no se puede diseñar un caso de uso con ventana larga.
- Idiomas no declarados: no hay garantía de multilingüismo ni de calidad en castellano.
- Estado del artefacto: 0 descargas y 0 likes en el momento de la ficha; es un checkpoint experimental recién publicado, sin validación comunitaria.
- Modelo «soup»: si se ha producido por mezcla de pesos, puede presentar degradaciones no evidentes en tareas específicas respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Outsider69/zils-lite-v2
- Modelo base: https://huggingface.co/zils-ai/z3-lite-weekly
- Paper, blog, repositorio o demo adicionales: no disponibles en la información proporcionada.
