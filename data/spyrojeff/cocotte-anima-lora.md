# spyrojeff/cocotte-anima-lora

## Resumen

cocotte-anima-lora es un LoRA de personaje entrenado sobre el modelo base Anima (circlestone-labs/Anima) que reproduce un peluche real llamado "cocotte", inspirado en el personaje Satono Diamond de Umamusume. Lo desarrolla el usuario spyrojeff y se publica en Hugging Face bajo licencia MIT. El LoRA fija como prioridad principal la textura de peluche mate y la forma de la cara (ojos bordados, mejillas redondas, pelo corto marrón), mientras que la ropa se trata como un recurso intercambiable mediante cola de prompt.

Se entrenó con 39 imágenes (33 fotorrealistas recaptionadas y 6 fotos originales del peluche real) durante 1872 pasos con el script `lora_anima` de sd-scripts, dimensión 16 y alpha 16, learning rate 1e-4, 12 épocas y un loss medio final de 0.0795. El repositorio ocupa aproximadamente 0.1 GB y contiene el safetensors final, muestras, scripts de conversión y el fichero de configuración TOML.

Es relevante porque documenta de forma muy detallada el pipeline completo (dataset, entrenamiento, conversión a diffusers, sampler er_sde y ajustes de scheduler) y porque muestra una práctica poco común: la ropa no se aprende como identidad fija sino como "cola de prompt" intercambiable, lo que facilita reutilizar el personaje con distintos atuendos sin reentrenar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter de bajo rango) sobre el modelo base Anima; red `lora_anima` con dim 16 y alpha 16, aplicada solo al UNet |
| Parametros totales | No disponible (el LoRA es de rango 16; el repo pesa 0.1 GB, pero no se indica el número exacto de parámetros del adapter) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el entrenamiento y la inferencia documentados usan bf16 |
| Idiomas soportados | Coreano (ko), según la etiqueta de idioma del repositorio |
| Licencia | MIT |
| Formato de pesos | safetensors (`cocotte_anima_v5.safetensors`, formato ComfyUI; existe conversión a formato diffusers mediante script) |
| Modelo base | circlestone-labs/Anima (checkpoint `anima_baseV10`) |
| Encoder de texto | Qwen3-0.6B base |
| VAE | qwen_image_vae |
| Resolucion de entrenamiento | 1024x1024 (buckets 512-1536) |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el UNet del modelo Anima, un modelo de difusion de la familia de image generation. La configuración de entrenamiento usa `networks.lora_anima`, dim 16, alpha 16, solo UNet, learning rate 1e-4 con AdamW8bit en modo constant, timestep sigmoid, flow shift 1.0, 12 épocas, bf16, gradient checkpointing, caché de latentes y de text encoder, y semilla 1337. El dataset tiene 39 imágenes con 4 repeticiones, lo que da 1872 pasos con batch 1 a 1024x1024.

El dataset combina 33 imágenes fotorrealistas recaptionadas (conservando escena e iluminación, sustituyendo solo ropa e identidad) con 6 fotos originales del peluche real que actúan como anclas de textura y composición. Las captions siguen una gramática de cuatro bloques: token disparador `cocotte`, tres tokens de textura, once tokens de forma de cara y una cola de escena más ropa. La distribución de ropa es 28 con atuendo estándar, 5 con medias lisas y 6 con recortes de piernas y pies. Se documentan tres ejecuciones: v4 (33 imágenes, 1584 pasos, loss 0.0845, línea base), v5 (39 imágenes, 1872 pasos, loss 0.0795, versión desplegada) y v6 (loss 0.0794, descartada salvo por las pruebas de intercambio de ropa y la galería).

Una innovación técnica destacable es el uso obligatorio del sampler `er_sde` con scheduler simple y shift 3.0. El autor documenta que con el sampler Euler determinista por defecto la textura de pelo, el bordado y las partículas se suavizan en exceso: en una comparativa de 10 pares, la métrica de bordes pasa de 814 a 918 y la saturación de 50.7 a 59.6 al usar er_sde, con una ganancia de ruido por paso de 0.82 frente a 5.42 de Euler. También documenta la conversión de pesos ComfyUI a diffusers mediante un script propio, ya que cargar el safetensors directamente en diffusers no empareja ningún módulo.

## Capacidades

- Generación de imágenes de un personaje de peluche concreto (cocotte) con textura de fieltro mate, bordado y forma de cara consistente.
- Control de atuendo mediante cola de prompt: atuendo estándar (chaleco azul marino, pajarita amarilla, medias rayadas verde y blanco), atuendo artístico (chaleco morado, ribete blanco) y atuendo de barista (delantal, camisa blanca, pañuelo).
- Control de pose y fondo mediante el bloque de escena del prompt (por ejemplo, fondo de bosque o de mar y playa).
- Fidelidad de identidad robusta al cambio de ropa: el autor verifica que la forma de cara, la textura mate, el bordado y el lazo verde se mantienen al cambiar de atuendo.
- Soporte de prompt negativo específico para evitar artefactos (baja calidad, desenfoque, artefactos JPEG, sepia, lazo morado, orejas caídas).
- No es un modelo de lenguaje: no tiene tool calling, razonamiento multi-paso ni capacidades de agente.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Generación de ilustraciones de personaje consistente: usar el LoRA con fuerza 1.0 sobre Anima para producir retratos del peluche cocotte en distintas escenas manteniendo la identidad facial y la textura de fieltro.
- Creación de galerías de producto o merchandising: generar variantes del peluche en fondos de bosque y playa con poses rotatorias, útil para catálogos de juguetes o fichas de producto.
- Pruebas de diseño de vestuario: sustituir la cola de ropa para evaluar atuendos alternativos (chaleco morado, delantal de barista) sin reentrenar el LoRA, manteniendo la cara y la textura intactas.
- Integración en pipelines ComfyUI: cargar `cocotte_anima_v5.safetensors` con `LoraLoaderModelOnly` a fuerza 1.0 y el sampler er_sde para flujos de generación por lotes.
- Integración en pipelines diffusers: convertir el LoRA con el script incluido, cargar con `load_lora_weights` y sobrescribir el paso del scheduler con er_sde para reproducir los resultados de ComfyUI fuera de ese entorno.
- Investigación sobre entrenamiento de LoRA de personajes: el repositorio documenta configuración TOML, gramática de captions, curvas de loss y comparativas de sampler, lo que lo convierte en material de referencia para reproducir el pipeline.
- Prototipado de personajes derivados: partir de este LoRA como base para personajes de peluche similares, reutilizando el esquema de bloques de caption y la separación entre identidad y ropa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor sí aporta métricas internas de calidad de imagen en la comparativa de samplers: bordes 814 con Euler frente a 918 con er_sde, y saturación 50.7 frente a 59.6, medidas sobre 10 pares de imágenes. También reporta un loss medio de entrenamiento de 0.0795 en la versión desplegada (v5).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10.2 GB en bf16 según el autor (medido en diffusers).
- GPU recomendadas: no se especifican modelos concretos; por el consumo de VRAM, encajan GPU de 12 GB o más (por ejemplo, RTX 3060 de 12 GB, RTX 4070, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM en bf16; no se documentan requisitos para cuantizaciones menores.
- Opciones de despliegue: ComfyUI (flujo documentado con UNETLoader, LoraLoaderModelOnly, KSampler y VAELoader) y diffusers mediante `AnimaModularPipeline` con el LoRA convertido y el scheduler sobrescrito con er_sde.
- Latencia y throughput estimados: aproximadamente 32 segundos por imagen a 1024x1024 en bf16 con diffusers, según el autor.
- Ajustes de inferencia obligatorios: sampler er_sde, scheduler simple con shift 3.0, 30 pasos, denoise 1.0, CFG 4.0, tamaño 1024x1024, fuerza de LoRA 1.0 (0.85 como tarjeta suave).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cocotte-anima-lora | LoRA de personaje sobre Anima | No disponible (rango 16, repo 0.1 GB) | No disponible | MIT | Hugging Face |
| circlestone-labs/Anima (base) | Modelo de difusion base | No disponible | No disponible | No disponible | Hugging Face |
| LoRA de personaje típico (sd-scripts) | LoRA de personaje sobre SD o similares | Rango variable (8-32) | No disponible | Variable según autor | Hugging Face / Civitai |

No se dispone de datos de benchmarks ni de parámetros exactos de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a tipo, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un LoRA de personaje, no un modelo de lenguaje: no genera texto, código ni razonamiento.
- El resultado depende críticamente del sampler y del scheduler; con Euler determinista por defecto se pierde la textura de pelo y el bordado, según las mediciones del autor.
- La carga en diffusers requiere conversión previa de pesos con el script incluido; el safetensors de ComfyUI no empareja módulos directamente.
- El LoRA está entrenado con 39 imágenes, un dataset pequeño, lo que puede limitar la generalización a poses, ángulos o escenas no vistas.
- El personaje está inspirado en Satono Diamond de Umamusume; el autor cita créditos de terceros en las fotos originales (©2021 LIPOZAP, ©2023 HYPERGRYPH), lo que puede afectar al uso comercial más allá de la licencia MIT del repositorio.
- La ropa está diseñada como cola de prompt intercambiable, no como identidad fija; cambios de atuendo fuera de los documentados pueden degradar la consistencia.
- El idioma declarado es coreano y la documentación está mayoritariamente en coreano, lo que puede dificultar su uso a lectores no familiarizados.
- Riesgo de alucinación visual propio de los modelos de difusión: detalles del personaje (bordado, lazo, cicatriz) pueden deformarse en resoluciones distintas de 1024x1024 o con fuerzas de LoRA alejadas de 1.0.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo base Anima.

## Enlaces

- Hugging Face: https://huggingface.co/spyrojeff/cocotte-anima-lora
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Versión diffusers del base: circlestone-labs/Anima-Base-v1.0-Diffusers (referenciada en la model card, sin URL completa en la información disponible)
- Repositorio sd-scripts (script `lora_anima`): no disponible en la información proporcionada
- Workflow ComfyUI y scripts de conversión: incluidos en el repositorio del modelo (`scripts/anima_api_workflow.json`, `scripts/anima_diffusers_ersde.py`, `scripts/anima_lora_convert.py`)
