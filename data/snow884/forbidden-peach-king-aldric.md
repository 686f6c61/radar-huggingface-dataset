# snow884/forbidden-peach-king-aldric

## Resumen
`forbidden-peach-king-aldric` es un adaptador LoRA publicado por el usuario snow884 sobre el modelo base Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video. El LoRA está orientado a un personaje concreto, "King Aldric", descrito en la model card como un hombre de unos cuarenta años, pelo oscuro engominado, rostro pálido, barba corta cuidada y túnica de terciopelo negro. La model card incluye ejemplos de prompts (portrait.png, the-crimson-sepulchre.mp4 y todavía de personaje).

El modelo no aporta una arquitectura nueva: hereda el backbone de Wan2.2-T2V-A14B, de 14.000 millones de parámetros en denominación, y el LoRA actúa únicamente como adaptador de bajo rango para fijar identidad y estilo del personaje. El repo ocupa 0,6 GB, lo que concuerda con pesos LoRA (no con el modelo base completo). El interés actual es limitado pero relevante para quienes construyen pipelines de generacion de video con personajes consistentes sobre Wan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre backbone Wan2.2-T2V-A14B (transformer de difusion texto-a-video) |
| Parametros totales | no disponible (repo de 0,6 GB; parametros del LoRA no indicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable / no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de ejemplo en ingles) |
| Licencia | other (no se especifica el texto de licencia) |
| Formato de pesos | formato LoRA sobre Wan (no se indica safetensors/GGUF; repo 0,6 GB) |

## Arquitectura y entrenamiento
Es un adaptador de bajo rango (LoRA) que se inyecta en los pesos de Wan2.2-T2V-A14B, un modelo de difusion texto-a-video de Wan-AI. La model card no documenta datos de entrenamiento: no se indican número de imágenes, horas de vídeo, dataset, iteraciones, rango del LoRA ni si hubo etapas adicionales como DPO o fine-tuning recurrente. El comportamiento observable se limita a los ejemplos de la model card: generación de un retrato completo del personaje y de clips de vídeo como "the-crimson-sepulchre.mp4".

La capacidad más destacable que se infiere de los ejemplos es la consistencia de identidad: la model card incluye una serie de prompts ("Keep this exact same single subject from image 1 visible in the frame...") destinados a mantener la misma identidad facial, pelo, proporciones, colores y ropa en tomas de tres cuartos, perfil, espalda, plano medio y cuerpo entero. Esto no es una técnica documentada del adaptador, sino un patrón de prompt reportado por el autor.

## Capacidades
- Generación de retratos fotorrealistas del personaje King Aldric a partir de descripción textual.
- Generación de vídeo texto-a-video con el personaje (ejemplo: escena "The Crimson Sepulchre").
- Consistencia de identidad en múltiples tomas mediante prompts de conservación del sujeto (vistas de tres cuartos, perfil, espalda, plano medio, cuerpo entero).
- Control de pose, iluminación y encuadre a través de prompt (golden hour, luz de tungsteno, luz de estudio, plano contrapicado, etc.).
- Soporte multilingüe: no disponible; los ejemplos están en inglés.
- Tool calling / function calling / agentes: no aplicable (modelo generativo de imagen y vídeo, no de lenguaje con herramientas).

## Casos de uso
- Consistencia de personaje en producción audiovisual: usar el LoRA sobre Wan2.2 para generar planos de un mismo personaje en distintas escenas, reutilizando los prompts de identidad que el autor documenta.
- Previsualización de personajes para cine o series: generar retratos y vídeos de prueba antes de casting o diseño de vestuario.
- Marketing y contenido para redes: clips cortos temáticos de un personaje (por ejemplo, "The Crimson Sepulchre") con estética cinematográfica.
- Storyboards animados: convertir guiones de escena en clips con un personaje coherente para equipos de previsualización.
- Creación de assets para videojuegos o visual novels: retratos y animaciones de un personaje concreto en distintas poses y planos.
- Demostraciones de LoRA sobre Wan2.2: caso de estudio de adaptación de bajo rango para identidad de personaje en un pipeline de video generativo.
- Investigación sobre consistencia de sujeto: banco de pruebas reproducible con prompts de conservación de identidad y múltiples ángulos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para el LoRA en sí: reducida (repo de 0,6 GB), pero la inferencia requiere cargar Wan2.2-T2V-A14B completo, con requisitos propios del modelo base.
- VRAM del modelo base: no disponible en la información proporcionada; hay que consultar la model card de Wan-AI/Wan2.2-T2V-A14B.
- GPU recomendadas: no disponible; el modelo base de 14B en generación de vídeo suele requerir GPUs de centro de datos (A100, H100) o GPUs de gama alta con suficiente VRAM.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: no especificadas en la model card; el despliegue depende de las herramientas compatibles con Wan2.2-T2V-A14B y adaptadores LoRA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| snow884/forbidden-peach-king-aldric | Wan-AI/Wan2.2-T2V-A14B | LoRA de personaje | other | HF (0 descargas, 0 likes) |
| Wan-AI/Wan2.2-T2V-A14B | — | Modelo base T2V | no disponible aquí | HF |
| Otros LoRA de personaje sobre Wan | Wan-AI/Wan2.2-T2V-A14B | LoRA de personaje | no disponible | no disponible |

No hay datos de rendimiento ni de alternativas adicionales en la información proporcionada; la comparativa queda limitada al modelo base y a la categoría de LoRA sobre Wan.

## Limitaciones y advertencias
- Es un LoRA de personaje muy específico ("King Aldric"); no es un modelo generalista y fuera del personaje o del dominio de los prompts de la model card su comportamiento no está documentado.
- Licencia "other": no se proporciona el texto de la licencia, por lo que no puede confirmarse el uso comercial.
- Sin benchmark público, sin métricas de evaluación ni de calidad de vídeo.
- Repo con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de robustez.
- Riesgo de alucinación o deriva de identidad: los propios prompts del autor exigen recordatorios explícitos de conservar el sujeto, lo que sugiere que el LoRA no mantiene la identidad de forma espontánea en todos los casos.
- Dependencia total de Wan2.2-T2V-A14B: cualquier cambio o retirada del modelo base afecta al LoRA.
- Idiomas soportados no documentados; los prompts están en inglés.
- Sin información de sesgos ni de contenido sensible.

## Enlaces
- Hugging Face: https://huggingface.co/snow884/forbidden-peach-king-aldric
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
