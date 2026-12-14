# Yento-io/thumbnailer-upscaler

## Resumen

thumbnailer-upscaler es un conjunto de exportaciones ONNX del modelo de superresolución de imagen Real-ESRGAN, concretamente de la variante `realesr-general-x4v3` publicada en la release v0.2.5.0 del repositorio oficial xinntao/Real-ESRGAN. Lo distribuye Yento-io, empresa detrás de thumbnailer.dev, para alimentar el upscaler de imágenes que se ejecuta íntegramente en el navegador del visitante mediante WebGPU, con WebAssembly como alternativa de respaldo en CPU. No hay reentrenamiento ni modificación de los pesos originales: es una conversión de formato con verificación de paridad numérica.

El modelo resuelve el problema de aumentar la resolución de imágenes en un factor de 4x con un modelo compacto de 1.213.296 parámetros, lo que permite ejecutarlo en el dispositivo del usuario sin enviar datos a un servidor. Esto es relevante para aplicaciones de privacidad por diseño y para reducir costes de infraestructura, ya que la inferencia no consume GPU en la nube.

La relevancia actual radica en la combinación de tres factores: el tamaño reducido del artefacto (2,4 MB en fp16 y 4,9 MB en fp32), la disponibilidad de dos precisiones para distintos backends (fp16 para WebGPU con `shader-f16`, fp32 para WebAssembly) y la licencia BSD 3-Clause, que permite uso comercial con atribución. Es un ejemplo práctico de despliegue de superresolución en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Real-ESRGAN, variante `realesr-general-x4v3` (red generativa de superresolución, exportada a ONNX) |
| Parámetros totales | 1.213.296 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantización | fp16 y fp32 (dos artefactos ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD 3-Clause |
| Formato de pesos | ONNX (`realesr-general-x4v3.fp16.onnx`, `realesr-general-x4v3.fp32.onnx`) |

## Arquitectura y entrenamiento

El modelo subyacente es Real-ESRGAN, presentado en el paper *Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data* (Wang, Xie, Dong, Shan; ICCVW 2021). La variante `realesr-general-x4v3` es una red de superresolución de un solo paso que opera sobre imágenes RGB en formato NCHW con valores en [0, 1] y produce una salida a 4x de altura y anchura. La entrada tiene altura y anchura dinámicas, lo que permite procesar imágenes de tamaños arbitrarios sin reexportar el grafo.

El entrenamiento original se realizó con datos sintéticos puros para simular degradaciones del mundo real (ruido, desenfoque, compresión JPEG, etc.), de ahí el calificativo "general". Los pesos exportados no han sido reentrenados ni ajustados: la model card indica explícitamente que la conversión mantiene los pesos intactos y verifica la paridad con el modelo PyTorch original. En fp32, la diferencia máxima absoluta respecto al original es de 1,9e-05; en fp16, la desviación máxima es de 1,5 sobre 255 en un único píxel. El informe de exportación está en `export_report.json`.

## Capacidades

- Superresolución de imágenes con factor de escala fijo de 4x en altura y anchura.
- Entrada RGB en coma flotante normalizada a [0, 1], formato NCHW, con dimensiones dinámicas.
- Salida RGB en coma flotante en el mismo rango y formato, a 4x de resolución.
- Ejecución en navegador mediante WebGPU (aprovechando `shader-f16` con los pesos fp16) y mediante WebAssembly en CPU (con los pesos fp32).
- Procesamiento local en el dispositivo, sin subida de imágenes a servidores.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente de visión, de imagen a imagen.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Mejora de miniaturas en aplicaciones web: el modelo puede ampliar imágenes pequeñas generadas por usuarios directamente en el navegador, manteniendo la privacidad y evitando costes de servidor, gracias a sus 2,4 MB en fp16.
- Edición fotográfica en el cliente: integrado en un editor basado en navegador, permite previsualizar el resultado de un reescalado 4x antes de guardar, sin subir el original a la nube.
- Preparación de imágenes para impresión o pantallas de alta densidad: ampliar capturas o assets de baja resolución a 4x para su uso en maquetas o prototipos.
- Procesamiento por lotes en el dispositivo: al ejecutarse con WebAssembly en CPU, puede aplicarse a colecciones de imágenes en un equipo sin GPU dedicada, con la precisión fp32 como respaldo.
- Aplicaciones de privacidad estricta: sectores como salud o legal, donde no se permite enviar imágenes a terceros, pueden beneficiarse de un upscaler que nunca sale del dispositivo.
- Restauración ligera de imágenes degradadas: la naturaleza "general" del modelo, entrenado con degradaciones sintéticas, lo hace adecuado para mejorar fotos con ruido o compresión moderada en un contexto de consumo.
- Demos y herramientas educativas: su tamaño reducido y su licencia permisiva permiten incluirlo en tutoriales o prototipos de superresolución en el navegador sin fricción legal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de paridad numérica respecto al modelo PyTorch original: diferencia máxima absoluta de 1,9e-05 en fp32 y de 1,5 sobre 255 en un píxel en fp16, medidas con onnxruntime en CPU sobre entradas aleatorias y reales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (1,2 M de parámetros) y los artefactos de 2,4 MB (fp16) y 4,9 MB (fp32), la huella de memoria es muy reducida, aunque depende de la resolución de entrada y de los buffers intermedios.
- GPU recomendadas: no se especifican; el modelo está pensado para ejecutarse en el navegador con WebGPU, por lo que cualquier GPU compatible con WebGPU y `shader-f16` es candidata.
- Compatibilidad con GPU de consumo: sí, por el tamaño reducido del modelo; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU/WebAssembly), WebGPU en navegador, y cualquier runtime compatible con ONNX. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de superresolución ni datos de rendimiento que permitan una comparación rigurosa. Como referencia cualitativa, el modelo deriva de Real-ESRGAN, del que existen otras variantes y exportaciones, pero no se aportan datos comparativos.

## Limitaciones y advertencias

- Factor de escala fijo de 4x: no permite elegir otros factores sin reescalar la salida posteriormente.
- Modelo de visión: no procesa texto, no tiene capacidades de lenguaje, tool calling ni agentes.
- La paridad en fp16 presenta una desviación máxima de 1,5 sobre 255 en un píxel, lo que puede introducir diferencias menores frente al original en casos límite.
- Al ser una exportación sin reentrenamiento, hereda las limitaciones del Real-ESRGAN original, incluidas posibles alucinaciones de textura en imágenes muy degradadas.
- No se detallan sesgos conocidos ni limitaciones idiomáticas porque el modelo no opera sobre texto.
- Licencia BSD 3-Clause: permite uso comercial con atribución y conservación del aviso de copyright; es necesario cumplir las condiciones de redistribución.
- La model card no documenta el rendimiento en resoluciones muy altas ni el consumo de memoria en dispositivos móviles; conviene validarlo en el hardware objetivo antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yento-io/thumbnailer-upscaler
- Producto que lo usa: https://thumbnailer.dev
- Empresa: https://yento.io
- Repositorio oficial de Real-ESRGAN: https://github.com/xinntao/Real-ESRGAN
- Paper de Real-ESRGAN: *Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data* (Wang, Xie, Dong, Shan; ICCVW 2021)
