# trkmnu/sketch-to-terrain-dit

## Resumen

Sketch-to-Terrain DiT es un modelo de difusion de tipo diffusion transformer (DiT) de 33,6 millones de parametros, entrenado desde cero por el usuario trkmnu, que convierte un boceto simple (lineas de crestas, altura aproximada y agua) en una imagen RGB de 128x128 con aspecto de satelite y un mapa de altura (heightmap) asociado. El modelo se publica en Hugging Face bajo licencia Apache 2.0 y pesa aproximadamente 0,1 GB en el repositorio.

La relevancia del modelo es acotada pero clara: demuestra que un DiT pequeno entrenado con rectified flow puede resolver una tarea de condicionamiento espacial (sketch-to-image) en el ambito geoespacial, usando datos de Sentinel-2 y ASTER DEM extraidos del dataset GeoMeld. Es un modelo de investigacion y demostracion, no un sistema de produccion: su resolucion es baja (128x128), no tiene ajuste fino con bocetos humanos reales y los mapas de altura presentan ruido.

No se dispone de informacion sobre idiomas soportados ni sobre resultados de benchmarks publicados. Su interes principal reside en la arquitectura (DiT con rectified flow aplicado a terreno) y en la disponibilidad abierta de pesos en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con rectified flow |
| Parametros totales | 33.590.820 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de difusion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de diffusion transformer (DiT) con formulacion de rectified flow, entrenada desde cero durante 40.000 pasos. El condicionamiento de entrada es un boceto con lineas de cresta, altura aproximada y zonas de agua; la salida es conjunta: una imagen RGB de 128x128 de estilo satelite y un heightmap de la misma resolucion.

El entrenamiento utiliza teselas RGB de Sentinel-2 y datos DEM de ASTER procedentes del dataset GeoMeld (vimageiitb/GeoMeld). Los bocetos de condicionamiento se generan de forma sintetica durante el propio entrenamiento, lo que explica una de las limitaciones declaradas por el autor: el modelo no ha sido ajustado con bocetos humanos reales. No se documenta el numero total de tokens ni si se emplearon tecnicas de RLHF o DPO (no aplicable a un modelo de difusion).

## Capacidades

- Generacion de imagenes RGB de estilo satelite a 128x128 a partir de un boceto condicionado.
- Generacion simultanea de un heightmap (mapa de altura) correspondiente a la imagen generada.
- Interpretacion de elementos de boceto: lineas de cresta, altura aproximada y zonas de agua.
- Generacion condicional mediante rectified flow con muestreo en varios pasos.
- No soporta tool calling, function calling ni razonamiento multi-paso agentico (no es un modelo de lenguaje).
- No dispone de capacidades multilingues documentadas.
- No dispone de modo de pensamiento (thinking mode), vision, audio ni otras capacidades multimodales.

## Casos de uso

- **Generacion rapida de prototipos de terreno para videojuegos y simulaciones**: el modelo convierte un boceto de crestas y agua en una imagen de satelite y un heightmap en una sola pasada, util para blockouts de niveles o mapas de fondo antes de un modelado 3D detallado.
- **Aumento de datos sinteticos para vision por computador geoespacial**: pares boceto-imagen-heightmap generados de forma controlada permiten crear datasets de condicionamiento para entrenar o evaluar modelos de segmentacion o superresolucion.
- **Demostraciones educativas de difusion condicional y rectified flow**: el modelo es pequeno (33,6 M de parametros) y cabe en una GPU de consumo, lo que lo hace adecuado para explicar DiT y rectified flow en cursos o talleres.
- **Investigacion en condicionamiento espacial (sketch-to-image)**: sirve como linea base para comparar metodos de control espacial en dominios geoespaciales concretos.
- **Exploracion en pipelines de cartografia estilizada**: para generar fondos de mapas de baja resolucion con estetica de imagen de satelite a partir de anotaciones rapidas.
- **Benchmarking de formatos y cuantizaciones**: al disponer de pesos safetensors pequenos, se puede usar para validar pipelines de inferencia DiT en distintos entornos (PyTorch, etc.) y medir latencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,6 millones de parametros y pesos en precisión completa (fp32), el modelo ocupa aproximadamente 134 MB; en fp16/bf16, unos 67 MB. La VRAM real dependera de la resolucion de trabajo (128x128) y del batch, pero es holgadamente inferior a 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU moderna con 2 GB o mas de VRAM; no requiere A100/H100 ni GPUs de centro de datos.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con al menos 2 GB de VRAM.
- Opciones de despliegue: inferencia en PyTorch con safetensors; no se documentan integraciones con vLLM, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje). Para difusion, se usarian pipelines personalizados en PyTorch o Diffusers segun implementacion del autor (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. Un modelo DiT de 33,6 M para sketch-to-terrain no tiene alternativas directas documentadas en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sketch-to-Terrain DiT (trkmnu) | 33,6 M | no disponible (difusion) | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resolucion fija de 128x128; no genera imagenes de mayor tamano sin tecnicas externas de superresolucion.
- Los heightmaps presentados por el autor son ruidosos y se suavizan con un filtro gaussiano para la visualizacion, por lo que no deben usarse tal cual en aplicaciones de elevacion precisa.
- Una linea de cresta unica a menudo se interpreta como una pendiente en lugar de una cresta.
- El agua puede renderizarse como nieve o hielo en algunos casos.
- No ha sido ajustado con bocetos humanos reales; los ejemplos mostrados por el autor proceden de una seleccion de varias semillas.
- Riesgo de alucinacion visual y de incoherencias en la relacion entre la imagen RGB y el heightmap al no existir garantia de consistencia fisica entre ambos.
- Sesgos conocidos: no documentados; al entrenarse con teselas de Sentinel-2 y ASTER de GeoMeld, heredara los sesgos de cobertura geografica del dataset.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones adicionales, pero el autor no ofrece garantias ni soporte.
- No se ha publicado pipeline de Hugging Face ni documentacion de inferencia detallada; el riesgo de integracion en produccion es alto.
- No hay pruebas de robustez frente a entradas fuera de dominio (bocetos muy abstractos, texto, fotos reales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trkmnu/sketch-to-terrain-dit
- Dataset: https://huggingface.co/datasets/vimageiitb/GeoMeld
- Imagen de muestras (demo_grid.png) y gif de denoising (denoise_terrain.gif): referenciados en la model card del repositorio de Hugging Face; no se dispone de URL directa en la informacion proporcionada.
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
