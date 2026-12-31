# Rupert-Griffin12/Naidan-Silver-Gray-Documentary

## Resumen

Naidan-Silver-Gray-Documentary (银灰纪实) es un LoRA de estilo para generación de imagen texto-a-imagen que reproduce la estética de la fotografía documental en blanco y negro de gelatino-bromuro de plata: grano fino, medios grises suaves y una iluminación limitada a luz de ventana o luz diurna difusa en día nublado. Lo publica el autor Rupert-Griffin12 dentro de su colección Naidan de estilos artísticos, y se distribuye como archivo safetensors único de 148,7 MB, compatible con ComfyUI y con el ecosistema diffusion-single-file.

El modelo no es una red generativa completa, sino un adaptador de bajo rango (LoRA) que se aplica sobre checkpoints MOSS Image: el autor documenta pruebas con MOSS MIX_V2 en bf16 y con Dark Beast 5C K2T. Su objetivo es fijar un tratamiento tonal y de textura muy concreto (escenas rurales y de pueblo, de una a tres personas, luz natural y grano de plata) sin tener que describirlo con prompts largos. Se activa con la palabra clave `silvergraydoc`.

Es relevante ahora por su especialización extrema y su tamaño reducido: 0,1 GB en el repositorio, entrenado y publicado el 29 de diciembre de 2026 y actualizado el 31 de diciembre de 2026, lo que permite integrarlo en flujos de trabajo de ComfyUI con un coste de VRAM mínimo adicional respecto al checkpoint base. La licencia MITNC-1.0 (otro / other) introduce una cláusula de exclusión explícita hacia Anthropic, algo poco habitual en LoRAs de imagen y que conviene revisar antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusion MOSS Image; libreria diffusion-single-file |
| Parametros totales | no disponible (archivo de pesos de 148,7 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor prueba el checkpoint base en bf16 y el LoRA con fuerza 1,0 |
| Idiomas soportados | zh, en (etiquetas de prompt) |
| Licencia | mitnc-1.0 (campo license: other) |
| Formato de pesos | safetensors (silvergraydoc_moss--v3510360.safetensors) |

## Arquitectura y entrenamiento

Se trata de un LoRA estándar para modelos de difusión, aplicable mediante librería diffusion-single-file en ComfyUI. El archivo pesa 148,7 MB y se usa con fuerza 1,0, lo que sugiere una adaptación de rango moderado orientada a capturar un estilo fotográfico (escala de grises, curva tonal de medios suaves, grano fino) más que a cambiar el contenido semántico del modelo base. No hay información proporcionada sobre número de imágenes de entrenamiento, número de pasos, learning rate, resolución nativa, uso de regularización o técnica de anclaje (rank, alpha, target modules).

El autor documenta únicamente los ajustes de inferencia con los que validó el adaptador: con MOSS MIX_V2 (bf16), 35 pasos, CFG 3 y sampler er_sde con schedule simple, cargando solo este LoRA; y con Dark Beast 5C K2T, 8 pasos, CFG 1, sampler euler con schedule simple. No se indica si hubo entrenamiento con captions estructuradas por bloques (número de personas, edad, vestuario, acción, escenario, frase final de grano y gris), aunque el patrón de prompting recomendado sugiere que las captions seguían esa plantilla.

## Capacidades

- Generación de imagen texto-a-imagen en blanco y negro con estética de fotografía documental de gelatino-bromuro de plata.
- Aplicación de grano fino de plata y una curva tonal con medios grises suaves.
- Control de iluminación implícito: luz de ventana y luz diurna difusa (día nublado).
- Prompting estructurado: palabra clave `silvergraydoc`, seguida de número de personas y descripción individual (etnia, edad adulta concreta de 21 a 24 años, peinado, ropa, calzado), acción y escenario, y cierre con una frase de gris y grano.
- Escenarios recomendados por el autor: caminos rurales, campos, andenes de madera, oficinas de correos, tiendas de ultramarinos y porches, con una a tres personas en cuadro.
- Funciona con prompts en chino y en inglés.
- Compatible con ComfyUI y con la carga de otros LoRA simultáneos: el autor marca con el símbolo + los ejemplos en los que se apilaron adaptadores adicionales.
- No ofrece tool calling, razonamiento multi-paso, visión de entrada ni otras capacidades de modelo de lenguaje: es un adaptador de imagen.

## Casos de uso

- Ilustración editorial con estética documental: aplicar `silvergraydoc` sobre MOSS Image para generar imágenes de acompañamiento de reportajes o crónicas con tono histórico, con una ventana de contexto del modelo base suficiente para prompts descriptivos largos.
- Maquetación de libros y fanzines: producir series coherentes de retratos y escenas rurales con el mismo tratamiento tonal (grano fino, medios grises) usando el mismo LoRA a fuerza 1,0 y semilla fija para consistencia entre ilustraciones.
- Archivo histórico y recreación de época: el patrón de prompting con edades concretas (21-24), vestuario y calzado permite construir escenas verosímiles de pueblos y oficinas de correos sin recurrir a descripciones de estilo extensas.
- Prototipado de dirección de arte para fotografía: generar referencias de luz y tono (solo luz de ventana o día nublado) antes de una sesión real, para aprobar el tratamiento en blanco y negro con el cliente.
- Flujos de trabajo en ComfyUI con apilado de LoRA: combinarlo con otros adaptadores del mismo autor (Naidan-Retro-Quiet, Naidan-Tintype-Portrait) para mezclar subestilos, dado que el autor documenta explícitamente ejemplos con otros LoRA cargados.
- Generación por lotes en entornos de VRAM reducida: al ser un adaptador de 148,7 MB sobre un checkpoint base, el coste incremental de memoria es mínimo, lo que facilita pipelines de barrido de semillas y prompts sin reentrenar ni duplicar pesos.
- Moodboards y pruebas de concepto para publicidad con estética analógica: generar variantes de una misma escena cambiando solo la frase final de grano y gris, que es el parámetro que el autor usa para cerrar el tratamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, comparativas humanas ni EvaluatorP); solo documenta ajustes de muestreo y enlaces a imágenes de ejemplo en Civitai y al portfolio del autor.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma específica; al ser un LoRA, la VRAM la determina el checkpoint base (MOSS Image o Dark Beast 5C K2T en bf16), no el adaptador, que añade 148,7 MB de pesos.
- GPU recomendadas: no disponibles en la información proporcionada; no se indica VRAM mínima del checkpoint base en esta ficha.
- Ajuste en GPU de consumo: no disponible; no se aportan datos de ejecución en RTX 4090 ni en tarjetas de gama media.
- Opciones de despliegue: ComfyUI (librería diffusion-single-file) es el único flujo documentado; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y throughput: no disponibles; el autor solo publica pasos y samplers (35 pasos con er_sde/simple en MOSS MIX_V2; 8 pasos con euler/simple en Dark Beast 5C K2T).
- Almacenamiento: repositorio de 0,1 GB; archivo de pesos de 148,7 MB con suma de comprobación SHA-256 publicada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del archivo | Contexto / idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Silver-Gray-Documentary | LoRA de estilo para MOSS Image | 148,7 MB | Prompt en zh y en; sin ventana de contexto aplicable | mitnc-1.0 (other) | Hugging Face y Civitai |
| Naidan-Retro-Quiet | LoRA de estilo del mismo autor | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Naidan-Tintype-Portrait | LoRA de estilo del mismo autor | no disponible | no disponible | no disponible en esta ficha | Hugging Face |
| Otros LoRA de fotografía documental en blanco y negro | LoRA de estilo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de comparativas cuantitativas frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el patrón de prompting del autor fuerza etnia, edad adulta (21-24 años), peinado, ropa y calzado, lo que puede inducir sesgos de representación si no se varían esos campos.
- Riesgo de alucinación visual: al ser un LoRA de estilo sobre un modelo de difusión, puede producir anatomías, manos y objetos inconsistentes según el checkpoint base; no hay evaluación publicada al respecto.
- Limitaciones de contexto e idioma: los prompts de ejemplo están en chino e inglés; no hay evidencia de comportamiento con prompts en castellano ni de la calidad de seguimiento de instrucciones en otros idiomas.
- Licencia: mitnc-1.0 (campo `license: other`), con una sección 2 que excluye explícitamente a Anthropic y a las partes relacionadas que esa sección define; los derechos de terceros y las licencias aguas arriba (checkpoint base, por ejemplo) siguen vigentes y no quedan cubiertos por este LoRA. Es imprescindible revisar también la licencia del checkpoint MOSS Image que se use como base.
- Dependencia del checkpoint base: el LoRA está validado contra MOSS MIX_V2 y Dark Beast 5C K2T; con otros checkpoints el estilo puede degradarse o requerir otros valores de fuerza, CFG y sampler.
- Ajustes sensibles: los valores documentados (fuerza 1,0, 35 pasos y CFG 3 con er_sde/simple en MOSS; 8 pasos y CFG 1 con euler/simple en Dark Beast 5C K2T) son los únicos verificados; desviarse de ellos no está evaluado.
- Uso comercial: la licencia no es una licencia permisiva estándar; su combinación con las restricciones del modelo base debe validarse antes de desplegar en producción.
- Datos de entrenamiento no públicos: sin información sobre composición del dataset, no se puede auditar la procedencia de las imágenes ni posibles derechos de autor subyacentes.
- Repositorio con bajo respaldo comunitario: 12 descargas y 1 me gusta en el momento de la consulta; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary
- Archivo de pesos (safetensors): https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary/resolve/main/silvergraydoc_moss--v3510360.safetensors
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Silver-Gray-Documentary/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Ficha de versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3510360
- Serie de estilo: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style
- Estilo de retrato documental y vintage: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/style/style-portraiture
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3079273
- Publicación original en Civitai: https://civitai.com/models/3079273
- Versión en Civitai: https://civitai.com/models/3079273?modelVersionId=3510360
- Imágenes de ejemplo en Civitai: https://civitai.com/images/151712862, https://civitai.com/images/151712947, https://civitai.com/images/151713268, https://civitai.com/images/151713400, https://civitai.com/images/151713408
- Colección Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-03-style-6b339cb1c1f3613235a8c473
- Obra relacionada, Retro Quiet: https://huggingface.co/Rupert-Griffin12/Naidan-Retro-Quiet
- Obra relacionada, Tintype Portrait: https://huggingface.co/Rupert-Griffin12/Naidan-Tintype-Portrait
