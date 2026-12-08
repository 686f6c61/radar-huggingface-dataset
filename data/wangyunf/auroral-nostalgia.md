# wangyunf/AURORAL-Nostalgia

## Resumen

AURORAL Nostalgia (极光旧梦) es un LoRA de estilo para el modelo de generación de imágenes Krea 2, desarrollado por el usuario wangyunf. No es un modelo de lenguaje ni un pipeline completo de difusión, sino un adaptador de bajo rango (LoRA) que se aplica sobre el modelo base Krea 2 Turbo para superponer una estética cinematográfica concreta: luz direccional cálida, rim light dorado, bloom suave, medios tonos enriquecidos y un grano analógico fino. Su función es modificar la iluminación y el grading de color de la imagen generada sin alterar el sujeto ni la composición.

El adaptador es de doble estilo: la etiqueta `cel shading` inclina el resultado hacia un acabado anime, mientras que `photograph` lo aproxima a un look realista. Se distribuye en cuatro rangos (rank128, rank64, rank32 y rank16), donde rank128 es el peso completo y los rangos menores son reducciones SVD del mismo. El repositorio ocupa 3,4 GB e incluye las versiones v1.0 y v1.1 gratuitas; la v1.2 es de pago.

Es relevante para flujos de trabajo de generación de imágenes con ComfyUI que busquen un acabado visual coherente y reproducible sin reentrenar el modelo base. Conviene subrayar que, pese a la etiqueta `library_name: diffusers`, no es un pipeline de diffusers y no puede cargarse con `DiffusionPipeline`; la etiqueta existe solo para que Hugging Face contabilice las descargas de los archivos `.safetensors`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion Krea 2 Turbo |
| Parametros totales | no disponible (pesos LoRA; rank128 = 872 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible (se distribuye en ranks 128, 64, 32 y 16 via SVD) |
| Idiomas soportados | en (prompts en ingles) |
| Licencia | auroral-nostalgia (other; ver LICENSE.md del repositorio GitHub) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un conjunto de matrices de bajo rango que se inyectan en las capas del modelo base Krea 2 Turbo para adaptar su comportamiento sin modificar los pesos originales. El adaptador se aplica mediante el nodo `LoraLoaderModelOnly` de ComfyUI con `strength_model = 1.0` por defecto (1.3–1.5 para un efecto de luz más intenso; las imágenes de muestra oficiales usan 1.5). El pipeline de referencia emplea el sampler euler con scheduler simple, 10 pasos, CFG 1.0, resolución de lado corto 1024 y prompt negativo vacío.

El repositorio ofrece cuatro rangos por versión: rank128 es el peso completo y los ranks 64, 32 y 16 son reducciones SVD del mismo, con tamaños de 872 MB, 436 MB, 218 MB y 109 MB respectivamente. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento, el número de pasos, la composición de las imágenes ni si se emplearon técnicas como RLHF o DPO (no aplicables a un LoRA de estilo). El modelo base declarado es `krea2`, y el flujo recomendado usa el checkpoint `krea2_turbo_nvfp4`, el codificador de texto `qwen3vl_4b_fp8_scaled` (con `type=krea2`) y el VAE `qwen_image_vae`.

## Capacidades

- Generación de imágenes text-to-image con estética cinematográfica y grading de película analógica.
- Superposición de luz direccional cálida, rim light dorado, bloom suave y grano fino sobre la imagen base.
- Doble estilo conmutable: `cel shading` (anime) y `photograph` (realista).
- Preservación del sujeto y la composición originales; el adaptador actúa sobre la iluminación y el color.
- Compatibilidad con ComfyUI mediante `LoraLoaderModelOnly`.
- Soporte de prompts estructurados en seis segmentos: sujeto, cámara, luz, fondo, tono y estilo, con una frase final de relleno de luz facial.
- No soporta tool calling, agentes, razonamiento multi-paso ni modalidades de audio o vídeo.

## Casos de uso

- Ilustración editorial y de revista: aplicar el LoRA sobre retratos o escenas generadas con Krea 2 para obtener un acabado de película analógica coherente en toda una serie, manteniendo el sujeto intacto y variando solo la luz.
- Concept art para cine y videojuegos: generar variantes de una misma escena con luz cálida direccional y rim light dorado para explorar direcciones de fotografía sin rehacer la composición.
- Retrato fotográfico estilizado: usar la variante `photograph` con strength 1.3–1.5 para conseguir medios tonos ricos y grano fino en encargos de retrato, aprovechando la frase de relleno de luz facial del prompt.
- Estilización de personajes anime: emplear la variante `cel shading` para dar a ilustraciones de personajes un acabado de animación con bloom y luz cinematográfica.
- Producción de contenido para redes y portadas: generar imágenes de portada con un look nostálgico y consistente aplicando el mismo LoRA y los mismos parámetros (euler/simple, 10 pasos, CFG 1.0, lado corto 1024) en lotes.
- Integración en pipelines de ComfyUI: encadenar el LoRA dentro de un grafo de generación por lotes para mantener un estilo de marca uniforme en catálogos o campañas, ajustando el rank (16 a 128) según el equilibrio entre fidelidad y peso del archivo.
- Prototipado rápido en consumer GPU: usar los ranks 16 o 32 (109–218 MB) para iterar estilos en hardware modesto antes de pasar al rank128 completo para las imágenes finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; depende del modelo base Krea 2 Turbo y del VAE, no del LoRA, cuyo peso adicional va de 109 MB (rank16) a 872 MB (rank128).
- GPU recomendadas: no disponible. El flujo de referencia usa el checkpoint `krea2_turbo_nvfp4` (formato NVFP4), lo que sugiere orientación a GPUs con soporte de cuantización de baja precisión.
- ¿Cabe en consumer GPU?: no disponible. El tamaño reducido de los ranks 16 y 32 (109–218 MB) facilita su carga en memoria, pero el requisito dominante es el del modelo base.
- Opciones de despliegue: ComfyUI (flujo recomendado, nodo `LoraLoaderModelOnly`); no es compatible con `DiffusionPipeline` de diffusers pese a la etiqueta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros LoRA de estilo comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un pipeline de diffusers: no puede cargarse con `DiffusionPipeline`; la etiqueta `library_name: diffusers` es solo para el recuento de descargas.
- Requiere el modelo base Krea 2 Turbo y un entorno ComfyUI configurado con el codificador de texto `qwen3vl_4b_fp8_scaled` y el VAE `qwen_image_vae`.
- Solo admite prompts en inglés según la model card.
- El adaptador modifica luz y color; puede alterar sutilmente el resultado esperado si se usa con strength alto (1.3–1.5) o con prompts que ya incluyan indicaciones de iluminación contradictorias.
- Licencia `auroral-nostalgia`: permite uso comercial de las imágenes, creación derivada, fusión y encargos, pero prohíbe la reventa o redistribución no autorizada de los archivos del modelo. Los canales oficiales son únicamente Civitai, GitHub y este repositorio de Hugging Face.
- La versión v1.2 es de pago y no está incluida en este repositorio; solo v1.0 y v1.1 son gratuitas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un LoRA de estilo, el riesgo relevante es la desviación estética respecto a la imagen base, no la generación de contenido factual.
- Los archivos del repositorio incluyen caracteres chinos en el nombre; en GitHub Release aparecen con nombre ASCII pero con el mismo SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/wangyunf/AURORAL-Nostalgia
- GitHub (documentación, código y verificación): https://github.com/AURORAL793/AURORAL-Nostalgia
- Licencia: https://github.com/AURORAL793/AURORAL-Nostalgia/blob/main/LICENSE.md
- Civitai: https://civitai.com/models/3001800
- Tienda del autor: https://auroral.wsells.com/
- Taobao: https://item.taobao.com/item.htm?ft=t&id=1107022692561
- Tutorial en vídeo (Bilibili): https://www.bilibili.com/video/BV15zk9zeEpU/
- Espejo de descarga: https://hf-mirror.com/wangyunf/AURORAL-Nostalgia
