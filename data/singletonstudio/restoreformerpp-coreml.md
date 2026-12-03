# singletonstudio/RestoreFormerPP-CoreML

## Resumen

RestoreFormerPP-CoreML es la conversión a Core ML del modelo RestoreFormer++, una red de restauración ciega de rostros en imágenes reales desarrollada originalmente por Zhouxia Wang y colaboradores. El modelo resuelve el problema de recuperar caras degradadas (baja resolución, desenfoque, ruido, compresión JPEG) a partir de un recorte cuadrado y alineado del rostro, produciendo una imagen restaurada de 512 × 512 píxeles. Esta versión concreta la publica el usuario singletonstudio y está pensada para ejecutarse en dispositivo dentro de la aplicación Halo para iPhone, donde el framework Vision detecta las caras y cada una se recorta, se restaura y se vuelve a componer en la imagen original.

La relevancia de esta ficha radica en que empaqueta un modelo de investigación de restauración facial en formato `mlpackage` ejecutable en iOS 18 o superior, con precisión mixta (float16 en convoluciones, float32 en atención, GroupNorm y distancias del codebook) que mantiene 42,3 dB de PSNR medio frente a la referencia en PyTorch. El repositorio ocupa unos 0,1 GB y se distribuye bajo licencia Apache-2.0, aunque el dataset de entrenamiento original (FFHQ) tiene licencia CC BY-NC-SA 4.0, lo que conviene revisar antes de un uso comercial.

No se dispone de información sobre arquitectura detallada en la model card más allá de la referencia al paper original, ni de número de parámetros, contexto o idiomas, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RestoreFormer++ (red de restauración facial ciega basada en transformer con pares clave-valor; detalles exactos no disponibles en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada fija 512 × 512) |
| Tipos de cuantizacion | Precisión mixta: float16 en convoluciones, float32 en atención (matmul, softmax), GroupNorm y distancia del codebook. Cuantización de pesos a 8 bits descartada por romper la salida |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | Apache-2.0 (código y pesos); dataset de entrenamiento FFHQ bajo CC BY-NC-SA 4.0 |
| Formato de pesos | Core ML `mlpackage` (`mlprogram`), despliegue mínimo iOS 18 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de identificar el modelo como RestoreFormer++ y remitir al repositorio oficial de GitHub y al paper de Wang et al. Por el nombre y la descripción ("blind face restoration from undegraded key-value pairs"), se trata de una red de restauración facial que emplea representaciones clave-valor para reconstruir rostros degradados. La conversión a Core ML sustituye la operación original de `scatter_` one-hot por una búsqueda `argmin` + `embedding` para el codebook, con resultado equivalente.

El entrenamiento original se realizó sobre el dataset FFHQ de NVIDIA, cuya licencia es CC BY-NC-SA 4.0. La conversión usa el checkpoint v1.0.0 `RestoreFormer++.ckpt`. La precisión mixta se validó sobre 6 recortes de caras frente a PyTorch: 42,3 dB de PSNR medio (40,7 dB mínimo), frente a 40,2 dB (37,9 dB mínimo) con float16 puro. La cuantización de pesos a 8 bits se descartó porque rompía la salida. El script de conversión está en el repositorio de la app Halo, en `Tools/ModelConversion/convert_restoreformerpp.py`.

## Capacidades

- Restauración ciega de rostros en imágenes reales a partir de un recorte cuadrado y alineado.
- Entrada RGB de 512 × 512 con normalización aplicada por Core ML (escala 1/127.5, bias −1).
- Salida RGB de 512 × 512 con el rostro restaurado.
- Ejecución en dispositivo en iOS 18 o superior mediante Core ML.
- Integración con el framework Vision para detección, recorte, restauración y composición de caras.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la restauración facial.

## Casos de uso

- Restauración de fotos antiguas o de baja calidad en apps móviles: el modelo recibe un recorte de 512 × 512 y devuelve una versión restaurada que se puede recomponer en la imagen original, todo en dispositivo y sin subir datos a un servidor.
- Mejora de retratos en aplicaciones de edición fotográfica para iOS: integrado con Vision para detectar caras y aplicar restauración selectiva por rostro.
- Preprocesado en pipelines de reconocimiento facial: restaurar caras degradadas antes de pasarlas a un modelo de identificación o verificación.
- Recuperación de imágenes de videollamadas o cámaras de baja resolución: aplicar restauración por fotograma o por recorte de cara en tiempo casi real en dispositivo.
- Herramientas de accesibilidad o documentación personal: mejorar retratos en documentos de identidad o archivos familiares escaneados.
- Prototipado de investigación en restauración facial: usar la conversión Core ML como referencia para comparar latencia y calidad en hardware Apple frente a la implementación PyTorch.
- Aplicaciones de creación de contenido: restaurar caras en miniaturas, avatares o material gráfico generado con degradación controlada.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| PSNR medio (6 recortes, vs. PyTorch) | 42,3 dB |
| PSNR mínimo (6 recortes, vs. PyTorch) | 40,7 dB |
| PSNR medio con float16 puro | 40,2 dB |
| PSNR mínimo con float16 puro | 37,9 dB |

No se han publicado resultados de benchmarks estándar (FFHQ, CelebA, LFW, etc.) en la información disponible. Los únicos datos numéricos son los de fidelidad de la conversión frente a PyTorch.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en dispositivo Apple (iPhone/iPad) mediante Core ML, no en GPU de escritorio.
- GPU recomendadas: hardware Apple con Neural Engine o GPU integrada compatible con Core ML en iOS 18.
- Cabe en consumer GPU: no aplica en el sentido habitual; está diseñado para hardware móvil Apple.
- Opciones de despliegue: Core ML (`mlpackage`), integración con Vision en apps iOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| RestoreFormerPP-CoreML | Restauración facial | 512 × 512 | Apache-2.0 (pesos); FFHQ CC BY-NC-SA 4.0 | Core ML `mlpackage` | Hugging Face |
| RestoreFormer++ (original) | Restauración facial | 512 × 512 | Apache-2.0 (según repo) | PyTorch checkpoint | GitHub |
| CodeFormer | Restauración facial | 512 × 512 | S-Lab License 1.0 (no comercial en algunos casos) | PyTorch | GitHub |
| GFPGAN | Restauración facial | 512 × 512 | Apache-2.0 (verificar) | PyTorch | GitHub |

No se dispone de datos de parámetros ni de benchmarks comparativos en la información proporcionada para esta ficha; la comparativa se limita a la categoría y al formato de distribución.

## Limitaciones y advertencias

- Solo restaura rostros en recortes cuadrados y alineados; no procesa imágenes completas sin un paso previo de detección y alineación.
- Requiere iOS 18 o superior; no es portable a otros sistemas sin reconversión.
- La licencia del dataset de entrenamiento (FFHQ, CC BY-NC-SA 4.0) puede imponer restricciones al uso comercial de los pesos, aunque el autor los publique como Apache-2.0; conviene revisarlo con asesoría legal.
- La cuantización a 8 bits rompe la salida, por lo que no se puede reducir el tamaño del modelo por esa vía.
- Riesgo de alucinación visual: como todo modelo generativo de restauración, puede inventar detalles faciales no presentes en la imagen original.
- Sesgos potenciales derivados del dataset FFHQ (mayoritariamente retratos de alta calidad y demografía concreta), no documentados en la model card.
- Solo 12 descargas y 1 like en el momento de la ficha; validación comunitaria muy limitada.
- No hay información sobre latencia real en dispositivos concretos ni sobre consumo energético.

## Enlaces

- Hugging Face: https://huggingface.co/singletonstudio/RestoreFormerPP-CoreML
- Repositorio oficial de RestoreFormer++: https://github.com/wzhouxiff/RestoreFormerPlusPlus
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia FFHQ (CC BY-NC-SA 4.0): https://creativecommons.org/licenses/by-nc-sa/4.0/
