# Rupert-Griffin12/Naidan-Anaglyph-3D

## Resumen

Naidan-Anaglyph-3D es un LoRA de difusión para generación de imagen texto-a-imagen, publicado por Rupert-Griffin12, que induce el efecto de fotografía estereoscópica anaglífica (doble imagen roja y cian visible en bordes de alto contraste, pensada para verse con gafas 3D rojo-cian). Se distribuye como archivo único safetensors de 148,7 MB (0,1 GB de repositorio) compatible con ComfyUI y pensado para aplicarse sobre checkpoints de la familia MOSS Image.

Su funcionamiento se basa en dos disparadores combinados, `anaglyph3d` y `vfmtphoto`, seguidos de una descripción de fotografía doméstica convencional. A diferencia de otras técnicas de estéreo 3D que requieren postprocesado o un modelo de profundidad, este LoRA integra el artefacto óptico dentro del propio muestreo, lo que permite obtener imágenes con desplazamiento rojo-cian directamente durante la inferencia.

Es relevante como pieza de utilidad muy específica dentro de la colección "camera & realism" del mismo autor, orientada a simular cámaras y ópticas concretas. Por su tamaño reducido, su impacto en VRAM y latencia es bajo, y se puede integrar en flujos de trabajo de ComfyUI ya existentes sin cambiar de checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador de bajo rango) sobre checkpoint de difusión texto-a-imagen; arquitectura base no especificada |
| Parametros totales | No disponible (peso del adaptador: 148,7 MB en safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de difusión; tamaño de prompt no especificado) |
| Tipos de cuantizacion | No disponible (distribuido en safetensors; el checkpoint base de prueba se usa en bf16) |
| Idiomas soportados | Chino (zh) e inglés (en) en los prompts |
| Licencia | MITNC-1.0 (licencia "other"; la sección 2 excluye a Anthropic y a las partes que define) |
| Formato de pesos | Safetensors, archivo único (`anaglyph3d_moss--v3486643.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura del modelo base ni los detalles del entrenamiento: no se indican número de tokens, composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. Lo único que se especifica es que se trata de un LoRA (`lora` en los tags), compatible con `diffusion-single-file` y orientado a ComfyUI, cuyo disparador doble `anaglyph3d, vfmtphoto` activa el efecto de doble imagen rojo-cian.

La configuración de referencia publicada por el autor indica que el adaptador se probó sobre el checkpoint `pornmasterMoss_mix_v2_bf16` (MOSS Image MIX_V2) con 35 pasos, CFG 3, sampler `er_sde` y schedule `simple`, con una intensidad de LoRA de 1. La model card recomienda un rango de intensidad de 0,8 a 1,0 y advierte de que en escenas adultas el efecto de doble imagen se debilita, en cuyo caso conviene reforzar el prompt con la frase "red and cyan stereoscopic offset ghosting across every edge".

## Capacidades

- Generación de imagen texto-a-imagen con efecto estereoscópico anaglífico (doble imagen rojo-cian) integrado en la generación.
- Activación controlada mediante los disparadores `anaglyph3d` y `vfmtphoto`, que deben usarse juntos.
- Producción de fotografías domésticas de tono suave (salones, cocinas, patios, fiestas de cumpleaños) con el artefacto anaglífico aplicado a todos los bordes.
- Prompts en inglés y chino.
- Integración como LoRA en ComfyUI y en cargadores de safetensors de archivo único.
- Ajuste de efecto mediante la intensidad del LoRA (rango recomendado 0,8-1,0) y refuerzo textual del doble contorno.
- No se documentan capacidades de control de cámara explícita, profundidad, tool calling, agentes ni multimodalidad de entrada.

## Casos de uso

- Ilustración retro 3D para editorial y merchandising: generar portadas o carteles con apariencia de fotografía anaglífica de época para acompañar contenidos sobre cine 3D doméstico, usando el LoRA sobre un checkpoint MOSS Image.
- Mockups de material promocional para gafas rojo-cian: crear piezas que ilustren el efecto real de las gafas en escenas cotidianas, con la doble imagen visible en los bordes para justificar visualmente el producto.
- Prototipado de escenas para instalaciones artísticas de realidad estereoscópica: obtener rápidamente vistas con desplazamiento rojo-cian que se puedan imprimir o proyectar, sustituyendo postprocesados manuales de anaglifo.
- Generación de fondos temáticos para vídeos y presentaciones con estética "snapshot": fiestas, interiores domésticos y escenas familiares con aspecto de fotografía de los años 80-90 con gafas 3D.
- Aplicaciones educativas sobre estereoscopia: ilustrar con ejemplos generados la diferencia entre pares estéreo y superposición anaglífica, ajustando la intensidad del LoRA para modular la magnitud del desplazamiento.
- Flujos de trabajo en ComfyUI con otros LoRA de óptica del mismo autor (lente ojo de pez, bokeh giratorio, espejo convexo): combinar varios adaptadores para obtener fotografías con varias "firmas" ópticas simultáneas, según indica la model card sobre ejemplos que apilan otros LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no especificada en la información disponible. El adaptador pesa 148,7 MB, por lo que su huella adicional es mínima frente al checkpoint base; el requisito dominante será el del checkpoint MOSS Image en bf16.
- GPU recomendadas: no disponibles en la documentación. La configuración publicada usa el checkpoint base en bf16.
- Compatibilidad con GPU de consumo: no se documenta explícitamente, pero el tamaño del LoRA (148,7 MB) no implica requisitos adicionales significativos sobre el modelo base.
- Opciones de despliegue: ComfyUI (tag y librería `diffusion-single-file`), cualquier cargador de LoRA en safetensors compatible con la arquitectura del checkpoint base. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a difusión).
- Latencia y throughput: no disponibles. Se documenta la configuración de generación: 35 pasos, CFG 3, sampler `er_sde`, schedule `simple`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Idiomas | Licencia | Efecto |
|---|---|---|---|---|---|
| Naidan-Anaglyph-3D | LoRA de difusión | 148,7 MB | zh, en | MITNC-1.0 | Anaglifo rojo-cian |
| Naidan-Convex-Mirror | LoRA de difusión (mismo autor) | No disponible | No disponible | No disponible | Espejo convexo |
| Naidan-Swirly-Bokeh-Lens | LoRA de difusión (mismo autor) | No disponible | No disponible | No disponible | Bokeh giratorio |
| Naidan-Lomo-Fisheye-Film | LoRA de difusión (mismo autor) | No disponible | No disponible | No disponible | Ojo de pez analógico |

No se dispone de datos comparativos de benchmarks ni de modelos externos equivalentes de anaglifo por LoRA en la información proporcionada. Los tres modelos alternativos listados pertenecen a la misma colección "camera & realism" del autor y comparten su enfoque (efectos ópticos simulados) pero no se documentan sus pesos, licencias ni configuraciones.

## Limitaciones y advertencias

- El efecto de doble imagen rojo-cian se debilita en escenas adultas; la model card recomienda reforzar el prompt con "red and cyan stereoscopic offset ghosting across every edge".
- El LoRA está ajustado y validado sobre el checkpoint `pornmasterMoss_mix_v2_bf16`; otros checkpoints base pueden degradar la calidad o el efecto.
- La licencia MITNC-1.0 contiene una cláusula de exclusión (sección 2) que afecta a Anthropic y a las partes definidas en ella, por lo que el uso comercial debe revisarse antes de adoptarlo. Los derechos de terceros y las licencias upstream siguen vigentes.
- El repositorio no documenta sesgos, tasas de alucinación visual ni límites de resolución o tamaño de prompt.
- Solo se documentan prompts en chino e inglés; no hay evidencia de comportamiento con otros idiomas.
- El repositorio es muy reciente (creado el 29 de diciembre de 2026) y tiene 12 descargas y 1 like, por lo que la validación comunitaria es escasa.
- Los ejemplos de la model card proceden del checkpoint de prueba concreto; su reproducibilidad en otros entornos no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D/resolve/main/anaglyph3d_moss--v3486643.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D/blob/main/LICENSE
- Hash SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Anaglyph-3D/blob/main/SHA256SUMS.txt
- Guía del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Portafolio: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie cámara y realismo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera
- Serie óptica: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/camera/camera-optics
- Página del modelo en Civitai: https://civitai.com/models/3063025
- Versión en Civitai: https://civitai.com/models/3063025?modelVersionId=3486643
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3063025
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-02-camera-and-realism-6b339c80b42b7565341de3d1
- Convex Mirror: https://huggingface.co/Rupert-Griffin12/Naidan-Convex-Mirror
- Swirly Bokeh Lens: https://huggingface.co/Rupert-Griffin12/Naidan-Swirly-Bokeh-Lens
- Prism Rainbow Lens: https://huggingface.co/Rupert-Griffin12/Naidan-Prism-Rainbow-Lens
- Lomo Fisheye Film: https://huggingface.co/Rupert-Griffin12/Naidan-Lomo-Fisheye-Film
- TLR Viewfinder: https://huggingface.co/Rupert-Griffin12/Naidan-TLR-Viewfinder
- Ejemplos: https://civitai.com/images/150032730, https://civitai.com/images/150032740, https://civitai.com/images/150032735, https://civitai.com/images/150032749, https://civitai.com/images/150032759
