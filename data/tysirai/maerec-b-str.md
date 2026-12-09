# tysirai/MAERec-B-STR

## Resumen

MAERec-B-STR es un modelo de reconocimiento de texto en escena (STR, *Scene Text Recognition*) publicado por el usuario tysirai en Hugging Face. Su tarea es convertir una imagen que contiene texto (letreros, matrículas, carteles, capturas) en la cadena de caracteres correspondiente. Se distribuye como un modelo de visión de aproximadamente 142 millones de parámetros en formato safetensors, con un peso de repositorio de 0,6 GB, lo que lo sitúa en la gama media de los modelos de reconocimiento óptico de caracteres modernos.

El modelo se entrenó sobre el conjunto Union14M-L, un corpus de referencia en STR con 14 millones de imágenes etiquetadas y anotaciones a nivel de carácter, y declara resultados en el *leaderboard* propio del autor (TysirAI str board 2026.3). Su relevancia radica en que ofrece un rendimiento alto en los benchmarks clásicos de STR (IIIT5K, SVT, IC13, CUTE80) con una licencia MIT permisiva, algo poco habitual en modelos de OCR de calidad, lo que facilita su integración en productos comerciales.

La nomenclatura "MAERec" remite a la familia de reconocedores basados en *masked autoencoding* aplicados a STR, y el sufijo "B" sugiere una variante de tamaño *base*. No obstante, la model card no detalla la arquitectura interna ni el proceso de entrenamiento, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia MAERec, variante B; transformer de visión para STR, segun nomenclatura) |
| Parametros totales | 142.265.182 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, sin ventana de contexto textual declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los benchmarks son de texto latino en inglés) |
| Licencia | MIT (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no describe la arquitectura con detalle. Por el nombre y la tarea, se trata de un reconocedor de texto en escena de tipo *image-to-text*: un codificador visual que procesa la imagen del recorte de texto y un decodificador que emite la secuencia de caracteres. La variante "B" y el recuento de 142 millones de parámetros son coherentes con un transformer de tamaño base con un decodificador ligero, pero no se confirma el mecanismo exacto (si es un decoder autorregresivo, CTC o un enfoque híbrido).

El entrenamiento se realizó sobre Union14M-L, un dataset de 14 millones de imágenes de texto en escena con anotaciones a nivel de carácter, ampliamente usado en la literatura de STR por su diversidad de estilos (curvo, multi-orientado, artístico). No se especifican el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO (estos últimos no aplican típicamente a STR). Tampoco se detalla ninguna innovación técnica concreta más allá de lo que sugiere el nombre MAERec.

## Capacidades

- Reconocimiento de texto en imágenes (OCR de escena): extrae la cadena de caracteres de un recorte de texto.
- Manejo de texto curvo, multi-orientado y artístico, según los benchmarks declarados sobre Union14M-L.
- Reconocimiento de texto en imágenes de baja resolución o con ruido, según los resultados en SVHN y COCO-Text-V2.
- Salida de texto plano (image-to-text); no se declaran capacidades de detección de cajas, layout o estructura.
- No se declara soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no disponibles; los benchmarks son de alfabeto latino en inglés.
- No se declara modo *thinking*, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización de matrículas y señalización: el modelo reconoce texto en recortes de matrículas y carteles; su accuracy del 97,53 % en SVT y 98,37 % en IIIT5K lo hace adecuado para pipelines de lectura de señalética en movilidad o logística.
- Extracción de texto de capturas y documentos escaneados: con 98,54 % en IC13, puede integrarse en flujos de digitalización de documentos impresos y facturas donde el recorte de texto ya está aislado.
- Lectura de texto en imágenes naturales para accesibilidad: reconocer letreros y texto en fotos para lectores de pantalla o aplicaciones de asistencia a personas con discapacidad visual.
- Procesamiento de texto artístico y curvo: su 87,22 % en el subconjunto artístico de Union14M-L lo hace útil en moderación de contenido o análisis de imágenes generadas por usuarios con tipografías decorativas.
- Automatización de inventario y logística: lectura de etiquetas y códigos alfanuméricos en almacenes, donde el texto suele aparecer en ángulos y con iluminación variable (benchmark multi-oriented: 90,14 %).
- Análisis de imágenes de redes sociales: extracción de texto superpuesto en memes y publicaciones (COCO-Text-V2: 83,12 %), para moderación o indexación de contenido.
- Preprocesado en pipelines de OCR de dos etapas: combinado con un detector de texto, el reconocedor procesa cada recorte; su licencia MIT permite integrarlo en productos comerciales sin fricción legal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el *leaderboard* TysirAI str board 2026.3 (run 64faceb52e2554b5). No verificados de forma independiente.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 98,37 | 99,63 |
| SVT | 97,53 | 99,45 |
| IC03 | 97,21 | 98,58 |
| IC13 | 98,54 | 99,43 |
| IC15 | 89,17 | 96,19 |
| SVTP | 94,11 | 98,06 |
| CUTE80 | 98,96 | 99,15 |
| SVHN | 87,96 | 88,52 |
| COCO-Text-V2 (valid) | 83,12 | 92,13 |
| TextZoom | 95,17 | 97,71 |
| Union14M-L curve | 93,32 | 97,62 |
| Union14M-L multi-oriented | 90,14 | 95,46 |
| Union14M-L artistic | 87,22 | 96,47 |

## Requisitos de hardware

- VRAM estimada para inferencia: con 142 millones de parámetros en fp32, el peso ocupa unos 0,57 GB; en fp16, unos 0,28 GB; en int8, unos 0,14 GB. Añadiendo activaciones y el codificador visual, una estimación práctica de 1-2 GB de VRAM es suficiente para inferencia por lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas. El modelo cabe holgadamente en GPU de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más.
- Opciones de despliegue: al ser un modelo de visión en safetensors con librería propia (`tysirai`), la vía natural es cargarlo con la librería del autor o con PyTorch/Transformers si la arquitectura es compatible. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI (no son herramientas orientadas a STR).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Como referencia cualitativa de la categoría STR, los reconocedores habituales (PARSeq, ABINet, MAERec original, SVTR) rondan los 90-99 % de word accuracy en IIIT5K y SVT, pero no se aportan cifras verificadas para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Word accuracy IIIT5K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MAERec-B-STR (este) | 142 M | no disponible | 98,37 % | MIT | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre Union14M-L, puede heredar los sesgos de ese corpus (predominio de texto latino, estilos y fuentes concretas).
- Riesgo de alucinación: en OCR, el equivalente es la sustitución o invención de caracteres en imágenes degradadas; los resultados en IC15 (89,17 %) y COCO-Text-V2 (83,12 %) indican una caída notable en texto natural desafiante.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; los benchmarks son de alfabeto latino en inglés, por lo que el rendimiento en otros alfabetos o idiomas no está garantizado.
- Restricciones de licencia: pesos y código bajo MIT, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento figura como "unknown", lo que introduce incertidumbre sobre la procedencia de Union14M-L para uso comercial.
- Caveats para producción: la model card no documenta la arquitectura, el preprocesado de imagen ni el formato de entrada exacto, lo que dificulta la integración sin consultar la librería del autor. Los resultados de los benchmarks no están verificados de forma independiente y proceden del propio autor.
- El modelo solo reconoce texto; no detecta regiones de texto ni analiza layout, por lo que requiere un detector previo en pipelines completos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/MAERec-B-STR
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Dataset de entrenamiento (Union14M-L): https://huggingface.co/datasets/tysirai/Union14M-L-STR
- Paper de referencia citado en los tags (arXiv:2307.08723): https://arxiv.org/abs/2307.08723
