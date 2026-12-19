# zetahug/document_image_binarization

## Resumen

`zetahug/document_image_binarization` es un modelo de segmentación de imagen orientado a la binarización de documentos históricos degradados. Lo publica el usuario zetahug y proviene de un trabajo de fin de máster en Ingeniería Informática de la Universidad de Módena y Reggio Emilia (2023). Su función es convertir fotografías o escaneos de documentos antiguos, con manchas, sangrado de tinta y ruido, en imágenes limpias en blanco y negro aptas para OCR posterior.

Técnicamente es una red totalmente convolucional construida sobre el generador de LaMa (Large Mask Inpainting) con bloques de convolución rápida de Fourier (FFC), lo que le otorga un campo receptivo global a nivel de página. El repositorio ocupa 0,2 GB e incluye dos checkpoints preentrenados en formato PyTorch (`.pth`), uno de ellos recomendado. La licencia es MIT, lo que facilita su integración en pipelines de digitalización de patrimonio documental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red totalmente convolucional basada en el generador de LaMa con bloques Fast Fourier Convolution (FFC), configuración de 9 bloques |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen); entrada de parches de 512×512 o 256×256 en entrenamiento |
| Tipos de cuantización | No disponible (pesos PyTorch en punto flotante) |
| Idiomas soportados | No aplica |
| Licencia | MIT |
| Formato de pesos | `.pth` (PyTorch) |

## Arquitectura y entrenamiento

El modelo es una red completamente convolucional derivada del generador de LaMa, sustituyendo las convoluciones habituales por bloques Fast Fourier Convolution (FFC) en una configuración de 9 bloques. Los bloques FFC realizan parte de la convolución en el dominio de la frecuencia mediante la transformada rápida de Fourier, lo que proporciona un campo receptivo de alcance global. En binarización de documentos esto permite usar contexto de página completa para distinguir tinta real de manchas, decoloración o sangrado de tinta del reverso.

El entrenamiento se realizó sobre el conjunto de datos DIBCO y se evaluó con un protocolo leave-one-year-out, manteniendo H-DIBCO 2018 fuera del entrenamiento. Se publican dos checkpoints con distinto tamaño de parche de entrenamiento: 512×512 (recomendado) y 256×256. No se detalla en la información disponible el número de tokens o imágenes de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de aumento de datos o regularización más allá de lo indicado en el repositorio de código.

## Capacidades

- Binarización de documentos históricos degradados: transforma imágenes en color o escala de grises con manchas, ruido y sangrado de tinta en imágenes binarias limpias.
- Segmentación de imagen a nivel de píxel (pipeline `image-segmentation`).
- Manejo de contexto global de página gracias a los bloques FFC, útil para separar tinta de artefactos.
- Procesamiento de imágenes de entrada de tamaño variable (entrenado con parches de 512×512 y 256×256).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Digitalización de archivos históricos: aplicar el modelo a escaneos de documentos de archivos y bibliotecas para obtener imágenes binarias limpias antes de pasarlas por un motor de OCR, mejorando la tasa de reconocimiento en documentos degradados.
- Preprocesado en pipelines de OCR: integrar el modelo como etapa previa a Tesseract, Kraken o similares, reduciendo el ruido de fondo y el sangrado de tinta que degradan el reconocimiento.
- Preservación de patrimonio documental: generar versiones binarizadas de manuscritos y documentos antiguos para su publicación en repositorios digitales con fines de consulta.
- Investigación en visión por computador: usar los checkpoints como línea base en experimentos de binarización de documentos y comparar con métodos clásicos (Sauvola, Niblack, Otsu) o redes U-Net.
- Evaluación en competiciones DIBCO: el modelo está entrenado y evaluado con el protocolo de DIBCO, por lo que es directamente utilizable como referencia en benchmarks de binarización de documentos históricos.
- Extracción de texto en documentos con fondo no uniforme: en escaneos de libros antiguos con páginas amarillentas o manchadas, el modelo produce una imagen binaria que facilita la segmentación de líneas y caracteres.
- Procesado por lotes en servidores: al ser una red convolucional de 0,2 GB, puede ejecutarse en GPU de consumo para digitalizar colecciones completas de forma automatizada.

## Benchmarks y rendimiento

Resultados publicados en la model card para los dos checkpoints (protocolo leave-one-year-out con H-DIBCO 2018 fuera del entrenamiento):

| Checkpoint | Parches de entrenamiento | H-DIBCO 2018 FM ↑ | pseudo-FM ↑ | PSNR (dB) ↑ | DRD ↓ |
|---|---|---|---|---|---|
| `ffc9_hdibco2018_patch512.pth` (recomendado) | 512×512 | 92,13 | 96,34 | 20,38 | 2,51 |
| `ffc9_hdibco2018_patch256.pth` | 256×256 | 91,03 | 97,04 | 19,78 | 3,02 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 0,2 GB, por lo que la inferencia cabe holgadamente en GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo (por ejemplo, RTX 3060 o superiores) dada la naturaleza convolucional y el tamaño reducido de los pesos.
- Opciones de despliegue: ejecución mediante el script `main.py` del repositorio de GitHub (PyTorch); no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un modelo de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de binarización de documentos en la información proporcionada. Como referencia cualitativa, el modelo se sitúa en la categoría de métodos de aprendizaje profundo para binarización de documentos históricos (frente a métodos clásicos como Sauvola u Otsu y a arquitecturas U-Net), pero no hay cifras publicadas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No se han documentado sesgos específicos en la información disponible.
- Riesgo de alucinación no aplica en el sentido habitual, pero el modelo puede producir artefactos de binarización en documentos con degradaciones extremas no representadas en el entrenamiento.
- El modelo está entrenado y evaluado sobre DIBCO/H-DIBCO; su generalización a otros dominios documentales (por ejemplo, documentos modernos o idiomas con alfabetos no latinos) no está verificada.
- La licencia MIT permite uso comercial, pero se recomienda citar el trabajo original y revisar las condiciones de los datasets DIBCO utilizados en el entrenamiento.
- No se especifican requisitos de resolución de entrada ni comportamiento con imágenes de tamaño muy distinto a los parches de entrenamiento (512×512 o 256×256).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/zetahug/document_image_binarization
- Código, entrenamiento y resultados completos: https://github.com/ZippoCode/DocumentImageBinarization
- Tesis: S. Prochilo, *Document Image Binarization with Fast Fourier Convolution*, MSc thesis, University of Modena and Reggio Emilia, 2023.
- LaMa: R. Suvorov et al., *Resolution-robust Large Mask Inpainting with Fourier Convolutions*, WACV 2022.
- Fast Fourier Convolution: L. Chi, B. Jiang, Y. Mu, *Fast Fourier Convolution*, NeurIPS 2020.
