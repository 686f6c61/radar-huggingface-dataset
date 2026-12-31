# Rupert-Griffin12/Naidan-SockSlider

## Resumen

Naidan-SockSlider es un LoRA de concepto para generación de imágenes mediante difusión, publicado por Rupert-Griffin12 (Naidan) y diseñado para el modelo base Krea 2. Su función es añadir un control graduado del desgaste y la suciedad en la planta de calcetines deportivos de hombre adulto, manteniendo un encuadre fijo y una coherencia material entre niveles.

El LoRA actúa como un "slider" de cinco posiciones (etiquetas `socklevel0` a `socklevel4`), desde un calcetín impoluto hasta la presencia de barro húmedo adherido a la planta. Se combina con una palabra de activación (`sockslider`) y una etiqueta de enfoque (`socksolefocus`), y está empaquetado en un único archivo safetensors de 234,7 MB pensado para ComfyUI y otros flujos de difusión de archivo único.

El modelo es relevante en el nicho de LoRA de detalle y materiales para generación de imagen fotorrealista: permite iterar sobre una misma escena cambiando solo el nivel de desgaste sin alterar composición ni cámara, algo útil para pruebas de consistencia visual, prototipado de texturas y series comparativas de un mismo sujeto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusión base Krea 2; se distribuye como archivo único de difusión (diffusion-single-file) |
| Parámetros totales | no disponible (lo RA se distribuye como pesos del adaptador; el archivo pesa 234,7 MB) |
| Parámetros activos | no disponible |
| Longitud de contexto | no aplica (modelo de generación de imagen texto-a-imagen) |
| Tipos de cuantización | no disponible (pesos safetensors; el ejemplo registrado usa un checkpoint base `darkbeast3_krea2_fp8`) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (licencia "other" con cláusula de exclusión en la sección 2 contra Anthropic y las partes que define) |
| Formato de pesos | safetensors (archivo `sockslider--v3270689.safetensors`) |
| Tamaño del repositorio | 0,2 GB |
| Región | us |
| Pipeline | text-to-image |
| Descargas / likes | 12 descargas, 1 like |
| Fecha de creación / actualización | 2026-12-29 / 2026-12-31 |

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA entrenado sobre Krea 2, un modelo de difusión texto-a-imagen. El repositorio no documenta el tipo exacto de arquitectura del backbone (UNet o DiT), ni el número de parámetros entrenables del adaptador, ni el número de pasos, datos o composición del dataset de entrenamiento. Tampoco se indica si hubo algún tipo de afinado posterior con RLHF o DPO, algo que en general no aplica a este tipo de adaptadores de concepto.

La innovación práctica del LoRA es su diseño como interruptor graduado: en lugar de un único concepto de "suciedad", ofrece cinco etiquetas discretas (`socklevel0` a `socklevel4`) que se seleccionan de una en una. La model card recomienda pesos de 0,75 a 0,90, un peso de 0,88 en el ejemplo registrado, y el uso de un `Caption:` descriptivo del nivel de suciedad elegido cuando se trabaja con Krea 2. El ejemplo público documenta 22 pasos, CFG 1,25, sampler Euler con scheduler simple, sobre el checkpoint `darkbeast3_krea2_fp8`, con otros LoRA cargados adicionalmente.

## Capacidades

- Generación de imágenes de calcetines deportivos de hombre adulto con control graduado de desgaste y suciedad en la planta.
- Cinco niveles seleccionables mediante etiquetas: `socklevel0` (nuevo, limpio), `socklevel1` (uso ligero, polvo gris tenue), `socklevel2` (desgastado, fricción gris en planta y talón), `socklevel3` (uso intenso, manchas de sudor amarillentas y suciedad gris oscura) y `socklevel4` (barro húmedo adherido a la planta).
- Palabras de activación: `sockslider` (concepto) y `socksolefocus` (enfoque en la planta del calcetín).
- Fijación del foco en la planta del calcetín, evitando pies descalzos sucios o suciedad extendida a toda la escena, según las notas del autor.
- Integración con ComfyUI y flujos de difusión de archivo único.
- Compatibilidad declarada con prompts en chino e inglés; la model card incluye un bloque de ejemplo en inglés con `Caption:` descriptivo.
- Restricción de contenido: el autor indica que es solo para adultos (18+) y para sujetos masculinos adultos.

## Casos de uso

- Generación de series comparativas de material textil: fijar la misma escena y el mismo encuadre y generar cinco variantes cambiando solo la etiqueta de nivel, para evaluar la progresión visual del desgaste sin variar composición ni cámara.
- Prototipado de texturas y estudios de envejecimiento de tejidos: útil para ilustradores o diseñadores que necesitan referencias rápidas de cómo se ensucia y desgasta un calcetín deportivo de algodón en distintos grados.
- Pruebas de consistencia de un flujo LoRA en ComfyUI: el adaptador sirve como caso de prueba para medir cuánto se desplaza la escena al cambiar de etiqueta y ajustar pesos entre 0,75 y 0,90.
- Control de calidad de pipelines texto-a-imagen: al tener una variable controlada (el nivel de suciedad) y un foco fijo (`socksolefocus`), permite verificar que el modelo base respeta los prompts descriptivos de material.
- Producción de ilustraciones narrativas o deportivas: el ejemplo documentado sitúa a un atleta de baloncesto sentado en la pista tras un partido, con calcetines blancos de caña y las plantas hacia la cámara, un plano poco habitual y específico que el LoRA ayuda a estabilizar.
- Documentación de modelos de la misma serie: el autor publica adaptadores relacionados (calzado y calcetines realistas, colección de detalles de pies masculinos), por lo que este LoRA encaja en flujos mixtos donde se combinan varios adaptadores con pesos declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia del ecosistema, un LoRA de 234,7 MB sobre un modelo de difusión de imagen se ejecuta con el checkpoint base completo, cuya huella de VRAM depende del modelo (el ejemplo usa una variante fp8 de Krea 2); el LoRA añade una sobrecarga pequeña respecto al checkpoint.
- GPU recomendadas: no disponible en la información proporcionada. El ejemplo registrado se ejecutó con el checkpoint `darkbeast3_krea2_fp8`, lo que sugiere uso de GPU con soporte para pesos en fp8.
- Cabe en GPU de consumo: no disponible de forma explícita; depende del checkpoint base, no del LoRA.
- Opciones de despliegue: ComfyUI es la vía declarada en las etiquetas y en la model card; también es compatible con flujos de difusión de archivo único. No se documenta vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de imagen.
- Latencia y throughput: no disponible. Los parámetros del ejemplo público son 22 pasos, CFG 1,25, sampler Euler con scheduler simple, peso de LoRA 0,88.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros / tamaño | Contexto o resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-SockSlider | LoRA de concepto para Krea 2 (texto-a-imagen) | Adaptador de 234,7 MB; parámetros totales no disponibles | No aplica; genera imagen texto-a-imagen | MITNC-1.0 con exclusión de Anthropic | Hugging Face y Civitai (modelo 2892787, versión 3270689) |
| Naidan-Shoes-and-Socks-Realism | LoRA/texturas de calzado y calcetines del mismo autor | no disponible | No aplica | no disponible en la información | Hugging Face |
| Naidan-Real-Male-Shoes-and-Socks | LoRA de calzado y calcetines masculinos reales del mismo autor | no disponible | No aplica | no disponible en la información | Hugging Face |
| Naidan-MaleFeetCollect | LoRA de detalles de pies y calzado deportivo del mismo autor | no disponible | No aplica | no disponible en la información | Hugging Face |

No se han localizado comparativas con LoRA de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el autor restringe el concepto a hombre adulto y a calcetines de caña blancos en los ejemplos; el comportamiento fuera de ese perfil no está documentado. No se describen sesgos demográficos ni evaluaciones al respecto.
- Riesgo de alucinación: en modelos de difusión no hay alucinación textual, pero sí riesgo de artefactos y de desviación del concepto: la model card advierte explícitamente de que el foco debe estar en la planta del calcetín y no en pies descalzos sucios ni en una escena entera manchada.
- Limitaciones de contexto o idioma: no hay ventana de contexto; los prompts se han documentado en chino e inglés, y Krea 2 requiere un encabezado corto más un bloque `Caption:` que describa el nivel de suciedad para que el resultado sea fiable.
- Ajuste de pesos: el rango recomendado es 0,75-0,90; valores fuera de rango pueden saturar o diluir el efecto. El ejemplo público incluye otros LoRA cargados además de este (marcado con "＋"), por lo que conviene reproducir ese contexto si se busca el mismo resultado.
- Contenido para adultos: el autor restringe el uso a adultos (18+) y a sujetos masculinos adultos; el material resultante debe gestionarse en consecuencia.
- Restricciones de licencia: MITNC-1.0 es una licencia propia con cláusula de exclusión que afecta a Anthropic y a las partes definidas en su sección 2; los derechos de terceros y las condiciones de las capas superiores (por ejemplo, el modelo base Krea 2) prevalecen y deben revisarse por separado antes de cualquier uso comercial.
- Madurez del modelo: 12 descargas y 1 like, creado el 2026-12-29 y actualizado el 2026-12-31; la documentación de entrenamiento es escasa y no hay benchmarks ni informes de robustez.
- Dependencia del modelo base: la calidad final depende del checkpoint Krea 2 y de su cuantización (el ejemplo usa fp8), no solo del LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-SockSlider
- Archivo de pesos safetensors: https://huggingface.co/Rupert-Griffin12/Naidan-SockSlider/resolve/main/sockslider--v3270689.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-SockSlider/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-SockSlider/blob/main/SHA256SUMS.txt
- Cartera del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2892787
- Serie de detalles y materiales: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details
- Serie de calzado y tejidos: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/details/details-footwear
- Publicación original en Civitai: https://civitai.com/models/2892787
- Versión en Civitai: https://civitai.com/models/2892787?modelVersionId=3270689
- Imágenes de ejemplo en Civitai: https://civitai.com/images/140956897 y https://civitai.com/images/140956901
- Colección Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-08-details-and-materials-6b339d782d45f98187fefbab
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Shoes-and-Socks-Realism, https://huggingface.co/Rupert-Griffin12/Naidan-Real-Male-Shoes-and-Socks, https://huggingface.co/Rupert-Griffin12/Naidan-MaleFeetCollect
