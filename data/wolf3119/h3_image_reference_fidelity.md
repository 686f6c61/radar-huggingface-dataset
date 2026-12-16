# Wolf3119/H3_Image_Reference_Fidelity

## Resumen

H3_Image_Reference_Fidelity es un LoRA de edición de imagen para el modelo base MiniMaxAI/MiniMax-H3-Image, publicado por el usuario Wolf3119 en Hugging Face. Su propósito es corregir una tendencia observada en H3 Image: la introducción de cambios no solicitados en rasgos faciales, proporciones corporales, expresiones, ropa, accesorios y coloración al editar imágenes de referencia. El LoRA busca que el modelo modifique solo lo que se le pide y preserve el resto.

El adaptador se entrenó con 292 pares de imágenes de 50 sujetos adultos (150 fotografías únicas extraídas de vídeo real), con captions direccionales generados localmente. Todos los checkpoints usan rango 16 y alpha 16, pesan unos 149 MB cada uno y se cargan mediante un LoRA loader estándar en ComfyUI. El checkpoint recomendado es H3_Image_Fidelity_E10.safetensors, con fuerza inicial de 1.0 y sin trigger word.

Es relevante porque aborda un problema práctico muy concreto en pipelines de edición de imagen: la deriva de identidad y de detalles incidentales en flujos image-to-image, sin necesidad de un LoRA de identidad específico por sujeto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMaxAI/MiniMax-H3-Image |
| Parametros totales | no disponible (rango 16, alpha 16; ~149 MB por checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen; sin datos de idioma) |
| Licencia | minimax-h3-image-community-license-agreement (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de edición de imagen (H3 Image Edit LoRA) con rango 16 y alpha 16, entrenado sobre el modelo base MiniMaxAI/MiniMax-H3-Image. El entrenamiento se realizó con el trainer Fizgig en una NVIDIA RTX 5060 Ti de 16 GB con 64 GB de RAM, a resolución de 0.5 MP, con learning rate inicial de 0.00028, seed 42, EMA de 0.98, learning rate adaptativo desactivado, training adapter habilitado, likeness optimization desactivado y auto-recaption desactivado. Se guardaron checkpoints cada 2 épocas.

El dataset consta de 50 sujetos adultos únicos y 150 fotografías fuente extraídas de vídeo real, tres por sujeto, capturando al mismo individuo en distintos ángulos, distancias, orientaciones, expresiones y posturas, con continuidad en apariencia física, ropa y accesorios. Cada trío de fotografías genera seis pares direccionales (A→B, A→C, B→A, B→C, C→A, C→B), lo que produjo 300 pares iniciales; ocho se eliminaron en la validación de relación de aspecto, quedando 292 pares de entrenamiento. Cada par recibió un caption de transformación direccional generado localmente con Ternary Bonsai 2 27B, con acceso a ambas fotografías; los captions describen los cambios entre imágenes en lugar de la identidad o características físicas del sujeto, con el objetivo de enseñar al modelo a transformar preservando lo que permanece invariante.

## Capacidades

- Edición de imagen image-to-image con preservación de referencia: mejora la conservación de geometría facial, proporciones corporales, expresiones sutiles, ropa, accesorios, detalles incidentales y coloración original.
- Reducción de la tendencia a importar la pose original de la referencia en una escena nueva, permitiendo cambios naturales de postura, orientación, encuadre y entorno.
- Compatibilidad con referencias ilustrativas pese a que el entrenamiento usó exclusivamente fotografías de personas.
- Manejo de referencias no humanas y turnarounds de objetos (ejemplo documentado con un reloj, preservando la sombra del segundero y el apoyo del objeto).
- Turnarounds de personajes: conservación de geometría facial distintiva, expresión y características físicas entre distintos ángulos de visión.
- No es un LoRA de identidad específico de un sujeto ni un LoRA estético; pretende mejorar el comportamiento de edición de H3 Image de forma general.
- No dispone de trigger word; se usa con instrucciones positivas que describan qué preservar y qué transformar.
- Soporte de tool calling, agentes, razonamiento, código, matemáticas, visión o audio: no disponible (es un adaptador de edición de imagen, no un modelo de lenguaje).

## Casos de uso

- Inserción de personajes en escenas nuevas: el LoRA permite colocar a un sujeto de una fotografía de referencia en un entorno distinto (por ejemplo, una cafetería) conservando rasgos faciales, expresión, coloración y accesorios como horquillas, cordón o bolso, mientras la postura y el entorno cambian de forma natural.
- Edición de producto y objetos: turnarounds y cambios de ángulo de objetos no humanos (relojes, etc.) preservando detalles finos como sombras y puntos de apoyo, útil en catálogos y fichas de producto.
- Producción de hojas de personaje (character sheets): generar vistas del mismo personaje desde distintos ángulos manteniendo geometría facial y características físicas, para pipelines de animación, cómic o videojuegos.
- Flujos de edición en ComfyUI: integrar el LoRA con un LoRA loader estándar sobre H3 Image para tareas image-to-image y edición basada en referencia, con fuerza inicial recomendada de 1.0.
- Retoque fotográfico con preservación de identidad: modificar encuadre, orientación o postura en fotografías de personas sin deriva en rasgos faciales ni en detalles de vestuario.
- Edición de referencias ilustrativas: aplicar el adaptador a imágenes de estilo ilustrado para cambiar postura o escena manteniendo el diseño del personaje y el estilo, pese a que el entrenamiento fue solo fotográfico.
- Experimentación con checkpoints: seleccionar entre E06, E08, E10 (recomendado), E12, E14, E16 y Full según el equilibrio deseado entre fidelidad de referencia y flexibilidad compositiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base MiniMax-H3-Image y del pipeline de ComfyUI.
- GPU recomendadas: no disponible para inferencia; el entrenamiento se realizó en una NVIDIA RTX 5060 Ti de 16 GB con 64 GB de RAM del sistema.
- Compatibilidad con GPU de consumo: el entrenamiento cupo en una RTX 5060 Ti de 16 GB; no hay datos publicados de requisitos de inferencia.
- Opciones de despliegue: ComfyUI mediante LoRA loader estándar; otras opciones (vLLM, llama.cpp, Ollama, TGI) no disponibles para un adaptador de imagen de este tipo.
- Latencia y throughput estimados: no disponible.
- Tamaño de cada checkpoint: aproximadamente 149 MB; tamaño total del repositorio: 0.9 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| H3_Image_Reference_Fidelity | LoRA sobre MiniMax-H3-Image | rango 16, alpha 16 (~149 MB/checkpoint) | no disponible | sin benchmarks publicados | minimax-h3-image-community-license-agreement | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| MiniMaxAI/MiniMax-H3-Image (base) | Modelo de imagen base | no disponible | no disponible | no disponible | minimax-h3-image-community-license-agreement | Hugging Face |
| Otros LoRA de edición de imagen para H3 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros adaptadores comparables en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento se realizó exclusivamente con fotografías de personas; aunque el autor reporta compatibilidad con referencias ilustrativas y objetos no humanos, el comportamiento fuera del dominio fotográfico de personas no está garantizado.
- Los checkpoints posteriores a E10 pueden introducir encuadres más cerrados u otras preferencias compositivas menores; el autor recomienda E10 como equilibrio general.
- Las instrucciones negativas detalladas pueden introducir conceptos visuales no deseados en la generación; se recomienda usar instrucciones positivas.
- No es un LoRA de identidad específico de un sujeto ni un LoRA estético; no debe esperarse una fidelidad de identidad superior a la que ofrezca el modelo base en escenarios de cambio extremo.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; al ser un modelo de imagen, aplican los sesgos del modelo base y del dataset de entrenamiento (50 sujetos adultos, composición no detallada).
- Restricciones de licencia: el adaptador hereda la licencia minimax-h3-image-community-license-agreement del modelo base; es necesario revisar sus términos antes de cualquier uso comercial.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el 2026-12-16; no hay evidencia de validación comunitaria extensa.
- No hay información sobre cuantizaciones, idiomas soportados ni requisitos de inferencia publicados.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/Wolf3119/H3_Image_Reference_Fidelity
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image
- Licencia del modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3-Image/blob/main/LICENSE
