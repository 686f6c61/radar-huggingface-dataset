# rj-01/real-esrgan-onnx

## Resumen
Real-ESRGAN ONNX es una conversión a formato ONNX de dos modelos de superresolución de imagen de la familia Real-ESRGAN publicada por el usuario rj-01. Se trata de un modelo de image-to-image que escala una imagen de entrada a cuatro veces su ancho y alto (factor x4), pensado para ejecutarse con ONNX Runtime sin depender de PyTorch. El trabajo original de Real-ESRGAN es de Xintao Wang y colaboradores (2021), y esta versión concreta preserva los pesos originales sin reentrenarlos.

El repositorio incluye dos variantes: `real_esrgan_x4plus.onnx`, orientada a fotografías, y `real_esrgan_x4plus_anime_6b.onnx`, orientada a dibujos y anime. La conversión fija un tamaño de entrada de 148x148 píxeles (un tile), y los pesos internos usan precisión reducida (half precision), mientras que la entrada y la salida permanecen en float32. Es relevante para desarrolladores que necesitan integrar superresolución en pipelines ligeros (aplicaciones móviles, servicios sin GPU, entornos con ONNX Runtime) sin arrastrar el stack de PyTorch. La licencia es BSD-3-Clause, igual que la del proyecto original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional de superresolucion (Real-ESRGAN; RRDBNet en x4plus y variante anime de 6 bloques) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 1x3x148x148) |
| Tipo de cuantizacion | pesos en half precision (FP16) en ONNX (opset 17); entrada y salida FP32 |
| Idiomas soportados | no aplica (modelo de imagen) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (opset 17), un archivo por variante |

## Arquitectura y entrenamiento
Se trata de modelos de superresolución de imagen basados en la arquitectura Real-ESRGAN publicada por Wang et al. en ICCVW 2021. Real-ESRGAN amplía las técnicas de ESRGAN empleando datos sintéticos puros para entrenar superresolución ciega en escenarios reales (degradaciones complejas como ruido, desenfoque o artefactos de compresión). Esta versión ONNX no ha sido reentrenada ni modificada en sus pesos: únicamente se ha convertido el grafo de PyTorch a ONNX para una entrada fija de 148x148 píxeles, manteniendo las operaciones internas en half precision y preservando FP32 en entrada y salida.

El autor indica que en sus pruebas la salida obtenida coincide con la del programa original en torno a 45 dB (PSNR), lo cual sugiere una conversión fiel sin degradación perceptible. Para procesar imágenes completas, la model card describe un esquema de teselado: cada tile de 128x128 píxeles del centro se acompaña de un borde de 10 píxeles (formando la entrada de 148x148), se rellenan los límites de la imagen original replicando píxeles en espejo, se amplía cada tile y se conserva el centro de 512x512 de cada salida, que se une con los demás para componer la imagen final.

## Capacidades
- Superresolución de imagen x4 (ancho y alto multiplicados por 4) sobre entradas RGB en rango [0, 1].
- Dos variantes especializadas: `x4plus` para fotografía real y `x4plus_anime_6b` para ilustración y anime.
- Ejecución sobre ONNX Runtime sin dependencia de PyTorch.
- Uso de cuantización interna FP16 con entradas y salidas FP32, lo que reduce el tamaño del modelo y acelera la inferencia en hardware con soporte de half precision.
- Diseño apto para integración en pipelines de procesamiento de imagen por teselado.
- No soporta generacion de texto, vision multimodal, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso
- Escalado de fotografías de baja resolución en servicios web: se aplica la variante `x4plus` por teselado con ONNX Runtime para ampliar imágenes subidas por usuarios sin requerir PyTorch ni GPU dedicada.
- Restauración de material de archivo o escaneos con degradaciones reales: Real-ESRGAN está entrenado específicamente para condiciones reales (ruido, compresión, desenfoque), lo que lo hace adecuado para recuperar fotos antiguas o documentos escaneados.
- Mejora de miniaturas y artículos de e-commerce: ampliación a 4x de imágenes de producto pequeñas para catálogos y fichas, manteniendo una inferencia ligera sobre ONNX Runtime.
- Upscaling de ilustraciones y material de anime: con `real_esrgan_x4plus_anime_6b.onnx` se obtienen ampliaciones más nítidas para fondos de pantalla, portadas o material gráfico de videojuegos.
- Preprocesamiento en pipelines de visión por computador: aumentar la resolución efectiva de imágenes antes de tareas posteriores (detección, OCR, segmentación) cuando el modelo aguas abajo se beneficia de mayor detalle.
- Procesado en dispositivos o entornos con recursos limitados: al poder ejecutarse con ONNX Runtime (CPU o GPU ligera) y usar FP16 internamente, es viable en aplicaciones de escritorio, entornos sin Python o contenedores mínimos.
- Integración en herramientas de escritorio o plugins (editores de imagen) que necesitan superresolución embebida sin añadir PyTorch como dependencia.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks detallados en la informacion disponible. El autor solo reporta que, en sus imágenes de prueba, la salida coincide con la del programa original alrededor de 45 dB (PSNR), lo cual indica fidelidad de la conversión más que rendimiento comparado frente a otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible explícitamente, pero al procesar tiles de solo 148x148 píxeles con pesos en FP16 el pico de memoria es bajo; lo determina sobre todo el tamaño del grafo (no reportado) y los buffers de entrada/salida (1x3x148x148 FP32 y 1x3x592x592 FP32).
- GPU recomendadas: no disponibles específicamente; cualquier GPU con soporte ONNX Runtime y half precision (por ejemplo, tarjetas NVIDIA Ampere o posteriores en proveedor CUDA) funcionaría.
- Cabida en GPU de consumo: por el tamaño reducido del tile y las operaciones FP16, es previsible que quepa en GPUs de consumo modestas; no obstante, el tamaño del modelo y la VRAM exacta no se reportan, por lo que ese dato queda como no disponible.
- Opciones de despliegue: ONNX Runtime (CPU o GPU). No se describe soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Factor de escala | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Real-ESRGAN ONNX (rj-01) | CNN superresolucion | x4 | ONNX (opset 17) | BSD-3-Clause | Hugging Face (repo rj-01/real-esrgan-onnx) |
| Real-ESRGAN original (xinntao) | CNN superresolucion | x4 | PyTorch (pth) | BSD-3-Clause | GitHub xinntao/Real-ESRGAN |
| ESRGAN | CNN superresolucion | x4 | PyTorch | BSD-3-Clause (aprox.; consultar repo) | GitHub xinntao/ESRGAN |

Las diferencias principales entre el ONNX de rj-01 y el original de xinntao están en el formato de ejecución (ONNX Runtime frente a PyTorch), la precisión interna (half precision frente a full en el original) y la fijación de tamaño de entrada por tile (148x148). No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias
- La entrada está fijada a tiles de 148x148 píxeles, lo que obliga a implementar teselado, relleno por espejo y composición por recorte central de 512x512 para procesar imágenes completas.
- Los pesos internos están en half precision; aunque el autor indica una coincidencia de ~45 dB con el original, cabe la posibilidad de ligeras diferencias numéricas según el hardware.
- Riesgo de alucinación visual: como cualquier modelo de superresolución generativa, puede inventar detalles plausibles en zonas con textura o información muy degradada.
- No incluye detección de texto ni restauración facial (no se describen esos módulos en este repositorio).
- No es un modelo multilingüe ni de texto: no aplica para tareas de NLP.
- El repositorio figura con tamaño 0.0 GB y 0 descargas/likes; conviene verificar la integridad de los archivos antes de usarlo en producción.
- La licencia BSD-3-Clause permite uso comercial con atribución; revisar el archivo LICENSE del repositorio y el del proyecto original para cumplir los términos.
- No se proporcionan benchmarks de calidad perceptual ni comparativas públicas en esta versión.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rj-01/real-esrgan-onnx
- Modelo base: https://huggingface.co/xinntao/Real-ESRGAN
- Proyecto original Real-ESRGAN en GitHub: https://github.com/xinntao/Real-ESRGAN
- Releases con los pesos originales: https://github.com/xinntao/Real-ESRGAN/releases
- Paper (ICCVW 2021): https://openaccess.thecvf.com/content/ICCV2021W/AIM/html/Wang_Real-ESRGAN_Training_Real-World_Blind_Super-Resolution_with_Pure_Synthetic_Data_ICCVW_2021_paper.html
- Cita BibTeX (incluida en la model card): Wang, X.; Xie, L.; Dong, C.; Shan, Y. 2021. Real-ESRGAN: Training Real-World Blind Super-Resolution with Pure Synthetic Data. ICCVW.
