# snow884/forbidden-peach-lost-man

## Resumen

`forbidden-peach-lost-man` es un adaptador LoRA publicado por el usuario snow884 sobre el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B. El adaptador esta etiquetado con el identificador "forbidden-peach" y esta disenado para fijar la identidad de un unico personaje (un hombre de 35 anos, pelo negro desordenado y barba descuidada, con chaqueta marron y vaqueros azules) y generar variaciones de ese mismo sujeto en distintas poses, angulos y escenarios.

El problema que resuelve es la consistencia de identidad en generacion de video e imagen: la model card incluye ejemplos de prompts que fuerzan a mantener al mismo sujeto en primer plano, en vistas de tres cuartos, perfil izquierdo y derecho, plano trasero, primer plano facial, cuerpo entero y planos medios sentado o de pie, con instrucciones explicitas de no sustituir al sujeto por un paisaje ni anadir otras personas.

Es relevante ahora como ejemplo de adaptadores personalizados de bajo coste (el repositorio ocupa 0,6 GB, coherente con pesos LoRA y no con un modelo completo) montados sobre un modelo base de video de gran tamano; sin embargo, el repositorio muestra 0 descargas y 0 likes, sin pipeline declarado ni idiomas soportados, por lo que no hay evidencia publicada de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan-AI/Wan2.2-T2V-A14B (modelo base texto-a-video); arquitectura interna del adaptador no disponible |
| Parametros totales | no disponible (repositorio de 0,6 GB, coherente con adaptador LoRA) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | other |
| Formato de pesos | no disponible (el repositorio contiene pesos del adaptador; el formato exacto no se especifica) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) acoplado al modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video a partir de texto propiedad de Wan-AI. El adaptador no modifica el modelo base; anade matrices de bajo rango que especializan la generacion hacia un personaje concreto ("lost man" dentro de la serie "forbidden-peach").

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o fotogramas utilizados, la composicion de las muestras, ni si se aplicaron tecnicas de refinamiento como RLHF, DPO o ajuste con datos preferentes. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal en el adaptador.

La model card incluye ejemplos de inferencia con prompts de texto e imagenes/ videos de salida referenciados (`portrait.png`, `coils-of-warmth.mp4` y una serie de `stills/*.png`), lo que sugiere que el adaptador se ha entrenado o evaluado con prompts de control de identidad y de punto de vista.

## Capacidades

- Generacion de video texto-a-video condicionada por el personaje fijado en el adaptador LoRA.
- Generacion de imagenes fijas (stills) del mismo sujeto en distintos angulos: tres cuartos izquierda y derecha, perfil izquierdo y derecho, tres cuartos trasero, primer plano facial, primer plano riendo, cuerpo entero de pie y plano medio sentado.
- Control de escena mediante prompts descriptivos (fondo negro plano, cueva iluminada, parque con luz de hora dorada, calle urbana nublada, interior con luz de ventana, iluminacion de tungsteno, patio de piedra, plaza al anochecer, cafeteria).
- Consistencia de identidad: los prompts de ejemplo insisten en mantener rasgos faciales, pelo, proporciones corporales, colores y ropa del sujeto original.
- Generacion de secuencias narrativas breves, como transformacion del hombre en serpiente en una cueva (ejemplo `coils-of-warmth.mp4`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidad especial: es un adaptador de identidad de personaje, no un modelo generalista de texto ni de vision.

## Casos de uso

- Produccion de hojas de personaje (character sheets): generar un conjunto coherente de stills del mismo sujeto en multiples angulos (frontal, tres cuartos, perfil, trasero) para preproduccion de animacion o videojuegos.
- Storyboards y prevision de escenas: crear planos de un personaje concreto en localizaciones variadas (parque, plaza, cafeteria, calle) manteniendo la identidad entre planos.
- Prototipado rapido de cortos generativos: producir clips de unos segundos con un personaje consistente para validar una idea narrativa antes de rodar o renderizar en alta calidad.
- Diseno de avatares y retratos consistentes: generar primeros planos faciales y medios planos del mismo sujeto bajo distintas condiciones de luz (luz de ventana, tungsteno, luz de dia nublada).
- Pruebas de concepto de transformaciones de personaje: escenas de metamorfosis o efectos fantasticos (por ejemplo, conversion en serpiente) con el mismo sujeto como punto de partida.
- Evaluacion comparativa de adaptadores LoRA: servir como caso de prueba para medir deriva de identidad, estabilidad entre fotogramas y fidelidad al prompt en pipelines de investigacion sobre Wan2.2-T2V-A14B.
- Demo educativa de ajuste fino con LoRA sobre modelos de video: ilustrar el flujo completo de entrenamiento de un adaptador de personaje de bajo coste (0,6 GB) sobre un modelo base grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay metricas de FVD, CLIP-Score, consistencia de identidad (por ejemplo, similitud facial) ni comparativas cuantitativas con otros adaptadores.

## Requisitos de hardware

- VRAM para inferencia: no disponible para el adaptador en si; depende del modelo base Wan2.2-T2V-A14B, cuyos requisitos no se detallan en la informacion proporcionada.
- El tamano del repositorio es de 0,6 GB, lo que corresponde a los pesos del adaptador, no al modelo base; el modelo base debe descargarse por separado y tiene un coste de memoria muy superior.
- GPU recomendadas: no disponibles. Por el tamano del modelo base (A14B en el nombre, indicativo de un modelo de aproximadamente 14 mil millones de parametros), se requerira previsiblemente hardware de gama alta (A100, H100 o similar); no se confirma en la informacion disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la model card; al ser un LoRA sobre Wan2.2-T2V-A14B, cualquier despliegue debe ejecutarse sobre el codigo de inferencia del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: no se dispone de datos de otros adaptadores LoRA de identidad sobre Wan2.2-T2V-A14B ni de resultados comparativos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snow884/forbidden-peach-lost-man | no disponible (repo 0,6 GB, LoRA) | no disponible | sin benchmarks | other | Hugging Face |
| Wan-AI/Wan2.2-T2V-A14B | no disponible en esta ficha | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "other": las condiciones concretas no se detallan en la informacion disponible; es imprescindible revisar los terminos del modelo base Wan2.2-T2V-A14B y los del adaptador antes de cualquier uso comercial.
- Sin descargas ni likes publicados (0 y 0) y sin pipeline declarado: no hay evidencia externa de calidad ni de mantenimiento del adaptador.
- No se documentan idiomas soportados; los prompts de ejemplo estan en ingles y su comportamiento en otros idiomas es desconocido.
- Riesgo de deriva de identidad: los prompts de ejemplo repiten instrucciones explicitas para evitar que el sujeto sea sustituido por un paisaje o que aparezcan otras personas, lo que sugiere que el adaptador puede fallar en ese sentido sin instrucciones refuerzadas.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no disponible como metrica; en generacion de video este riesgo se manifiesta como artefactos visuales o incoherencias entre fotogramas, pero no hay documentacion de tasas.
- Sin documentacion sobre el formato exacto de pesos del adaptador ni sobre la version o configuracion del modelo base necesaria para cargarlo.
- El contenido tematico ("forbidden-peach") sugiere una especializacion en un personaje concreto muy acotada; no es un modelo generalista y su utilidad fuera de ese personaje es nula.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-lost-man
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
