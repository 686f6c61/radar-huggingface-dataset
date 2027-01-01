# Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle

## Resumen

Naidan-Co-op-Split-Screen-Puzzle es un LoRA de generación de imagen texto-a-imagen desarrollado por Rupert-Griffin12 (bajo la marca Naidan) para el modelo base Krea 2. Su función es especializada: genera escenas de videojuego cooperativo a pantalla dividida, con una división vertical del encuadre, un icono de jugador en cada esquina superior y dos personajes adultos masculinos operando mecanismos distintos del mismo nivel (placas de presión, palancas, tornos, piedras de paso, cajas).

El recurso se distribuye como archivo único safetensors de 234,7 MB (repositorio de 0,2 GB), compatible con ComfyUI y con el ecosistema de difusión de un solo archivo. Se activa mediante la palabra clave `coopsplitpuzzlemale` y está orientado a la producción de conceptos de diseño de niveles, escenas de aventura cooperativa y recursos visuales para videojuegos con estética de render 3D semirrealista.

Su relevancia es acotada pero clara: cubre una necesidad de nicho (composición de dos vistas coherentes en un solo fotograma) que los modelos generalistas rara vez resuelven con consistencia entre mitades. La licencia MITNC-1.0, con una cláusula que excluye a Anthropic y a las partes que define, es un caveat relevante para cualquier uso comercial o corporativo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo de difusión texto-a-imagen; modelo base Krea 2 |
| Parámetros totales | no disponible (adaptador LoRA; el archivo pesa 234,7 MB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de difusión) |
| Tipos de cuantización | no disponible (el artefacto publicado es un safetensors de precisión nativa; el checkpoint de referencia usado en los ejemplos es `darkbeast5c_fp8`) |
| Idiomas soportados | chino (zh) y inglés (en) para las indicaciones de texto |
| Licencia | MITNC-1.0 (licencia personalizada, con exclusión de Anthropic y partes relacionadas en la sección 2) |
| Formato de pesos | safetensors (archivo único, `coopsplitpuzzlemale--v3402728.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA, es decir, un adaptador de bajo rango que se inyecta sobre los pesos de un modelo de difusión preentrenado (Krea 2) sin modificar el modelo base. No hay información pública sobre el número de pasos de entrenamiento, el volumen de imágenes utilizadas, la composición del dataset ni si se aplicaron técnicas de ajuste adicionales. El autor no publica detalles de arquitectura interna del adaptador (rango, módulos objetivo, alpha) en la model card.

La única evidencia empírica de configuración es la tabla de ajustes de los ejemplos publicados: checkpoint `darkbeast5c_fp8`, fuerza de LoRA 0,85, 8 pasos, CFG 1 y muestreador Euler con planificador simple. Las muestras marcadas con «＋» incluyen otros LoRA cargados simultáneamente. El entrenamiento apunta a un estilo concreto de render 3D semirrealista y a una composición muy específica: división vertical del encuadre con línea oscura central, icono de jugador en cada esquina superior y dos protagonistas masculinos adultos ejecutando acciones independientes en el mismo nivel.

## Capacidades

- Generación de imagen texto-a-imagen con composición de pantalla dividida en dos vistas verticales.
- Coherencia entre mitades: empareja personajes y mecanismos relacionados en las dos vistas (placas de presión, palancas, tornos, piedras de paso, cajas).
- Colocación de elementos de interfaz: línea divisoria oscura central e iconos de jugador en las esquinas superiores.
- Estética de render 3D semirrealista de videojuego.
- Escenarios temáticos: ruinas de castillo, laboratorios, picos nevados, templos en la selva y torres de reloj.
- Indicaciones bilingües: chino e inglés.
- Integración con ComfyUI y con el flujo de trabajo de difusión de archivo único.
- No dispone de soporte de tool calling, agentes, visión ni razonamiento multi-paso: es un modelo de generación de imagen.

## Casos de uso

- Conceptos de diseño de niveles cooperativos: generar bocetos de pantalla dividida donde cada mitad muestra la acción de un jugador en la misma sala, útil para validar ideas de puzles antes de construir el nivel en el motor.
- Diseño de interfaz de juego cooperativo local: obtener referencias visuales del encuadre dividido con línea central e iconos de jugador, para discutir proporciones y jerarquía de la HUD con el equipo de UI.
- Moodboards y documentación de proyecto: ilustrar documentos de diseño o presentaciones con escenas de aventura cooperativa en escenarios concretos (castillo, laboratorio, templo) sin depender de un artista para cada iteración.
- Prototipado rápido de capturas de pantalla falsas para pruebas de usuario: crear imágenes de aspecto plausible para evaluar la comprensión del jugador sobre la mecánica cooperativa antes de tener un build jugable.
- Material promocional para juegos indie: generar imágenes de estilo 3D semirrealista para páginas de tienda, portadas de redes sociales o tráilers estáticos.
- Exploración temática de escenarios: producir variaciones de una misma mecánica en entornos distintos (torres de reloj, picos nevados, ruinas) para ampliar la biblioteca de referencias de arte del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas cuantitativas de calidad de imagen (FID, CLIP score, preferencias humanas) ni comparaciones numéricas con otros LoRA.

## Requisitos de hardware

- El LoRA pesa 234,7 MB. El requisito real de VRAM lo determina el modelo base Krea 2, no el adaptador; no se dispone de cifras oficiales de VRAM para Krea 2 en la información proporcionada.
- Los ejemplos publicados se generaron con el checkpoint `darkbeast5c_fp8`, es decir, una variante en formato FP8 del modelo base. Una variante FP8 reduce el consumo de memoria frente a la versión de precisión nativa, pero no se publican valores concretos de VRAM.
- GPU recomendadas: no disponible. Con 8 pasos de muestreo y CFG 1, el coste por imagen es bajo en términos de número de evaluaciones del modelo, pero no hay mediciones de latencia ni de throughput publicadas.
- Viabilidad en GPU de consumo: no se puede confirmar sin datos del modelo base; el LoRA en sí no añade una carga apreciable de memoria.
- Opciones de despliegue: ComfyUI (mencionado explícitamente en las etiquetas del repositorio) y el flujo de trabajo de difusión de un solo archivo (`diffusion-single-file`). El autor enlaza su propia guía de uso en su portfolio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Temática | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Naidan-Co-op-Split-Screen-Puzzle | LoRA para Krea 2 | Pantalla dividida cooperativa, render 3D semirrealista | MITNC-1.0 | Hugging Face y Civitai | 234,7 MB; 19 descargas y 1 «me gusta» en el momento de la consulta |
| Naidan-Cartoon-Two-Player-Co-op-Rescue | LoRA del mismo autor | Cooperativo a dos jugadores, estilo cartoon | no disponible en la información | Hugging Face | Capacidad y licencia no verificadas en esta consulta |
| Naidan-Fixed-Camera-Suspense | LoRA del mismo autor | Suspense con cámara fija | no disponible en la información | Hugging Face | Capacidad y licencia no verificadas en esta consulta |
| Naidan-Visitor-Check-Male | LoRA del mismo autor | Escena de inspección de visitante con personaje masculino | no disponible en la información | Hugging Face | Capacidad y licencia no verificadas en esta consulta |

Los tres modelos relacionados pertenecen al mismo autor y a la misma colección de temática de videojuegos; sirven como alternativas directas según el estilo deseado. No se dispone de datos de modelos comparables de otros autores para esta tarea concreta.

## Limitaciones y advertencias

- La licencia MITNC-1.0 excluye explícitamente a Anthropic y a las partes relacionadas que define la sección 2 del texto de licencia. Cualquier uso en organizaciones vinculadas a esas partes debe revisarse antes de adoptar el modelo.
- Los derechos de terceros y las licencias upstream aplicables (en particular las del modelo base Krea 2) se mantienen vigentes y no quedan cubiertos por la licencia del LoRA. Hay que verificar la licencia del checkpoint base por separado.
- El LoRA está entrenado para una composición muy concreta: pantalla dividida vertical, dos personajes adultos masculinos y mecanismos de puzle. Fuera de ese patrón el resultado puede degradarse o ignorar la instrucción.
- Los ajustes de ejemplo dependen de un checkpoint concreto (`darkbeast5c_fp8`) y, en varios casos, de otros LoRA cargados simultáneamente; reproducir los resultados sin ese stack no está garantizado.
- El soporte de idioma se limita a chino e inglés según las etiquetas del repositorio; no hay declaración de rendimiento en castellano.
- Riesgo de alucinación visual: como cualquier modelo de difusión, puede generar mecanismos incoherentes entre las dos mitades, iconos de jugador mal formados o líneas divisorias irregulares. Conviene revisar las imágenes antes de usarlas en material publicable.
- El volumen de adopción publicado es bajo (19 descargas, 1 «me gusta»), lo que implica poca validación por parte de la comunidad.
- No hay información sobre sesgos demográficos; el LoRA está orientado a personajes masculinos adultos, lo que restringe la diversidad de las salidas.
- No se publican detalles del entrenamiento (dataset, pasos, rango del adaptador), lo que dificulta auditar su comportamiento o reproducirlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle
- Descarga directa del safetensors: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle/resolve/main/coopsplitpuzzlemale--v3402728.safetensors?download=true
- Licencia MITNC-1.0: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle/blob/main/LICENSE
- Checksums SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Co-op-Split-Screen-Puzzle/blob/main/SHA256SUMS.txt
- Portfolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=2999875
- Página del modelo en Civitai: https://civitai.com/models/2999875
- Versión en Civitai (Krea 2): https://civitai.com/models/2999875?modelVersionId=3402728
- Colección de Naidan en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-06-games-6b339d23f07f7c529304ba7d
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Cartoon-Two-Player-Co-op-Rescue · https://huggingface.co/Rupert-Griffin12/Naidan-Fixed-Camera-Suspense · https://huggingface.co/Rupert-Griffin12/Naidan-Visitor-Check-Male
- Imágenes de ejemplo: https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145535507.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145535512.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145535515.jpg · https://rupert-griffin12-naidan-portfolio.static.hf.space/examples/145535518.jpg
