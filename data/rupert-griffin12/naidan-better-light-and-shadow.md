# Rupert-Griffin12/Naidan-Better-Light-and-Shadow

## Resumen

Naidan-Better-Light-and-Shadow es un LoRA de control de iluminación y sombras para modelos de difusión de texto a imagen, publicado por el usuario Rupert-Griffin12 dentro de la serie artística «Naidan» (明暗控制 · Better Light & Shadow). No es un modelo base autónomo: se distribuye como archivos `safetensors` de un solo archivo (formato `diffusion-single-file`) pensados para cargarse sobre checkpoints de Krea 2 y MOSS Image, principalmente en ComfyUI. Su función es hacer que el modelo base respete de forma explícita la dirección de la luz, las sombras proyectadas y las superficies que permanecen en penumbra.

El repositorio ocupa 0,4 GB e incluye dos versiones del adaptador: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB), ambas activadas con la misma palabra de disparo, `lightshadowart`. El modelo está etiquetado para chino e inglés y se publica bajo la licencia MITNC-1.0, una licencia personalizada cuyo artículo 2 excluye a Anthropic y a las partes relacionadas que define.

Su relevancia es acotada pero concreta: el control de luz física es uno de los puntos débiles habituales de los modelos de difusión, y este LoRA ofrece un ajuste ligero (un único archivo, sin necesidad de reentrenar el checkpoint) que se puede aplicar a dos bases distintas con parámetros de muestreo documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion de texto a imagen; no es un modelo base |
| Parametros totales | no disponible (adaptador; pesos en archivos de 234,7 MB para Krea 2 y 148,7 MB para MOSS Image) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, sin ventana de contexto textual propia) |
| Tipos de cuantizacion | no disponible (los archivos se distribuyen en `safetensors`; el checkpoint base determina la precision, p. ej. `bf16` en el ejemplo de Krea 2) |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (`license: other`), con exclusion explicita de Anthropic y partes relacionadas en la seccion 2 |
| Formato de pesos | safetensors (archivo unico, `diffusion-single-file`) |

## Arquitectura y entrenamiento

El artefacto es un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas de atención y proyección de un modelo de difusión preentrenado. El repositorio no documenta el rango, los módulos objetivo ni la receta de entrenamiento (número de imágenes, pasos, tasa de aprendizaje o composición del dataset). Tampoco se indica si se entrenó con pares de anotaciones de iluminación o mediante curación manual de un conjunto de imágenes con luz direccional.

Los parámetros de muestreo sí están documentados para dos combinaciones verificadas: con el checkpoint `darkbeast5C_K2T_bf16` (Krea 2) se recomienda intensidad de LoRA 1, 8 pasos, CFG 1 y sampler Euler con schedule simple; con `pornmasterMoss_mix_v2` (MOSS Image) se recomienda intensidad 0,8, 35 pasos, CFG 3 y sampler `er_sde` con schedule simple. El autor advierte que las muestras publicadas con marca «＋» tenían otros LoRA cargados adicionalmente, por lo que la intensidad indicada corresponde solo a este archivo. El texto de la publicación en Civitai describe el objetivo: interiores domésticos habitados con estanterías, plantas y madera desgastada, iluminados a través de celosías, contraventanas, claraboyas, puertas o una única lámpara de pie, con profundidad tonal marcada y marcos de puerta oscuros en primer plano.

## Capacidades

- Generación de imágenes de texto a imagen con control explícito de la dirección de la luz, las sombras proyectadas y las zonas en sombra, aplicando el LoRA sobre Krea 2 o MOSS Image.
- Interpretación de descripciones de esquema de luz: luz de puerta fría a contraluz, luz solar filtrada por celosía o luz cálida suave de lámpara.
- Control de la profundidad tonal y de la separación entre primer plano y fondo (marcos oscuros, zonas de penumbra).
- Funciona con interiores habitados y también con habitaciones vacías, según las notas del autor.
- Compatible con ComfyUI y con el cargador de LoRA estándar de los pipelines de difusión que admitan `safetensors` de archivo único.
- No dispone de tool calling, razonamiento multi-paso, modo de pensamiento, visión, audio ni capacidades de agente: es un adaptador de generación de imagen.
- Capacidad multilingüe limitada al prompt en chino e inglés.

## Casos de uso

- Arquitectura e interiorismo conceptual: generar variantes de una misma escena con esquemas de luz distintos (contraluz de puerta, luz filtrada por celosía, lámpara cálida) para presentar opciones al cliente antes de renderizar en 3D.
- Ilustración editorial y de cómic: fijar la dirección de la luz y las sombras proyectadas en una viñeta para mantener coherencia entre planos de una misma secuencia.
- Dirección de arte para publicidad: producir bocetos rápidos de bodegones o interiores con profundidad tonal marcada y primer plano oscuro, usando Krea 2 con 8 pasos y CFG 1 para iterar a bajo coste.
- Previsualización de iluminación en producción audiovisual: explorar cómo afecta una claraboya o una contraventana a una localización antes de rodar, con prompts en inglés o chino.
- Generación de fondos y «moodboards» para proyectos web o de videojuegos: interiores con luz direccional coherente que sirven como base para pintado posterior.
- Flujos por lotes en ComfyUI: integrado en un grafo que aplique el LoRA con intensidad 0,8 sobre MOSS Image (35 pasos, CFG 3, `er_sde`) para generar series consistentes de una misma estancia.
- Exploración artística personal: la serie Naidan está orientada a un portafolio de autor, por lo que el caso de uso natural es la producción de imágenes de estilo propio con control fino de la luz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor no reporta métricas cuantitativas (FID, CLIP score, comparativas automáticas) ni evaluaciones humanas sistemáticas; la evidencia de funcionamiento se limita a las imágenes de ejemplo enlazadas a Civitai y al portafolio.

## Requisitos de hardware

- El LoRA en sí ocupa 234,7 MB (Krea 2) o 148,7 MB (MOSS Image); el requisito real de VRAM lo marca el checkpoint base, no el adaptador.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende por completo del modelo de difusión sobre el que se aplique y de la precisión de carga (el ejemplo documentado usa `bf16`).
- GPU recomendadas: no disponible; no se especifican modelos de GPU en la documentación.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; vendrá determinada por el checkpoint base y la resolución de generación.
- Opciones de despliegue: ComfyUI (soporte explícito, etiqueta `comfyui`) y cualquier pipeline de difusión que cargue LoRA en `safetensors` de archivo único. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de imagen.
- Latencia y throughput: no disponibles. Los pasos de muestreo recomendados (8 con CFG 1 en Krea 2; 35 con CFG 3 en MOSS Image) sugieren que la variante de Krea 2 está pensada para iteración rápida, pero no hay cifras de tiempo por imagen.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Better-Light-and-Shadow | LoRA de control de luz para Krea 2 y MOSS Image | no disponible (adaptador de 148,7-234,7 MB) | no aplica | sin benchmarks; evidencia visual en Civitai | MITNC-1.0 (excluye Anthropic) | Hugging Face y Civitai, 43 descargas |
| Naidan-Freeze-Flash-Shot | LoRA de la misma serie (fotografía con flash) | no disponible | no aplica | sin benchmarks publicados en la información | no disponible | Hugging Face |
| Naidan-Dim-Intimate-Scene | LoRA de la misma serie (escena íntima con poca luz) | no disponible | no aplica | sin benchmarks publicados en la información | no disponible | Hugging Face |
| LoRA genéricos de iluminación para SDXL/Flux | LoRA de control de luz | no disponible | no aplica | variable según autor | habitualmente abiertas | Civitai, Hugging Face |

No se dispone de datos comparativos cuantitativos frente a alternativas de la misma categoría; la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un checkpoint base compatible (Krea 2 o MOSS Image) y no funcionará correctamente con otras bases.
- Los parámetros de muestreo documentados son específicos de los checkpoints de ejemplo (`darkbeast5C_K2T_bf16` y `pornmasterMoss_mix_v2`); con otros checkpoints habrá que reajustar intensidad, pasos y CFG.
- Las muestras publicadas con marca «＋» incluían otros LoRA cargados, de modo que los resultados reproducidos solo con este archivo pueden diferir de las imágenes mostradas.
- Sesgos conocidos: no documentados por el autor. El sesgo estilístico es evidente (interiores domésticos, profundidad tonal marcada), lo que limita su uso fuera de ese dominio visual.
- Riesgo de alucinación: no aplica en el sentido textual; en imagen se traduce en sombras inconsistentes o direcciones de luz contradictorias cuando el prompt es ambiguo o la intensidad del LoRA es baja.
- Limitaciones de idioma: solo chino e inglés en la documentación de prompts; el comportamiento con prompts en castellano no está verificado.
- Licencia MITNC-1.0: es una licencia personalizada con una cláusula de exclusión explícita hacia Anthropic y partes relacionadas en su sección 2, lo que puede impedir su uso en productos de esas entidades y exige revisión legal antes de un despliegue comercial. Los derechos de terceros y las licencias upstream aplicables se mantienen.
- Advertencia de contenido: el checkpoint de ejemplo para MOSS Image se denomina `pornmasterMoss_mix_v2`, lo que sugiere que parte de la comunidad de uso orienta estos LoRA a contenido para adultos; conviene revisar las políticas de contenido antes de integrarlo en productos comerciales.
- Repositorio con muy poca tracción (43 descargas, 1 like) y creado el 29 de diciembre de 2026: no hay historial suficiente para evaluar estabilidad ni mantenimiento.
- El contenido de la ficha se basa exclusivamente en la model card y los metadatos; no se ha validado el funcionamiento del LoRA de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Light-and-Shadow
- Licencia (MITNC-1.0): https://huggingface.co/Rupert-Griffin12/Naidan-Better-Light-and-Shadow/blob/main/LICENSE
- Sumas de verificación SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Better-Light-and-Shadow/blob/main/SHA256SUMS.txt
- Descarga Krea 2 (234,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Better-Light-and-Shadow/resolve/main/lightshadowart_krea2--v3459297.safetensors
- Descarga MOSS Image (148,7 MB): https://huggingface.co/Rupert-Griffin12/Naidan-Better-Light-and-Shadow/resolve/main/lightshadowart--v3454405.safetensors
- Publicación original en Civitai: https://civitai.com/models/3039481
- Versión Krea 2 en Civitai: https://civitai.com/models/3039481?modelVersionId=3459297
- Versión MOSS Image en Civitai: https://civitai.com/models/3039481?modelVersionId=3454405
- Portafolio Naidan: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie «Light & Weather»: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/light
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3039481
- Colección Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-04-light-and-weather-6b339cd35dfe6706db82e1b1
- Obra relacionada, Freeze Flash Shot: https://huggingface.co/Rupert-Griffin12/Naidan-Freeze-Flash-Shot
- Obra relacionada, Dim Intimate Scene: https://huggingface.co/Rupert-Griffin12/Naidan-Dim-Intimate-Scene
