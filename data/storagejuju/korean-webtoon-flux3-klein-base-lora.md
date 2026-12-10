# storagejuju/korean-webtoon-flux3-klein-base-lora

## Resumen

Korean Webtoon LoRA es un adaptador de bajo rango (LoRA) entrenado sobre el modelo de difusion base FLUX.3 Image Klein Base, desarrollado por el usuario storagejuju. Su proposito es especializar la generacion texto-a-imagen de FLUX.3 en el estilo visual del webtoon coreano en color (manhwa): contornos nitidos de personajes, sombreado cel tipico del comic digital y direccion de encuadre consistente. No es un modelo autonomo, sino un adaptador que requiere el modelo base de Black Forest Labs, que es de acceso restringido (gated).

El adaptador se entreno con 3.015 imagenes y captions en coreano, todas ellas encabezadas por la frase disparadora fija "컬러 한국 웹툰의 한 장면", y utiliza un formato de prompt estructurado con etiquetas exactas de plano, angulo e iluminacion. El checkpoint publicado corresponde al paso 1.500, seleccionado por perdida de validacion minima (0,604), y pesa 135.314.640 bytes (unos 0,1 GB), lo que lo hace muy ligero de distribuir.

La relevancia actual reside en su caracter de adaptador QLoRA de bajo coste para un modelo de difusion reciente y en la documentacion inusualmente detallada de su pipeline de entrenamiento y reproduccion (versiones fijadas, revision del modelo base, hash SHA-256). Esta orientado a ilustradores y desarrolladores que quieran generar viñetas de webtoon con un control de encuadre predecible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusion FLUX.3 Image Klein Base; proyecciones objetivo to_q, to_k, to_v, to_out.0 |
| Parametros totales | No disponible (adaptador de 135.314.640 bytes; el modelo base no se distribuye) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen; no aplica ventana de texto) |
| Tipos de cuantizacion | Entrenado con NF4 QLoRA y computo FP32; el adaptador se distribuye en safetensors; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | flux-kommunity-license (license: other, con LICENSE.md) |
| Formato de pesos | pytorch_lora_weights.safetensors (diffusers/peft) |
| Rango / alpha | 32 / 32 |
| Dropout LoRA | 0,1 |
| Resolucion de entrenamiento | 512 (configuracion basada en area) |
| Paso seleccionado | 1.500 |
| Perdida de validacion | 0,6040568351745605 |
| Imagenes de entrenamiento | 3.015 (validacion: 362) |
| Frase disparadora | "컬러 한국 웹툰의 한 장면" (obligatoria, en coreano) |
| Modelo base (revision) | black-forest-labs/flux-3-image-klein-base @ 617a460237d514f6affc64684ca4e7fb2edecd5c |
| SHA-256 del adaptador | ea202c002d86dd2921c896ff27d25e99c3a5a4870d7c37ec0384f2b701f5cf9c |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 32 insertado en las proyecciones de atencion (to_q, to_k, to_v y to_out.0) del transformer de difusion de FLUX.3 Image Klein Base. El entrenamiento empleo NF4 QLoRA con computo en FP32, dropout de 0,1, batch size de 1, tasa de aprendizaje 0,0001, semilla 42 y una planificacion de 2 epocas, ejecutado con SimpleTuner (commit 852868bbb5285f971b9660d3b6ea9f202202b972). El conjunto de datos consta de 3.015 imagenes con captions en coreano y una particion de validacion de 362 imagenes; la perdida de validacion se muestreo sobre 32 imagenes.

Cada caption sigue un formato fijo: la frase disparadora, una descripcion en lenguaje natural de personaje, vestuario, expresion, accion y fondo, y un bloque "화면 연출" con exactamente un valor de cada uno de tres grupos de etiquetas (plano, angulo e iluminacion). La distribucion esta fuertemente sesgada: el plano medio aparece en 2.278 imagenes, el angulo a nivel de ojos en 2.435 y la iluminacion frontal en 2.337, mientras que combinaciones como plano largo (40) o iluminacion inferior (55) son escasas. La combinacion medio + nivel de ojos + frontal concentra 1.485 imagenes. No se declaran tokens especiales adicionales ni se distribuyen imagenes, captions originales, estados del optimizador ni pesos del modelo base.

## Capacidades

- Generacion de imagenes texto-a-imagen en estilo webtoon coreano en color, con enfasis en contornos nitidos y sombreado cel.
- Control estructurado de encuadre mediante etiquetas exactas de plano (미디엄 샷, 클로즈업 샷, 풀 샷, 롱 샷), angulo (아이레벨, 로우앵글, 하이앵글) e iluminacion (전면조명, 상부조명, 측면조명, 역광조명, 하부조명).
- Comprension de captions en coreano en lenguaje natural para describir personajes, vestuario, expresiones, acciones y fondos.
- Soporte de prompts en ingles a nivel de metadatos, aunque el autor advierte que la generacion con prompts solo en ingles no ha sido validada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Produccion de viñetas de webtoon: generar paneles individuales con el estilo del comic digital coreano usando la frase disparadora y el formato de caption estructurado, lo que permite mantener coherencia visual entre escenas de un mismo episodio.
- Previsualizacion de storyboards: describir en coreano la accion, el vestuario y el fondo de cada plano y fijar plano, angulo e iluminacion con las etiquetas exactas para obtener bocetos rapidos antes del entintado final.
- Generacion de personajes recurrentes: reutilizar descripciones de apariencia y vestuario en lenguaje natural para producir variaciones de un mismo personaje en distintos encuadres, apoyandose en la fuerte representacion del plano medio y el angulo a nivel de ojos.
- Ilustracion de portadas y promocionales: usar combinaciones de plano y angulo menos frecuentes (por ejemplo, plano completo con angulo contrapicado) para composiciones mas dramaticas, asumiendo menor fiabilidad en etiquetas escasas.
- Prototipado para estudios de manhwa: integrar el adaptador en un pipeline de diffusers para generar material de referencia y validar direccion de arte antes de encargar ilustracion humana.
- Experimentacion en investigacion de personalizacion: servir como caso de estudio reproducible de QLoRA sobre un modelo de difusion reciente, con versiones de paquetes y revision del modelo base fijadas para replicar el entrenamiento.
- Localizacion de contenido coreano: generar ilustraciones a partir de captions redactados directamente en coreano, evitando la traduccion al ingles que el autor desaconseja.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (FID, CLIP score, etc.) en la informacion disponible. El autor unicamente documenta una comparacion cualitativa y de rendimiento de inferencia entre el modelo base y el adaptador con el mismo prompt, semilla y configuracion:

| Metrica | Base | LoRA (paso 1.500) |
|---|---:|---:|
| Resolucion | 512 × 640 | 512 × 640 |
| Pasos de inferencia | 50 | 50 |
| Tiempo de generacion | 372,81 s | 388,84 s |
| VRAM pico asignada | 7,514 GiB | 7,514 GiB |
| Escala LoRA | 0 | 1,0 |
| Capas LoRA activas | no aplica | 172 |

Las mediciones se realizaron en una Tesla T4 de Colab, con semilla 42 y sin postprocesado; los tiempos excluyen la descarga y la carga inicial del modelo. No se aportan metricas objetivas de calidad ni comparaciones con otros adaptadores de estilo.

## Requisitos de hardware

- VRAM estimada: el autor reporta un pico de 7,514 GiB durante la generacion a 512 × 640 con 50 pasos en una Tesla T4, incluyendo el modelo base y el adaptador cargados.
- GPU recomendadas: Tesla T4 es suficiente para el flujo verificado; A100 y H100 permiten resoluciones mayores y mayor throughput; RTX 4090 es adecuada por su VRAM (24 GB) para resoluciones mas altas.
- GPU de consumo: cabe en tarjetas con al menos 8 GB de VRAM para la configuracion probada; tarjetas con 12-16 GB permiten margen para resoluciones superiores.
- Opciones de despliegue: diffusers 0.43.0 con peft, transformers y bitsandbytes; el pipeline modular de FLUX.3 requiere eliminar el bloque prompt_upsampler cuando se pasan captions completos en coreano.
- Versiones verificadas: diffusers 0.43.0, transformers 5.23.0, peft 0.21.3, bitsandbytes 0.50.2, accelerate 1.15.0, huggingface-hub 2.6.0, safetensors 0.8.0, sentencepiece 0.2.3, protobuf 7.36.2, PyTorch 2.14.1+cu130.
- Latencia: aproximadamente 373-389 s por imagen a 512 × 640 y 50 pasos en T4; no se documenta throughput en otras GPU.
- El modelo base esta restringido (gated) y requiere autenticacion con la cuenta propia de Hugging Face o la variable de entorno HF_TOKEN.

## Comparativa con modelos similares

No se dispone de informacion sobre otros adaptadores LoRA de estilo webtoon coreano para FLUX.3 Image Klein Base ni de datos de rendimiento comparables en la informacion proporcionada.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Korean Webtoon LoRA (este) | LoRA sobre FLUX.3 Klein Base | adaptador de 135 MB | no aplica | flux-kommunity-license | publico, requiere modelo base gated |
| FLUX.3 Image Klein Base | modelo de difusion base | no disponible | no aplica | flux-kommunity-license | gated en Hugging Face |
| Otros adaptadores de estilo webtoon | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere el modelo base FLUX.3 Image Klein Base, de acceso restringido, y la revision concreta 617a460237d514f6affc64684ca4e7fb2edecd5c para reproducir el comportamiento documentado.
- La frase disparadora debe ser exactamente "컬러 한국 웹툰의 한 장면"; el autor advierte que los prompts solo en ingles y otras frases disparadoras no han sido validados.
- Las etiquetas de plano, angulo e iluminacion deben ser las exactas del entrenamiento; el uso de etiquetas en ingles o de tokens nuevos no se corresponde con el formato aprendido.
- Fuerte desequilibrio en el dataset: el plano medio, el angulo a nivel de ojos y la iluminacion frontal dominan; las etiquetas escasas (plano largo, iluminacion inferior o trasera) no han sido validadas y su rendimiento es incierto.
- Riesgo de sesgo estilistico: al estar entrenado con un unico estilo y una unica distribucion de encuadres, puede reproducir composiciones repetitivas y limitarse a variaciones del plano medio frontal.
- Riesgo de alucinacion visual: como todo modelo de difusion, puede generar anatomia incorrecta, texto ilegible o incoherencias entre la descripcion y la imagen resultante.
- No se distribuyen imagenes, captions originales, estados del optimizador ni pesos del modelo base, lo que limita la auditoria del dataset y la reproduccion exacta del entrenamiento.
- Licencia flux-kommunity-license: es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que impone condiciones adicionales sobre el modelo base y sus derivados.
- El checkpoint publicado es el paso 1.500 seleccionado por validacion, no un checkpoint reanudable de las 2.100 iteraciones planificadas.
- El autor no reclama exito de generacion para todos los prompts de ejemplo; solo el prompt del cafe esta verificado en report.json.
- No se han publicado benchmarks objetivos de calidad ni comparaciones con otros adaptadores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/storagejuju/korean-webtoon-flux3-klein-base-lora
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- Registro de validacion (report.json): https://huggingface.co/storagejuju/korean-webtoon-flux3-klein-base-lora/blob/main/examples/report.json
- Imagen comparativa: https://huggingface.co/storagejuju/korean-webtoon-flux3-klein-base-lora/blob/main/examples/comparison.png
- Licencia: https://huggingface.co/storagejuju/korean-webtoon-flux3-klein-base-lora/blob/main/LICENSE.md
- SimpleTuner (herramienta de entrenamiento): https://github.com/bghira/SimpleTuner
- Diffusers: https://github.com/huggingface/diffusers
