# ssaanndd/dexjoco-pi05-base-actexp-50k

## Resumen

dexjoco-pi05-base-actexp-50k es un ajuste fino (fine-tuning) del modelo pi0.5 de robotica sobre el conjunto de datos DexJoCo, orientado a manipulacion dexterosa con mano Allegro y un unico brazo. Lo publica el usuario ssaanndd en Hugging Face y deriva de pi0.5-base-20k, con la parte vision-lenguaje congelada y solo el modulo *action expert* entrenado durante 30k pasos adicionales, lo que suma 50k pasos acumulados desde los pesos base de pi0.5.

El modelo resuelve la tarea de generar acciones continuas de 22 dimensiones para 6 tareas de manipulacion con mano Allegro (DexJoCo), combinando percepcion visual, instrucciones en lenguaje natural y control motor de alta frecuencia. Es relevante porque ofrece pesos completos en precisión bf16 (~3.350 M parametros) y, por separado, los parametros del action expert en fp32, lo que facilita la inspeccion, la reanudacion del entrenamiento y la evaluacion reproducible.

El repositorio ocupa 8,7 GB e incluye `model.safetensors`, `action_expert_fp32.safetensors` y un `config.json` con la arquitectura, las estadisticas de normalizacion y los argumentos de entrenamiento. La implementacion PyTorch es personalizada y el codigo asociado al articulo aun no se ha publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje-accion derivado de pi0.5 / PaliGemma con action expert; detalles concretos (numero de capas, atencion, flow matching) no disponibles |
| Parametros totales | 3.353.433.872 (~3,35 mil millones) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos publicados en bf16 y action expert en fp32) |
| Idiomas soportados | no disponible (el condicionamiento linguistico proviene de pi0.5/PaliGemma) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (`model.safetensors` en bf16, `action_expert_fp32.safetensors` en fp32) |

## Arquitectura y entrenamiento

El modelo sigue el esquema pi0.5: una torre vision-lenguaje congelada que procesa imagenes e instrucciones y un modulo action expert que produce una accion de 22 dimensiones para la mano Allegro. En este ajuste la torre vision-lenguaje permanece congelada y solo se actualiza el action expert durante 30k pasos adicionales sobre el punto de partida pi0.5-base-20k, con learning rate 2,5e-5, planificador cosine, batch global de 128, semilla 42 y SaND desactivado.

El resultado son 50k pasos acumulados desde los pesos base de pi0.5. Los tensores usan nombres propios de una implementacion PyTorch de pi0.5 cuya publicacion esta pendiente junto con el articulo; el `config.json` recoge arquitectura, estadisticas de normalizacion y argumentos de entrenamiento. No se informa de RLHF, DPO ni de datos de entrenamiento adicionales fuera de DexJoCo (6 tareas de un brazo con mano Allegro).

## Capacidades

- Generacion de acciones continuas de 22 dimensiones para manipulacion dexterosa con mano Allegro y un brazo.
- Control guiado por lenguaje: condicionamiento por instruccion textual (heredado de pi0.5/PaliGemma).
- Percepcion visual mediante la torre vision-lenguaje de pi0.5.
- Ejecucion de 6 tareas especificas del benchmark DexJoCo.
- Ajuste especifico del action expert, apto para reanudar entrenamiento (pesos fp32 disponibles).
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.
- No se documenta modo de razonamiento extendido, audio ni vision de propósito general fuera del pipeline de robotica.

## Casos de uso

- Manipulacion dexterosa de laboratorio: ejecutar las 6 tareas de DexJoCo con una mano Allegro en un banco de pruebas para reproducir resultados del articulo, usando directamente `model.safetensors` en bf16.
- Investigacion en aprendizaje por imitacion: partir de `action_expert_fp32.safetensors` para continuar el entrenamiento con otros conjuntos de datos o tasas de aprendizaje, ya que la torre visual-linguistica permanece congelada.
- Estudio del efecto de recetas de congelacion: comparar este modelo `base` con las variantes `sand` del mismo autor (nomenclatura `{benchmark}-pi05-{base|sand}-{variant}-{steps}`) para medir el impacto de SaND en las tasas de exito.
- Evaluacion reproducible de politicas: el `config.json` incluye estadisticas de normalizacion y argumentos, lo que permite recomponer el preprocesado exacto de acciones en bucle de control.
- Integracion en simuladores de manos articuladas: emitir comandos de 22-D que se remapean a los actuadores de la mano Allegro en un entorno simulado antes de pasa a fisico.
- Prototipado de agentes roboticos con instrucciones en lenguaje natural: usar el condicionamiento textual heredado para lanzar tareas concretas y medir generalizacion entre las 6 tareas definidas.
- Docencia y experimentacion: al pesar ~3,35 mil millones de parametros y ofrecerse en bf16/fp32, sirve para analizar dentro de un entorno academico como pi0.5 separa percepcion y control motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo refiere que `model.safetensors` es la version evaluada, sin tasas de exito ni metricas numericas.

## Requisitos de hardware

- VRAM estimada en bf16: del orden de 7-9 GB solo para pesos; con estado de inferencia y buffers visuales, se recomienda >=12-16 GB.
- VRAM estimada con action expert en fp32: conjunto completo en fp32 ronda los 13-14 GB, mas overhead de inferencia.
- GPU recomendadas: A100 40/80 GB, H100 u otros aceleradores con >=16 GB para evaluacion en bf16.
- GPU consumer: tarjetas con >=16 GB (RTX 4080, 4090, RTX 3090) pueden alojar los pesos en bf16; con 12 GB habria que recurrir a carga parcial por modulos o cuantizacion no documentada.
- Opciones de despliegue: carga directa con PyTorch usando los nombres de tensor propios del proyecto; vLLM, llama.cpp, Ollama y TGI no estan documentados para esta implementacion.
- Latencia y throughput: no disponibles; no se aportan cifras de frecuencia de control ni de tiempo por accion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| dexjoco-pi05-base-actexp-50k | 3,35 mil millones | no disponible | gemma | Fine-tuning de pi0.5 sobre DexJoCo, action expert entrenado 30k pasos adicionales |
| pi05-base-20k (punto de partida) | no disponible | no disponible | gemma (heredada) | Base previa con 20k pasos acumulados; referencia directa del ajuste |
| Variantes `sand` del mismo autor | 3,35 mil millones (presumible) | no disponible | gemma | Receta equivalente con SaND activado; usadas para comparar |
| Otros modelos de manipulacion dexterosa (p. ej. politicas VLA equivalentes) | no disponible | no disponible | no disponible | Sin datos de la busqueda web para contrastar |

## Limitaciones y advertencias

- Especializacion estrecha: entrenado solo con 6 tareas de DexJoCo y una mano Allegro, por lo que no se espera transferencia robusta a otros robots, manos u objetos.
- Torce vision-lenguaje congelada: las capacidades perceptivas y linguisticas no se actualizan en este ajuste, lo que limita la adaptacion al dominio.
- Riesgo de sobreajuste a las condiciones del conjunto DexJoCo (iluminacion, camaras, objetos).
- No hay datos de benchmarks publicados; cualquier afirmacion de rendimiento es una suposicion.
- Licencia Gemma Terms of Use: impone obligaciones y restricciones de uso comercial que deben revisarse antes de desplegar.
- Codigo de referencia pendiente de publicacion y nombres de tensor personalizados, lo que complica la integracion con frameworks estandar (vLLM, llama.cpp, Ollama).
- Idiomas y longitud de contexto no documentados; no se debe asumir soporte multilingue general.
- Uso en robotica fisica: sin validacion publicada de seguridad, conviene probar en simulacion antes de ejecutar en hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ssaanndd/dexjoco-pi05-base-actexp-50k
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Articulo y codigo del proyecto: no disponibles en la busqueda web
