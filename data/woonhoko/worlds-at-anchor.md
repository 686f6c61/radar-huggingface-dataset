# woonhoko/worlds-at-anchor

## Resumen

Worlds at Anchor es un modelo de generacion de video condicionado por imagen (image-to-video) orientado a la sintesis de "mundos" consistentes con multiples agentes. Lo desarrolla un equipo de la Universidad Yonsei (Woonho Ko, Minjun Kim, Hyun-kyu Ko, Younghyun Kim, Woojeong Baek y Eunbyung Park) y se presenta en el articulo arXiv 2612.09618. El modelo parte del checkpoint Wan-AI/Wan2.2-TI2V-5B, sobre el que se aplica un ajuste fino de 100.000 pasos para incorporar el mecanismo de anclajes 3D que da nombre al trabajo.

El problema que aborda es la inconsistencia espacio-temporal en la generacion de video multiagente: cuando varios agentes aparecen en una escena generada, mantener su identidad, posicion y coherencia geometrica a lo largo del tiempo es dificil. Worlds at Anchor introduce anclajes 3D como representacion intermedia que guia la generacion, de modo que los agentes se mantienen estables y coherentes con la geometria de la escena.

El repositorio pesa 6,5 GB y contiene un unico checkpoint (`ours_step100000.pt`) que debe combinarse con los pesos base de Wan2.2-TI2V-5B. La licencia es MIT y el codigo de instalacion y evaluacion esta disponible en GitHub. Es relevante ahora porque propone un enfoque de world model multiagente sobre una base de difusion de video consolidada, con implicaciones para simulacion, contenido sintetico y entornos interactivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (base Wan2.2-TI2V-5B) con ajuste fino para anclajes 3D multiagente |
| Parametros totales | no disponible (heredados de Wan2.2-TI2V-5B, ~5B segun el nombre del modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de video, sin especificacion de idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El modelo se construye sobre Wan2.2-TI2V-5B, un modelo de difusion texto-imagen-a-video de aproximadamente 5.000 millones de parametros. Worlds at Anchor anade un ajuste fino de 100.000 pasos que incorpora anclajes 3D como senal de control para mantener la coherencia de multiples agentes a lo largo de la secuencia de video. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens de video ni si se empleo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

La innovacion principal es el uso de anclajes 3D como representacion geometrica intermedia que condiciona la generacion, permitiendo que los agentes mantengan identidad y posicion consistentes en escenas multiagente. El checkpoint distribuido corresponde al paso 100.000 y debe cargarse sobre los pesos base de Wan2.2-TI2V-5B. No se especifican tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video condicionada por imagen (image-to-video) a partir de una imagen inicial.
- Generacion de escenas con multiples agentes manteniendo coherencia espacio-temporal mediante anclajes 3D.
- Modelado de "mundos" (world model) para simulacion visual de entornos.
- Control geometrico de agentes a traves de la representacion de anclajes 3D.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes LLM ni razonamiento multi-paso en el sentido de modelos de lenguaje.
- Capacidades multilingues: no disponibles (modelo de video).
- No se documenta modo thinking, vision adicional ni audio.

## Casos de uso

- Simulacion de entornos multiagente: generar secuencias de video donde varios agentes interactuan manteniendo coherencia geometrica, util para prototipado de escenas en videojuegos o simuladores.
- Previsualizacion de animaciones con personajes multiples: a partir de una imagen de referencia, generar clips donde los personajes conservan identidad y posicion gracias a los anclajes 3D.
- Generacion de contenido sintetico para entrenamiento: producir video de escenas controladas para aumentar datasets de vision por computador.
- Investigacion en world models: servir como base para experimentos sobre consistencia espacio-temporal y control geometrico en difusion de video.
- Prototipado de storyboards animados: convertir una imagen clave en un clip breve con varios sujetos coherentes para previsualizacion creativa.
- Evaluacion de tecnicas de anclaje 3D: el checkpoint y el codigo permiten reproducir y comparar el enfoque frente a generacion de video sin anclajes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio pesa 6,5 GB (solo el checkpoint ajustado), y debe sumarse el peso de los pesos base Wan2.2-TI2V-5B (~5B parametros), por lo que la inferencia requiere GPU con memoria suficiente para el modelo base completo.
- GPU recomendadas: no especificadas en la model card; por el tamano del modelo base, se requiere una GPU de gama alta (A100, H100 o similar) para inferencia comoda.
- Cabe en GPU consumer: no confirmado; depende de los requisitos del modelo base Wan2.2-TI2V-5B, no documentados aqui.
- Opciones de despliegue: no documentadas; el autor remite al repositorio de GitHub para instalacion y evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Worlds at Anchor | ~5B (base Wan2.2) | no disponible | Image-to-video multiagente con anclajes 3D | MIT | Hugging Face + GitHub |
| Wan-AI/Wan2.2-TI2V-5B | ~5B | no disponible | Image-to-video base | no disponible en esta ficha | Hugging Face |
| Otros modelos de world model multiagente | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada; la comparativa se limita a la relacion de dependencia con el modelo base.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo de generacion visual, puede reproducir sesgos presentes en los datos de entrenamiento del modelo base.
- Riesgo de alucinacion visual: como modelo generativo de video, puede producir artefactos o inconsistencias no deseadas, especialmente fuera de las condiciones de entrenamiento.
- Limitaciones de contexto e idioma: no documentadas; no se especifican resolucion, duracion de clip ni condiciones de entrada mas alla de la imagen inicial.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero el modelo depende de Wan2.2-TI2V-5B cuyos terminos deben verificarse por separado.
- Requiere cargar el checkpoint sobre los pesos base de Wan2.2-TI2V-5B; no es un modelo autonomo.
- Sin datos publicados de benchmarks, latencia ni requisitos de hardware, lo que dificulta evaluar su idoneidad en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/woonhoko/worlds-at-anchor
- Articulo arXiv: https://arxiv.org/abs/2612.09618
- Pagina del proyecto: https://kowoonho.github.io/Worlds-at-Anchor/
- Codigo en GitHub: https://github.com/kowoonho/Worlds-at-Anchor
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
