# Rupert-Griffin12/Naidan-Billiard-Hall

## Resumen

Naidan-Billiard-Hall es un LoRA de difusión para generación de imágenes de texto a imagen, obra del usuario Rupert-Griffin12 y distribuido en formato de archivo único (`diffusion-single-file`). Su cometido concreto es el de un modelo de estilo y escena: reproduce un salón de billar de estética antigua con mesas de paño verde, bandas de madera, lámparas metálicas colgantes y, opcionalmente, jugadores con taco en posición de tiro. Es, por tanto, un adaptador especializado y no un modelo base; debe cargarse sobre checkpoints de la familia Krea 2 o MOSS Image.

El repositorio ocupa 0,4 GB y contiene dos variantes de pesos safetensors: una para Krea 2 (234,7 MB) y otra para MOSS Image (148,7 MB). Ambas se activan con la misma palabra desencadenante (`billiardhallconcept`). El conjunto de entrenamiento está partido en dos mitades: fotografías a la altura de los ojos y tomas de vigilancia desde un ángulo alto de esquina con marca de tiempo blanca, de modo que el modelo responde a ambas gramáticas visuales.

Su relevancia es de nicho: 15 descargas y 1 me gusta desde su publicación el 29 de diciembre de 2026. No es un modelo de propósito general, sino una pieza de una serie temática de espacios y locales (conveniencia, cibercafé, salas KTV, salón de masaje de pies) orientada a entornos de imagen como ComfyUI y Civitai, con soporte declarado de los idiomas chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelos de difusión de texto a imagen; no es un modelo completo |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se distribuyen en safetensors (no se publican variantes cuantizadas) |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | `mitnc-1.0` (campo `license: other` en Hugging Face; texto completo en el archivo LICENSE del repositorio) |
| Formato de pesos | Safetensors de archivo único (`diffusion-single-file`) |

Detalles adicionales: tamaño del repositorio 0,4 GB; variante Krea 2 de 234,7 MB y variante MOSS Image de 148,7 MB; pipeline declarado `text-to-image`; biblioteca `diffusion-single-file`; etiquetas `lora`, `comfyui`, `naidan`, `naidan-scenes`, `krea2`, `moss-image`.

## Arquitectura y entrenamiento

El artefacto es un LoRA de bajo rango, es decir, un conjunto de matrices de adaptación que se aplican a las capas de atención de un modelo de difusión preentrenado. La model card no detalla el rango, épocas, tasa de aprendizaje ni método de entrenamiento, ni el número de pasos o imágenes del conjunto de datos. Sí describe la composición del dataset: la mitad son fotografías a la altura de los ojos y la mitad son capturas de vigilancia desde una esquina alta con marca de tiempo blanca. La variante Krea 2 se entrenó sobre el mismo conjunto que la variante MOSS Image.

La guía de uso indica un orden de composición de la escena: primero la mesa de billar y las lámparas, después los jugadores, los tacos y la dirección del tiro. El gatillo debe ir seguido de un punto (`billiardhallconcept.`). Para la estética de vigilancia se recomienda incluir la frase `A high corner surveillance view ... with white camera text and a timestamp along the upper edge.` en inglés; las instrucciones equivalentes se ofrecen también en chino.

Ajustes registrados en los ejemplos publicados:

| Versión | Checkpoint de prueba | LoRA | Pasos | CFG | Muestreador · Planificador |
|---|---|---|---|---|---|
| Krea 2 | `darkbeast5C_K2T_bf16` | 1 | 8 | 1 | Euler · simple |
| MOSS Image | `pornmasterMoss_mix_v2` | 1 | 35 | 3 | er_sde · simple |

La model card advierte que las configuraciones marcadas con «＋» en los ejemplos llevan además otros LoRA cargados, y que la columna de fuerza refleja solo el valor de este archivo. En la nota de versión de Krea 2 se menciona una combinación de LoRA a 1,0 junto con otro adaptador a 0,3.

## Capacidades

- Generación de texto a imagen de escenas de interior: salones de billar con mesas de paño verde, bandas de madera, lámparas metálicas colgantes, paneles de madera en la pared, taqueros y cuadros enmarcados.
- Dos ángulos de cámara: plano a la altura de los ojos y toma de vigilancia desde esquina alta, con texto de cámara y marca de tiempo en el borde superior.
- Composición de sujetos opcionales: jugadores apuntando, personas colocando bolas, o el local vacío tras el cierre.
- Control de la dirección del tiro y posición de los tacos mediante descripción textual.
- Integración con ComfyUI y con el formato de archivo único para un solo adaptador.
- Uso combinado con otros LoRA (la propia model card documenta composiciones con adaptadores adicionales).
- Indicaciones en inglés y en chino; la documentación y los ejemplos están en ambos idiomas.
- No se declaran capacidades de edición de imagen, imagen a imagen, control estructural (ControlNet), inpainting, audio, ni funcionamiento como modelo de lenguaje.

## Casos de uso

- Diseño de conceptos ambientales para videojuegos y cine: generar variantes de un salón de billar con la misma estética (paño verde, madera oscura, lámparas bajas) para construir un libro de referencias de dirección de arte, usando la variante Krea 2 con 8 pasos y CFG 1 para iterar rápido.
- Storyboards de escenas de vigilancia: para secuencias narrativas que necesitan material de cámara de seguridad, la variante admite el encuadre de esquina alta con marca de tiempo, algo inusual en un LoRA de escena y directamente utilizable en planes de plano corto.
- Ambientación de interiores de bajo presupuesto para maquetas arquitectónicas: combinar la salida con otras piezas de la serie de locales (conveniencia, cibercafé, sala KTV) para poblar una calle con un estilo coherente.
- Generación de fondos para material de juegos de mesa o juegos de rol: el local vacío tras el cierre es un motivo explícitamente cubierto por los datos de entrenamiento y sirve como fondo reutilizable sin figuras que distraigan.
- Creación de material de referencia para pintura o ilustración: la instrucción de colocar primero la mesa y las lámparas y luego a los jugadores sirve como plantilla de prompt reutilizable para composiciones controladas.
- Pruebas de pipelines de ComfyUI: por su peso reducido (234,7 MB y 148,7 MB) y su ajuste de 8 pasos, es un adaptador cómodo para validar cadenas de carga de LoRA, resolución de conflictos entre adaptadores y automatización de flujos antes de emplear adaptadores más pesados.
- Localización de contenido en dos idiomas: sirve para comprobar el comportamiento de un mismo checkpoints con indicaciones en inglés y en chino sobre un mismo motivo visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye puntuaciones objetivas (FID, CLIP score ni evaluaciones humanas cuantificadas); solo ofrece imágenes de ejemplo y parámetros de muestreo.

## Requisitos de hardware

- No se publican requisitos oficiales de VRAM, y al tratarse de un LoRA los requisitos vienen determinados por el modelo base (Krea 2 o MOSS Image), no por el adaptador.
- Benchmark de referencia: el archivo pesa 234,7 MB (Krea 2) y 148,7 MB (MOSS Image), cantidades marginales frente al peso del checkpoint base.
- No disponible: GPU concretas recomendadas por el autor (A100, H100, RTX 4090 u otras) y si cabe en GPU de consumo; la respuesta depende del checkpoint de difusión que se use, no del LoRA.
- Opciones de despliegue: ComfyUI (etiqueta explícita en el repositorio) y, por extensión, cualquier runner de difusión capaz de cargar safetensors de LoRA; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de difusión.
- Latencia y rendimiento: no disponibles. Como referencia de coste, los ajustes publicados usan 8 pasos con Euler/simple para Krea 2 y 35 pasos con er_sde/simple para MOSS Image.

## Comparativa con modelos similares

La model card enlaza cuatro adaptadores hermanos de la misma serie y autoría, entrenados para otros espacios interiores:

| Modelo | Tipo | Base | Tamaño | Licencia | Idiomas | Estado |
|---|---|---|---|---|---|---|
| Naidan-Billiard-Hall | LoRA de escena | Krea 2 / MOSS Image | 0,4 GB (234,7 MB + 148,7 MB) | `mitnc-1.0` | zh, en | Publicado 29-12-2026 |
| Naidan-Convenience-Store | LoRA de escena | No disponible | No disponible | No disponible | No disponible | Enlazado como obra relacionada |
| Naidan-Internet-Cafe | LoRA de escena | No disponible | No disponible | No disponible | No disponible | Enlazado como obra relacionada |
| Naidan-KTV-Room | LoRA de escena | No disponible | No disponible | No disponible | No disponible | Enlazado como obra relacionada |
| Naidan-Foot-Spa | LoRA de escena | No disponible | No disponible | No disponible | No disponible | Enlazado como obra relacionada |

No hay datos de parámetros, contexto ni rendimiento de los modelos hermanos ni de alternativas de la misma categoría (LoRA de escenas de interior) en la información disponible.

## Limitaciones y advertencias

- El checkpoint base empleado en los ejemplos de MOSS Image (`pornmasterMoss_mix_v2`) sugiere un modelo afinado para contenido para adultos; el autor no aclara las condiciones ni la procedencia de los pesos base, y la reutilización responsable del LoRA depende del modelo sobre el que se aplique.
- La licencia es `mitnc-1.0` con campo de Hugging Face `license: other`: no es una licencia estándar abierta. Hay que leer `MITNC` en el archivo LICENSE del repositorio antes de cualquier uso comercial; la model card no resume sus restricciones.
- La model card no detalla composición del dataset, filtrado de datos sensibles, sesgos ni evaluación de calidad; el riesgo de artefactos en anatomía de manos y rostros en escenas con jugadores no está cuantificado.
- El uso de la variante de vigilancia puede producir texto y marcas de tiempo ilegibles o inconsistentes, un fallo conocido de los modelos de texto a imagen.
- Riesgo de sobreajuste al motivo: el adaptador solo genera salones de billar; fuera de ese tema y de sus prompts de apertura, la muestra tiende a degradarse. No sirve para otras escenas aunque el checkpoint base sí lo haga.
- Los prompts de ejemplo incluyen la apertura `billiardhallconcept.` con punto; la card advierte explícitamente de que la puntuación debe seguir el ejemplo, y omitirla reduce la activación.
- Los ajustes publicados incorporan otros LoRA en algunos casos; replicar los ejemplos sin ellos dará resultados distintos.
- No hay evaluaciones de seguridad ni de contenido, y el repositorio es reciente (publicado el 29-12-2026, actualizado el 31-12-2026) con 15 descargas; no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall/blob/main/SHA256SUMS.txt
- Pesos Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall/resolve/main/billiardhallconcept_krea2--v3485275.safetensors?download=true
- Pesos MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Billiard-Hall/resolve/main/billiardhallconcept_moss--v3467833.safetensors?download=true
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Serie de escenas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes
- Subserie de locales y ocio nocturno: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/scenes/scenes-city
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3049608
- Página de la serie en Civitai: https://civitai.com/models/3049608
- Versión Krea 2 en Civitai: https://civitai.com/models/3049608?modelVersionId=3485275
- Versión MOSS Image en Civitai: https://civitai.com/models/3049608?modelVersionId=3467833
- Ejemplos en Civitai: https://civitai.com/images/149932783 · https://civitai.com/images/149932787 · https://civitai.com/images/149932792 · https://civitai.com/images/148852502 · https://civitai.com/images/148852507
- Colección Naidan 05 Scenes: https://huggingface.co/collections/Rupert-Griffin12/naidan-05-scenes-6b339ce32304652f8bc89099
- Modelos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Convenience-Store · https://huggingface.co/Rupert-Griffin12/Naidan-Internet-Cafe · https://huggingface.co/Rupert-Griffin12/Naidan-KTV-Room · https://huggingface.co/Rupert-Griffin12/Naidan-Foot-Spa
