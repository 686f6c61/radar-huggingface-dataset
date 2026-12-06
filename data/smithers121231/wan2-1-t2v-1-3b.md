# smithers121231/Wan2.1-T2V-1.3B

## Resumen

Wan2.1-T2V-1.3B es un modelo de generación de vídeo a partir de texto (text-to-video) desarrollado por el equipo Wan del grupo Alibaba, distribuido originalmente en el repositorio oficial Wan-AI y replicado en este repositorio por el usuario smithers121231. Forma parte de la familia Wan2.1, una suite de modelos fundacionales de vídeo que incluye variantes de texto a vídeo (1.3B y 14B) y de imagen a vídeo (14B en 480P y 720P). Esta variante de 1.3B está pensada para ejecutarse en GPUs de consumo, con un requisito de VRAM de aproximadamente 8,19 GB, lo que la sitúa al alcance de tarjetas como la RTX 4090.

El modelo resuelve la generación de clips de vídeo de 5 segundos a resolución 480P a partir de una descripción textual, e incorpora la capacidad de generar texto legible en inglés y chino dentro del propio vídeo, algo poco habitual en modelos de vídeo de código abierto. Su relevancia actual radica en que democratiza la generación de vídeo: equipos creativos y académicos con recursos de cómputo limitados pueden desplegarlo localmente sin depender de servicios cerrados.

La arquitectura es un modelo de difusión para vídeo (pipeline `text-to-video` en diffusers) con 1.418.996.800 parámetros totales según los safetensors del repositorio, licencia Apache 2.0, idiomas inglés y chino, y un tamaño de repositorio de 17,6 GB. El contexto de entrenamiento y la ventana de tokens no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (text-to-video), integración diffusers |
| Parametros totales | 1.418.996.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card menciona que las cifras de VRAM son sin técnicas de cuantización) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers) |
| Resolución de salida | 480P recomendado; 720P posible pero menos estable |
| Duración de clip | 5 segundos |
| VRAM mínima | ~8,19 GB |

## Arquitectura y entrenamiento

Wan2.1 es una suite de modelos generativos de vídeo basados en difusión. Esta variante T2V-1.3B emplea un pipeline de texto a vídeo con un VAE de vídeo propio, denominado Wan-VAE, que según la model card codifica y decodifica vídeos en 1080P de cualquier duración preservando la información temporal. El modelo está integrado en la librería diffusers, lo que facilita su uso mediante la API estándar de pipelines.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí destaca dos innovaciones: la capacidad de generar texto visual (inglés y chino) dentro del vídeo, presentada como la primera en un modelo de vídeo, y la eficiencia del Wan-VAE para codificar y decodificar vídeo de alta resolución manteniendo coherencia temporal. El modelo de 1.3B está entrenado principalmente para 480P; aunque puede generar 720P, la model card advierte que los resultados a esa resolución son menos estables por falta de entrenamiento suficiente.

## Capacidades

- Generación de vídeo a partir de texto: produce clips de 5 segundos en 480P (recomendado) o 720P.
- Generación de texto visual: renderiza texto legible en inglés y chino dentro del propio vídeo.
- Codificación y decodificación de vídeo de alta resolución mediante Wan-VAE, con preservación de la información temporal.
- Ejecución en GPUs de consumo gracias a su bajo requisito de VRAM (~8,19 GB).
- Integración con diffusers para pipelines de generación programáticos.
- Soporte multilingüe de prompts en inglés y chino.
- No se documentan capacidades de tool calling, agentes, visión de entrada ni audio en esta variante.

## Casos de uso

- Prototipado rápido de vídeo creativo: un estudio pequeño puede generar storyboards animados de 5 segundos a 480P en una RTX 4090 en unos 4 minutos por clip, sin depender de APIs de pago.
- Generación de contenido para redes sociales: creación de clips cortos con texto incrustado en inglés o chino, útil para anuncios o piezas promocionales que requieren tipografía legible en pantalla.
- Investigación académica en generación de vídeo: el bajo requisito de VRAM permite a grupos con recursos limitados experimentar con modelos de difusión de vídeo y comparar resultados frente a variantes mayores de 14B.
- Docencia y demos interactivas: integración en una interfaz Gradio (la model card menciona una demo) para mostrar generación de vídeo en tiempo casi real a estudiantes.
- Previsualización de conceptos en producción audiovisual: generar borradores de escenas a partir de guiones textuales antes de invertir en renderizado de alta calidad.
- Automatización de contenido multilingüe: al soportar prompts en inglés y chino y generar texto en ambos idiomas, sirve para campañas dirigidas a mercados asiáticos y anglosajones.
- Pruebas de pipelines de difusión en CI: al integrarse en diffusers, puede incorporarse a tests automatizados de generación de vídeo en entornos con GPU modesta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.1 supera a modelos de código abierto y soluciones comerciales en múltiples benchmarks, pero no incluye cifras concretas (MMLU, VBench u otras) en el texto proporcionado. Tampoco se detallan métricas de latencia o throughput más allá de la referencia aproximada de 4 minutos por clip de 5 segundos a 480P en una RTX 4090 sin optimizaciones.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8,19 GB según la model card (sin cuantización).
- GPU recomendadas: RTX 4090 para el escenario de referencia (4 minutos por clip de 5 segundos a 480P); cualquier GPU de consumo con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4090).
- Opciones de despliegue: diffusers (librería declarada), script de inferencia del repositorio oficial Wan-Video/Wan2.1, demo Gradio. La model card indica que la integración con ComfyUI está pendiente en el momento de su publicación.
- Latencia y throughput: aproximadamente 4 minutos por clip de 5 segundos a 480P en RTX 4090 sin optimizaciones. No se documentan cifras para otras GPU.
- Tamaño del repositorio: 17,6 GB, a tener en cuenta para el almacenamiento local.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | VRAM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.1-T2V-1.3B | 1.418.996.800 | 480P (720P inestable) | ~8,19 GB | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1-T2V-14B | 14B (no confirmado en detalle) | 480P y 720P | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1-I2V-14B-480P | 14B | 480P | No disponible | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1-I2V-14B-720P | 14B | 720P | No disponible | Apache 2.0 | Hugging Face, ModelScope |

La comparativa se limita a la propia familia Wan2.1, ya que la información proporcionada no incluye datos de benchmarks ni especificaciones de modelos competidores de otros desarrolladores. No se dispone de cifras de rendimiento comparadas para establecer una tabla frente a alternativas externas.

## Limitaciones y advertencias

- Resolución recomendada de 480P: aunque acepta 720P, la model card advierte que los resultados a esa resolución son menos estables por falta de entrenamiento.
- Duración limitada: los clips generados son de 5 segundos, insuficiente para producciones de mayor metraje sin concatenación.
- Idiomas restringidos: solo inglés y chino; no se documenta soporte para castellano ni otros idiomas.
- Riesgo de alucinación visual: como modelo generativo, puede producir contenido incoherente o físicamente implausible; no se documentan métricas de fidelidad.
- Sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los pesos y del VAE asociado.
- Repositorio réplica: este repositorio concreto (smithers121231/Wan2.1-T2V-1.3B) tiene 0 descargas y 0 likes; para producción se recomienda usar el repositorio oficial Wan-AI.
- Integración diffusers: la model card original marcaba la integración con diffusers y ComfyUI como pendiente; verificar compatibilidad antes de desplegar.

## Enlaces

- Repositorio del modelo en Hugging Face: https://huggingface.co/smithers121231/Wan2.1-T2V-1.3B
- Repositorio oficial T2V-1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Repositorio oficial T2V-14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Repositorio oficial I2V-14B-720P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-720P
- Repositorio oficial I2V-14B-480P: https://huggingface.co/Wan-AI/Wan2.1-I2V-14B-480P
- Organización Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- GitHub del proyecto: https://github.com/Wan-Video/Wan2.1
- ModelScope: https://modelscope.cn/organization/Wan-AI
- Blog: https://wanxai.com
- Discord: https://discord.gg/p5XbdQV7
