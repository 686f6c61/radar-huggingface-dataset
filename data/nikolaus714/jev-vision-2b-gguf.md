# nikolaus714/Jev-Vision-2B-GGUF

## Resumen

Jev-Vision-2B-GGUF es una conversión comunitaria a formato GGUF del modelo multimodal IntelligenceLab/Jev-Vision-2B, un modelo de decisión ("SystemOne Decision Model") ajustado a partir de Qwen3.5-2B. Su propósito no es generar texto libre, sino seleccionar de forma tipada una opción entre un conjunto de candidatas (etiquetas A, B, C...) a partir de una imagen o secuencia de imágenes y un contexto textual. El repositorio lo publica el usuario nikolaus714 y está pensado para inferencia local con Ollama y llama.cpp.

El modelo base tiene 1.881.825.088 parámetros (aproximadamente 1,88 B) y soporta entre cero y cuatro imágenes por consulta, además de contextos expresados como cadena, objeto o array. El pipeline declarado en el Hub es visual-question-answering y el único idioma listado es inglés. La relevancia actual radica en que ofrece un patrón de decisión estructurada (elección de letra, sí/no o puntuación ordenada) que evita parsear explicaciones en lenguaje natural, algo útil para agentes, robótica y automatización de GUI.

El propio autor de la conversión advierte en la model card que no lo recomienda para producción y que los modelos de decisión pequeños tienen dificultades con visión comparados con alternativas como D1 o Clef-flash. La licencia no está disponible en los metadatos del repositorio GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-2B con proyector de visión); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (lenguaje); proyector de visión en BF16 |
| Idiomas soportados | en (inglés) |
| Licencia | no disponible |
| Formato de pesos | GGUF (con archivo `mmproj` separado para visión) |

Tamaños de archivo declarados en la model card:

| Archivo | Cuantización | Tamaño aproximado | Notas |
|---|---:|---:|---|
| `jev-vision-2b-bf16.gguf` | BF16 | 3,52 GiB | Referencia de precisión completa convertida |
| `jev-vision-2b-Q8_0.gguf` | Q8_0 | 1,88 GiB | Opción cuantizada de mayor fidelidad |
| `jev-vision-2b-Q4_K_M.gguf` | Q4_K_M | 1,19 GiB | Opción más pequeña y eficiente en memoria |
| `mmproj-jev-vision-2b-bf16.gguf` | Proyector BF16 | 0,63 GiB | Proyector de visión; obligatorio para entradas de imagen con modelos de lenguaje cuantizados |

Los tres GGUF de lenguaje son alternativas excluyentes: se carga uno cada vez. El proyector BF16 debe mantenerse junto al GGUF de lenguaje seleccionado para inferencia multimodal; cuantizar el modelo de lenguaje no cuantiza el proyector.

## Arquitectura y entrenamiento

La información disponible indica que el modelo deriva de Qwen3.5-2B y que fue ajustado por IntelligenceLab como "SystemOne Decision Model" multimodal. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF, DPO u otras técnicas de alineamiento. Tampoco se especifica la arquitectura interna del proyector de visión ni la del transformer subyacente más allá de su origen en Qwen3.5-2B.

La innovación destacable es el formato de salida tipado: el modelo elige entre etiquetas temporales (`A`, `B`, `C`, ...) que el llamador mapea de vuelta a las opciones semánticas correspondientes, lo que evita parsear explicaciones en texto libre. Soporta formas de decisión de elección, sí/no (etiqueta `noul`) y puntuación ordenada. La model card recomienda mantener el modo de razonamiento desactivado (etiquetas think desactivadas) para puntuación de decisión en un solo forward pass, y sugiere barajar el orden de las candidatas para reducir el sesgo de posición, invirtiendo después el mapeo.

## Capacidades

- Decisión tipada sobre imágenes y texto: el modelo elige entre 2 y 26 opciones candidatas, devolviendo una etiqueta de letra.
- Soporte de cero a cuatro imágenes por consulta; varias imágenes pueden representar una secuencia cronológica.
- Contexto de estado expresado como cadena, objeto o array.
- Formas de decisión: elección única, sí/no (etiqueta `noul`) y puntuación ordenada.
- Aplicaciones declaradas: GUI, visual question answering, robótica y fotogramas de vídeo, videojuegos, tareas espaciales y decisiones solo de texto.
- Capacidad multilingüe: limitada al inglés según los metadatos.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso en la información disponible.
- Modo de razonamiento: la model card menciona etiquetas think en el formato de chat, pero recomienda desactivarlo para puntuación de decisión de un solo paso.

## Casos de uso

- Automatización de GUI: el modelo puede recibir una captura de pantalla y un contexto de estado, y elegir entre opciones como "hacer clic en el botón A" o "abrir el menú B", devolviendo la letra de la opción seleccionada sin necesidad de parsear texto libre.
- Robótica basada en visión: con hasta cuatro imágenes en secuencia cronológica, puede seleccionar la siguiente acción entre un conjunto acotado de candidatas, útil para políticas de decisión de bajo nivel.
- Visual question answering con opciones cerradas: en lugar de generar una respuesta abierta, el modelo elige entre 2 y 26 respuestas candidatas, lo que simplifica la evaluación automática.
- Análisis de fotogramas de vídeo: las secuencias de hasta cuatro imágenes permiten decisiones sobre evolución temporal, como detectar el fotograma en el que ocurre un evento entre opciones predefinidas.
- Tareas espaciales y videojuegos: selección de acciones o direcciones entre opciones discretas a partir de una imagen del entorno.
- Decisiones solo de texto: omitiendo el proyector y la imagen, el modelo puede elegir entre opciones candidatas a partir de un contexto textual, por ejemplo para enrutamiento de consultas o clasificación con etiquetas explícitas.
- Evaluación de agentes en entornos simulados: al devolver etiquetas tipadas, facilita la integración en bucles de evaluación donde cada acción debe mapearse a una opción conocida.

## Benchmarks y rendimiento

La model card del modelo upstream (BF16) reporta resultados internos en un conjunto de validación propio (held-out) de 65.989 registros. No son evaluaciones independientes de estas cuantizaciones GGUF.

| Metrica | Valor |
|---|---|
| Precisión global | 92,61 % |
| Precisión macro por familia | 87,36 % |
| NLL condicional | 0,1963 |
| ECE | 1,14 % |

Precisión por familia reportada por el upstream:

| Familia | Precisión |
|---|---:|
| GUI | 95,54 % |
| VQA | 92,62 % |
| Robótica | 92,67 % |
| Espacial | 91,64 % |
| Videojuegos | 85,10 % |
| Texto | 66,57 % |

La model card advierte que las filas de test de BEV y las derivadas de Mind2Web se incluyeron en el entrenamiento, por lo que no deben usarse para afirmaciones de generalización no contaminada. La cuantización puede afectar a la precisión y a la calibración; se recomienda evaluar el archivo seleccionado con datos representativos del caso de uso.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF Q4_K_M ocupa 1,19 GiB y el Q8_0 1,88 GiB; el BF16 3,52 GiB. A esto hay que sumar el proyector de visión BF16 de 0,63 GiB cuando se usan imágenes, más el overhead de contexto y activaciones.
- GPU recomendadas: no se especifican GPU recomendadas en la información disponible. La prueba de humo del publicador se realizó en una NVIDIA RTX 3050 con 4 GB de VRAM y 64 GB de RAM de sistema, en Windows 11 con cliente en WSL, mediante el endpoint `/v1/systemone` de Ollama 0.40.13.
- Cabe en GPU de consumo: sí, según la prueba de humo con RTX 3050 de 4 GB. No se detallan otras GPU de consumo probadas.
- Opciones de despliegue: Ollama (importando un `Modelfile` con dos líneas `FROM`, una para el GGUF de lenguaje y otra para el proyector) y llama.cpp con soporte multimodal (`llama-cli` con `--mmproj` y `--image`). Para decisiones solo de texto se omite `--mmproj` y `--image`.
- Latencia y throughput estimados: no disponibles. La prueba de humo no midió utilización de GPU, offload ni carga concurrente del host.

## Comparativa con modelos similares

La model card del publicador menciona alternativas de la misma categoría (modelos de decisión con visión) sin aportar sus especificaciones completas. Los datos disponibles son limitados:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jev-Vision-2B-GGUF | ~1,88 B | no disponible | 92,61 % global (upstream, interno) | no disponible | Hugging Face (GGUF) |
| Jev-Vision 0.8B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| D1 | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| Clef-flash | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |
| Clef 27B | no disponible | no disponible | no disponible | no disponible | mencionado en la model card |

El publicador afirma que tanto esta versión de 2B como la de 0,8B tienen dificultades con visión en comparación con D1, Clef-flash y Clef 27B. No se proporcionan números que respalden esa comparación.

## Limitaciones y advertencias

- El propio publicador de la conversión GGUF declara que no usaría estos cuantizados en producción y los describe como un experimento.
- Los modelos de decisión pequeños tienen dificultades con visión según el publicador, en comparación con alternativas como D1 o Clef-flash.
- La precisión en la familia de texto es notablemente inferior (66,57 %) que en GUI, VQA o robótica (por encima del 91 %).
- Riesgo de sesgo de posición en la selección de opciones; la model card recomienda barajar el orden de las candidatas y revertir el mapeo.
- Las etiquetas de razonamiento (etiquetas think) deben mantenerse desactivadas para puntuación de decisión de un solo paso; el formato de chat y la sintaxis de imagen pueden variar según la build de llama.cpp.
- La cuantización puede degradar la precisión y la calibración respecto al BF16; hay que evaluar el archivo concreto con datos propios.
- Las filas de test de BEV y las derivadas de Mind2Web se incluyeron en el entrenamiento del upstream, por lo que los resultados reportados no son una medida limpia de generalización.
- Idioma limitado al inglés.
- Licencia no disponible en los metadatos del repositorio GGUF; hay que consultar el repositorio upstream para las notas de licencia del modelo fuente.
- La importación en Ollama y el manejo de imágenes pueden variar según versión y empaquetado; el estado probado no garantiza todas las builds.
- El proyector de visión no se cuantiza al cuantizar el modelo de lenguaje y debe cargarse por separado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nikolaus714/Jev-Vision-2B-GGUF
- Modelo upstream: https://huggingface.co/IntelligenceLab/Jev-Vision-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
