# nkavassalis/sharp-onnx

## Resumen

SHARP es un modelo de síntesis de vistas monocular desarrollado por Apple Machine Learning Research. Dada una única fotografía, genera aproximadamente 1,2 millones de gaussianas 3D en un solo pase directo, lo que permite reconstruir una representación volumétrica de la escena y renderizarla desde nuevos puntos de vista. La conversión aquí descrita, publicada por el usuario nkavassalis, transforma los pesos originales de PyTorch a formato ONNX en precisión float16 para su uso con ONNX Runtime.

El modelo resuelve el problema de la reconstrucción 3D a partir de una sola imagen sin necesidad de múltiples vistas ni de un proceso de optimización por escena, algo que tradicionalmente requiere minutos u horas de cómputo. SHARP produce directamente los parámetros de las gaussianas (medias, escalas, cuaterniones, colores y opacidades) en un espacio de cámara normalizado, dejando al consumidor la tarea de desproyección a espacio métrico.

Esta conversión es relevante porque empaqueta el modelo en un grafo ONNX portable, con pesos en float16 que reducen el tamaño a 1,3 GB y permiten inferencia en unos 0,5 segundos con aproximadamente 6 GB de VRAM en una GPU de consumo. Está empaquetada para el visor de código abierto Diorama, que descarga el modelo tras aceptar la licencia de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de síntesis de vistas monocular basado en gaussian splatting (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float16 (pesos y activaciones); entradas y salidas en float32 |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | apple-amlr (Apple Machine Learning Research Model License Agreement), solo investigación científica no comercial |
| Formato de pesos | ONNX (opset 18), con fichero de datos externo `sharp.onnx.data` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de que se trata de un modelo de síntesis de vistas monocular que produce gaussianas 3D. El modelo original fue desarrollado por Apple Machine Learning Research y publicado en el repositorio `apple-aiml-research/ml-sharp`. Los pesos originales corresponden al checkpoint `sharp_2572gikvuh.pt` en PyTorch.

Esta conversión no ha reentrenado ni ajustado el modelo: únicamente se ha exportado el grafo a ONNX con `torch.onnx.export` (opset 18) y se han convertido pesos y activaciones a float16 con el conversor de ONNX Runtime. El grafo float32 coincide con PyTorch con un error absoluto medio de 5e-6 en posiciones; los renders del grafo float16 presentan una diferencia media de píxel de aproximadamente 3/255, atribuida a desplazamientos subpíxel en texturas finas. El preprocesamiento de tamaño fijo (redimensionado a 1536×1536) y la desproyección final a espacio métrico quedan a cargo del consumidor.

## Capacidades

- Síntesis de vistas monocular: genera aproximadamente 1.179.648 gaussianas 3D a partir de una sola imagen en un único pase directo.
- Representación 3D explícita: produce medias, escalas, cuaterniones de orientación, colores en RGB lineal y opacidades para cada gaussiana.
- Estimación de profundidad implícita: las medias en espacio de cámara normalizado permiten derivar estructura 3D al aplicar el factor de disparidad (distancia focal / anchura de imagen).
- Reconstrucción con calibración de cámara: acepta un factor de disparidad derivado de EXIF (equivalente a 35 mm) o un valor por defecto de equivalente a 30 mm.
- Inferencia portable: grafo ONNX ejecutable con ONNX Runtime en CUDA o DirectML.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reconstrucción 3D a partir de fotografías de producto: una sola imagen de catálogo permite generar una representación gaussiana que se puede renderizar desde ángulos alternativos para fichas de producto interactivas, sin necesidad de escaneo multivista.
- Visores de realidad aumentada y VR: el modelo produce las gaussianas en espacio de cámara normalizado, que el visor (como Diorama) desproyecta a metros y renderiza en tiempo real; la inferencia de 0,5 s hace viable la generación bajo demanda.
- Digitalización de patrimonio y arquitectura: a partir de una foto de un edificio o una pieza de museo se obtiene una representación volumétrica navegable, útil para documentación o divulgación no comercial.
- Prototipado en investigación de visión 3D: sirve como línea base monocular para comparar frente a métodos de optimización por escena, con la ventaja de un solo pase directo y pesos ONNX reproducibles.
- Generación de contenido para videojuegos y previsualización: crear borradores de escenas o props a partir de una imagen de referencia para iterar rápidamente antes de un modelado manual.
- Educación y demostraciones interactivas: convertir una foto en una escena 3D explorable para explicar conceptos de geometría, fotografía o gráficos por computador en entornos académicos.
- Integración en pipelines de código abierto: al ser un grafo ONNX con soporte de ONNX Runtime en CUDA y DirectML, se puede incrustar en aplicaciones de escritorio o servicios de investigación que ya usan ese runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son de inferencia: aproximadamente 0,5 segundos y unos 6 GB de memoria GPU con ONNX Runtime en una RTX 5070 Ti (DirectML o CUDA), y una coincidencia numérica con PyTorch de 5e-6 de error absoluto medio en posiciones para el grafo float32.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6 GB de memoria GPU según el autor.
- GPU recomendadas: RTX 5070 Ti como referencia medida; cualquier GPU con al menos 6 GB de VRAM y soporte de CUDA o DirectML.
- Cabe en GPU de consumo: sí, con al menos 6 GB de VRAM (por ejemplo, RTX 3060 de 12 GB, RTX 4060 Ti, RTX 4070 en adelante).
- Opciones de despliegue: ONNX Runtime con ejecución CUDA o DirectML; el preprocesamiento (redimensionado a 1536×1536) y la desproyección métrica deben implementarse en el código anfitrión.
- Latencia y throughput: aproximadamente 0,5 s por imagen en RTX 5070 Ti; no se dispone de datos de throughput por lotes.
- Tamaño en disco: 1,3 GB en total (`sharp.onnx` de 4,5 MB más `sharp.onnx.data` de 1,31 GB).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia cualitativa, existen otros enfoques de reconstrucción 3D monocular y de gaussian splatting, pero sus parámetros, contexto y rendimiento no están disponibles en esta ficha.

## Limitaciones y advertencias

- Licencia restrictiva: la licencia apple-amlr permite únicamente uso para investigación científica no comercial; prohíbe el uso comercial, el desarrollo de productos y el uso en productos o servicios comerciales. Esta conversión es una obra derivada bajo los mismos términos.
- Conversión no oficial: no está hecha, respaldada ni soportada por Apple.
- Preprocesamiento obligatorio: la entrada debe redimensionarse a 1536×1536 en sRGB 0..1 con alineación de esquinas (`align_corners=True`); cualquier desviación degrada la calidad.
- Dependencia de la distancia focal: el factor de disparidad debe derivarse de EXIF o asumirse un equivalente a 30 mm; una focal incorrecta produce una escala métrica errónea en la desproyección.
- Precisión float16: los renders presentan una diferencia media de píxel de aproximadamente 3/255 respecto a float32, con posibles artefactos en texturas finas.
- Sin datos de sesgos ni de alucinación: al no ser un modelo generativo de texto, no aplican sesgos lingüísticos, pero no se han publicado evaluaciones de sesgo geométrico o de fidelidad en escenas complejas.
- Idiomas no aplicables: el modelo no procesa texto.
- Sin benchmarks públicos en esta ficha: no se puede garantizar su comportamiento frente a otros métodos en métricas estándar de síntesis de vistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkavassalis/sharp-onnx
- Repositorio original de Apple: https://github.com/apple-aiml-research/ml-sharp
- Visor Diorama (consumidor del modelo): no disponible como enlace en la información proporcionada
