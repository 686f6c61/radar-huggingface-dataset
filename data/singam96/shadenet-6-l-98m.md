# singam96/ShadeNet-6-L-98M

## Resumen

ShadeNet-6 L es una red neuronal de inferencia directa (feed-forward) disenada para realizar *inverse rendering* o descomposicion intrinseca a partir de una unica imagen RGB. Desarrollada por el usuario singam96, la red toma una fotografia y devuelve tres mapas intrinsecos: albedo (color base), profundidad relativa y normales de superficie. El modelo se construye sobre un backbone DINOv2 ViT-B/14 congelado de Meta AI (86,58 M de parametros) y anade una cabeza entrenable de 11,77 M de parametros, totalizando 98,35 M.

La relevancia del modelo reside en su enfoque de un solo pase: a diferencia de aproximaciones iterativas como las basadas en difusion, ShadeNet-6 L produce los tres mapas en una unica pasada hacia adelante, con una latencia de aproximadamente 39 ms por imagen de 448x448 en una RTX 5060 Ti en bf16. Segun la model card, supera a su predecesor ShadeNet-5 en las 23 imagenes de validacion, con una mejora del 26% en el error medio L1 (de 0,1659 a 0,1232).

El modelo se distribuye bajo licencia Apache-2.0, con pesos en PyTorch y exportaciones ONNX cuantizadas en int8 (103 MB) e int4 (55 MB), lo que facilita su despliegue en entornos con recursos limitados. El repositorio ocupa 0,7 GB e incluye codigo de inferencia autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT (DINOv2 ViT-B/14 congelado) + cabeza convolucional y decoder |
| Parametros totales | 98,35 M (86,58 M backbone congelado + 11,77 M entrenables) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | ONNX int8 (103 MB) e int4 (55 MB) |
| Idiomas soportados | No disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (safetensors/binario), ONNX (incluye variantes `*_refined.onnx` con refinador integrado) |

## Arquitectura y entrenamiento

ShadeNet-6 L combina un backbone DINOv2 ViT-B/14 congelado (parches de 14 pixeles) con una cabeza entrenable de 11,77 M de parametros. La cabeza incluye un proyector, un codificador convolucional de detalles que procesa la imagen a resolucion completa (para compensar la suavidad de los mapas de DINOv2), un decoder ancho, una pequena red de parches densos que proporciona una estimacion inicial gruesa, un diccionario de parches de entrada y un refinador diminuto. El modelo produce 7 canales de salida: `[0:3]` albedo, `[3:4]` profundidad relativa y `[4:7]` normales, todos en el rango [-1, 1].

Segun la model card, se trata de una arquitectura nueva entrenada desde cero, no de una continuacion de los pesos de ShadeNet-5. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de vision de este tipo). Las etiquetas de validacion son pseudo-etiquetas generadas con Marigold-V2, no mediciones reales. El modelo admite entradas de 448x448 (multiplos de 14 y 32, como 896) y el script `inference/run.py` conserva la fotografia completa.

## Capacidades

- Inverse rendering de una sola imagen: predice albedo, profundidad relativa y normales de superficie en una unica pasada.
- Descomposicion intrinseca: separa el color base de la iluminacion implicita sin canal de shading explicito.
- Estimacion de profundidad relativa por imagen (mayor valor = mas lejos).
- Prediccion de normales de superficie con convencion x derecha, y arriba, z hacia el observador.
- Procesamiento a resolucion completa mediante el codificador convolucional de detalles.
- Inferencia feed-forward sin iteracion, adecuada para pipelines en tiempo real.
- Soporte de exportacion ONNX (int8 e int4) para ONNX Runtime, con refinador opcional integrado.
- Promediado espejo (2 pasadas) y rotaciones opcionales para mejora marginal.
- No soporta tool calling, agentes ni capacidades multilingues (es un modelo puramente visual).

## Casos de uso

- **Relighting y edicion de imagenes**: el mapa de albedo permite recolorear o reiluminar una fotografia conservando la estructura de la escena, util en herramientas de retoque y sintesis de imagen.
- **Generacion de assets 3D**: los mapas de normales y profundidad relativa sirven como entrada para pipelines de reconstruccion o *normal mapping* en motores de renderizado en tiempo real.
- **Realidad aumentada**: la estimacion de normales y profundidad en un solo pase (39 ms) permite insertar objetos virtuales con coherencia de iluminacion en aplicaciones moviles o de escritorio.
- **Preprocesado para modelos generativos**: los mapas intrinsecos pueden condicionar modelos de difusion para *image-to-image* o *inpainting* con control de geometria e iluminacion.
- **Vision por computador en robotica**: la profundidad relativa y las normales ayudan a la navegacion y manipulacion en entornos donde no se dispone de sensores de profundidad dedicados.
- **Analisis de documentos y material**: la separacion albedo/shading facilita tareas de inspeccion visual o deteccion de defectos superficiales en imagenes industriales.
- **Prototipado rapido en investigacion**: al ser Apache-2.0 y con exportaciones ONNX ligeras (55-103 MB), es adecuado para experimentos academicos y despliegues en dispositivos de borde.

## Benchmarks y rendimiento

Resultados de la model card sobre 23 imagenes de validacion (error L1 medio por mapa, menor es mejor; albedo y normales evaluados solo en pixeles etiquetados, profundidad en todos):

| Modelo y receta | Parametros | Albedo | Profundidad | Normal | Media |
|---|---|---|---|---|---|
| ShadeNet-5, una pasada + normales unitarias | 34,65 M | 0,166 | 0,169 | 0,163 | 0,1659 |
| ShadeNet-5 + su refinador | 34,65 M + 0,91 M | 0,160 | 0,168 | 0,151 | 0,1597 |
| ShadeNet-5, seis pasadas | 34,65 M | 0,158 | 0,162 | 0,150 | 0,1562 |
| ShadeNet-6 L, una pasada + normales unitarias | 98,35 M | 0,123 | 0,124 | 0,122 | 0,1232 |
| ShadeNet-6 L, promedio espejo | 98,35 M | 0,122 | 0,122 | 0,119 | 0,1213 |
| ShadeNet-6 L + refinador separado, una pasada | 98,35 M + 0,91 M | 0,121 | 0,124 | 0,121 | 0,1223 |
| ShadeNet-6 L, promedio espejo + refinador | 98,35 M + 0,91 M | 0,120 | 0,122 | 0,119 | 0,1207 |
| ShadeNet-6 XS, una pasada + normales unitarias | 1,99 M | 0,176 | 0,186 | 0,166 | 0,1759 |

Diferencias pareadas por imagen (ShadeNet-6 L menos ShadeNet-5; negativo = mejor ShadeNet-6 L):

| Comparacion | Diferencia | Mejor en |
|---|---|---|
| Una pasada vs una pasada | -0,0427 ± 0,0055 | 23 de 23 imagenes |
| Una pasada vs ShadeNet-5 + refinador | -0,0364 ± 0,0055 | 23 de 23 |
| Promedio espejo vs ShadeNet-5 + refinador | -0,0384 ± 0,0056 | 23 de 23 |
| Seis pasadas vs ShadeNet-5 seis pasadas | -0,0340 ± 0,0053 | 22 de 23 |

Velocidad: aproximadamente 39 ms por imagen en RTX 5060 Ti (bf16), frente a los 283 ms de la receta de seis pasadas de ShadeNet-5. No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de vision.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explicita; con 98,35 M de parametros, la inferencia en fp32 requiere aproximadamente 0,4 GB de pesos, y en bf16 alrededor de 0,2 GB, mas activaciones para 448x448.
- **GPU recomendadas**: cualquier GPU moderna con soporte bf16 (RTX 30xx/40xx/50xx, A100, H100). La model card cita una RTX 5060 Ti como referencia de 39 ms por imagen.
- **Consumer GPU**: cabe holgadamente en cualquier GPU de consumo con al menos 2-4 GB de VRAM; las exportaciones ONNX int4 (55 MB) permiten incluso despliegue en CPU o dispositivos de borde.
- **Opciones de despliegue**: PyTorch con `transformers`, ONNX Runtime (int8/int4), codigo de inferencia autonomo en `inference/`. No se mencionan vLLM, llama.cpp ni Ollama (no aplicables a este tipo de modelo).
- **Latencia y throughput**: ~39 ms por imagen 448x448 en RTX 5060 Ti (bf16); el refinador opcional anade una pasada adicional economica.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Salidas | Licencia | Notas |
|---|---|---|---|---|---|
| ShadeNet-6 L | 98,35 M | Feed-forward, DINOv2 ViT-B/14 | Albedo, profundidad, normales | Apache-2.0 | Una pasada, ~39 ms |
| ShadeNet-5 | 34,65 M | Feed-forward | Albedo, profundidad, normales | No disponible | Predecesor; peor error medio (0,1659 vs 0,1232) |
| ShadeNet-6 XS | 1,99 M | Feed-forward | Albedo, profundidad, normales | No disponible | Version minima; error medio 0,1759 |
| Marigold-V2 | No disponible | Difusion (iterativo) | Profundidad (usado para pseudo-etiquetas) | No disponible | Referencia para generar etiquetas de validacion |

No se dispone de datos comparativos con otros modelos de inverse rendering de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- **Conjunto de validacion minimo**: solo 23 imagenes, lo que limita la significancia estadistica de las mejoras reportadas.
- **Pseudo-etiquetas**: todas las etiquetas de validacion son generadas por Marigold-V2, no mediciones reales, lo que puede introducir sesgos del modelo etiquetador.
- **Seleccion del checkpoint sobre el mismo conjunto**: el checkpoint se eligio sobre las mismas 23 imagenes de validacion, lo que puede inflar el rendimiento reportado.
- **Profundidad relativa**: la salida de profundidad es relativa por imagen (mayor = mas lejos), no metricamente absoluta; no sirve para mediciones de distancia reales.
- **Sin canal de shading explicito**: la descomposicion no separa la iluminacion como mapa independiente.
- **Promediado de test poco efectivo**: el promedio espejo apenas mejora 0,002 y seis pasadas empeoran la profundidad (0,124 a 0,129); se recomienda una pasada o el promedio espejo.
- **Riesgo de alucinacion en regiones ambiguas**: como todo modelo de vision, puede producir mapas inconsistentes en escenas con iluminacion atipica, materiales translucidos o superficies especulares.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- **Sin informacion sobre sesgos**: no se documentan sesgos demograficos o de dominio en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/singam96/ShadeNet-6-L-98M
- Modelo base: https://huggingface.co/facebook/dinov2-base
- Repositorio del autor (singam96): https://huggingface.co/singam96
- No se han encontrado enlaces adicionales (papers, blogs, demos) en la informacion disponible.
