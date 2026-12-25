# pranavbelligundu/inkling-looped-lens

## Resumen

Inkling Looped Lens es un conjunto de adaptadores de interpretabilidad (no un modelo de lenguaje completo) publicado por el usuario pranavbelligundu como entrada del Looped Lens Challenge, bajo el equipo "Pranav B". Consiste en correcciones de bajo rango que se aplican a estados ocultos intermedios del modelo thinkingmachines/Inkling-2-Mini antes de su normalización final y su unembedding, de modo que los logits calculados tras la corrección revelan qué respuesta intermedia "necesita" una pregunta en una visita de capa concreta. El repositorio tiene 0,2 GB y no contiene pesos del modelo base ni datos.

El paquete incluye tres familias de artefactos: un answer lens de bajo rango sobre las visitas de capa 44 y 46 (rango 64, matrices de 2304×64 en bf16); dos lectores de parches de imagen (`patch-reader-3b35c0b00ffa.safetensors` y `patch-reader-72434d7d3be2.safetensors`) que puntúan colores, luminosidad y palabras de objeto a partir del estado en visitas de capa seleccionadas; y dos lectores de texto (`text-reader-dd3d860de57b.safetensors` y `text-reader-28f5558dd8c0.safetensors`) con correcciones de rango 64 para varias visitas.

Su relevancia es metodológica: demuestra que es posible interrogar estados intermedios de un transformer con "loops" (reutilización iterativa de capas) mediante sondas lineales entrenadas con etiquetas propias, y reporta mejoras medibles frente al logit lens clásico (0,601 frente a 0,214 de acierto por coincidencia exacta en 272 prompts retenidos, según las mediciones del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de bajo rango (sondas lineales) sobre estados ocultos de thinkingmachines/Inkling-2-Mini; no es un transformer completo |
| Parametros totales | No disponible (el repo ocupa 0,2 GB; solo se detallan dimensiones de los adaptadores) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no documentada en la model card) |
| Tipos de cuantizacion | No disponible; los tensores se distribuyen en bf16 (answer lens), fp16 (mapas de imagen) y fp32 (sesgos y lectores de texto) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Sobre el modelo base (Inkling-2-Mini, con arquitectura de capas repetidas o "looped"), el answer lens aplica una corrección de rango 64 al estado oculto `h` de dimensión 2304: `logits = lm_head(norm(h + (h @ U) @ V.T + b))`, con `U` y `V` de forma [2304, 64] y `b` de forma [2304], todo en bf16. Existen dos variantes de lectura: `qmark.v46.*` lee en la última visita de capa 46 en la posición del último signo de interrogación de la pregunta, y `read.v44.*` lee en la visita 44 en la posición de lectura (se usa cuando el prompt no contiene "?"). En entrenamiento se usaron preguntas etiquetadas por el propio autor, sin preguntas del challenge.

El lector de parches de imagen (`patch-reader-3b35c0b00ffa.safetensors`) contiene un mapa lineal por cada visita de capa 24, 36 y 43 a 47. En un parche de imagen lee el estado en curso y los estados de bloque almacenados de esa visita, cada uno dividido por su raíz cuadrática media, y puntúa 11 colores, "light" frente a "dark" y 340 palabras de objeto. Cada mapa se factoriza en dos matrices de rango 256 en fp16 (`{visit}.A`, `{visit}.B`) con sesgo en fp32, y se ajustó por regresión ridge sobre parches de 1.500 fotos de Visual Genome. La versión ampliada (`patch-reader-72434d7d3be2.safetensors`) cubre 419 palabras de objeto y se ajustó sobre 3.900 fotos de Visual Genome más 600 gráficos, páginas, patrones y formas dibujados por script; las etiquetas de color siguen el tono y las de objeto usan contornos exactos además de cajas.

Los lectores de texto aplican una corrección de rango 64 por visita (`text.{visit}.down`, `.up`, `.bias`, en fp32) para las visitas 12, 24, 36 y 42 a 47, y en las visitas 12 y 42 incluyen además mapas de imagen. En las visitas 12, 44, 45 y 47 la corrección lee el estado en curso y los bloques almacenados (todos menos el primero), cada uno dividido por su raíz cuadrática media, y se suma al estado normalizado; en las visitas 24, 36, 42, 43 y 46 edita el estado en curso en unidades de su raíz cuadrática media y las últimas capas del modelo leen solo el estado editado. La versión amplia añade correcciones para las visitas 24, 36 y 42 a 47 sin visitas 12 y se entrenó con 56.173 posiciones en 70 tipos de pregunta propios y 21 de WorkspaceBench. En las variantes de texto se documenta que la visita 12 no se usa en la entrada del challenge porque, en tipos de pregunta no vistos en el ajuste, repetía la respuesta de su propio prompt solo el 3,3 % de las veces frente al 2,5 % de otro prompt, lo que indica sobreajuste a palabras de entrenamiento.

## Capacidades

- Interrogación de estados intermedios (answer lens) para recuperar la respuesta que el modelo "necesita" en una visita de capa concreta.
- Lectura de parches de imagen con puntuación de 11 colores, contraste light/dark y entre 340 y 419 palabras de objeto.
- Localización de la posición de lectura óptima: signo de interrogación (visita 46) o posición de lectura genérica (visita 44).
- Sondas de texto de rango 64 para múltiples visitas de capa (12, 24, 36, 42 a 47).
- Adaptación específica a modelos con capas repetidas, aprovechando los estados de bloque almacenados además del estado en curso.
- No incluye generación de texto, tool calling, agentes, capacidades multilingües propias ni modo de razonamiento; todas esas capacidades dependen del modelo base Inkling-2-Mini.
- No soporta por sí mismo decodificación, cuantización dinámica ni despliegue como servicio; es un artefacto de análisis que se carga junto al modelo base.

## Casos de uso

- Auditoría de razonamiento intermedio en transformers con loops: aplicar el answer lens sobre las visitas 44 y 46 para ver en qué capa aparece la respuesta correcta antes de que el modelo termine de calcularla, útil para depurar fallos de recuperación de hechos.
- Interpretabilidad de conocimiento factual: combinar `qmark.v46` y `read.v44` con técnicas tipo logit lens para comparar cuándo un hecho emerge en un modelo de capas repetidas frente a uno estándar.
- Análisis de sesgo visual en representaciones: usar el patch reader para medir qué colores y objetos activa el modelo en cada visita de capa (24, 36, 43 a 47) sobre parches de imagen, y detectar asociaciones espurias.
- Estudio de contraste y luminosidad: la clasificación light/dark por parche permite investigar cómo codifica el modelo la iluminación de escenas antes de las capas finales.
- Reproducción de experimentos de Representaciones Lineales: su layout safetensors con factorizaciones de rango bajo facilita reproducir el entrenamiento riguroso de sondas (ridge, posiciones etiquetadas) para trabajos de mecánica interpretativa.
- Evaluación de contenido de objetos en imágenes más allá de cajas: la segunda versión del patch reader (419 palabras) sirve para comparar cómo se construye la representación de objetos con cajas o contornos exactos en el estado intermedio.
- Investigación sobre confusión por sobreajuste de sondas: el caso documentado de la visita 12 (repetición de palabras de entrenamiento en tipos de pregunta no vistos) sirve de ejemplo para diseñar controles de evaluación en sondas lógicas.

## Benchmarks y rendimiento

Las mediciones propias del autor (coincidencia exacta) sobre prompts retenidos y tipos de pregunta no vistos son:

| Experimento | Resultado |
|---|---|
| Lector de texto (9 visitas), 272 prompts de WorkspaceBench retenidos | 0,601 de posiciones correctas frente a 0,214 del logit lens clásico |
| Lector de texto (9 visitas), seis tipos de pregunta no vistos | 0,343 frente a 0,254 |
| Añadir WorkspaceBench al entrenamiento, tipos propios de WorkspaceBench | +0,097 |
| Añadir WorkspaceBench al entrenamiento, seis tipos no vistos | -0,003 |
| Visita 12 en tipos de pregunta no vistos | 3,3 % repite la respuesta de su propio prompt frente a 2,5 % de otro |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval o GSM8K, ni comparativas estándar con otros modelos.

## Requisitos de hardware

- No aplicable como modelo autónomo: los adaptadores son ligeros (repo de 0,2 GB) y no requieren GPU propia si se cargan junto al modelo base.
- El coste real de inferencia lo determina thinkingmachines/Inkling-2-Mini, del que no se detalla tamaño de parámetros ni VRAM en la información disponible; sin esos datos no se puede estimar el requisito de memoria.
- Los tensores de los adaptadores están en bf16, fp16 y fp32; su tamaño es despreciable frente al modelo base y caben en cualquier GPU consumer (incluso RTX 3060 de 12 GB) siempre que el modelo base quepa.
- El bucle de inferencia con visitas repetidas exige ejecutar el modelo base hacia adelante y capturar estados de bloque y estados en curso en las visitas 12, 24, 36 y 42 a 47, lo que añade coste de activaciones pero no de pesos.
- Opciones de despliegue: carga directa con safetensors sobre el modelo base en PyTorch/Transformers o frameworks compatibles; no son artefactos GGUF ni se emplean con llama.cpp, Ollama, vLLM o TGI como sustituto del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | Inkling Looped Lens (este repo) | Logit lens clásico | Sondas de regresión ridge estándar |
|---|---|---|---|
| Tipo de artefacto | Adaptadores de bajo rango (rango 64 / 256) sobre estados de Inkling-2-Mini | Método sin pesos entrenables | Sonda lineal por capa |
| Visita/posición específica | Sí: visitas 12, 24, 36, 42 a 47 y lecturas en "?" o posición genérica | No: lectura superficie tras cada capa | Normalmente sí por capa, no por visita de loop |
| Uso de estados de bloque almacenados | Sí en varias visitas (12, 44, 45, 47) | No | Raramente |
| Precisión reportada (posiciones correctas) | 0,601 en 272 prompts retenidos; 0,214 del logit lens para comparar | 0,214 | No disponible |
| Licencia | MIT | No aplica | Depende de cada implementación |
| Disponibilidad | Público en Hugging Face | Público en literatura | Múltiples implementaciones |

No se dispone de modelos comparables de la misma categoría publicados con métricas equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Se usaron preguntas de WorkspaceBench para el entrenamiento de los lectores de texto pese a que sus autores piden que no se haga así, por lo que las puntuaciones en WorkspaceBench no son una medida justa del lector.
- La visita 12 quedó descartada de la entrada del challenge por sobreajuste: en tipos de pregunta no vistos repetía palabras de su entrenamiento.
- Preliminares de evaluación: las métricas mostradas son mediciones propias del autor, no validaciones independientes.
- Los artefactos no contienen pesos ni datos del modelo base; requieren cargar Inkling-2-Mini por separado y su uso está limitado a las visitas de capa soportadas.
- No ha sido evaluado con benchmarks estándar de lenguaje ni con conjuntos de preguntas del challenge.
- La evaluación se limita a coincidencia exacta en respuestas; no hay métricas de calibración ni de robustez ante paráfrasis.
- Los datos visuales provienen de Visual Genome, COCO y fotos de Flickr con licencias CC BY 2.0 / CC BY 4.0; cualquier redistribución derivada debe respetar esas atribuciones.
- El modelo es un instrumento de interpretabilidad; no debe usarse como sustituto de un modelo de lenguaje para producción.
- Sin datos sobre sesgos lingüísticos ni sobre idiomas soportados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/pranavbelligundu/inkling-looped-lens
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de preguntas públicas (bridges-bravo): https://huggingface.co/datasets/garipovroma/inkling2-mini-public-bridges-bravo
- Dataset de preguntas públicas (restart-families): https://huggingface.co/datasets/garipovroma/inkling2-mini-restart-families
- WorkspaceBench: https://github.com/camila-blank/workspace-bench
- Visual Genome (paper, etiquetas CC BY 4.0): https://arxiv.org/abs/1602.07332
- COCO (anotaciones panópticas): https://cocodataset.org
- Licencia CC BY 2.0 de las fotos: https://creativecommons.org/licenses/by/2.0/
- Lista de países mledoze/countries: https://github.com/mledoze/countries
- GeoNames: https://www.geonames.org
