# Tbs4y/DDColor

## Resumen

DDColor es un modelo de colorizacion automatica de imagenes que transforma fotografias en escala de grises en imagenes a color realistas. Desarrollado originalmente por Xiaoyang Kang, Chu-Tak Li, Man Zhou, Xiaoyang Kang et al. y presentado en el paper "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (ICCV 2023), el modelo emplea una arquitectura de doble decodificador sobre un encoder ConvNeXt.

Este repositorio concreto, publicado por el usuario Tbs4y, contiene una conversion a formato ONNX (opset 17) de los pesos oficiales, pensada para ejecucion en navegador mediante ONNX Runtime Web y en dispositivos moviles. Se ofrecen dos variantes: DDColor-T (ConvNeXt-T, ~110 MB en fp16w) y DDColor-L (ConvNeXt-L, ~457 MB en fp16w), ademas de una version empaquetada para telefonos con cuantizacion mixta en formato LPQ2. La licencia es Apache 2.0, la misma del proyecto original.

El modelo es relevante porque la colorizacion fotorrealista sigue siendo un problema dificil, y disponer de pesos ONNX optimizados permite integrar colorizacion de imagenes directamente en aplicaciones web y moviles sin necesidad de infraestructura GPU en servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Doble decodificador (pixel decoder + color decoder transformer) con encoder ConvNeXt |
| Parametros totales | No disponible (dos variantes: Tiny con ConvNeXt-T y Large con ConvNeXt-L) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrenado a 512x512, entrada H y W multiplos de 32) |
| Tipos de cuantizacion | fp16w (pesos float16, computo float32), LPQ2 (8-bit GPTQ y 6-bit en decodificador de color) para movil |
| Idiomas soportados | No aplica (tarea de vision independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 17), pesos originales PyTorch (.pth) en carpeta `original/` |

## Arquitectura y entrenamiento

DDColor se basa en un encoder ConvNeXt (Tiny o Large) que extrae caracteristicas de la imagen de luminancia, seguido de dos decodificadores paralelos: uno de pixel y otro de color basado en transformer con 100 consultas (`num_queries` 100), 3 escalas (`num_scales` 3) y 9 capas de decodificador (`dec_layers` 9). El color decoder usa normalizacion espectral (`last_norm` Spectral) que se fusiona en pesos planos durante la exportacion a ONNX.

El modelo se entrena a resolucion 512x512 y toma como entrada una imagen en escala de grises convertida a espacio CIE L*a*b* con los canales a* y b* anulados. La salida predice los canales a* y b*, que se recombinan con el canal L* original para producir la imagen a color. Los detalles de entrenamiento (dataset, numero de tokens, uso de RLHF) no estan disponibles en la informacion proporcionada. La conversion a ONNX elimina la normalizacion espectral y reescribe dos operaciones (LayerNorm por canal y el einsum final) para compatibilidad con ONNX Runtime Web. La version fp16w almacena como float16 los pesos con al menos 1024 valores e inserta un Cast a float32 antes de cada uso, reduciendo el tamano a la mitad sin cambiar el computo.

## Capacidades

- Colorizacion automatica de imagenes en escala de grises a color, con prediccion de canales a* y b* en espacio CIE L*a*b*.
- Inferencia en navegador via ONNX Runtime Web (WebAssembly), con salida identica a la ejecucion nativa.
- Ejecucion en dispositivos moviles mediante la version empaquetada LPQ2 con cuantizacion mixta (8-bit GPTQ, 6-bit y float16).
- Entrada con dimensiones dinamicas H y W multiplas de 32.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes (es un modelo puramente de vision).
- No dispone de capacidades multilingues ni de procesamiento de audio.

## Casos de uso

- Restauracion de fotografias historicas: el modelo convierte fotos antiguas en blanco y negro a color de forma automatica, adecuado para archivos y colecciones patrimoniales donde se necesita un resultado fotorrealista sin intervencion manual.
- Aplicacion web de colorizacion en el navegador: al estar exportado a ONNX con soporte de ONNX Runtime Web, puede integrarse en una pagina web para que el usuario suba una foto y vea el resultado coloreado sin enviar datos a un servidor.
- Colorizacion en aplicaciones moviles: la version LPQ2 reduce el archivo a ~57 MB comprimido, lo que permite empaquetar el modelo en apps de telefono y ejecutar la colorizacion de forma local en el dispositivo.
- Procesamiento por lotes en servidor: con los ficheros ONNX fp16w se puede desplegar en ONNX Runtime para colorizar grandes volumenes de imagenes con un uso de memoria moderado (~457 MB para la variante Large).
- Herramienta de edicion fotografica: integracion en pipelines de edicion donde el usuario parte de una foto en gris y obtiene una propuesta de color como punto de partida para ajustes posteriores.
- Generacion de puntos de partida para animacion o ilustracion: colorear bocetos o lineas en gris para obtener una base de color sobre la que trabajar en postproduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card incluye verificaciones de fidelidad de la conversion, no benchmarks de calidad de colorizacion:

| Verificacion | Resultado |
|---|---|
| Exportacion float32 vs. PyTorch oficial | Diferencia maxima en a*/b* inferior a 1.1e-3 a 256, 384 y 512 px |
| fp16w vs. exportacion float32 (5 fotos a 512 px) | Diferencia media a*/b* de 0.003 a 0.027; RGB final 61.9-71.7 dB (Tiny) y 65.4-71.7 dB (Large) |
| LPQ2 vs. fp16w (25 fotos, ΔE76) a 512 px | Media 0.11; peor foto 0.19; 99% de pixeles bajo 1.05; 99.9% bajo 1.99; maximo 4.0 |
| LPQ2 vs. fp16w (25 fotos, ΔE76) a 384 px | Media 0.11; peor foto 0.22; 99% bajo 0.94; 99.9% bajo 2.57; maximo 9.4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano de peso es de ~110 MB (Tiny fp16w), ~457 MB (Large fp16w) y ~57 MB comprimido (Tiny Mobile LPQ2), por lo que el uso de memoria en GPU sera del orden de esos valores mas activaciones.
- GPU recomendadas: no especificadas; cualquier GPU con al menos ~1 GB de VRAM disponible deberia poder ejecutar la variante Tiny, y ~2 GB la Large.
- Compatibilidad con GPU de consumo: por tamano de pesos, ambas variantes caben en GPUs de consumo habituales (RTX 3060, RTX 4090, etc.), aunque no hay datos oficiales de latencia o throughput.
- Opciones de despliegue: ONNX Runtime (nativo), ONNX Runtime Web (WebAssembly en navegador), ejecucion en CPU verificada con ONNX Runtime 1.23 y en Web con ONNX Runtime Web 1.31.1.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DDColor (este repo, ONNX) | No disponible (Tiny y Large) | Entrenado a 512x512, entrada multiplos de 32 | Apache 2.0 | ONNX, PyTorch (.pth) | Hugging Face (Tbs4y/DDColor), piddnad/DDColor-models |
| DDColor oficial (piddnad) | No disponible | Entrenado a 512x512 | Apache 2.0 | PyTorch (.pth) | Hugging Face |
| No disponibles otros modelos comparables en la informacion proporcionada | - | - | - | - | - |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de colorizacion, puede presentar sesgos derivados de los datos de entrenamiento (por ejemplo, en tonos de piel o paisajes).
- Riesgo de alucinacion: la colorizacion es intrinsecamente ambigua; el modelo predice colores plausibles, no necesariamente los reales de la escena original.
- Limitaciones de contexto o idioma: no aplica idioma; la resolucion de entrada debe ser multipla de 32, y el modelo fue entrenado a 512x512, por lo que resoluciones muy distintas pueden degradar la calidad.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; los pesos originales son de piddnad/DDColor-models y el repo incluye una copia sin cambios de la licencia del repositorio DDColor.
- Caveats para produccion: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha; la calidad de la cuantizacion LPQ2 muestra un maximo de ΔE 9.4 a 384 px en una imagen con letras de colores, aunque el 99% de pixeles queda por debajo de 0.94. La carpeta `original/` contiene pesos PyTorch sin modificar; la conversion ONNX solo es valida para ONNX Runtime y ONNX Runtime Web.

## Enlaces

- Hugging Face: https://huggingface.co/Tbs4y/DDColor
- Repositorio de codigo DDColor: https://github.com/piddnad/DDColor
- Pesos oficiales: https://huggingface.co/piddnad/DDColor-models
- Paper (ICCV 2023): no disponible como enlace en la informacion proporcionada
- Demo: no disponible
