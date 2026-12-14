# sayakpaul/torchtpu-sdxl-lora-sprint

## Resumen

`sayakpaul/torchtpu-sdxl-lora-sprint` es un adaptador LoRA (Low-Rank Adaptation) para Stable Diffusion XL Base 1.0, publicado por Sayak Paul bajo licencia OpenRAIL++. No es un modelo generativo independiente, sino un conjunto de pesos de bajo rango que se cargan sobre el U-Net de SDXL para especializarlo en un concepto visual concreto: un perro concreto, aprendido a partir de cinco fotografías del dataset `diffusers/dog-example`. El resultado es un adaptador de tipo DreamBooth que permite invocar al sujeto mediante el token raro `sks dog` en el prompt.

El interés del repositorio no reside en la calidad artística del adaptador, sino en su función como artefacto de verificación técnica. Documenta dos entrenamientos independientes e idénticos en hiperparámetros (rango 4, 100 pasos de AdamW, learning rate 1e-4, batch size 1, recortes centrales de 512 × 512, semilla 0) ejecutados con Diffusers sobre dos backends de hardware distintos: un slice de TPU v6e en Google Cloud Platform y una TPU v5e1 en Colab. El repositorio incluye los pesos de ambas ejecuciones, hashes SHA-256, y un informe de verificación de inferencia en GPU NVIDIA A10G.

La relevancia actual es doble: por un lado, sirve como referencia reproducible para validar que el entrenamiento en TPU produce pesos numéricamente idénticos a los esperados y que estos se cargan y ejecutan correctamente en CUDA; por otro, demuestra un flujo de trabajo de extremo a extremo (entrenamiento en TPU, verificación en GPU, publicación con hashes) que es poco habitual en adaptadores LoRA de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre U-Net de SDXL (adaptador de bajo rango, rango 4) |
| Parametros totales | No disponible (adaptador LoRA de rango 4; el recuento exacto de parámetros del adaptador no se publica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo text-to-image; resolución de entrenamiento 512 × 512) |
| Tipos de cuantizacion | No se documentan cuantizaciones específicas del adaptador; el ejemplo de inferencia usa `float16` para el pipeline base |
| Idiomas soportados | No disponible (el prompt de entrenamiento está en inglés: `a photo of sks dog`) |
| Licencia | OpenRAIL++ |
| Formato de pesos | `pytorch_lora_weights.safetensors` (safetensors) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de atención del U-Net de `stabilityai/stable-diffusion-xl-base-1.0`. Se trata de un LoRA de rango 4, es decir, matrices de baja dimensionalidad que se suman a las proyecciones de atención existentes sin modificar los pesos originales del modelo base. El entrenamiento sigue el esquema DreamBooth: se asocia un token raro (`sks`) al concepto visual (un perro concreto) y se ajusta el adaptador para que el modelo reproduzca ese sujeto cuando el token aparece en el prompt.

Los hiperparámetros son idénticos en las dos ejecuciones: 100 actualizaciones con AdamW, learning rate 0.0001, batch size 1, recortes centrales de 512 × 512 píxeles, semilla 0 y prompt de entrenamiento `a photo of sks dog`. La única diferencia documentada entre ambas ejecuciones es el uso de gradient checkpointing: desactivado en la ejecución GCP-v6e-1 y activado en la ejecución Colab-v5e1. El dataset de entrenamiento es `diffusers/dog-example`, compuesto por cinco fotografías del mismo perro. No se documenta el número de tokens de entrenamiento (no aplica en este contexto), ni el uso de RLHF/DPO (no aplica a un adaptador de difusión de este tipo).

La innovación técnica del repositorio no está en el método de entrenamiento, sino en el proceso de verificación: se publican los pesos de ambas ejecuciones junto con hashes SHA-256, y se documenta una verificación de inferencia en una GPU NVIDIA A10G (CUDA 12.6) que carga cada adaptador sobre SDXL, ejecuta el prompt `a photo of sks dog wearing a red scarf` con semilla 0, 512 × 512, 25 pasos de denoising y guidance scale 5.0, y comprueba que retirar los adaptadores reproduce la imagen base píxel a píxel.

## Capacidades

- Generación de imágenes texto-a-imagen condicionada al concepto aprendido: el adaptador permite generar el perro concreto del dataset cuando el prompt incluye `sks dog`.
- Personalización de concepto (DreamBooth): especializa SDXL en un sujeto visual concreto a partir de pocas imágenes (cinco en este caso).
- Compatibilidad con el ecosistema Diffusers: se carga mediante `pipe.load_lora_weights(...)` sobre `StableDiffusionXLPipeline`.
- Verificación de integridad de pesos: el repositorio incluye hashes SHA-256 y un informe JSON con revisiones de modelo, versiones de paquetes, hashes de imagen y diferencias de píxeles.
- Reproducibilidad entre backends: los pesos entrenados en TPU se cargan y ejecutan en GPU CUDA sin modificaciones.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un adaptador de difusión, no un modelo de lenguaje.

## Casos de uso

- Verificación de pipelines de entrenamiento en TPU: el repositorio sirve como referencia para comprobar que un entrenamiento LoRA ejecutado en TPU v6e o v5e1 produce pesos con hashes deterministas y que estos se cargan correctamente en CUDA. Se usaría comparando los hashes publicados con los generados en una ejecución propia.
- Prueba de regresión de Diffusers: al fijar semilla, pasos, resolución y guidance scale, el adaptador permite detectar cambios de comportamiento en versiones nuevas de la librería comparando las imágenes generadas con las publicadas en `gpu-verification/`.
- Docencia y demostración de DreamBooth con pocos datos: cinco imágenes y 100 pasos son un coste muy bajo para ilustrar el flujo completo de personalización de SDXL en un taller o tutorial.
- Validación de portabilidad TPU → GPU: útil para equipos que entrenan en TPU y despliegan en GPU, ya que el repositorio documenta explícitamente que los adaptadores TPU funcionan en una A10G con CUDA 12.6.
- Generación de imágenes de un sujeto concreto en prototipos creativos: con el prompt adecuado (`a photo of sks dog ...`), el adaptador permite producir variaciones del perro en distintos contextos (por ejemplo, con una bufanda roja) para maquetas o pruebas de concepto.
- Auditoría de artefactos de modelo: el informe `verification.json` y el fichero `SHA256SUMS` permiten auditar la cadena de custodia de los pesos, algo relevante en entornos donde se exige trazabilidad de artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas cuantitativas como FID, CLIP score o similitud perceptual; únicamente documenta la verificación de inferencia (coincidencia píxel a píxel al retirar los adaptadores) y las diferencias de píxeles registradas en `verification.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra concreta. El pipeline SDXL Base 1.0 en `float16` requiere del orden de 8-12 GB de VRAM en función de la resolución y de si se usan optimizaciones de memoria; el adaptador LoRA de rango 4 añade una sobrecarga mínima.
- GPU recomendadas: el repositorio verifica la inferencia en una NVIDIA A10G (24 GB). Cualquier GPU con VRAM suficiente para SDXL en `float16` debería funcionar.
- ¿Cabe en GPU de consumo? No se documenta explícitamente. SDXL en `float16` es viable en GPUs de consumo con 12 GB o más (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090), aunque el repositorio no lo confirma.
- Opciones de despliegue: Diffusers (`StableDiffusionXLPipeline` + `load_lora_weights`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un adaptador de difusión).
- Latencia y throughput: no disponibles. El ejemplo de inferencia usa 25 pasos de denoising, 512 × 512 y guidance scale 5.0, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Rango / parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `sayakpaul/torchtpu-sdxl-lora-sprint` | LoRA DreamBooth | SDXL Base 1.0 | Rango 4 | 512 × 512 (entrenamiento) | OpenRAIL++ | Hugging Face |
| Adaptadores LoRA DreamBooth para SDXL (genéricos) | LoRA DreamBooth | SDXL Base 1.0 | Variable (típicamente 4-64) | Variable | Según autor | Hugging Face |
| `stabilityai/stable-diffusion-xl-base-1.0` | Modelo base de difusión | — | ~2.600 M (U-Net) | 1024 × 1024 nativo | OpenRAIL++ | Hugging Face |

No se dispone de datos de rendimiento comparativo (FID, CLIP score) entre este adaptador y alternativas, por lo que la comparativa se limita a aspectos estructurales y de licencia. La diferencia principal frente a otros LoRA DreamBooth para SDXL es la documentación de verificación (hashes, informe JSON, comparación TPU vs. GPU) y el reducido número de pasos de entrenamiento (100).

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos. Al estar entrenado con cinco fotografías de un perro concreto, el adaptador reproduce ese sujeto y puede sobrerrepresentarlo en prompts genéricos si el token `sks` aparece por accidente.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero el adaptador puede generar variaciones no fieles al sujeto original cuando el prompt se aleja del dominio de entrenamiento (por ejemplo, escenas muy distintas o estilos artísticos).
- Limitaciones de contexto o idioma: el prompt de entrenamiento está en inglés (`a photo of sks dog`); no se documenta soporte multilingüe. La resolución de entrenamiento es 512 × 512, inferior a la resolución nativa de SDXL (1024 × 1024), lo que puede limitar la calidad a resoluciones altas.
- Restricciones de licencia: OpenRAIL++ incluye cláusulas de uso restringido (no uso para vigilancia masiva, discriminación, etc.). Es responsabilidad del usuario revisar los términos completos antes de un uso comercial.
- Caveats para producción: el adaptador está pensado como artefacto de verificación, no como modelo de producción. El número de pasos de entrenamiento (100) es muy bajo y el dataset (cinco imágenes) es mínimo; la calidad del concepto aprendido puede ser limitada. Además, el repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Dependencia de la versión de Diffusers: la reproducibilidad de las imágenes publicadas depende de la versión de la librería; el informe de verificación registra las versiones usadas, pero cambios futuros en Diffusers podrían alterar los resultados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sayakpaul/torchtpu-sdxl-lora-sprint
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- Dataset de entrenamiento: https://huggingface.co/datasets/diffusers/dog-example
- Dashboard público del sprint: https://huggingface.co/spaces/sayakpaul/torchtpu-sdxl-lora-sprint
- Informe de verificación en GPU: https://huggingface.co/sayakpaul/torchtpu-sdxl-lora-sprint/blob/main/gpu-verification/verification.json
- Hugging Face Job de verificación: https://huggingface.co/jobs/sayakpaul/6b0041d64fdc5ab3c55b63f8
- Pesos GCP v6e-1: https://huggingface.co/sayakpaul/torchtpu-sdxl-lora-sprint/tree/main/gcp-v6e-1
- Pesos Colab v5e1: https://huggingface.co/sayakpaul/torchtpu-sdxl-lora-sprint/tree/main/colab-v5e1
