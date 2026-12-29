# wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA

## Resumen

MOSS-Image-Base-ZenlessZoneZero-LoRA es un adaptador LoRA de estilo para generación de texto a imagen, publicado por el usuario wesjos en Hugging Face. Se entrena sobre el modelo base OpenMOSS-Team/MOSS-Image-Base, un transformer de difusión (DiT) denso de 5.100 millones de parámetros acompañado de un codificador de texto Qwen3.5-9B. Su objetivo es reproducir el lenguaje visual del videojuego *Zenless Zone Zero*: colores saturados y audaces, renderizado limpio con trazos gruesos, escaparates y rótulos urbanos, personajes estilizados y criaturas tipo Bangboo.

El adaptador se entrenó con 80 imágenes seleccionadas y un total de 3000 pasos, de modo que solo modifica el bloque DiT mientras mantiene congelado el codificador de texto. El repositorio ofrece nueve checkpoints en formato safetensors (rango 32, alfa 32, 149 MB cada uno) que permiten elegir entre una desviación menor respecto al modelo base (checkpoints tempranos) o una aplicación más intensa del estilo (checkpoints finales).

Su relevancia radica en que demuestra un flujo de fine-tuning de estilo muy accesible: el entrenamiento completo se realizó en 1 hora y 49 minutos sobre una única RTX 4090, con un tamaño de repositorio de 1,4 GB y licencia Apache-2.0. Es una pieza útil para quienes trabajan con pipelines de generación de ilustración y arte de videojuego en ComfyUI y quieren un estilo concreto sin reentrenar el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT denso (MOSS-Image-Base) con codificador de texto Qwen3.5-9B |
| Parámetros totales | No disponible para el adaptador; el modelo base declara 5,1B en el DiT y 9B en el codificador de texto |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en fp16 y el base en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (9 archivos, rango 32 / alfa 32, 149 MB cada uno) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo DiT: se aplican 504 tensores en fp16 sobre el transformer de difusión del modelo base, dejando el codificador de texto Qwen3.5-9B completamente congelado. El entrenamiento emplea flow matching, resolución única de 1024, tamaño de lote 1, tasa de aprendizaje 1e-4, optimizador AdamW8bit y precisión bf16. El conjunto de datos son 80 imágenes curadas del estilo *Zenless Zone Zero* con leyendas en lenguaje natural antepuestas con la palabra de activación `zenlesszonezero_style`, con un 5 % de caption dropout.

Se ejecutaron 3000 pasos (aproximadamente 37 épocas), con una pérdida media de 0,409 en la cola de los últimos 300 pasos. El entrenamiento completo costó 1 hora y 49 minutos en una sola RTX 4090 (≈2,06 s/it). El autor documenta una métrica de desviación frente al modelo base mediante la diferencia media absoluta de píxeles RGB a 512² con la misma semilla sobre las tres prompts de entrenamiento: 22,6 en el paso 500, 30,4 en el paso 1000, 29,0 en el 1500, 31,9 en el 2000, 31,3 en el 2500 y 31,1 en el 3000; la desviación se estabiliza a partir del paso 1000, lo que indica que los checkpoints tempranos son más ligeros y los tardíos aplican el estilo con más fuerza.

## Capacidades

- Generación de texto a imagen con el estilo visual de *Zenless Zone Zero*: paleta saturada, trazos gruesos y limpios, estética urbana y personajes estilizados.
- Reproducción de motivos específicos: escaparates y rótulos urbanos, criaturas tipo Bangboo y personajes de diseño anime.
- Activación mediante la palabra clave `zenlesszonezero_style`, aunque el autor indica que no es estrictamente obligatoria.
- Selección granular del nivel de estilo mediante nueve checkpoints (pasos 1000 a 3000, cada 250 pasos).
- Funciona como adaptador plug-and-play sobre MOSS-Image-Base en ComfyUI.
- No soporta tool calling, agentes, razonamiento multietapa ni otras capacidades de texto que no sean las propias del codificador de texto del modelo base.

## Casos de uso

- Ilustración de arte de juego con estética ZZZ: generar concepts y key art con el estilo del juego usando la palabra de activación, aprovechando que el LoRA reproduce la paleta y el renderizado característicos sin reentrenar el base.
- Producción de fan art y material promocional: crear imágenes coherentes con el universo visual de *Zenless Zone Zero* (personajes y Bangboo) para comunidades y proyectos personales, respetando el aviso legal del autor sobre uso personal y de investigación.
- Prototipado de escenarios urbanos: generar escaparates, rótulos y calles con un tratamiento visual coherente para maquetas de entornos de videojuego antes de pasar a producción 3D.
- Flujos de trabajo en ComfyUI: integrar el LoRA como nodo adicional sobre MOSS-Image-Base con los ajustes recomendados (50 pasos, guidance 3,0, shift 5) para pipelines de ilustración repetibles.
- Exploración de estilos intermedios: usar los checkpoints tempranos (paso 1000-1500) para aplicar el estilo de forma sutil, o los tardíos (paso 3000) para resultados más marcados, según el grado de fidelidad deseado.
- Investigación sobre fine-tuning de estilo en difusión: servir como referencia reproducible por su bajo coste de entrenamiento (2 horas en RTX 4090) y su metodología documentada paso a paso, útil para experimentos académicos sobre adaptadores de bajo rango.
- Generación de assets para prototipos rápidos: crear sprites, fondos y elementos decorativos estilizados para pruebas de concepto de juegos o interfaces, a resoluciones de 768×1024 o 1024×1024, que coinciden con la distribución de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor únicamente aporta una métrica interna de desviación frente al modelo base (diferencia media absoluta de píxeles RGB a 512²):

| Checkpoint | Diferencia media RGB (512²) |
|---|---|
| Paso 500 | 22,6 |
| Paso 1000 | 30,4 |
| Paso 1500 | 29,0 |
| Paso 2000 | 31,9 |
| Paso 2500 | 31,3 |
| Paso 3000 | 31,1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; depende del modelo base MOSS-Image-Base (DiT 5,1B bf16 + codificador de texto Qwen3.5-9B bf16) más el adaptador LoRA (149 MB fp16). El entrenamiento requirió una sola RTX 4090, lo que sitúa la inferencia en el rango de una GPU de gama alta de consumo, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: RTX 4090 (validada por el autor en entrenamiento); no se especifican otras.
- Cabe en GPU de consumo: el entrenamiento se completó en una RTX 4090 (≈2,06 s/it), lo que sugiere que la inferencia también es viable en esa clase de tarjeta, aunque no se documenta el uso de memoria.
- Opciones de despliegue: ComfyUI con los archivos oficiales del modelo base (diffusers `moss-image-base-bf16.safetensors`, codificador de texto `moss-image-qwen3.5-9b-bf16.safetensors` y VAE `moss-image-vae.safetensors`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión.
- Latencia y throughput: no disponible. Los ajustes recomendados son 50 pasos, guidance 3,0, shift 5 y una fuerza de LoRA inicial de 1,0 (bajar a 0,8 si el efecto resulta demasiado intenso).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores LoRA de estilo para MOSS-Image-Base ni modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La model card declara que el LoRA se entrenó con capturas de pantalla del juego de acceso público para investigación y uso creativo personal; *Zenless Zone Zero* y sus activos son marcas de miHoYo/HoYoverse, sin afiliación ni respaldo oficial.
- La licencia del repositorio es Apache-2.0, pero el uso comercial de un estilo derivado de un videojuego con propiedad intelectual registrada puede plantear problemas legales al margen de la licencia del adaptador.
- El entrenamiento se hizo con 80 imágenes y una única resolución (1024), por lo que la cobertura de sujetos y composiciones puede ser limitada fuera de esa distribución.
- La métrica de desviación del autor mide diferencias de píxeles, no calidad subjetiva ni fidelidad semántica; no existen evaluaciones independientes publicadas.
- El adaptador solo modifica el DiT y deja congelado el codificador de texto, de modo que su comportamiento lingüístico depende íntegramente del modelo base.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación específica del adaptador.
- El modelo tiene 0 descargas y 0 me gusta en el momento de la consulta, con una única actualización reciente; no cuenta con validación de la comunidad ni soporte documentado más allá de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/MOSS-Image-Base-ZenlessZoneZero-LoRA
- Modelo base en Hugging Face: https://huggingface.co/OpenMOSS-Team/MOSS-Image-Base
- Modelo base en ModelScope: https://modelscope.cn/models/openmoss/MOSS-Image-Base
