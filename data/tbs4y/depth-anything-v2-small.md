# Tbs4y/Depth-Anything-V2-Small

## Resumen

Depth Anything V2 Small empaquetado en ONNX es una conversión del modelo de estimación de profundidad monocular de la familia Depth Anything V2, desarrollado originalmente por Yang, Kang, Huang, Zhao, Xu, Feng y Zhao (el autor del repositorio empaquetado es Tbs4y). El modelo resuelve el problema de estimar un mapa de profundidad denso a partir de una única imagen RGB, algo útil para realidad aumentada, robótica, visión 3D y herramientas en navegador.

Esta variante concreta no modifica la matemática del modelo original: aplica fusiones de grafos (SkipLayerNormalization, BiasGelu, atención desplegada en menos nodos) y cuantiza los pesos de MatMul y Conv a enteros simétricos de 8 bits en bloques de 64 con escalas en bfloat16, comprimidos con Zstandard, para reducir el tamaño del repositorio a unos 0,1 GB. Es relevante porque el archivo resultante (25,5 MB) está pensado para ejecutarse con ONNX Runtime Web directamente en el navegador, manteniendo una diferencia media de solo 0,0023 respecto al ONNX original en las pruebas publicadas.

La versión Small es la más ligera de la familia Depth Anything V2, y el repositorio incluye tanto el modelo empaquetado en 8 bits como una copia sin cambios del ONNX original de la comunidad (99 MB), lo que permite verificar la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de estimacion de profundidad monocular de la familia Depth Anything V2; se infiere una red tipo vision transformer/encoder-decoder, pero la informacion disponible no lo detalla) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada [1, 3, H, W] con H y W multiplos de 14) |
| Tipos de cuantizacion | Pesos de MatMul y Conv en enteros simetricos de 8 bits en bloques de 64 con escalas bfloat16, comprimidos con Zstandard; el ONNX original en 32 bits (float32) tambien esta incluido |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (original float32 y empaquetado int8 + Zstandard `.lpq.zst`) |

## Arquitectura y entrenamiento

La informacion disponible no documenta la arquitectura interna ni el proceso de entrenamiento del modelo base Depth Anything V2 Small. Lo que se indica es que el modelo original pertenece a la familia Depth Anything V2 y que este repositorio contiene una copia del ONNX de la comunidad (`onnx-community/depth-anything-v2-small`, commit `4472b7362082ad9968fee890ca0f1e5aca36b93d`), empaquetado para ONNX Runtime Web.

Las modificaciones técnicas realizadas sobre el ONNX original son únicamente de grafos y cuantización: fusión de SkipLayerNormalization y BiasGelu, reescritura de la atención de cada bloque con menos nodos, cuantización int8 simétrica en bloques de 64 con escalas en bfloat16 y compresión Zstandard. La diferencia frente al original en 8 fotos (lado mayor de 1036 px, profundidad escalada a 0-1, mejor ajuste lineal) es de 0,0023 de media y 0,012 en el percentil 99.

## Capacidades

- Estimación de profundidad monocular densa a partir de una imagen RGB: entrada `pixel_values` [1, 3, H, W] float32, RGB normalizada a 0-1 con media (0.485, 0.456, 0.406) y desviación estándar (0.229, 0.224, 0.225); H y W deben ser múltiplos de 14.
- Salida de profundidad inversa relativa `predicted_depth` [1, H, W] float32, donde valores mayores indican mayor cercanía.
- Ejecución en navegador mediante ONNX Runtime Web gracias al formato empaquetado `.lpq.zst`, que se descomprime y vuelve a float32 antes de la inferencia.
- Ejecución también con el ONNX convencional (float32) en entornos locales con ONNX Runtime.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión general, audio ni multilingüismo.

## Casos de uso

- Realidad aumentada en navegador: la salida de profundidad permite situar objetos virtuales a distancias coherentes con la escena, y el empaquetado de 25,5 MB con ONNX Runtime Web evita descargas pesadas.
- Herramientas web de recorte y desenfoque selectivo: un editor online puede usar la profundidad relativa para aplicar desenfoque de fondo, efectos de bokeh o segmentación por planos directamente en el cliente.
- Robótica y percepción en dispositivos de borde: la versión int8 cabe en dispositivos con pocos recursos y ofrece mapas de profundidad densos a partir de una sola cámara sin sensores de profundidad dedicados.
- Reconstrucción y visualización 3D a partir de fotos: el mapa de profundidad se puede usar para generar mallas o nubes de puntos en aplicaciones de fotogrametría sencillas y modelos de edificios.
- Análisis de escenas para automoción o vigilancia: permite estimar distancias relativas de peatones, vehículos u obstáculos con un modelo pequeño y predesplegable en hardware limitado.
- Integración en pipelines de modelo de visión-ordenador con ONNX Runtime: el repositorio facilita la reutilización del grafo optimizado y la verificación byte a byte mediante los scripts de conversión y descompresión.
- Demos educativas e investigación sobre cuantización: el repositorio incluye tanto el original como el empaquetado y los scripts para reconstruirlo idénticamente, lo que sirve para estudiar el impacto de int8 y la compresión sin pérdida de grafos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la diferencia frente al ONNX original en 8 fotografías (lado mayor de 1036 px, profundidad escalada a 0-1, mejor ajuste lineal): error medio de 0,0023 y 0,012 en el percentil 99.

## Requisitos de hardware

- VRAM estimada: el ONNX original ocupa 99,06 MB en float32; el empaquetado ocupa 25,54 MB y se descomprime a float32 en memoria antes de la inferencia, por lo que la huella en ejecución ronda el centenar de MB más los tensores de activación, que dependen de la resolución (H y W múltiplos de 14).
- GPU recomendadas: por su tamaño, funciona en cualquier GPU moderna; para producción en servidores sería adecuada una T4, L4 o RTX 4090, pero la información disponible no incluye mediciones específicas.
- Cabe en GPU de consumo: sí, en cualquier GPU con más de 1 GB de VRAM de los últimos años, y es apto para ejecución en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime Web (objetivo principal del empaquetado), ONNX Runtime en local, y potencialmente otros ejecutores basados en ONNX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tbs4y/Depth-Anything-V2-Small (esta ficha) | No disponible | No aplica | Apache-2.0 | ONNX empaquetado int8 + Zstandard y ONNX float32 | Empaquetado para navegador, 25,5 MB |
| onnx-community/depth-anything-v2-small | No disponible | No aplica | Apache-2.0 (segun el modelo base) | ONNX | ONNX original sin empaquetar, 99 MB |
| depth-anything/Depth-Anything-V2-Small | No disponible | No aplica | Apache-2.0 | Pesos originales del modelo base | Modelo oficial, refrente al empaquetado |
| Depth Anything V2 Base / Large / Giant | No disponible | No aplica | No disponible | No disponible | Variantes mayores; el repositorio indica explícitamente que no contiene sus pesos |

No se dispone de datos de rendimiento comparativos entre las variantes en la información proporcionada.

## Limitaciones y advertencias

- La información disponible no documenta sesgos del modelo; al ser un modelo de profundidad, es previsible que herede errores del conjunto de entrenamiento y de la distribución de las imágenes, pero no se puede cuantificar con los datos aportados.
- Riesgo de alucinación o artefactos en la predicción de profundidad: no hay métricas publicadas de comportamiento en escenas complejas, objetos transparentes o superficies reflectantes.
- La salida es profundidad inversa relativa, no una profundidad absoluta en metros; cualquier uso métrico requiere calibración externa.
- La entrada debe tener H y W múltiplos de 14 y la normalización específica indicada; no cumplir esto produce resultados incorrectos.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y la atribución original.
- El repositorio es una conversión de terceros: la responsabilidad de entrenamiento, datos y evaluación recae en el modelo base; el autor solo documenta las modificaciones de grafo y cuantización.
- No contiene pesos Base, Large ni Giant; cualquier uso que requiera mayor calidad debe acudir a las variantes superiores de la familia.
- No se han publicado mediciones de latencia ni throughput, por lo que no se pueden garantizar acuerdos de nivel de servicio sin validación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tbs4y/Depth-Anything-V2-Small
- Modelo base en Hugging Face: https://huggingface.co/depth-anything/Depth-Anything-V2-Small
- ONNX de la comunidad: https://huggingface.co/onnx-community/depth-anything-v2-small
- Código oficial Depth Anything V2: https://github.com/DepthAnything/Depth-Anything-V2
