# shikhar-cs-eng/dekho-ui-clip

## Resumen

Dekho UI CLIP es un modelo de visión-lenguaje especializado en el reconocimiento de iconos y elementos de interfaz gráfica de escritorio. Lo desarrolla Shikhar Srivastava como un fine-tune de `apple/MobileCLIP2-S2`, el backbone CLIP ligero de Apple. El modelo convierte recortes de iconos de pantalla en etiquetas de texto en inglés ordenadas por similitud coseno, lo que permite a un agente de escritorio construir un mapa textual de la pantalla sin enviar capturas completas a un LLM.

La propuesta es reducir latencia y coste de API en tareas de comprensión de pantalla: el reconocimiento de iconos se ejecuta localmente en CPU o GPU y el agente solo transmite al modelo de lenguaje un mapa de texto compacto. El modelo usa una arquitectura CLIP dual-encoder con embeddings de 512 dimensiones, 35,7 M de parámetros en el codificador visual y 63,4 M en el codificador de texto, que permaneció congelado durante todo el entrenamiento.

El fine-tune se realizó durante 20 épocas sobre aproximadamente 2 millones de renders de iconos y elementos de UI procedentes de más de 20 bibliotecas de iconos. Se distribuye con un catálogo de 6.098 etiquetas y sus vectores de texto precalculados, además de una exportación ONNX FP32 para inferencia con ONNX Runtime. La licencia es `apple-amlr`, heredada del modelo base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP dual-encoder (ViT visual + text transformer), backbone MobileCLIP2-S2 |
| Parametros totales | 99.243.329 (35.815.232 visual + 63.4M texto) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de embeddings, no generativo) |
| Tipos de cuantizacion | FP32; exportacion ONNX FP32 (143,6 MB); no se documentan otras |
| Idiomas soportados | inglés (en) |
| Licencia | apple-amlr |
| Formato de pesos | safetensors, ONNX |
| Dimension de embeddings | 512 |
| Resolucion de entrada | 256 x 256 (Lanczos, fondo median corner color) |
| Tamano del repo | 0,3 GB |
| Catalogo de etiquetas | 6.098 candidatos con vectores de texto precalculados |

## Arquitectura y entrenamiento

Dekho UI CLIP mantiene la arquitectura CLIP estándar de dos torres: un codificador visual que produce embeddings de imagen y un codificador de texto que produce embeddings de texto en el mismo espacio vectorial de 512 dimensiones. La recuperación de etiquetas se hace por similitud coseno entre el vector del recorte y los vectores del catálogo, generados con el prompt `a UI icon for {label}`. El helper de inferencia usa el layout OpenCLIP original sin fusión ni reparameterización estructural, replicando la configuración del benchmark.

El entrenamiento consistió en 20 épocas con el codificador de texto congelado y solo el visual ajustado. Se usaron 5.862 conceptos de bibliotecas de iconos y aproximadamente 2 millones de renders acumulados, con un render por fuente y época a 16, 24, 48 o 96 píxeles. Los fondos de entrenamiento fueron blanco, casi negro, gris claro y gris oscuro; los emojis usaron blanco y casi negro. Las fuentes incluyen Material Symbols, Fluent System Icons, Phosphor, Apple SF Symbols, Tabler, Bootstrap, Font Awesome Free, Remix Icon, Carbon, Heroicons, Lucide, Iconoir, Ionicons, Feather, Radix Icons, CoreIcon, Segoe Fluent Icons, glifos de calculadora y emojis de Microsoft, Apple y Google.

## Capacidades

- Recuperación de etiquetas de iconos de UI: devuelve las k etiquetas más probables de un catálogo de 6.098 candidatos para un recorte de icono.
- Clasificación zero-shot de imagen y texto mediante similitud coseno en espacio compartido.
- Reconocimiento de iconos de múltiples familias de diseño (Material, SF Symbols, Font Awesome, Lucide, etc.).
- Integración con detectores de UI y OCR para construir un mapa textual de la pantalla.
- Inferencia local en CPU y GPU, sin dependencia de API externa.
- Exportación ONNX para despliegue con ONNX Runtime.
- No soporta generación de texto, tool calling, agentes multi-paso ni capacidades multimodales más allá de imagen-texto.
- Capacidad multilingüe limitada al inglés en las etiquetas del catálogo.

## Casos de uso

- Agentes de escritorio: combinar detección de elementos de UI, etiquetas de Dekho y OCR para generar un mapa de texto de la pantalla que el LLM del agente consuma en lugar de una captura completa. Adecuado por su latencia de 15,62 ms por recorte en L40S.
- Automatización de escritorio: identificar botones y controles por su icono cuando no hay etiqueta textual accesible, permitiendo a un agente localizar el control a pulsar.
- Accesibilidad como respaldo: etiquetar iconos visualmente cuando Windows UI Automation o las APIs de accesibilidad de macOS devuelven etiquetas incompletas o ausentes.
- Búsqueda de iconos: ordenar las etiquetas del catálogo para un recorte dado en herramientas de diseño o documentación.
- Investigación en accesibilidad: explorar métodos para añadir etiquetas a iconos de UI sin texto alternativo.
- Reducción de coste en pipelines de visión: sustituir el envío de capturas a un modelo de visión remoto por un mapa de texto local, bajando el coste de API y la latencia.
- Procesamiento por lotes en CPU: con 113,70 ms por recorte en un worker Modal de cuatro hilos, es viable procesar pantallas completas en entornos sin GPU.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| recall@1 (6.098 etiquetas, 1.386 iconos de test) | 67,24% |
| recall@5 (6.098 etiquetas, 1.386 iconos de test) | 88,24% |
| Latencia por recorte en NVIDIA L40S | 15,62 ms |
| Latencia por recorte en CPU Modal (4 hilos) | 113,70 ms |

La evaluación se realizó sobre un render de cada uno de 1.881 grupos de test retenidos, con puntuaciones calculadas sobre los 1.386 iconos que tenían una etiqueta aceptada en el catálogo. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: el codificador visual tiene 35,7 M de parámetros; en FP32 son aproximadamente 143 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA L40S para máxima velocidad (15,62 ms por recorte); cualquier GPU con al menos 1 GB de VRAM libre es suficiente.
- Cabe en GPU consumer: sí, en cualquier RTX o equivalente; también funciona en CPU.
- CPU: 113,70 ms por recorte en un worker de cuatro hilos, incluyendo preprocesado y búsqueda en catálogo.
- Opciones de despliegue: OpenCLIP (`open-clip-torch==3.3.0`) con PyTorch, ONNX Runtime con la exportación FP32, o el helper `DekhoClip` incluido en el bundle.
- Throughput estimado: no disponible de forma explícita; a partir de la latencia por recorte se pueden inferir decenas de recortes por segundo en L40S y alrededor de 8-9 por segundo en CPU de cuatro hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dekho UI CLIP | 99,2 M totales (35,7 M visual) | 256 x 256, 512 dim | recall@1 67,24%, recall@5 88,24% | apple-amlr | Hugging Face, ONNX |
| apple/MobileCLIP2-S2 | 35,7 M visual + 63,4 M texto | 256 x 256 | no disponible en esta ficha | apple-amlr | Hugging Face |
| CLIP ViT-B/32 (OpenAI) | ~151 M | 224 x 224 | no disponible para este dominio | MIT | Hugging Face, OpenCLIP |
| SigLIP base | ~203 M | 224 x 224 | no disponible para este dominio | Apache 2.0 | Hugging Face |

La comparación con CLIP y SigLIP es orientativa: no se han publicado resultados de Dekho frente a estos modelos en el mismo conjunto de test de iconos de UI.

## Limitaciones y advertencias

- Licencia `apple-amlr` heredada de MobileCLIP2-S2: restricciones para uso comercial; conviene revisar los términos antes de desplegar en producción.
- El catálogo está limitado a 6.098 etiquetas en inglés; iconos fuera de ese vocabulario no se reconocerán correctamente.
- El modelo solo produce etiquetas de un catálogo cerrado, no descripciones libres ni texto generativo.
- Riesgo de confusión entre iconos visualmente similares de distintas familias o con glifos ambiguos.
- Entrenado principalmente con iconos de bibliotecas de diseño y emojis; el rendimiento en iconos propietarios o muy estilizados puede degradarse.
- Los benchmarks usaron recortes RGB opacos; el helper compone transparencia sobre blanco, lo que puede introducir diferencias respecto al benchmark.
- No soporta otros idiomas distintos del inglés en las etiquetas.
- Requiere un detector de UI previo para localizar los recortes; el modelo no detecta elementos por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shikhar-cs-eng/dekho-ui-clip
- Modelo base: https://huggingface.co/apple/MobileCLIP2-S2
- Checkpoint fijado de MobileCLIP2-S2: https://huggingface.co/apple/MobileCLIP2-S2/tree/72424e7
- Perfil del autor: https://www.linkedin.com/in/itisshikhar/
- Exportación ONNX: https://huggingface.co/shikhar-cs-eng/dekho-ui-clip/blob/main/onnx/dekho-ui-clip.onnx
- Vectores de texto: https://huggingface.co/shikhar-cs-eng/dekho-ui-clip/blob/main/dekho_ui_clip_text_vectors.safetensors
- Etiquetas del catálogo: https://huggingface.co/shikhar-cs-eng/dekho-ui-clip/blob/main/labels.json
- Configuración de preprocesado: https://huggingface.co/shikhar-cs-eng/dekho-ui-clip/blob/main/preprocessing.json
