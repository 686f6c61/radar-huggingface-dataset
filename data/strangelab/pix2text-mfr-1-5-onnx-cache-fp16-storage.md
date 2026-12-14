# strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage

## Resumen

pix2text-mfr-1.5-onnx-cache-fp16-storage es una exportación optimizada del modelo de reconocimiento de fórmulas matemáticas Pix2Text MFR 1.5, desarrollado originalmente por BreezeDeus y redistribuido por Strange Lab. El modelo convierte imágenes de ecuaciones en cadenas LaTeX y está empaquetado en formato ONNX para ejecución en CPU mediante ONNX Runtime, con almacenamiento de pesos en FP16 para reducir el tamaño de descarga. No es un modelo de lenguaje generalista, sino un componente especializado de OCR matemático que se integra en el pipeline de Pix2Text.

La aportación concreta de esta variante es la compactación: el encoder pasa de 87,51 MB a 43,91 MB gracias al almacenamiento en FP16, mientras que el decoder cacheado permanece byte a byte idéntico al paquete de referencia. El total de ficheros baja de 119,83 MB a 76,22 MB, un 36,4% menos. La arquitectura subyacente es un vision-encoder-decoder de tipo transformer, con el encoder ejecutándose en FP32 durante la inferencia pese al almacenamiento en FP16.

El modelo es relevante para quienes despliegan OCR de fórmulas en entornos sin GPU, como portátiles o servidores CPU, donde el tamaño de descarga y la velocidad de arranque importan. La licencia MIT y la compatibilidad con el ecosistema transformers y ONNX Runtime facilitan su integración. Las mediciones publicadas son limitadas: cuatro páginas de PDF, 32 recortes de UniMER-Test y 12 ejemplos de Pix2Text, todas en un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP16 en almacenamiento del encoder; decoder cacheado sin cambios; encoder ejecutado en FP32 |
| Idiomas soportados | no disponible (la salida es LaTeX, independiente del idioma natural) |
| Licencia | MIT |
| Formato de pesos | ONNX (con cache de decoder) |
| Tamano del repo | 0,1 GB |
| Tamano de ficheros del modelo | 76,22 MB (frente a 119,83 MB del paquete FP32 cacheado) |
| Pipeline | image-to-text |
| Libreria | transformers |
| Modelo base | breezedeus/pix2text-mfr-1.5 |

## Arquitectura y entrenamiento

El modelo base Pix2Text MFR 1.5 sigue una arquitectura vision-encoder-decoder: un encoder procesa la imagen de la fórmula y un decoder autorregresivo genera la secuencia LaTeX correspondiente. Esta variante no reentrena ni modifica los pesos en su semántica, sino que exporta la inferencia a ONNX con cache de decoder y convierte el almacenamiento del encoder a FP16. El encoder se ejecuta en FP32 en tiempo de inferencia, de modo que la compactación afecta al peso en disco y a la descarga, no a la precisión de los cálculos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste por RLHF o DPO en la información proporcionada. La model card únicamente documenta el proceso de exportación y conversión realizado por Strange Lab sobre los pesos publicados por BreezeDeus. La innovación técnica destacable es el uso de cache de decoder en ONNX Runtime, que acelera la generación autorregresiva en CPU, combinado con almacenamiento FP16 del encoder para reducir el tamaño del paquete.

## Capacidades

- Reconocimiento de fórmulas matemáticas en imágenes y conversión a LaTeX.
- OCR de ecuaciones impresas y manuscritas, según los ejemplos del proyecto Pix2Text (imagen de ejemplo `hw-formula1.png`).
- Integración como componente de un pipeline mayor de Pix2Text para procesamiento de páginas completas de PDF, incluyendo extracción de Markdown y assets.
- Ejecución en CPU mediante ONNX Runtime con `CPUExecutionProvider`.
- Cache de decoder activable (`use_cache: True`) para acelerar la decodificación autorregresiva.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo especializado de image-to-text.
- No dispone de modo thinking, visión general, audio ni capacidades conversacionales.

## Casos de uso

- Digitalización de apuntes y libros de matemáticas: el modelo convierte recortes de ecuaciones en LaTeX listo para pegar en un editor, adecuado porque su encoder compacto cabe en 76 MB y se ejecuta en CPU sin GPU.
- Extracción de fórmulas en pipelines de publicación científica: integrado en Pix2Text sobre páginas completas de PDF, permite reconstruir Markdown con ecuaciones embebidas, como demuestra la prueba sobre cuatro páginas con 94 cadenas LaTeX coincidentes.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse con ONNX Runtime en `CPUExecutionProvider`, puede desplegarse en contenedores ligeros o funciones serverless con límites de tamaño de paquete ajustados.
- Aplicaciones de escritorio offline: el tamaño reducido del paquete y la licencia MIT permiten empaquetarlo dentro de herramientas locales de edición de fórmulas sin dependencia de red.
- Generación de datasets de entrenamiento: sirve para etiquetar automáticamente imágenes de ecuaciones con su LaTeX y construir corpus supervisados para otros modelos.
- Herramientas educativas de corrección automática: convierte la respuesta manuscrita de un alumno en LaTeX para compararla con la solución esperada, aprovechando el soporte de fórmulas manuscritas del modelo base.
- Migración de repositorios LaTeX: permite escanear documentos antiguos en PDF e incorporar las ecuaciones a un repositorio versionado, reduciendo el trabajo manual de transcripción.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index. Las pruebas se realizaron con Pix2Text 1.1.7 en CPU Apple M4 y comparan contra el paquete FP32 cacheado.

| Metrica | Paquete compacto FP16 | Referencia FP32 cacheada |
|---|---:|---:|
| Ficheros del modelo (MB) | 76,22 | 119,83 |
| Tiempo medio por página en caliente (s) | 9,26 | 9,49 |
| Cadenas de fórmula coincidentes (de 94) | 94 | 94 (referencia) |

Además, la model card indica que ambos paquetes devolvieron LaTeX idéntico en 32 recortes de UniMER-Test y 12 ejemplos de Pix2Text. Estas métricas miden la concordancia con el paquete FP32 cacheado, no la precisión absoluta frente a un ground truth independiente. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, y ninguno de los valores anteriores está verificado de forma independiente (`verified: false`).

## Requisitos de hardware

- VRAM: no aplica; el modelo está pensado para ejecución en CPU mediante ONNX Runtime.
- GPU recomendadas: no disponibles; la model card no documenta comportamiento en GPU y lo deja explícitamente como no medido.
- CPU: probado en Apple M4. Cualquier CPU x86-64 o ARM con ONNX Runtime 1.32.0 debería poder ejecutarlo, aunque no se han publicado mediciones en otras plataformas.
- Memoria RAM: no disponible; el consumo en tiempo de ejecución no se ha medido según la model card.
- Despliegue: ONNX Runtime con `CPUExecutionProvider`; integración a través de Pix2Text 1.1.7 con `LatexOCR` o `Pix2Text.from_config`.
- Latencia: mediana de 9,26 s por página en caliente en Apple M4 sobre cuatro páginas de PDF; el throughput no se ha publicado.
- Dependencias del entorno probado: Python 3.12, pix2text 1.1.7, cnstd 1.2.7.1, cnocr 2.3.2.3, torch 2.7.1, torchvision 0.22.1, transformers 4.52.3, optimum 1.27.0, onnxruntime 1.32.0, huggingface-hub 0.36.0.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de ficheros | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| pix2text-mfr-1.5-onnx-cache-fp16-storage | ONNX, encoder FP16 en almacenamiento | 76,22 MB | no disponible | MIT | Esta ficha; ejecución CPU |
| strangelab/pix2text-mfr-1.5-onnx-cache (FP32) | ONNX, FP32 cacheado | 119,83 MB | no disponible | MIT | Referencia directa; mismo LaTeX en las pruebas |
| breezedeus/pix2text-mfr-1.5 | Pesos originales (transformers) | no disponible | no disponible | MIT | Modelo base sin exportar a ONNX |
| Otros OCR de fórmulas (p. ej. LaTeX-OCR, pix2tex) | Especializados en fórmulas | no disponible | no disponible | variable | No se dispone de comparación numérica en la información proporcionada |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; solo se puede contrastar contra las dos variantes del propio Pix2Text MFR 1.5.

## Limitaciones y advertencias

- Las mediciones publicadas son muy acotadas: cuatro páginas de PDF, 32 recortes de UniMER-Test y 12 ejemplos de Pix2Text, todas en un único hardware (Apple M4). No hay validación en otros documentos ni dominios.
- El consumo de memoria en tiempo de ejecución, el comportamiento en GPU y la precisión en otros documentos quedan explícitamente sin medir según la model card.
- Las métricas del model-index están marcadas como no verificadas (`verified: false`); proceden del propio autor.
- No se han publicado datos sobre sesgos, riesgo de alucinación en LaTeX malformado ni tasas de error por tipo de fórmula.
- El modelo solo genera LaTeX a partir de imágenes de fórmulas; no es un modelo conversacional ni admite instrucciones en lenguaje natural.
- La licencia MIT permite uso comercial, pero al derivar de breezedeus/pix2text-mfr-1.5 conviene conservar la atribución correspondiente.
- El paquete depende de versiones concretas del ecosistema (Pix2Text 1.1.7, ONNX Runtime 1.32.0, optimum 1.27.0); cambios de versión pueden alterar el comportamiento del cache de decoder.
- El encoder se almacena en FP16 pero se ejecuta en FP32; no debe interpretarse como una cuantización de inferencia completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage
- Model card y mediciones: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache-fp16-storage/blob/83d989fa42628bc104e889d370ca13a07de47379/README.md
- Variante FP32 cacheada: https://huggingface.co/strangelab/pix2text-mfr-1.5-onnx-cache
- Modelo base: https://huggingface.co/breezedeus/pix2text-mfr-1.5/tree/1cef9f0bdcd6a4c63df7de1311fb0894593340cc
- Repositorio Pix2Text: https://github.com/breezedeus/Pix2Text
- Imagen de ejemplo usada en las pruebas: https://raw.githubusercontent.com/breezedeus/Pix2Text/f52e671247c14a29aa59b44e99849e00aee984cd/docs/examples/hw-formula1.png
- Dataset UniMER-Test: https://huggingface.co/datasets/wanderkid/UniMER_Dataset/tree/2343ddd963290469da36ca83e3a56c66e068add9
