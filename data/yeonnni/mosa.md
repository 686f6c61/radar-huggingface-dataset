# yeonnni/MOSA

## Resumen

MOSA (Multi-Object Scene Affordance Grounding) es un proyecto academico de investigacion que extiende el grounding de affordances guiado por lenguaje desde objetos aislados (LASO) a escenas con multiples objetos. Lo desarrolla el usuario yeonnni y se publica como un conjunto de diez checkpoints de PyTorch en Hugging Face, acompanados de codigo, dataset y pagina de proyecto en GitHub.

El modelo se basa en Espresso-3D y compara variantes de adaptacion multi-objeto y refinamiento de caracteristicas residuales locales. Su metodo principal, "Multi-object + Local", utiliza caracteristicas PartField congeladas y vecindarios espaciales de 8 y 24 puntos. La evaluacion se realiza sobre 14.496 ejemplos sinteticos de test con la metrica aIoU.

Es relevante en el ambito de vision 3D y robotica porque aborda la localizacion de regiones funcionales (affordances) en nubes de puntos de escenas completas a partir de instrucciones en lenguaje natural, un paso previo a la manipulacion robotica y a la comprension semantica de escenas. No es un modelo de lenguaje generalista: es un checkpoint especializado de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Espresso-3D con caracteristicas PartField congeladas y refinamiento residual local; procesa nubes de puntos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de nubes de puntos, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (grounding de lenguaje; idiomas del texto de entrada no especificados) |
| Licencia | no disponible |
| Formato de pesos | checkpoints PyTorch (.pt); repo de 21,6 GB |

## Arquitectura y entrenamiento

MOSA parte de Espresso-3D como backbone para grounding de affordances en nubes de puntos. El metodo principal combina dos componentes: adaptacion multi-objeto (para manejar escenas con varios objetos en lugar de objetos aislados) y refinamiento de caracteristicas residuales locales mediante vecindarios espaciales de 8 y 24 puntos sobre caracteristicas PartField congeladas. Se comparan cinco configuraciones: baseline single-object, adaptacion single-object, adaptacion multi-object, single-object + Local y multi-object + Local (el metodo propuesto).

El entrenamiento se evalua sobre 14.496 ejemplos sinteticos de test en dos regimenes, Seen y Unseen, con seleccion de checkpoints por validacion. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a este tipo de modelo). Los checkpoints A contienen el modelo completo con PartField; los checkpoints B/C/D/E son compactos y omiten los pesos congelados de PartField, por lo que requieren el checkpoint A correspondiente.

## Capacidades

- Grounding de affordances en nubes de puntos 3D guiado por instrucciones en lenguaje natural.
- Localizacion de regiones funcionales (affordances) en escenas con multiples objetos, no solo en objetos aislados.
- Refinamiento local de caracteristicas mediante vecindarios espaciales de 8 y 24 puntos.
- Evaluacion en regimen Seen y Unseen (generalizacion a categorias no vistas).
- Salida como mapa de affordance evaluado con aIoU (average Intersection over Union).
- No dispone de generacion de texto, tool calling, agentes ni capacidades conversacionales: es un modelo discriminativo de vision 3D.

## Casos de uso

- Manipulacion robotica: dado un comando como "coge la taza por el asa", el modelo localiza la region de agarre sobre la nube de puntos de la escena, proporcionando la affordance necesaria para planificar la presa.
- Grasping en escenas desordenadas: al operar sobre escenas multi-objeto, identifica la region funcional del objeto objetivo aunque haya otros objetos presentes, algo que los baselines single-object no resuelven.
- Anotacion automatica de datasets 3D: genera mapas de affordance sobre nubes de puntos para preetiquetar datos de entrenamiento en pipelines de robotica.
- Investigacion en vision 3D: sirve como linea base reproducible (diez checkpoints con inventario SHA256) para comparar metodos de grounding de affordances.
- Simulacion y planificacion en entornos sinteticos: evaluado sobre ejemplos sinteticos, puede integrarse en simuladores para validar politicas de interaccion antes del despliegue real.
- Analisis de accesibilidad funcional de objetos: localizar partes manipulables (asas, botones, superficies) en modelos 3D para aplicaciones de diseno o inspeccion.

## Benchmarks y rendimiento

Resultados de aIoU (%) sobre los mismos 14.496 ejemplos sinteticos de test, con checkpoints seleccionados por validacion:

| Modelo | Seen | Unseen |
|---|---:|---:|
| Single-object baseline | 6,1131 | 5,1085 |
| Single-object adaptation | 6,1131 | 5,2328 |
| Multi-object adaptation | 15,5916 | 12,9315 |
| Single-object + Local | 6,1644 | 5,3822 |
| Multi-object + Local (Ours) | 16,2208 | 13,5285 |

El salto principal proviene de la adaptacion multi-objeto (de ~6 a ~15,6 en Seen), y el refinamiento local anade una mejora adicional de ~0,6 puntos en Seen y ~0,6 en Unseen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los checkpoints A pesan 5,342 GB cada uno y los B/C/D/E 1,366 GB, por lo que la inferencia requiere al menos cargar el checkpoint A mas el compacto correspondiente.
- GPU recomendadas: no disponible; por el tamano de los checkpoints, se necesita una GPU con al menos ~6-8 GB de VRAM para el checkpoint A en precision completa, aunque no se especifica.
- Cabe en GPU consumer: probablemente si en GPUs con >=8 GB, pero no confirmado en la informacion disponible.
- Opciones de despliegue: inferencia via PyTorch con el codigo del repositorio GitHub (REPRODUCIBILITY.md); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de nubes de puntos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Rendimiento (aIoU Seen) | Licencia |
|---|---|---|---|---|---|
| MOSA (Multi-object + Local) | Grounding de affordances multi-objeto en nubes de puntos | no disponible | no aplica | 16,2208 | no disponible |
| Single-object baseline (incluido en MOSA) | Grounding de affordances single-object | no disponible | no aplica | 6,1131 | no disponible |
| Espresso-3D | Backbone base de grounding de affordances | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de otros modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Proyecto academico: no hay garantia de mantenimiento, soporte ni estabilidad de la API.
- Licencia no especificada: no se puede confirmar el uso comercial; debe consultarse el repositorio antes de cualquier despliegue productivo.
- Evaluacion unicamente sobre datos sinteticos (14.496 ejemplos de test): el rendimiento en nubes de puntos reales no esta validado en la informacion disponible.
- aIoU absolutos bajos (~16% en Seen, ~13,5% en Unseen): el modelo es experimental y no apto para produccion sin validacion adicional.
- Los checkpoints B/C/D/E dependen del checkpoint A correspondiente (Seen o Unseen); no son autocontenidos.
- No se incluyen los datos originales de LASO ni las caches de caracteristicas en el repositorio del modelo.
- Idiomas soportados no especificados: el comportamiento multilingue del texto de instruccion no esta documentado.
- Riesgo de sobreajuste a las categorias Seen: la caida de ~2,7 puntos en Unseen indica menor generalizacion a objetos no vistos.

## Enlaces

- Hugging Face: https://huggingface.co/yeonnni/MOSA
- Pagina del proyecto: https://yeonnnnni.github.io/MOSA/
- Codigo y entorno: https://github.com/yeonnnnni/MOSA
- Dataset: https://github.com/yeonnnnni/MOSA/blob/main/DATASET.md
- Reproducibilidad: https://github.com/yeonnnnni/MOSA/blob/main/REPRODUCIBILITY.md
- Checkpoint A_seen.pt: https://huggingface.co/yeonnni/MOSA/resolve/main/weights/A_seen.pt
- Checkpoint A_unseen.pt: https://huggingface.co/yeonnni/MOSA/resolve/main/weights/A_unseen.pt
