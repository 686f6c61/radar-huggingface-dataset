# snow884/forbidden-peach-rufus

## Resumen

Rufus es un LoRA de personaje entrenado sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de la familia Wan 2.2. Lo publica el usuario snow884 en Hugging Face y su proposito es fijar la apariencia de un personaje concreto (Rufus) para que pueda reproducirse de forma consistente en generaciones de video.

El LoRA se entreno a partir de material de la plataforma Forbidden Peach, en concreto de un video titulado "Homeless man picks a fight with a pig", y se activa mediante la palabra disparadora `fpchr0rufus`. Incluye archivos separados para los dos expertos de Wan 2.2 (low-noise y high-noise), lo que indica que esta disenado especificamente para la arquitectura de doble experto de ese modelo base.

Su relevancia es acotada: no es un modelo generalista sino un adaptador de nicho para generacion de video con un personaje concreto. Resulta util para quien ya trabaje con Wan 2.2 T2V A14B y necesite consistencia de personaje en sus videos, pero no aporta capacidades nuevas fuera de ese caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B (modelo de difusion texto-a-video) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de difusion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt se procesa con el codificador de texto del modelo base) |
| Licencia | other |
| Formato de pesos | no disponible (archivos LoRA para los expertos low-noise y high-noise de Wan 2.2) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de personaje sobre Wan2.2-T2V-A14B. Wan 2.2 en su variante T2V A14B emplea una arquitectura de difusion con dos expertos (high-noise y low-noise) que se combinan durante el proceso de generacion; el repositorio proporciona archivos LoRA separados para cada uno de esos expertos, lo que confirma que el entrenamiento se hizo respetando esa division.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el tamano del dataset, la resolucion o duracion de los clips usados, ni sobre tecnicas de regularizacion o ajuste de hiperparametros. La unica referencia al material de entrenamiento es el video de origen en Forbidden Peach y la presencia de un retrato en el propio repositorio. No consta que se haya aplicado RLHF, DPO ni ninguna tecnica de alineacion adicional, algo esperable en un LoRA de personaje.

## Capacidades

- Generacion de video texto-a-video condicionada por el LoRA, heredando las capacidades de Wan2.2-T2V-A14B.
- Consistencia de personaje: reproduce la apariencia de Rufus cuando se incluye la palabra disparadora `fpchr0rufus` en el prompt.
- Compatibilidad con los dos expertos de Wan 2.2 (low-noise y high-noise), con archivos dedicados para cada uno.
- No dispone de soporte de tool calling, function calling ni comportamiento de agente: es un adaptador de difusion, no un modelo de lenguaje.
- No dispone de capacidades multilingues declaradas ni de modo de razonamiento.
- No se declaran capacidades de vision, audio ni edicion de video.

## Casos de uso

- Generacion de clips con un personaje recurrente: incluyendo `fpchr0rufus` en el prompt se obtienen videos de texto a video con la apariencia consistente de Rufus, util para series cortas o piezas narrativas con un protagonista fijo.
- Prototipado de escenas para guiones: generar planos de prueba con el personaje antes de producir el material definitivo, aprovechando la ventana de generacion de Wan 2.2.
- Creacion de contenido para redes: clips cortos de un personaje concreto sin necesidad de rodaje ni de actores.
- Pruebas de estilo y composicion: combinar el LoRA con prompts de escena, iluminacion y camara para evaluar variaciones manteniendo la identidad del personaje.
- Integracion en pipelines de generacion de video: el LoRA se carga junto con el modelo base en flujos de trabajo de difusion (por ejemplo, ComfyUI o scripts de inferencia de Wan) para automatizar la produccion de clips.
- Investigacion sobre adaptadores de bajo rango en modelos de video: sirve como ejemplo practico de entrenamiento de LoRA de personaje sobre una arquitectura de doble experto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del modelo base Wan2.2-T2V-A14B, no del LoRA, que anade una sobrecarga minima.
- GPU recomendadas: no disponible. El modelo base T2V A14B requiere GPUs de gama alta (clase A100/H100 o equivalentes) para inferencia comoda; no se dispone de cifras concretas en esta ficha.
- Cabe en GPU de consumo: no disponible; un modelo de video de 14B de parametros no suele caber en GPUs de consumo sin cuantizacion agresiva u offloading.
- Opciones de despliegue: no disponible en la informacion proporcionada; el LoRA esta pensado para cargarse sobre Wan2.2-T2V-A14B en el entorno de inferencia que soporte ese modelo base.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada para establecer una comparativa con otros LoRA de personaje o con otros modelos de video.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snow884/forbidden-peach-rufus | no disponible | no aplica | no disponible | other | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B (base) | no disponible | no aplica | no disponible | no disponible | Hugging Face |
| Otros LoRA de personaje para Wan 2.2 | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un LoRA de nicho: solo funciona cargado sobre Wan2.2-T2V-A14B y no aporta capacidades fuera de la generacion de video con el personaje Rufus.
- La licencia es "other" y no se detallan sus terminos en la informacion disponible; antes de un uso comercial es imprescindible revisar las condiciones del repositorio y las del modelo base.
- El material de entrenamiento procede de una plataforma de terceros (Forbidden Peach) y de un video concreto; no consta informacion sobre derechos de uso de ese material.
- Riesgo de sobreajuste al material de origen: al entrenarse con un unico video y un retrato, el LoRA puede reproducir sesgos de pose, encuadre o iluminacion del clip original.
- No se declaran idiomas soportados ni evaluaciones de sesgo; el comportamiento dependera del codificador de texto del modelo base.
- Sin descargas ni likes registrados en el momento de la consulta, no hay evidencia publica de validacion por parte de la comunidad.
- No se han publicado benchmarks ni metricas de calidad de generacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/snow884/forbidden-peach-rufus
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/8ea2d5f3-5de3-45ee-b1e4-ae62e2d0f629
- Video de origen: https://forbiddenpeach.adamland.net/browse/v/e5838ed4-d630-41d1-8444-69aa8a39475c
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
