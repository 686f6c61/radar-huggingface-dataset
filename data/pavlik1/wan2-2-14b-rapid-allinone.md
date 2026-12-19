# PAVLIK1/WAN2.2-14B-Rapid-AllInOne

## Resumen

WAN2.2-14B-Rapid-AllInOne es un conjunto de modelos de generación de vídeo publicados por el usuario PAVLIK1 en Hugging Face, construidos como fusiones (merges) de los modelos Wan-AI/Wan2.2-I2V-A14B y Wan-AI/Wan2.2-T2V-A14B junto con aceleradores tipo Lightning, PUSA, SkyReels y Lightx2v, además de incluir CLIP y VAE en el mismo archivo safetensors. El objetivo declarado es ofrecer una solución "todo en uno" que permita generar vídeo desde texto, desde imagen y desde primer/último fotograma con muy pocos pasos de muestreo (1 CFG y 4 pasos), reduciendo el coste computacional frente a los modelos base.

El repositorio ocupa 1215,3 GB e incluye múltiples versiones (base, V2 a V10 y la familia MEGA), con pesos en precisión FP8. La versión MEGA integra VACE para cubrir text-to-video, image-to-video, first-frame-to-last-frame y last-frame-only en un único checkpoint, pensado para cargarse con el nodo "Load Checkpoint" de ComfyUI. El autor indica explícitamente que el proyecto está abandonado y que estos modelos están obsoletos.

No se trata de un modelo de lenguaje, sino de un modelo de difusión para vídeo; por tanto, las capacidades de razonamiento, código o tool calling no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para vídeo (familia Wan 2.2), fusión de checkpoints I2V/T2V con aceleradores |
| Parametros totales | 14B (según el nombre del modelo y los modelos base A14B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP8 (precisión declarada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint AIO con modelo, CLIP y VAE) |

## Arquitectura y entrenamiento

El modelo es una fusión de pesos (merge) de los modelos Wan 2.2 I2V-A14B y T2V-A14B con modelos aceleradores y LoRAs de terceros (Wan 2.2 Lightning, PUSA, SkyReels, Lightx2v adaptativo, y en las variantes NSFW LoRAs de Wan 2.1 y 2.2). La versión MEGA añade VACE para soportar condicionamiento por primer y último fotograma. No se han publicado datos sobre el proceso de entrenamiento, el número de tokens o la composición de los datos, ya que se trata de una fusión de pesos existentes y no de un entrenamiento desde cero.

Las innovaciones destacables son de tipo práctico: la inclusión de CLIP y VAE en el mismo safetensors para simplificar el flujo en ComfyUI, el uso de aceleradores que permiten generar con 1 CFG y 4 pasos, y la compatibilidad declarada con LoRAs de Wan 2.1 y con LoRAs "low noise" de Wan 2.2 (no así con las "high noise"). El changelog documenta la evolución entre versiones: la V8 reorienta el T2V a Wan 2.2 "low" con aceleradores, la V9 elimina PUSA y SkyReels del lado Wan 2.2, y la V10 corrige qué aceleradores se aplican en I2V y T2V.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) en las variantes T2V y MEGA.
- Generación de vídeo a partir de una imagen (image-to-video) en las variantes I2V y MEGA.
- Generación condicionada por primer y último fotograma, y por último fotograma únicamente, en la versión MEGA gracias a VACE.
- Muestreo rápido con 1 CFG y 4 pasos, orientado a reducir el tiempo de generación.
- Compatibilidad con LoRAs de Wan 2.1 y LoRAs "low noise" de Wan 2.2 para ajustar estilo y movimiento.
- Ejecución en ComfyUI mediante el nodo estándar "Load Checkpoint".
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingües de texto; no aplica.

## Casos de uso

- Prototipado rápido de vídeo publicitario: con 1 CFG y 4 pasos, el modelo permite iterar sobre guiones visuales en minutos usando el flujo T2V o MEGA, lo que encaja en fases de exploración creativa donde el coste por iteración es crítico.
- Animación de imágenes fijas para redes sociales: el flujo I2V convierte una fotografía o ilustración en un clip corto, útil para equipos de marketing que necesitan contenido animado sin rodaje.
- Interpolación entre primer y último fotograma: la versión MEGA con VACE permite generar transiciones entre dos imágenes dadas, aplicable a presentaciones, vídeos de producto o efectos de morphing controlado.
- Postproducción y storyboards: la combinación de T2V e I2V en un único checkpoint simplifica la generación de planos de referencia para equipos de preproducción cinematográfica.
- Investigación en modelos de difusión de vídeo: el repositorio documenta fusiones de aceleradores y LoRAs, lo que lo convierte en material de estudio para analizar cómo afectan distintas combinaciones a la calidad y al movimiento.
- Automatización en pipelines de ComfyUI: al incluir CLIP y VAE en el mismo archivo, se reduce la complejidad de los grafos y facilita integrar la generación de vídeo en flujos automatizados de contenido.
- Generación de vídeo en equipos con VRAM limitada: el autor reporta que funciona en GPU de 8 GB de VRAM, lo que abre el uso en estaciones de trabajo consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor reporta funcionamiento en 8 GB de VRAM; el modelo base es de 14B en FP8, por lo que se recomienda al menos 16-24 GB para mayor comodidad y resolución.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; por el tamaño y la precisión FP8, encajan GPU consumer de gama alta (RTX 3090/4090) y GPU de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, según el autor, incluso en 8 GB de VRAM.
- Opciones de despliegue: ComfyUI (flujo principal documentado con el nodo "Load Checkpoint"); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión de vídeo.
- Latencia y throughput: no disponibles; el diseño con 1 CFG y 4 pasos busca reducir el tiempo de generación, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PAVLIK1/WAN2.2-14B-Rapid-AllInOne | 14B | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face (repo de 1215,3 GB, obsoleto según autor) |
| Wan-AI/Wan2.2-I2V-A14B | 14B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-T2V-A14B | 14B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (modelo base) |

La comparativa se limita a los modelos base declarados, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que no mantiene el proyecto y que los modelos están obsoletos; no cabe esperar actualizaciones ni soporte.
- Las versiones tempranas (V2 a V7) presentan ruido y desplazamientos de color en I2V, especialmente en los primeros fotogramas; la V10 tiende a hacer zoom hacia el contenido del prompt.
- La compatibilidad con LoRAs es parcial: funciona con LoRAs de Wan 2.1 y con LoRAs "low noise" de Wan 2.2, pero no con las "high noise".
- Las variantes NSFW incorporan LoRAs de contenido para adultos y el propio autor las desaconseja para uso general; su uso conlleva riesgos de contenido inapropiado.
- El repositorio ocupa 1215,3 GB, lo que supone un coste de almacenamiento y descarga muy elevado.
- No hay información sobre sesgos, idiomas ni evaluación de calidad objetiva; al ser una fusión de pesos, la calidad depende de los modelos base y de los aceleradores combinados.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de modelos base conviene verificar las condiciones de los modelos Wan-AI originales y de los aceleradores/LoRAs incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/PAVLIK1/WAN2.2-14B-Rapid-AllInOne
- Modelo base I2V: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Modelo base T2V: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
