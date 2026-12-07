# otterjason/cs224n-multitask

## Resumen

`otterjason/cs224n-multitask` es un repositorio experimental que contiene una implementación en PyTorch de DeiT (Data-efficient Image Transformer) configurada para aprendizaje multitarea en escala "xlarge". Lo publica el usuario otterjason, presumiblemente en el contexto del curso CS224N de Stanford, y no procede de un laboratorio con infraestructura de entrenamiento a gran escala. El propio autor indica que el checkpoint incluido es una inicialización válida para pruebas de humo, no un modelo entrenado ni evaluado.

El modelo emplea una arquitectura transformer de visión con atención de tipo grouped query, fusión tensorial de modalidades/tareas, activación mish y normalización RMSNorm. El recuento real de parámetros en el fichero safetensors es de solo 33.088, un valor muy alejado de lo que cabría esperar de una configuración DeiT xlarge (del orden de cientos de millones), lo que sugiere que el checkpoint es un esqueleto mínimo de inicialización más que un modelo funcional completo.

Su relevancia es, por tanto, didáctica y de investigación: sirve como plantilla reproducible para experimentar con arquitecturas multitarea basadas en DeiT, no como modelo listo para producción. No hay benchmarks publicados, ni idiomas declarados, ni pipeline asignado en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeiT (vision transformer) con atencion grouped query, fusion tensorial, activacion mish, normalizacion RMSNorm |
| Parametros totales | 33.088 (segun safetensors; el autor declara escala "xlarge" en la model card, discrepancia no explicada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es un DeiT, es decir, un transformer de visión con destilación, adaptado aquí a un esquema multitarea mediante fusión tensorial y atención grouped query. La configuración declarada incluye activación mish y normalización RMSNorm, elecciones poco habituales en DeiT estándar que apuntan a una implementación personalizada. El repositorio incluye `run.py` como artefacto principal, `config.json` con los ajustes de arquitectura y `training_args.json` con la receta por defecto (optimizador Adam con schedule de warmup lineal).

No hay evidencia de entrenamiento real: el autor afirma explícitamente que el checkpoint es una inicialización para pruebas de humo y que no se reclama ninguna puntuación de benchmark. Tampoco se documentan el volumen de tokens, la composición del dataset ni fases de RLHF o DPO. La carga mediante APIs automáticas genéricas requiere un adaptador explícito, según advierte la propia model card.

## Capacidades

- No hay capacidades verificadas: el checkpoint no ha sido entrenado ni auditado.
- La arquitectura está pensada para tareas de visión (clasificación de imágenes y potencialmente multitarea visión-lenguaje), pero no se documenta ningún comportamiento funcional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (thinking mode, visión, audio): solo la vertiente de visión implícita en DeiT; sin confirmación empírica.

## Casos de uso

- Plantilla didáctica para un curso o proyecto de investigación: sirve para arrancar experimentos con DeiT multitarea sin partir de cero, dado que incluye script, configuración y receta de entrenamiento.
- Pruebas de humo de pipelines de entrenamiento: el checkpoint de inicialización permite validar que el código de carga, el forward pass y el guardado de pesos funcionan antes de lanzar un entrenamiento real.
- Reproducción de experimentos académicos: el repositorio enfatiza código transparente y recetas repetibles, lo que facilita comparar variantes de arquitectura bajo las mismas condiciones.
- Base para ablaciones de arquitectura: al incorporar grouped query attention, fusión tensorial, mish y RMSNorm, permite estudiar el efecto de estas elecciones frente a un DeiT estándar.
- Desarrollo de adaptadores de carga personalizados: útil para quienes necesiten integrar implementaciones no estándar en frameworks de inferencia genéricos.
- Docencia sobre buenas prácticas de evaluación: la model card insiste en evaluar con conjuntos held-out, al menos tres semillas y una línea base de capacidad comparable, lo que lo convierte en un ejemplo de rigor metodológico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor omite deliberadamente cualquier afirmación de rendimiento y califica el checkpoint como no entrenado.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima, dado que el checkpoint real tiene 33.088 parámetros; cabe en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no aplica para el checkpoint actual; para entrenar una configuración DeiT xlarge real harían falta GPUs de datacenter (A100, H100) o varias RTX 4090 con estrategias de paralelismo.
- Cabe en GPU consumer: sí, en cualquier modelo actual (RTX 3060 en adelante), por el tamaño mínimo del fichero.
- Opciones de despliegue: al ser una implementación personalizada, requiere adaptador explícito; no se garantiza compatibilidad directa con vLLM, llama.cpp, Ollama o TGI. La vía prevista es ejecutar `run.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| otterjason/cs224n-multitask | 33.088 (checkpoint) | no disponible | apache-2.0 | Inicialización sin entrenar |
| facebook/deit-base-distilled-patch16-224 | ~87 M | 224 px (visión) | apache-2.0 | Entrenado y evaluado en ImageNet |
| facebook/deit-small-distilled-patch16-224 | ~22 M | 224 px (visión) | apache-2.0 | Entrenado y evaluado en ImageNet |
| google/vit-base-patch16-224 | ~86 M | 224 px (visión) | apache-2.0 | Entrenado y evaluado en ImageNet |

La comparación es orientativa: los modelos de referencia son checkpoints de visión entrenados y con métricas públicas, mientras que este repositorio es una implementación experimental sin entrenamiento. No se dispone de datos de rendimiento comparables.

## Limitaciones y advertencias

- El checkpoint no ha sido entrenado: no produce predicciones útiles fuera de pruebas de humo.
- No hay auditoría de robustez, equidad ni transferencia de dominio, según reconoce el propio autor.
- Discrepancia entre la escala declarada ("xlarge") y el recuento real de parámetros (33.088), lo que impide fiarse de la configuración sin inspeccionar `config.json`.
- Ausencia total de benchmarks e idiomas declarados; no apto para decisiones de producción.
- Requiere adaptador explícito para cargarse con APIs automáticas; no es plug-and-play.
- Licencia apache-2.0 permisiva para uso comercial, pero el autor advierte de revisar por separado los términos de los datos de origen si se usan datasets externos.
- Riesgo de alucinación y sesgos: no evaluables al no existir un modelo entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/otterjason/cs224n-multitask
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.
