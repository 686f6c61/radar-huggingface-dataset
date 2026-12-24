# snow884/forbidden-peach-rufus

## Resumen

Forbidden Peach Rufus es un adaptador LoRA publicado por el usuario snow884 sobre el modelo Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video desarrollado por Alibaba. El adaptador está orientado a reproducir un personaje concreto —un hombre sin hogar de mediana edad llamado Rufus, con barba larga gris y ropa ajada— tanto en clips de video como en imagenes fijas derivadas de ese personaje.

El repositorio, de apenas 0,6 GB y sin descargas ni valoraciones en el momento de la consulta, contiene únicamente los pesos del adaptador en formato LoRA, no un modelo completo. Su relevancia es limitada fuera de su nicho: sirve como ejemplo de fine-tuning de identidad sobre un modelo de video open source y de las técnicas de prompting necesarias para mantener consistencia facial en tomas múltiples.

No se dispone de información sobre el dataset de entrenamiento, el número de pasos ni el método exacto de ajuste. La licencia figure como "other" y el autor no ha detallado sus condiciones en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Wan2.2-T2V-A14B (transformer de difusion para video texto-a-video) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base es Wan2.2-T2V-A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de ejemplo únicamente en inglés) |
| Licencia | other |
| Formato de pesos | no disponible (repositorio de 0,6 GB con adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Wan-AI/Wan2.2-T2V-A14B, un modelo de generacion de video texto-a-video de Wan (Alibaba), de arquitectura de transformer de difusion. Al tratarse de un LoRA, los pesos del modelo base permanecen congelados y solo se ajustan matrices de bajo rango sobre las capas del transformer para inducir la identidad y apariencia del personaje "forbidden peach" / Rufus.

La model card incluye numerosos ejemplos de prompt con sus salidas esperadas: un retrato fotorrealista inicial, un clip donde Rufus se pelea con un cerdo en un vertedero y una série de diez "stills" que insisten en preservar la identidad del sujeto (mismas比例, rasgos faciales, pelo, ropa) en distintos ángulos y encuadres. Este patrón de prompts sugiere que el adaptador se entrenó o evaluó principalmente para consistencia de personaje en condiciones controladas (fondo neutro, iluminación de estudio, poses concretas). No hay información pública sobre número de tokens o clips de entrenamiento, composición del dataset, uso de RLHF/DPO ni técnicas de regularización.

## Capacidades

- Generacion de video texto-a-video condicionada a un personaje concreto (Rufus) sobre el modelo base Wan2.2-T2V-A14B.
- Generacion de imagenes fijas de ese mismo personaje (stills, retratos, tomas de cuerpo entero) mediante prompts descriptivos.
- Mantenimiento de identidad facial y de vestuario en distintos ángulos (frontal, tres cuartos, perfil izquierdo y derecho, vista trasera).
- Variaciones de plano y encuadre: plano medio, primer plano, cuerpo entero estático y en movimiento.
- Control de iluminación y fondo mediante prompting (luz de estudio, hora dorada, nublado, luz de ventana, luz tungsteno, etc.).
- No hay indicación de soporte de tool calling, function calling, razonamiento multi-paso, agentes ni capacidades de audio.
- Capacidad multilingüe: no disponible; los ejemplos de prompt son exclusivamente en inglés.

## Casos de uso

- Previsualizacion de personajes para animación o videojuegos: generar una hoja de turnos (vistas frontal, tres cuartos, perfiles, primer plano, cuerpo entero) del mismo personaje en pocas pasadas para revisión de diseño antes de producir assets definitivos.
- Storyboard y previsualización de escenas: crear clips cortos con Rufus en situaciones concretas (pelea en un vertedero, retrato en estudio) para validar guion o dirección de arte sin rodaje real.
- Creación de contenido narrativo para una serie o personaje ficticio: mantener la apariencia estable de Rufus entre episodios o tomas plenamente distintas, evitando la deriva de identidad que ocurre al usar prompts sin fine-tuning.
- Pruebas comparativas de LoRA sobre Wan2.2: este repositorio sirve como caso de estudio para investigadores que analizan cómo el ajuste de bajo rango afecta a la consistencia facial en modelos de video de difusión.
- Generación de material de referencia para artistas: retratos y poses del personaje con iluminación controlada para usar como referencia en modelado 3D o pintura.
- Evaluación de robustez de prompts: los prompts de la model card incluyen instrucciones explícitas ("Keep this exact same single subject from image 1 visible in the frame..."), útiles para estudiar cómo redactar condicionamiento de identidad en modelos de difusión.
- Prototipado de escenas con personajes en contextos variados (entorno urbano, parque, patio, interior) para decisiones de ambientación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El repositorio no incluye métricas cuantitativas (FVD, CLIP score, similitud facial, etc.) ni comparaciones con otros adaptadores. La única evidencia de funcionamiento son los ejemplos cualitativos de la model card (un retrato fotorrealista, un clip y diez stills).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende íntegramente del modelo base Wan2.2-T2V-A14B (14B parámetros), no del adaptador de 0,6 GB.
- GPU recomendadas: no disponible. Para un modelo de difusión de video de 14B se requiere previsiblemente hardware profesional (A100/H100 de 80 GB o superior para inferencia en precisión alta; RTX 4090 de 24 GB solo con cuantización o pipelines optimizados).
- Cabida en GPU de consumo: no determinable con la información disponible; el adaptador en sí (0,6 GB) es trivial, pero el modelo base determina el requisito real.
- Opciones de despliegue: no disponible. Las pipelines para Wan2.2 no se detallan en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Resultados |
|---|---|---|---|---|---|---|
| snow884/forbidden-peach-rufus | LoRA sobre Wan2.2-T2V-A14B | no disponible (adaptador) | no disponible | other | 0 descargas, 0 likes | no disponible |
| Wan-AI/Wan2.2-T2V-A14B (base) | Texto-a-video | 14B (según denominación) | no disponible | no disponible | modelo base oficial | no disponible |
| Otros LoRA de personaje sobre Wan2.2 | Adaptadores comunitarios | no disponible | no disponible | variables | no disponible | no disponible |

No se dispone de datos suficientes para comparar de forma cuantitativa este adaptador con alternativas de la misma categoría. Se indica "no disponible" en los campos no documentados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; el personaje representado es un hombre sin hogar y algunos ejemplos incluyen escenas potencialmente sensibles (pelea con un cerdo, vertedero), lo que exige revisión ética antes de publicación.
- Riesgo de alucinación: alta probabilidad de deriva de identidad y de aparición de elementos no solicitados en generación de video de difusión; los propios prompts de la model card insisten repetidamente en "do not replace the subject" y "do not add any other people", lo que sugiere que estos fallos son frecuentes.
- Limitaciones de contexto e idioma: no hay información sobre longitud de contexto ni soporte multilingüe; los únicos prompts de ejemplo están en inglés.
- Licencia "other": el autor no ha especificado los términos de uso comercial. Es imprescindible revisar la licencia tanto del adaptador como la del modelo base Wan2.2-T2V-A14B antes de cualquier uso en producción o comercial.
- Estado del repositorio: 0 descargas, 0 likes y actualización única el 2026-12-19; no hay evidencia de mantenimiento ni de comunidad que valide el adaptador.
- Requisitos reales de inferencia: dependen del modelo base de 14B y no se documentan; no asumir que el adaptador de 0,6 GB puede ejecutarse por sí solo.
- Caveat de producción: no hay tests, métricas ni evaluación cuantitativa; no se recomienda su uso en pipelines de producción sin validación adicional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/snow884/forbidden-peach-rufus
- Modelo base Wan-AI/Wan2.2-T2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
