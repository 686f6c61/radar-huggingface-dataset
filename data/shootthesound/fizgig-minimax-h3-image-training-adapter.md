# ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter

## Resumen

Fizgig MiniMax-H3-Image Training Adapter es un adaptador LoRA auxiliar disenado para acompanar el entrenamiento de otros LoRA sobre el modelo de generacion de imagenes MiniMax-H3-Image, desarrollado por MiniMaxAI. Lo publica el usuario ShootTheSound como parte del proyecto Fizgig, una herramienta de entrenamiento de LoRA para modelos de difusion. No es un modelo generativo autonomo: es un componente intermedio que se mantiene activo y congelado durante el entrenamiento de un LoRA de sujeto o estilo, y se desactiva en la inferencia.

El problema que resuelve es concreto: segun el autor, entrenar un LoRA directamente sobre MiniMax-H3-Image produce deformaciones faciales tipo caricatura. Con este adaptador activo durante el entrenamiento, el LoRA resultante aprende rasgos faciales con piel fotografica y conserva la calidad nativa del modelo base. Es, por tanto, una pieza de infraestructura de entrenamiento mas que un modelo desplegable.

El repositorio ocupa 0,1 GB y contiene unicamente el adaptador, no las imagenes de entrenamiento. Se distribuye como derivado del modelo base bajo la MiniMax-H3-Image Community License, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer de difusion (modelo base MiniMax-H3-Image) |
| Parametros totales | no disponible (rank 16 sobre atencion y MLP de 50 bloques) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-image-community-license (Model Derivative) |
| Formato de pesos | LoRA con claves kohya (compatible con ComfyUI) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 aplicado sobre las capas de atencion y MLP de los 50 bloques del transformer de difusion de MiniMax-H3-Image. Usa claves de nomenclatura kohya, lo que permite cargarlo tanto en el pipeline de Fizgig como en ComfyUI. Su funcion es estabilizar el entrenamiento de un LoRA de sujeto: se mantiene activo, congelado y a fuerza 1.0 durante el proceso de entrenamiento del LoRA objetivo.

El entrenamiento del adaptador se realizo con fotografias reales junto con renders generados por el propio MiniMax-H3-Image, a aproximadamente 1 megapixel. Se aprovecharon los 6 niveles de ruido destilados del modelo base, cada uno procesado por su cabeza correspondiente. Se uso el optimizador AdamW con tasa de aprendizaje 1e-4, EMA de 0.998 y 4.000 pasos. Solo se publica el adaptador; las imagenes de entrenamiento no se distribuyen.

## Capacidades

- No genera imagenes por si mismo: modifica el comportamiento del modelo base durante el entrenamiento de LoRA.
- Estabiliza el aprendizaje de rostros en LoRA de sujeto, evitando deformaciones tipo caricatura segun el autor.
- Preserva la calidad fotografica de piel y la calidad nativa de MiniMax-H3-Image en los LoRA resultantes.
- Compatible con el flujo de entrenamiento de Fizgig y con ComfyUI como archivo LoRA estandar.
- Funciona sobre los 6 niveles de ruido destilados del modelo base.
- No dispone de tool calling, capacidades de agente ni soporte multilingue (no es un modelo de lenguaje).

## Casos de uso

- Entrenamiento de LoRA de sujeto (personas): se mantiene el adaptador activo y congelado a fuerza 1.0 mientras se entrena el LoRA del rostro, y se desactiva al inferir, obteniendo retratos con piel fotografica en lugar de caricaturas.
- Entrenamiento de LoRA de estilo sobre MiniMax-H3-Image: el adaptador actua como regularizador del proceso, reduciendo artefactos en zonas faciales cuando el dataset incluye retratos.
- Pipelines de generacion de retratos personalizados: integrado en Fizgig, automatiza la descarga y el uso del adaptador sin intervencion manual del usuario.
- Flujos en ComfyUI: al ser un LoRA con claves kohya, se carga como cualquier otro nodo LoRA para reproducir el entorno de entrenamiento o experimentar con su efecto.
- Investigacion sobre estabilidad de entrenamiento de LoRA en modelos de difusion destilados: sirve como referencia de configuracion (rank 16, AdamW 1e-4, EMA 0.998, 4.000 pasos).
- Reproduccion de experimentos de la comunidad: permite replicar el setup del autor para comparar resultados con y sin adaptador en el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base MiniMax-H3-Image, no del adaptador (0,1 GB).
- GPU recomendadas: no disponibles para el adaptador; vienen determinadas por el modelo base.
- Cabe en GPU consumer: el adaptador en si ocupa 0,1 GB, pero el modelo base condiciona el requisito real de VRAM.
- Opciones de despliegue: Fizgig (flujo nativo) y ComfyUI mediante carga de LoRA estandar; otros entornos compatibles con LoRA kohya no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fizgig MiniMax-H3-Image Training Adapter | LoRA de entrenamiento (rank 16, 50 bloques) | no disponible | no aplica | minimax-h3-image-community-license | Hugging Face, 0 descargas, 4 likes |
| MiniMax-H3-Image (modelo base) | Modelo de generacion de imagenes | no disponible | no disponible | community license | Hugging Face (MiniMaxAI) |
| Alternativas de adaptadores de entrenamiento para difusion | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de informacion sobre adaptadores equivalentes de otros autores para este mismo modelo base.

## Limitaciones y advertencias

- No es un modelo autonomo: sin MiniMax-H3-Image no tiene utilidad; no debe cargarse en inferencia junto con el LoRA entrenado.
- Solo se publica el adaptador; las imagenes de entrenamiento no estan disponibles, lo que limita la reproducibilidad exacta del dataset.
- La mejora descrita (evitar caricaturas faciales) es una afirmacion del autor sin benchmarks publicados que la cuantifiquen.
- Licencia restrictiva: al ser un Model Derivative, se aplican las restricciones de la Seccion V y el Exhibit A de la MiniMax-H3-Image Community License; es imprescindible revisar el archivo NOTICE antes de cualquier uso comercial.
- Sin datos sobre sesgos, riesgo de alucinacion visual, idiomas o rendimiento fuera del caso de retratos.
- Repositorio con 0 descargas y creado recientemente: ecosistema y validacion de la comunidad muy limitados.
- El uso con otros modelos base distintos de MiniMax-H3-Image no esta soportado ni documentado.

## Enlaces

- Hugging Face: https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Proyecto Fizgig: https://github.com/shootthesound/Fizgig
- Licencia: https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter/blob/main/LICENSE
- Aviso legal (NOTICE): https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter/blob/main/NOTICE
