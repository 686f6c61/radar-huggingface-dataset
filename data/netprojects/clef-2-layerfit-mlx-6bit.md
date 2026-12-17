# netprojects/Clef-2-LayerFit-MLX-6bit

## Resumen

Clef-2-LayerFit-MLX-6bit es una cuantización en 6 bits para Apple Silicon (formato MLX) del modelo de decisión Cloudflare/clef-2, publicada por NetProjects el 12 de diciembre de 2026. Clef-2 no es un modelo generativo: recibe un estado (texto o JSON) y un conjunto de preguntas tipadas (`noul` sí/no, `choice` y `score`) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta. Internamente es un backbone Qwen4-35B-A3B (MoE) afinado por Cloudflare al que se le añade una cabeza de esquema conjunta (*joint schema head*).

La relevancia de esta ficha concreta es de despliegue: permite ejecutar el modelo en Macs con Apple Silicon mediante la librería MLX y el runtime `clef2_mlx`, que expone un servidor HTTP con endpoint `/v1/systemone` y admite una imagen PNG o JPEG junto al texto. La receta LayerFit mantiene en 8 bits los pesos que usa cada token (atención, expertos compartidos, hiperconexiones y embeddings) y comprime únicamente los expertos enrutados, lo que según el autor preserva el 97,3 % de la opción top respecto al BF16 de referencia con una brecha media de probabilidad de 0,012.

El repositorio ocupa 48,2 GB, la licencia es Apache 2.0 y el pipeline declarado es `text-classification`. No se han publicado en la información disponible el número de parámetros, la longitud de contexto ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta (*joint schema head*); cuantización MLX LayerFit |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el backbone de referencia se denomina Qwen4-35B-A3B, pero no se detalla el recuento) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (esta build); el autor publica también builds de 3, 4 y 8 bits en MLX y una variante GGUF Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); cabeza conjunta en BF16 (`joint_head.safetensors`); capa de salida en 8 bits |
| Tamano del repositorio | 48,2 GB |
| Libreria | mlx (`mlx-vlm>=0.8.4`, runtime `clef2_mlx`) |
| Modelo base | Cloudflare/clef-2 |
| Pipeline | text-classification |
| Entrada multimodal | texto + una imagen PNG o JPEG por petición (vídeo no soportado) |
| Descargas / likes | 78 / 0 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un backbone Qwen4-35B-A3B (arquitectura Mixture-of-Experts) afinado para tareas de decisión, al que Cloudflare añade una cabeza de esquema conjunta que puntúa todas las opciones de todas las preguntas en un solo forward pass, sin generar texto. La cabeza se distribuye sin modificar en BF16 y lee las filas de tokens de opción de la capa de salida, que permanece en 8 bits. La cabeza MTP (*multi-token prediction*) se elimina porque Clef-2 no genera texto.

La cuantización aplicada por NetProjects sigue la receta LayerFit de sus builds Qwen4-35B-A3B: los pesos que intervienen en cada token (atención, expertos compartidos, hiperconexiones y embeddings) se mantienen en 8 bits y solo se comprimen los expertos enrutados, redondeados con una matriz de importancia medida sobre los propios pesos BF16 de Clef-2. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades por opción para preguntas de tipo `noul` (sí/no), `choice` (elección entre criterios) y `score` (puntuación sobre una escala de criterios).
- Evaluación conjunta de varias preguntas en una sola pasada, con un estado de entrada arbitrario (texto libre o JSON).
- Entrada multimodal limitada: acepta una imagen PNG o JPEG por petición junto al texto; los pesos de visión están incluidos y no requieren descargar un `mmproj` en MLX.
- Servidor HTTP local con endpoint `/v1/systemone` y API Python (`ClefMLX(...).systemone(request)`).
- No genera texto: no hay decodificación autoregresiva, ni tool calling, ni razonamiento multi-paso, ni modo *thinking*.
- No soporta vídeo.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutado de tickets de soporte: se envía el mensaje del cliente como `state` y preguntas `choice` (reembolso, envío, otro) más `noul` (cliente enfadado) y `score` (urgencia); el modelo devuelve todas las probabilidades en una pasada, lo que permite umbralizar y escalar a un humano cuando la confianza es baja.
- Moderación y clasificación de reseñas: puntuación de sentimiento y detección de spam o abuso con preguntas `score` y `noul` sobre el texto de la reseña, sin coste de generación.
- Inspección visual básica en Mac: con una imagen adjunta en `images` (data URI base64) se pueden hacer preguntas de elección sobre su contenido; el autor reporta aciertos de color con probabilidad 0,998 en su prueba de humo sobre M5 Max, aunque advierte que no mide precisión general de imagen.
- Automatización de decisiones en pipelines internos: al exponer un servidor HTTP local, puede integrarse como microservicio de clasificación en un flujo mayor (por ejemplo, un orquestador que decide si una incidencia requiere revisión humana).
- Evaluación de políticas o criterios: definir criterios con descripciones textuales y obtener la distribución de probabilidad sobre ellos permite auditar cómo interpreta el modelo cada categoría antes de fijar umbrales.
- Prototipado en Apple Silicon: investigadores que quieran probar Clef-2 sin GPU NVIDIA pueden usar la build de 6 bits con `mlx-vlm` y el runtime `clef2_mlx`, con la variante de 3 o 4 bits si necesitan menor huella.

## Benchmarks y rendimiento

El autor publica una comparación de fidelidad frente a su propia referencia MLX BF16, no benchmarks de tareas:

| Build | Tamano | Coincidencia con la opcion top de MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3-bit | 30,6 GB | 97,3 % | 0,034 |
| LayerFit MLX 4-bit | 34,9 GB | 97,3 % | 0,022 |
| LayerFit MLX 6-bit (esta) | 48,2 GB | 97,3 % | 0,012 |
| LayerFit MLX 8-bit | 61,4 GB | 100,0 % | 0,008 |

Prueba de humo declarada por el autor: 36 de 37 elecciones coinciden con la referencia MLX BF16, con una brecha máxima media de probabilidad de 0,0218; en la prueba con imágenes sobre la build de 4 bits, la selección de color fue correcta en rojo, azul y rojo repetido (0,998 cada vez) y el control de facturación se mantuvo en 0,9964 antes y después de las imágenes.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; el autor remite a la model card de Cloudflare/clef-2 para sus resultados.

## Requisitos de hardware

- Huella en disco del repositorio: 48,2 GB (build de 6 bits); las builds de 3, 4 y 8 bits ocupan 30,6 GB, 34,9 GB y 61,4 GB respectivamente.
- VRAM/unified memory estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio, la build de 6 bits requiere del orden de 48 GB o más de memoria unificada, y las de 3 y 4 bits son las opciones realistas para equipos con 32-36 GB.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; el autor probó en un MacBook Pro M5 Max con MLX 0.32.5. No hay soporte CUDA en esta build (es específica de MLX).
- Cabe en GPU de consumo: sí, en Apple Silicon de gama alta (M-series Pro/Max/Ultra) según la build elegida; no aplica a RTX 4090 ni similares porque el formato es MLX.
- Opciones de despliegue: runtime `clef2_mlx` con `clef2 serve --model <dir> --port 8091`, librería `mlx-vlm>=0.8.4`; el autor indica que si oMLX está instalado, `clef2_mlx` usa su runtime Qwen4. Para llama.cpp y otras plataformas existe la variante GGUF Q4_K_M con proyector BF16 opcional.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-6bit | no disponible | no disponible | Decisión estructurada (MoE Qwen4-35B-A3B + cabeza conjunta), MLX 6 bits | Apache 2.0 | Hugging Face, MLX |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Modelo de decisión original en BF16 | Apache 2.0 (según repo derivado) | Hugging Face |
| Clef-2-LayerFit-MLX-4bit / 3bit | no disponible | no disponible | Misma receta, menor huella (34,9 / 30,6 GB) | Apache 2.0 | Hugging Face, MLX |
| netprojects/Clef-2-GGUF (Q4_K_M) | no disponible | no disponible | Misma familia para llama.cpp | Apache 2.0 | Hugging Face, GGUF |

No se dispone de datos para comparar con modelos de clasificación o decisión de otros fabricantes.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso; cualquier expectativa de chatbot o asistente queda fuera de su diseño.
- Solo acepta una imagen PNG o JPEG por petición; no admite vídeo.
- La prueba de imagen del autor es una prueba de humo (colores sólidos) y no mide precisión general de visión.
- La fidelidad reportada (97,3 % de coincidencia con la opción top) implica que en torno a un 2,7 % de las decisiones pueden diferir de la referencia BF16; la brecha media de probabilidad es de 0,012 en esta build.
- El modelo está atado al ecosistema MLX/Apple Silicon; para otros entornos hay que recurrir a la variante GGUF.
- Sesgos conocidos, idiomas soportados y comportamiento fuera de dominio: no disponibles.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; conviene revisar el archivo LICENSE del repositorio.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades de decisión pueden estar mal calibradas en entradas fuera de distribución; se recomienda validar umbrales con datos propios.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build MLX 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build MLX 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Web del autor: https://netprojects.com
