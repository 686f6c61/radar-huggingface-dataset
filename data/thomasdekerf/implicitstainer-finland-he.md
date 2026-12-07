# thomasdekerf/implicitstainer-finland-he

## Resumen

ImplicitStainer Finland H&E es un modelo convolucional (CNN) de regresión de coordenadas para *virtual staining*: transforma imágenes de tejido sin teñir en campo claro (brightfield) a imágenes equivalentes de tinción hematoxilina-eosina (H&E). Lo publica Thomas De Kerf como adaptación de benchmark del método ImplicitStainer descrito en el paper arXiv:2505.09831, no como checkpoint oficial de los autores del artículo. El modelo trabaja sobre próstata anterior de ratón y está empaquetado con pesos FP32 seleccionados para inferencia.

Se trata de una variante CNN pura, con un codificador de 16 bloques y anchura 64 y dos MLP aprendidas (coordenada y color), y no de la variante Swin/híbrida del paper ni de una reproducción exacta de la receta de entrenamiento original. El tamaño es muy reducido: 1.666.187 parámetros en safetensors, lo que permite ejecución en CPU y en GPUs de consumo. El repositorio ocupa prácticamente 0 GB.

Su relevancia es acotada y de tipo metodológico: sirve como referencia reproducible para comparar variantes de virtual staining dentro de un protocolo de evaluación concreto (split slide-disjoint local, no el de los autores), con métricas publicadas en validación y test. No es un modelo clínico ni un modelo de propósito general: la propia model card advierte que no está validado para diagnóstico ni para condiciones de adquisición no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN con codificador de 16 bloques y anchura 64, más dos MLP aprendidas (coordenada y color); regresión de coordenadas para virtual staining |
| Parametros totales | 1.666.187 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen); crop nativo center256 sin redimensionado |
| Tipos de cuantizacion | no disponible; se distribuyen pesos nativos FP32 sin cuantizar |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause (el código upstream ImplicitStainer/LIIF conserva sus propios términos BSD-3-Clause en CODE_LICENSE.txt) |
| Formato de pesos | safetensors; librería pytorch |
| Pipeline | image-to-image |
| Entrada / salida | entrada brightfield sin teñir (crop center256); salida HWC float32 recortada a [0,1] para visualización, más prediction.raw.npy sin modificar |
| Dataset de entrenamiento | Finland (Etsin, CC BY 4.0); no se incluyen imágenes ni manifiestos de casos/slides |
| Dominio | próstata anterior de ratón, H&E |

## Arquitectura y entrenamiento

La arquitectura es una CNN de regresión de coordenadas con un codificador de 16 bloques y anchura 64, seguida de dos MLP aprendidas que modelan coordenada y color. No requiere un modelo fundacional preentrenado separado para inferencia. El cargador utiliza el crop nativo center256 sin redimensionar, y las imágenes externas deben respetar el dominio y el muestreo de entrenamiento descritos en config.json y en el dataset oficial. El modelo distribuido es la variante CNN, no la Swin/híbrida del paper, y no es una reproducción exacta de la receta de entrenamiento original.

El entrenamiento se realizó sobre el dataset Finland (próstata anterior de ratón, H&E) con un split slide-disjoint local; la independencia animal no está verificada y el split no es el publicado por los autores. La selección del checkpoint se hizo únicamente con LPIPS de validación completo; el conjunto TEST se reporta después de la selección. El checkpoint seleccionado corresponde al paso 155.700, con paso terminal observado de 173.700. No se documentan en la información disponible detalles sobre número de tokens, composición del dataset ni uso de RLHF/DPO (no aplicables a este tipo de modelo). El release pasó comprobaciones de ida y vuelta FP32 sobre 96 tensores exactos y tests de predicción software nativa frente a exportada, que establecen fidelidad de exportación, no validez clínica.

## Capacidades

- Traducción de imagen a imagen: convierte brightfield sin teñir a una predicción de tinción H&E en el dominio de próstata anterior de ratón.
- Regresión de coordenadas y color mediante dos MLP aprendidas sobre características del codificador CNN.
- Inferencia en CPU y en GPUs compatibles con PyTorch.
- Ejecución sin modelo fundacional preentrenado adicional.
- Salida en múltiples formatos: prediction.npy (HWC float32, recortado a [0,1]), prediction.raw.npy sin modificar y un registro JSON de geometría y canales; PNG opcional con rango fijo [0,1].
- Uso por línea de comandos (predict.py) y por API de tensores (load_model, prepare_file, predict_tensor con tensor NCHW float32 ya preparado).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües; no es un modelo de lenguaje.

## Casos de uso

- Benchmark de métodos de virtual staining: sirve como referencia CNN con métricas publicadas (LPIPS, SSIM, PSNR) para comparar frente a variantes como Restormer o Pix2Pix dentro del mismo protocolo de evaluación.
- Investigación en histología computacional: permite estudiar la relación entre tejido sin teñir y tinción H&E en muestras de próstata de ratón sin coste de tinción física.
- Prototipado de pipelines de image-to-image: al ser un modelo de 1,6 M de parámetros, se puede integrar en scripts de preprocesado y evaluación con bajo coste computacional.
- Validación de exportación y reproducibilidad: los tests de ida y vuelta FP32 y de predicción nativa frente a exportada lo hacen útil como caso de control en tooling de empaquetado de modelos.
- Docencia y experimentación con CNNs de regresión: su tamaño reducido y su API de tensores permiten usarlo en entornos de aprendizaje o en pruebas en CPU.
- Comparación de arquitecturas CNN frente a Swin/híbridas: al existir una variante híbrida del mismo método en el paper, este checkpoint permite aislar el efecto de la arquitectura en las métricas.
- Evaluación de perceptual frente a métricas estructurales: la model card indica que es el ganador perceptual del release, mientras que Restormer/Pix2Pix preservan compensaciones complementarias en validación, lo que permite estudiar el trade-off LPIPS/SSIM/PSNR.

## Benchmarks y rendimiento

| Split | Campos | LPIPS ↓ | SSIM ↑ | PSNR dB ↑ |
|---|---:|---:|---:|---:|
| VAL | 5.979 | 0,2001 | 0,6626 | 22,66 |
| TEST | 5.179 | 0,2040 | 0,6680 | 22,12 |

Métricas comparables solo dentro del mismo dataset, marcador y protocolo de evaluación. Las métricas agregadas completas y los recuentos de muestras están en evaluation.json. La evaluación se etiqueta como «Legacy full evaluation»: la adecuación del horizonte nativo no está establecida de forma independiente para esta ejecución antigua. No se han publicado en la información disponible resultados frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,6 M de parámetros en FP32 los pesos ocupan aproximadamente 6,7 MB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo y en CPU.
- GPU recomendadas: cualquier GPU compatible con PyTorch; no se requiere A100 ni H100. Una RTX 4090 o modelos inferiores son más que suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con soporte PyTorch, e incluso en CPU.
- Opciones de despliegue: ejecución local mediante predict.py o la API de inferencia del repositorio (load_model, prepare_file, predict_tensor); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Métricas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ImplicitStainer Finland H&E (este) | CNN, regresión de coordenadas | 1.666.187 | crop center256 | VAL LPIPS 0,2001 / SSIM 0,6626 / PSNR 22,66; TEST LPIPS 0,2040 / SSIM 0,6680 / PSNR 22,12 | BSD-3-Clause | Hugging Face (thomasdekerf) |
| Restormer (mencionado en la model card) | no disponible | no disponible | no disponible | preserva compensaciones complementarias en validación (sin cifras en la información) | no disponible | no disponible |
| Pix2Pix (mencionado en la model card) | no disponible | no disponible | no disponible | preserva compensaciones complementarias en validación (sin cifras en la información) | no disponible | no disponible |
| Variante Swin/híbrida de ImplicitStainer (paper) | híbrida | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo se dispone de los nombres de Restormer, Pix2Pix y la variante Swin/híbrida como referencias del release; no se han proporcionado sus parámetros, contexto ni cifras de rendimiento en la información disponible.

## Limitaciones y advertencias

- No validado para diagnóstico, decisiones clínicas ni condiciones de adquisición no vistas; es un modelo de investigación.
- Dominio restringido a próstata anterior de ratón y tinción H&E; las imágenes externas deben seguir el dominio y el muestreo de entrenamiento descritos en config.json y en el dataset oficial.
- Split slide-disjoint local, no el de los autores; independencia animal no verificada, lo que limita la comparabilidad con resultados publicados.
- No es una reproducción exacta de la receta de entrenamiento del paper ni la variante Swin/híbrida; es la variante CNN.
- Evaluación etiquetada como «Legacy full evaluation»: la adecuación del horizonte nativo no está establecida de forma independiente para esa ejecución.
- El checkpoint seleccionado (paso 155.700) precede al paso terminal observado (173.700), por lo que no representa el final del entrenamiento.
- Un especialista perceptual puede puntuar de forma distinta en métricas estructurales y de píxel; conviene inspeccionar predicciones representativas para la aplicación prevista.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; al ser un modelo de imagen, el riesgo relevante es generar estructuras histológicas no reales, que debe evaluarse empíricamente.
- Licencia BSD-3-Clause para el modelo, con términos separados para el código upstream ImplicitStainer/LIIF en CODE_LICENSE.txt; el dataset Finland se registra como CC BY 4.0 y no se incluyen imágenes ni manifiestos de casos o slides.
- La descarga pública no proporciona inferencia alojada gratuita.
- El repositorio no incluye imágenes del dataset ni manifiestos, por lo que la reproducibilidad completa depende de obtener el dataset por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/implicitstainer-finland-he
- Paper del método ImplicitStainer: https://arxiv.org/abs/2505.09831
- Código fuente de los autores: https://github.com/tushaarkataria/ImplicitStainer
- Dataset Finland (Etsin): https://etsin.fairdata.fi/dataset/4be10dd9-b0f8-401a-a74b-7dfe154d0b38
