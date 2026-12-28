# ruisv/rcdl-pe-core

## Resumen
rcdl-pe-core es un paquete de inferencia para el codificador de imagen (torre visual) de Perception Encoder PE-Core-S16-384 de Meta, compilado como fichero `.rnpu` de 69,1 MB en fp16 para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro de su biblioteca RCDL (C++17/Python), que conduce la NPU, la RGA y la VPU como un único pipeline de copia cero y habla directamente con el driver de kernel rknpu, sin librknnrt ni rknn-toolkit2 y sin build `.rknn`.

El modelo resuelve extracción de embeddings de imagen de 512 dimensiones en placa, sin exportación a ONNX ni conversión: recibe RGB uint8 a 384×384 (el fotograma completo se estira al cuadrado) y devuelve un vector unitario. Junto al `.rnpu` se distribuye una tabla de embeddings de texto precomputada para las 80 etiquetas COCO (`[80, 512]`, 160 KB), de modo que la clasificación zero-shot funciona de inmediato con un producto escalar por etiqueta.

Es relevante porque permite llevar un modelo de la familia Perception Encoder a hardware de borde con NPU, con una fidelidad muy alta respecto al modelo en coma flotante (coseno medio de 0,99991 en 23 imágenes) y licencia Apache-2.0 en código y pesos, redistribuible comercialmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-S/16 (torre de imagen de Perception Encoder PE-Core), parches 16×16, posiciones rotatorias 2D y attention pooling |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen; entrada fija 384×384) |
| Tipos de cuantizacion | fp16 (compilado a `.rnpu`); la API acepta RGB uint8 y normaliza internamente con (x − 127,5) / 127,5 |
| Idiomas soportados | no disponibles (la salida es un embedding de imagen; la tabla de texto usa prompts en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rnpu` (formato propio de RCDL para NPU Rockchip) + `.npy` (`[80, 512]`) + `.txt` de etiquetas |

Ficheros del repositorio (0,1 GB en total):

| Fichero | Contenido | Tamano |
|---|---|---|
| `pe_core_s16_384_fp16.rnpu` | Codificador de imagen: RGB 384×384 estirado → vector unitario de 512-d | 69,1 MB |
| `pe_core_s16_384_text_coco80.npy` | Embeddings de texto de las 80 etiquetas COCO, `[80, 512]` | 160 KB |
| `pe_core_s16_384_labels.txt` | Las 80 etiquetas, una por línea, en el orden de filas de la tabla | 1 KB |

## Arquitectura y entrenamiento
El modelo es la torre visual de PE-Core-S16-384 de Meta (repositorio `perception_models`, cargada como `CLIP.from_config("PE-Core-S16-384").visual`): un Vision Transformer pequeño con parches de 16×16 sobre entradas de 384×384, posiciones rotatorias bidimensionales y attention pooling. Se exportó a ONNX en opset 17 y se compiló después con el compilador de NPU de RCDL a un fichero `.rnpu` en fp16 que ejecuta el runtime propio de RCDL sobre el driver rknpu del kernel.

Solo la torre de imagen se ejecuta en la placa. La parte de texto es una tabla fija de vectores unitarios generada fuera de la placa por la torre de texto del mismo checkpoint, con el prompt `a photo of a <name>.` para los 80 nombres de COCO. La clasificación zero-shot se reduce a un producto escalar por etiqueta. La compilación deja fuera de la NPU las posiciones rotatorias y las divisiones por cabeza asociadas: se ejecutan en CPU, con 90 conversiones en cada sentido entre NPU y CPU, pese a que la atención en NPU está preparada para recibirlas; el compilador de RCDL todavía no ubica ahí un rotary embedding. No se dispone de datos sobre corpus de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO para el modelo base.

## Capacidades
- Extracción de embeddings de imagen: de un fotograma RGB a un vector unitario de 512 dimensiones.
- Clasificación zero-shot con las 80 etiquetas COCO incluidas, mediante producto escalar contra la tabla de texto.
- Clasificación zero-shot con vocabularios personalizados: basta sustituir la tabla de texto, sin reconvertir el modelo, generándola con la torre de texto del mismo checkpoint y la misma forma de prompt.
- Embedding de recortes: la API `rcdl.embed(emb, img, box=(x1, y1, x2, y2))` procesa un recorte en lugar del fotograma completo.
- Integración en pipeline de copia cero con RGA y VPU gestionados por RCDL (preprocesado y decodificación de vídeo en la misma placa).
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales más allá del embedding visual.
- No hay modo thinking ni etiquetas think en este paquete.

## Casos de uso
- Clasificación de imágenes en el borde sin conexión: en una placa RK3588 se obtiene una etiqueta COCO en aproximadamente 168 ms por fotograma usando la tabla incluida, lo que permite etiquetar capturas de cámara localmente sin enviar datos a la nube.
- Búsqueda y filtrado visual por similitud: almacenar los vectores de 512-d de un archivo de imágenes y recuperar las más parecidas con producto escalar, aprovechando que el embedding es unitario y la comparación es una simple multiplicación de matrices.
- Detección de objetos por recorte: aplicar `rcdl.embed(..., box=...)` sobre las cajas que entregue un detector previo para clasificar cada recorte con vocabulario propio, útil en control de calidad industrial o conteo de categorías.
- Clasificación con vocabulario propio en dominio específico: generar una tabla de texto nueva con la torre de texto de PE-Core-S16-384 (por ejemplo, tipos de piezas, especies o defectos) y reutilizar el mismo `.rnpu` sin recompilar.
- Agrupación y deduplicación de imágenes: calcular embeddings de un lote de capturas y agruparlas por similitud coseno para eliminar duplicados o construir clústeres temáticos en un dispositivo sin GPU.
- Monitorización de vídeo en tiempo real con muestreo: con 143 ms por inferencia en tres núcleos NPU de RK3588, procesar unos pocos fotogramas por segundo de un flujo decodificado por la VPU en el mismo pipeline de copia cero, suficiente para alertas de presencia de clases concretas.
- Moderación o triaje previo en dispositivos de campo: descartar o marcar fotogramas que contengan categorías no deseadas antes de transmitirlos, reduciendo el ancho de banda necesario.

## Benchmarks y rendimiento

| Metrica | RK3588S | RK3588 |
|---|---|---|
| Inferencia (modelo, segmentos NPU + operadores CPU intermedios) | 169,59 ms | 166,79 ms |
| Tarea completa (un fotograma a un embedding) | 170,9 ms | 168,1 ms |
| Inferencia con 3 núcleos NPU | no disponible | 143 ms |

Condiciones de medida: paquetes conda de RCDL 0.3.0 sobre el runtime NPU propio de RCDL, driver NPU 0.9.8, un núcleo NPU, gobernador de CPU `performance` con el proceso fijado a los núcleos A76, mediana de nueve ejecuciones tras al menos un segundo de calentamiento. RK3588S con kernel BSP 6.1.118 y RK3588 con 6.1.141.

Resultados funcionales: `bus.jpg` → bus, `bird.jpg` → bird, el transbordador espacial → airplane. En `bus.jpg` la etiqueta superior es `bus` con +0,30 y la segunda con +0,23.

Fidelidad frente al modelo en coma flotante sobre 23 imágenes (20 de COCO, más bus, bird y el transbordador): coseno medio de 0,99991 y mínimo de 0,99981; la mejor etiqueta COCO coincide con la del modelo float en todas las imágenes.

No se han publicado resultados de benchmarks estándar (ImageNet, MMLU, etc.) en la información disponible.

## Requisitos de hardware
- Hardware objetivo: NPU de Rockchip RK3588 o RK3588S, sobre Linux aarch64; no se ha publicado build para otras plataformas ni formato `.rknn`.
- VRAM: no aplica (SoC sin GPU dedicada); el fichero de pesos ocupa 69,1 MB y la tabla de texto 160 KB.
- Software: RCDL 0.3.1 o superior, distribuido como paquete conda (`conda create -n rcdl -c https://mirrors.ruis.ai/conda -c conda-forge rcdl`), que actúa como runtime de inferencia en lugar de vLLM, llama.cpp, Ollama o TGI.
- Núcleos NPU: el modelo escala poco; 167 ms en un núcleo frente a 143 ms en tres en RK3588, porque parte del grafo (posiciones rotatorias y divisiones por cabeza) se ejecuta en CPU con 90 conversiones por sentido.
- Latencia y rendimiento: aproximadamente 5,9 inferencias por segundo en RK3588S con un núcleo NPU, en condiciones de gobernador `performance`; con gobernador por defecto (`schedutil`) las medidas publicadas se degradan hasta cuatro veces y varían entre ejecuciones.
- No cabe plantearlo en GPU de consumo (RTX 4090, etc.) con este paquete: el artefacto `.rnpu` solo lo ejecuta el runtime de RCDL sobre el driver rknpu.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rcdl-pe-core (PE-Core-S16-384, torre visual) | no disponible (ViT-S/16) | 384×384, embedding de 512-d | 168 ms por fotograma en RK3588; coseno 0,99991 frente a float | Apache-2.0 (código y pesos) | Hugging Face, formato `.rnpu` para NPU Rockchip |
| rcdl-siglip-b16 (SigLIP base/16, torre visual) | no disponible (ViT-B/16) | no disponible; embedding de 768-d | no disponible | no disponible | Hugging Face, formato `.rnpu`; usa las mismas 80 etiquetas COCO pero las tablas de texto no son intercambiables |
| facebook/PE-Core-S16-384 (original) | no disponible | 384×384, embedding de 512-d | referencia float frente a la cual se mide el paquete | Apache-2.0 | Hugging Face y `facebookresearch/perception_models` |

## Limitaciones y advertencias
- Buena parte del grafo corre en CPU: las posiciones rotatorias y las divisiones por cabeza generan 90 conversiones en cada sentido entre NPU y CPU, lo que limita la ganancia al añadir núcleos NPU (167 ms en uno frente a 143 ms en tres en RK3588).
- Los cosenos entre etiquetas son muy próximos entre sí (en `bus.jpg`, +0,30 frente a +0,23): conviene decidir por el margen respecto a la segunda etiqueta y no por un umbral fijo de coseno.
- La tabla de texto solo es válida con el modelo que la generó; no es intercambiable con la de SigLIP base/16 de RCDL, aunque compartan nombres y orden de las 80 etiquetas COCO.
- El preprocesado estira el fotograma completo a 384×384, sin recorte ni letterbox: las imágenes con proporciones muy alejadas de 1:1 sufren distorsión geométrica.
- Los prompts de la tabla de texto están en inglés (`a photo of a <name>.`); no hay datos sobre comportamiento multilingüe y las etiquetas por defecto se limitan a las 80 clases de COCO.
- El paquete solo se ejecuta sobre NPU Rockchip RK3588/RK3588S con Linux aarch64 y el driver rknpu; no hay soporte documentado para otras plataformas ni para GPU.
- Las mediciones dependen críticamente del gobernador de CPU: con `schedutil`, los tiempos publicados se multiplican hasta por cuatro y son inconsistentes entre ejecuciones; es necesario fijar `performance`.
- Licencia Apache-2.0 en código y pesos, redistribuible comercialmente según el autor; aun así, conviene verificar los términos del modelo base y de la tabla de texto generada antes de un despliegue en producción.
- No se han publicado datos de entrenamiento, sesgos ni evaluaciones amplias; el riesgo de alucinación se traslada aquí a falsos positivos en clasificación cuando las etiquetas candidatas no cubren la imagen.

## Enlaces
- Hugging Face: https://huggingface.co/ruisv/rcdl-pe-core
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentación de la pila NPU: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Benchmarks de RCDL: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Modelo base (Meta Perception Encoder): https://github.com/facebookresearch/perception_models
- Alternativa de RCDL (SigLIP base/16): https://huggingface.co/ruisv/rcdl-siglip-b16
