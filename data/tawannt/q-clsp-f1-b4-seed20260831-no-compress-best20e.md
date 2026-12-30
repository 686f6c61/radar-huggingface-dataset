# tawannt/Q-CLSP-F1-B4-Seed20260831-NO-COMPRESS-Best20e

## Resumen

Q-CLSP-F1-B4-Seed20260831-NO-COMPRESS-Best20e es un checkpoint publicado por el usuario tawannt en Hugging Face el 23 de diciembre de 2026, con una actualización el 30 de diciembre de 2026. El identificador sugiere un experimento de la familia Q-CLSP (prefijo Q, variante F1, batch 4, semilla 20260831, sin compresión y mejor época en la iteración 20), pero la model card no está disponible en la información proporcionada, por lo que no se puede confirmar el propósito declarado del modelo. El repositorio declara 738.821.028 parámetros en los metadatos del Hub y un tamaño de 3,0 GB.

El modelo se distribuye en formato safetensors con código personalizado (`custom_code`), lo que implica que la arquitectura requiere cargar código remoto del repositorio para instanciar el modelo. No se dispone de datos sobre pipeline, licencia, idiomas ni conjunto de entrenamiento. Por su volumen de descargas (24) y ausencia de likes, se trata de un artefacto de investigación reciente y de adopción muy limitada, no de un modelo listo para producción.

Su relevancia actual es acotada: sirve como registro reproducible de un experimento concreto (semilla y configuración fijadas en el nombre) para quien quiera auditar o reproducir esa variante. Cualquier evaluación de capacidades requiere consultar el repositorio y el código personalizado asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `qclsp`, requiere `custom_code`) |
| Parámetros totales | 738.821.028 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 3,0 GB |
| Pipeline declarado | no disponible |
| Fecha de creación | 2026-12-23 |
| Última actualización | 2026-12-30 |
| Descargas | 24 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna más allá de la etiqueta `qclsp` y de la necesidad de `custom_code` para cargar el modelo. El nombre del checkpoint indica una configuración experimental con semilla 20260831, tamaño de batch 4, variante F1 y una ejecución sin compresión ("NO-COMPRESS"), seleccionada como mejor resultado en la época 20 ("Best20e"). No hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO.

Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, arquitecturas híbridas, etc.). El recuento de 738,8 millones de parámetros sitúa al modelo en la franja de los modelos de ~0,7B, pero sin la model card no es posible confirmar si se trata de un transformer denso, una variante con capas recurrentes o un diseño propietario.

## Capacidades

- No se documentan capacidades específicas en la información disponible.
- No hay confirmación de soporte de tool calling o function calling.
- No hay confirmación de capacidades de agente o razonamiento multi-paso.
- No hay confirmación de capacidades multilingües.
- No hay confirmación de modo de razonamiento explícito ni de capacidades de visión o audio.
- El pipeline no está declarado en el Hub, por lo que no se puede asumir generación de texto, clasificación ni otra tarea concreta.

## Casos de uso

Dado que no se dispone de model card ni de pipeline declarado, los casos de uso son hipotéticos y deben validarse contra el código personalizado del repositorio:

- Reproducción de experimentos: el nombre fija semilla, batch y configuración, lo que permite reproducir exactamente esa ejecución en un entorno de investigación.
- Auditoría de checkpoints intermedios: al tratarse de la "mejor época 20", puede usarse para comparar curvas de entrenamiento frente a otras variantes de la misma familia.
- Estudio de código personalizado: el flag `custom_code` obliga a revisar la implementación antes de cargar el modelo, lo que lo convierte en un caso de análisis de seguridad de repositorios.
- Benchmark interno de la familia Q-CLSP: sirve como referencia base para medir si variantes posteriores con compresión mejoran o degradan el rendimiento.
- Pruebas de carga en pipelines de Hugging Face `transformers` con `trust_remote_code=True`, para validar compatibilidad de versiones.
- Evaluación de huella de memoria: con 738,8 M de parámetros y pesos safetensors de ~3 GB, es útil para calibrar requisitos de VRAM en un entorno controlado antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: ~2,96 GB solo de pesos (738,8 M × 4 bytes), más activaciones y KV cache; en la práctica, entre 4 y 6 GB según longitud de contexto.
- VRAM estimada en FP16/BF16: ~1,48 GB de pesos; entre 2 y 4 GB con activaciones.
- VRAM estimada en cuantización de 8 bits: ~0,74 GB de pesos; en 4 bits, ~0,37 GB, siempre que el código personalizado soporte cuantización (no confirmado).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090) debería poder cargar el modelo en FP16; A100 y H100 son innecesarias para este tamaño.
- Compatibilidad con GPU consumer: sí, previsiblemente en todas las RTX con 4 GB o más, sujeto a que el código personalizado no imponga requisitos adicionales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es la vía natural; vLLM, llama.cpp, Ollama y TGI no están confirmados y dependen de que la arquitectura `qclsp` esté soportada por esas herramientas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa fiable con modelos de la misma familia o tamaño. La ausencia de model card, pipeline y benchmarks impide confirmar la categoría del modelo.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Q-CLSP-F1-B4-Seed20260831-NO-COMPRESS-Best20e | 738,8 M | no disponible | no disponible | Hugging Face, safetensors con `custom_code` |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia total de model card: no hay documentación de entrenamiento, datos, sesgos ni evaluación, lo que impide un uso responsable sin auditoría previa.
- Licencia no declarada: no se puede asumir uso comercial; en ausencia de licencia explícita, los derechos de uso quedan sin definir.
- Riesgo de alucinación desconocido: sin benchmarks ni evaluación, no se puede estimar la fiabilidad de las salidas.
- Idiomas no declarados: no se puede garantizar el rendimiento en castellano ni en ningún otro idioma.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas que requieran ventanas largas.
- `custom_code` obligatorio: cargar el modelo implica ejecutar código remoto del repositorio, con el riesgo de seguridad asociado; conviene revisar el código antes de instanciarlo.
- Adopción mínima: 24 descargas y 0 likes indican que el modelo no ha sido validado por la comunidad.
- Nombre de checkpoint de investigación: la nomenclatura (semilla, batch, época) sugiere un artefacto experimental, no un modelo final pulido para producción.
- No se ha confirmado compatibilidad con herramientas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita las opciones de despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tawannt/Q-CLSP-F1-B4-Seed20260831-NO-COMPRESS-Best20e
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
