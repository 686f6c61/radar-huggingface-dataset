# Rupert-Griffin12/Naidan-Home-CCTV-HD

## Resumen

Naidan-Home-CCTV-HD es un LoRA de generación de imágenes texto-a-imagen publicado por Rupert-Griffin12 (bajo el sello Naidan) que especializa modelos de difusión en la estética de cámaras de vigilancia doméstica: planos generales en color tomados desde una esquina alta de la habitación, con gran angular, profundidad de campo amplia y una superposición de dos líneas de texto monoespaciado blanco con número de cámara, estancia, altura y hora. Se distribuye como archivos safetensors de un solo fichero (*diffusion-single-file*) para su uso en ComfyUI, con versiones adaptadas a dos checkpoints base distintos: Krea 2 y MOSS Image.

El modelo llega con la captura temporal actual: el repositorio se creó el 29 de diciembre de 2026 y su última actualización es del 31 de diciembre de 2026. Tiene un tamaño total de 0,4 GB entre sus dos variantes (234,7 MB la de Krea 2 y 148,7 MB la de MOSS Image). No es un modelo de lenguaje: es un adaptador generativo de imágenes, por lo que las filas de arquitectura, parámetros y contexto de la tabla siguiente reflejan esa naturaleza y quedan marcadas como no disponibles cuando el autor no publica el dato.

Su relevancia es de nicho pero muy concreta: resuelve un estilo de plano (CCTV doméstico de esquina elevada) y un elemento gráfico difícil de obtener por prompting genérico (la cartela de dos líneas con texto exacto), con un repositorio de descarga pequeña y disparadores simples (`homecctvhd`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA de difusión (adaptador de bajo rango sobre checkpoints base de difusión) |
| Parámetros totales | No disponible para el modelo de difusión base; los ficheros LoRA pesan 234,7 MB (versión Krea 2) y 148,7 MB (versión MOSS Image) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplicable a texto-a-imagen) |
| Tipos de cuantización | No disponible (se distribuye en safetensors sin cuantizar) |
| Idiomas soportados | chino (zh) e inglés (en), para los prompts |
| Licencia | mitnc-1.0 (campo `license: other` en la model card) |
| Formato de pesos | safetensors, fichero único |
| Librería | diffusion-single-file |
| Pipeline | text-to-image |
| Trigger word | `homecctvhd` (idéntico en ambas versiones) |
| Tamaño del repositorio | 0,4 GB |
| Descargas / likes | 20 / 1 |

## Arquitectura y entrenamiento

Se trata de un LoRA (Low-Rank Adaptation) pensado para inyectar en checkpoints de difusión de imagen en el ecosistema ComfyUI. La model card no detalla la naturaleza exacta de los modelos base más allá de nombrarlos: Krea 2 y MOSS Image. No se especifica el número de parámetros del modelo base, ni el rango del adaptador, ni el componente sobre el que actúa (UNet o Transformer/DiT), ni el número de imágenes o pasos de entrenamiento utilizados.

Tampoco se documenta composición del dataset, proceso de curación ni si hubo entrenamiento por etapas. Las únicas referencias técnicas publicadas son las configuraciones de muestreo con las que se han generado las imágenes de ejemplo: con el checkpoint `darkbeast5C_K2T_bf16`, LoRA a intensidad 0,8 con 8 pasos, CFG 1 y sampler Euler con schedule simple; con el checkpoint `pornmasterMoss_v1`, LoRA a intensidad 0,6 con 50 pasos, CFG 3 y sampler Euler con schedule `sgm_uniform`. En ambos casos, las muestras publicadas llevaban además otros LoRA cargados, y la intensidad reportada corresponde solo a este fichero.

La especificidad del adaptador se centra en un patrón de composición muy particular: plano frontal único, cámara fija en una esquina alta mirando en diagonal hacia abajo por toda la estancia, gran angular, enfoque profundo y texturas nítidas de muebles, suelo y tejidos. Un elemento aprendido relevante es la cartela superpuesta en la esquina superior izquierda sobre una caja translúcida oscura, con dos líneas de texto blanco monoespaciado (por ejemplo, `CAM 01 | LIVING ROOM` y `HIGH CORNER 2.4M | 22:48:30`).

## Capacidades

- Generación de imágenes texto-a-imagen en formato de fotograma estático de cámara de seguridad doméstica en color.
- Composición de ángulo fijo: cámara en esquina elevada con vista oblicua descendente sobre toda la estancia y gran angular.
- Renderizado de texto superpuesto en dos líneas monoespaciadas sobre caja translúcida oscura, mediante comillas en el prompt.
- Cobertura de varias tipologías de interior: salones, cocinas, dormitorios, pasillos, balcones y habitaciones de litera de residencia universitaria.
- Prompts en inglés y chino.
- Integración directa en flujos de trabajo de ComfyUI.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni multimodalidad entrada/salida; es un adaptador de imagen pura.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Ambientación para escenas de narrativa de suspense o thriller doméstico: el LoRA garantiza el plano exacto de esquina elevada y la cartela de cámara, lo que permite generar rápidamente storyboards coherentes sin retoques de composición.
- Diseño de atrezo y documentación gráfica de CCTV falsa para piezas audiovisuales: las placas con `CAM 01 | LIVING ROOM` y el par altura-hora se generan directamente en imagen, evitando composición posterior en edición.
- Maquetas conceptuales para simuladores, juegos o recreaciones de interfaz de cuadro de monitores: se produce una biblioteca de fotogramas de distintas estancias con el mismo ángulo y estética.
- Creación de contenido para autores de cómic o fanzine de temática de intimidad no vigilada: con un simple prompt se obtiene el encuadre de "captado por la cámara" con personajes durmiendo o cocinando a medianoche.
- Experimentación visual en investigación sobre control de estética y de tipografía rasterizada en modelos de difusión: el adaptador es un caso claro de superposición de texto exacto en la imagen y sirve para medir fidelidad al literal entre comillas.
- Pruebas de transferencia de estilo sobre distintos checkpoints base: el mismo disparador `homecctvhd` está disponible para Krea 2 y MOSS Image, lo que permite comparar fidelidad de estilo entre bases con la misma referencia.
- Generación de datasets sintéticos etiquetados con placas de texto legible para entrenamiento de OCR o de modelos de detección de salas y ángulos de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay métricas objetivas como FID, CLIP Score, evaluaciones de fidelidad tipográfica ni comparativas cuantitativas con otros LoRA. Los únicos datos de rendimiento reproducible son las configuraciones de muestreo documentadas en la model card, incluidas en la tabla siguiente:

| Versión | Checkpoint base | LoRA | Pasos | CFG | Sampler · Schedule |
|---|---|---|---|---|---|
| Krea 2 (con otros LoRA) | `darkbeast5C_K2T_bf16` | 0,8 | 8 | 1 | Euler · simple |
| MOSS Image (con otros LoRA) | `pornmasterMoss_v1` | 0,6 | 50 | 3 | Euler · sgm_uniform |

## Requisitos de hardware

- Peso del adaptador: 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); se suman al checkpoint base que se utilice.
- VRAM estimada: no disponible en la documentación, dado que depende íntegramente del checkpoint de difusión base y de la resolución de salida. Un checkpoint de difusión de imagen típico en fp16 oscila entre 6 y 24 GB de VRAM según arquitectura y tamaño, pero el autor no publica valores.
- GPU recomendadas: no disponible. No se indica compatibilidad con H100, A100 ni RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la documentación; el formato de fichero único safetensors de bajo peso sugiere que está orientado a entornos de consumo con ComfyUI, pero no se especifica una VRAM mínima.
- Despliegue: ComfyUI (indicado expresamente entre los tags y en las instrucciones de descarga). No se menciona soporte en vLLM, llama.cpp, Ollama ni TGI, herramientas no aplicables a un adaptador de difusión de imagen.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Licencia | Idiomas promt | Disponibilidad |
|---|---|---|---|---|---|
| Naidan-Home-CCTV-HD | LoRA para difusión de imagen (Krea 2 y MOSS Image) | 234,7 MB / 148,7 MB | mitnc-1.0 | zh, en | Hugging Face + Civitai (modelo 3015044) |
| Otros LoRA de la serie Naidan (misma cuenta) | LoRA para difusión de imagen | No disponible | No disponible | No disponible | Referenciados en el portfolio del autor y en Civitai |
| LoRA de cámara de seguridad genéricos | LoRA para difusión de imagen | No disponible | No disponible | No disponible | En Civitai y Hugging Face; no se aportan datos concretos en la información disponible |

No se dispone de comparativas cuantitativas con alternativas. Los únicos rasgos diferenciales documentados de este LoRA son la doble versión para Krea 2 y MOSS Image a partir del mismo disparador `homecctvhd` y la inclusión explícita de la cartela de texto en dos líneas.

## Limitaciones y advertencias

- Contenido para adultos: la model card incluye la marca `not-for-all-audiences` y la advertencia "18+ / solo adultos" y "tema adulto o marcado en Civitai". No es apto para contextos de uso general ni para generación de imágenes para menores.
- Licencia mitnc-1.0: es una licencia personalizada remitida a un enlace del repositorio, no una licencia estándar tipo MIT o Apache. No se ha podido verificar en la información disponible si permite uso comercial; debe revisarse el fichero LICENSE antes de cualquier despliegue productivo.
- Riesgo de alucinación visual: como adaptador de difusión, puede generar anatomías o interiores incoherentes y puede producir texto de cartela deformado si la redacción no se ajusta estrictamente a las comillas indicadas en la model card.
- Fidelidad tipográfica limitada: la cartela solo se reproduce de forma fiable si se sigue la estructura de prompt indicada (disparador → descripción del plano → posición de cámara → `The single feed:` → posición de figuras → dos líneas entre comillas → cierre de estética de vigilancia). No se documentan tasas de éxito de la transcripción exacta.
- Dependencia del checkpoint base y de otros LoRA: ambas configuraciones dadas se obtuvieron con otros LoRA adicionales cargados; la intensidad indicada (0,8 y 0,6) solo corresponde a este fichero, lo que hace no reproducible el resultado sin replicar todo el apilamiento.
- Estética muy cerrada: es un especialista, no un modelo generalista; se desaconseja su uso con estilos fuera del plano de esquina elevada de cámara de vigilancia.
- Muy pocos datos de actividad: 20 descargas y 1 like, sin benchmarks ni problemas reportados; no hay evidencia pública de robustez en producción.
- Idiomas: los prompts se documentan solo en chino e inglés; el castellano no está entre los idiomas declarados.
- Sin hoja de datos: se desconocen el dataset de entrenamiento y los sesgos derivados de su composición.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD/blob/main/SHA256SUMS.txt
- Descarga versión Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD/resolve/main/homecctvhd_krea2--v3450163.safetensors?download=true
- Descarga versión MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD/resolve/main/homecctvhd--v3422347.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Serie adulta: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Serie con clasificación de Civitai: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature/mature-rated
- Estadísticas de descarga: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3015044
- Versión Krea 2 en Civitai: https://civitai.com/models/3015044?modelVersionId=3450163
- Versión MOSS Image en Civitai: https://civitai.com/models/3015044?modelVersionId=3422347
- Página de la versión Krea 2: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3450163
- Página de la versión MOSS Image: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/v/3422347
- Ejemplos: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/146458100.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/146458104.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/146458098.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/146458107.jpg , https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/146458101.jpg
- Enlaces Civitai de los ejemplos: https://civitai.com/images/146458100 , https://civitai.com/images/146458104 , https://civitai.com/images/146458098 , https://civitai.com/images/146458107 , https://civitai.com/images/146458101
