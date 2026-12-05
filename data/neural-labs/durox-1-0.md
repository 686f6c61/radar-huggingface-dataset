# Neural-Labs/Durox-1.0

## Resumen

Durox 1.0 es un modelo de generación de vídeo corto a partir de texto desarrollado por Neural-Labs. Se distribuye como un LoRA de rango 16 aplicado exclusivamente sobre las capas temporales (motion) de un pipeline construido a partir de dos modelos existentes: el fine-tune fotorrealista de Stable Diffusion 1.5 `epiCRealism` como modelo de imagen y el módulo de movimiento `AnimateDiff-Lightning` de ByteDance en su variante de 4 pasos. El resultado es un sistema que genera clips de 2 a 4 segundos a 16 fps y resolución 384×256 con contenido realista de animales, personas y objetos.

El modelo no es un transformer de lenguaje ni un modelo fundacional entrenado desde cero, sino un adaptador de preferencias entrenado con Diffusion-DPO sobre un conjunto acotado de combinaciones de sujeto, acción y fondo. Su propuesta de valor está en la curaduría: ofrece 26 sujetos, 29 acciones, 13 fondos, opciones de clima, tono de color y cámara, con bloqueo de combinaciones incoherentes (por ejemplo, una jirafa saltando o un elefante en una calle urbana), lo que reduce la varianza de resultados frente a un text-to-video genérico.

Es relevante ahora porque demuestra que un ajuste fino con preferencias, ejecutado íntegramente en CPU y sobre un LoRA pequeño (el repositorio ocupa 0,1 GB), puede aumentar de forma medible el movimiento percibido en un pipeline de difusión de vídeo congelado, sin reentrenar los modelos base. La contrapartida es un ámbito de aplicación muy delimitado y una calidad de detalle limitada por la resolución y por el modelo de imagen subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusión latente: Stable Diffusion 1.5 (epiCRealism) + módulo temporal AnimateDiff-Lightning; LoRA sobre capas temporales |
| Parametros totales | No disponible (el adaptador es un LoRA de rango 16; los pesos base no se incluyen en el repo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana temporal de 16 fotogramas por bloque con FreeNoise para clips largos |
| Tipos de cuantizacion | No disponible (se menciona un flag `--precision` sin detallar opciones) |
| Idiomas soportados | No disponible (las prompts de ejemplo están en inglés) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (`durox-1.0.safetensors`) |
| Resolución de salida | 384×256 |
| Duración | 2, 3 o 4 segundos |
| Cadencia | 16 fps (8 fps si se usa `--no-smooth`) |
| Tamaño del repositorio | 0,1 GB |
| Modelos base | emilianJR/epiCRealism, ByteDance/AnimateDiff-Lightning |
| Librería | diffusers |

## Arquitectura y entrenamiento

El sistema combina un modelo de imagen de difusión latente (epiCRealism, fine-tune fotorrealista de SD 1.5) con un módulo de movimiento temporal de AnimateDiff-Lightning en configuración de 4 pasos, lo que permite inferencia rápida. Para clips de hasta 4 segundos se emplea FreeNoise, que aplica ventanas deslizantes de 16 fotogramas, y después se interpolan fotogramas intermedios mediante flujo óptico para pasar de 8 a 16 fps. El único componente entrenado por Neural-Labs es `durox-1.0.safetensors`, un LoRA de rango 16 que actúa solo sobre las capas temporales.

El entrenamiento consistió en dos rondas de Diffusion-DPO ejecutadas únicamente en CPU. La primera (v2) usó 256 clips de mascotas y objetos, con 4 semillas por prompt, puntuados por una recompensa de movimiento basada en flujo óptico penalizada por parpadeo y condicionada por CLIP para verificar un sujeto único correcto; los pares de preferencia enfrentaban el mejor clip de cada prompt contra el peor y clips en movimiento contra copias congeladas de sí mismos. La segunda (v3) partió de v2 y añadió 320 clips de 4 segundos (40 % personas, 35 % animales salvajes, 25 % mascotas y objetos), con una recompensa que incorporaba movimiento sostenido durante todo el clip, realismo medido por CLIP (foto real frente a dibujo, render 3D, pintura o imagen borrosa) y consistencia de identidad; se añadieron pares de tipo «stall» para evitar que el movimiento se agotara en clips largos. El LoRA v3 a plena intensidad sobrepasaba el objetivo (mucho movimiento pero más borroso y menos realista), por lo que la versión publicada lo incorpora a media intensidad, fijada en los pesos.

## Capacidades

- Generación de vídeo corto a partir de texto: clips de 2 a 4 segundos a 16 fps y 384×256.
- Composición guiada por menús: 26 sujetos (gatos, perros, husky, conejo, zorro, león, leona, tigre, jirafa, elefante, cebra, caballo, oso pardo, hombre, mujer, niño, niña, anciano, pelota roja, coche de juguete, entre otros), 29 acciones, 13 fondos, opciones de clima e iluminación, tono de color y cámara.
- Validación semántica de combinaciones: bloquea pares incoherentes (animal en interior inadecuado, acción imposible para la especie, etc.).
- Prompts predefinidos: 16 combinaciones listas para usar.
- Cámara: seguimiento, estática o primer plano.
- Texto libre adicional o prompt completamente libre.
- Interpolación temporal por flujo óptico para duplicar la cadencia de 8 a 16 fps.
- Modo sin LoRA (`--no-lora`) para comparar contra el modelo base.
- Interfaz Gradio incluida (`app.py`) y cuaderno de Colab con GPU T4.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras modalidades (audio, visión de entrada).

## Casos de uso

- Prototipado rápido de vídeo para redes sociales: generación de clips de 4 segundos de animales o personas en escenarios cotidianos, útil para maquetas de anuncios o pruebas de concepto antes de producir con herramientas de mayor resolución.
- Prerrelleno de storyboards: usar los 16 prompts predefinidos para obtener tomas de referencia de acciones concretas (león rugiendo, mujer bebiendo café) y validar la narrativa de un guion.
- Generación de material para investigación en difusión de vídeo: el pipeline es reproducible en CPU para el ajuste y en GPU T4 para inferencia, lo que permite estudiar el efecto de DPO sobre el movimiento temporal con un coste bajo.
- Docencia y demostraciones: la aplicación Gradio con menús desplegables y el cuaderno de Colab facilitan explicar el funcionamiento de AnimateDiff, FreeNoise y la interpolación por flujo óptico sin infraestructura dedicada.
- Pruebas de estrés de sistemas de moderación o de detección de contenido sintético: al ser un modelo pequeño y de ámbito acotado, sirve para generar lotes controlados de vídeo sintético con parámetros conocidos.
- Generación de fondos animados breves: los 13 fondos (playa, bosque, calle urbana, sabana, etc.) con clima y tono de color permiten crear bucles cortos para composición posterior.
- Evaluación comparativa de adaptadores LoRA: el flag `--no-lora` permite medir el efecto del adaptador frente al modelo base con las mismas semillas, útil en experimentos de ablación.

## Benchmarks y rendimiento

Evaluación sobre conjuntos retenidos: 24 combinaciones de opciones nunca vistas en entrenamiento por 2 semillas, es decir, 48 clips de 4 segundos con las mismas semillas para cada modelo. Las métricas son automáticas (flujo óptico y CLIP), no valoraciones humanas.

| Métrica | Base | v2 | Durox 1.0 (v3 a ½) | v3 plena |
|---|---|---|---|---|
| Movimiento (flujo, % ancho por fotograma) | 1,04 | 1,67 | 1,73 | 2,81 |
| Clips prácticamente congelados | 25 % | 6 % | 6 % | 0 % |
| Un solo sujeto (sin duplicados) | 54 % | 65 % | 62 % | 71 % |
| Realismo (CLIP p «foto real») | 0,28 | 0,19 | 0,23 | 0,15 |
| Parpadeo y morphing (menor es mejor) | 6,4 | 7,1 | 7,5 | 9,7 |
| Mismo sujeto inicio-fin (coseno CLIP) | 0,96 | 0,95 | 0,95 | 0,93 |

En una prueba anterior de 2 segundos (v2 frente a base, solo mascotas) el movimiento aumentó un 43 % y los clips congelados pasaron del 23 % al 10 %. El modelo publicado mejora el movimiento un 66 % respecto al base y reduce los clips congelados del 25 % al 6 %, a costa de una ligera pérdida de realismo y algo más de parpadeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los modelos base (SD 1.5 y AnimateDiff-Lightning) se sitúa en el rango de 6 a 10 GB según precisión y resolución, aunque el autor no publica cifras.
- GPU recomendadas: el autor valida el flujo en una GPU T4 de Colab; tarjetas con 8 GB o más de VRAM son el objetivo razonable para este pipeline.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, 4060 y superiores, aunque no se confirma con mediciones publicadas.
- Opciones de despliegue: diffusers con peft, transformers, accelerate y safetensors; aplicación Gradio incluida (`app.py`, con `DUROX_SHARE=1` para enlace público); script `inference.py` con flags de control.
- Latencia y throughput: el autor indica que un clip de 4 segundos tarda aproximadamente 2 minutos (la model card queda truncada en ese punto; no se especifica el hardware de referencia).
- El ajuste con Diffusion-DPO se ejecutó íntegramente en CPU, lo que reduce la barrera de entrada para reproducir el entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Resolución | Duración | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Durox 1.0 | LoRA sobre SD 1.5 + AnimateDiff-Lightning | 384×256 | 2-4 s a 16 fps | creativeml-openrail-m | Hugging Face, Gradio, Colab |
| AnimateDiff-Lightning (base) | Módulo temporal sobre SD 1.5 | Depende del modelo de imagen | Variable | No disponible en la información | Hugging Face |
| epiCRealism (base) | Fine-tune de SD 1.5 para imagen | 512×512 típico | No aplica (imagen) | No disponible en la información | Hugging Face |

No se dispone de datos de benchmarks de los modelos base ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa de rendimiento entre ellos.

## Limitaciones y advertencias

- Rostros y manos de personas aparecen a veces blandos o distorsionados.
- Objetos pequeños pueden duplicarse brevemente (por ejemplo, dos tazas de café).
- Acciones como «rugir» o «caer» se ejecutan solo parcialmente en muchos casos.
- Resolución limitada a 384×256 y duración máxima de 4 segundos.
- El realismo medido por CLIP baja respecto al modelo base (0,28 a 0,23) y el parpadeo aumenta (6,4 a 7,5), por lo que el incremento de movimiento tiene un coste en calidad visual.
- Ámbito de aplicación restringido a las combinaciones de sujeto, acción y fondo definidas en `options.json`; las combinaciones incoherentes se bloquean por diseño.
- Riesgo de alucinación visual: el modelo puede generar anatomías o interacciones físicas incorrectas, especialmente en acciones complejas.
- Sesgos conocidos: no se documentan en la información disponible; la composición del conjunto de entrenamiento (mayoría de mascotas y animales salvajes, 40 % de personas en la segunda ronda) puede sesgar la calidad hacia esas categorías.
- Licencia CreativeML OpenRAIL-M: permite uso comercial con restricciones de uso responsable recogidas en la propia licencia; conviene revisar sus cláusulas antes de desplegar en producción.
- El idioma de las prompts no se especifica; los ejemplos están en inglés y no se garantiza el rendimiento en castellano.
- La model card está truncada en la sección de velocidad, por lo que las cifras de latencia deben tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neural-Labs/Durox-1.0
- Cuaderno de Colab: https://huggingface.co/Neural-Labs/Durox-1.0/resolve/main/durox.ipynb
- Space con muestras y selector de opciones: https://huggingface.co/spaces/Neural-Labs/Neural-Labs
- Modelo base de imagen (epiCRealism): https://huggingface.co/emilianJR/epiCRealism
- Módulo de movimiento (AnimateDiff-Lightning): https://huggingface.co/ByteDance/AnimateDiff-Lightning
- Colab: https://colab.research.google.com
