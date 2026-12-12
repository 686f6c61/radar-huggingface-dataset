# rupeshs/flux3-image-klein-int4-ov

## Resumen

FLUX.3 Image Klein es un modelo de generación y edición de imágenes de Black Forest Labs, distribuido originalmente en formato de pesos completos (20,5 GB) y con una licencia comunitaria propia. Esta ficha describe la conversión no oficial publicada por el usuario rupeshs en Hugging Face: una versión del modelo base con la LoRA de destilación a 4 pasos de Muinez ya fusionada, convertida a OpenVINO IR y comprimida a INT4 mediante NNCF para inferencia rápida en CPU.

El resultado es un paquete de 5,6 GB que reduce el peso del DiT de 5,6B parámetros a 3,37 GB en INT4 simétrico con grupo 64, y el codificador de texto Qwen3-VL-4B (solo capas 1-32) a 2,07 GB en INT4 con grupo 128. Los decodificadores y codificadores VAE se mantienen en FP16. La destilación a 4 pasos permite generar imágenes con 4 pasos Euler, shift 3 y CFG 1, es decir, una sola pasada condicional por paso y sin prompt negativo.

La relevancia de esta conversión es práctica: hace viable ejecutar un modelo de la familia FLUX.3 en hardware sin GPU dedicada, integrándose con FastSDCPU. Es una conversión comunitaria, no validada por Black Forest Labs, y hereda la licencia comunitaria de FLUX, lo que condiciona su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) con codificador de texto Qwen3-VL-4B y VAE; destilación a 4 pasos |
| Parámetros totales | DiT de 5,6B; codificador de texto Qwen3-VL-4B (capas 1-32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT4 simétrico grupo 64 (DiT), INT4 simétrico grupo 128 (text encoder), FP16 (VAE encoder y decoder) |
| Idiomas soportados | no disponible |
| Licencia | flux-kommunity-license (other) |
| Formato de pesos | OpenVINO IR (modelo convertido); pesos originales en formato no especificado en la información disponible |

## Arquitectura y entrenamiento

El modelo original combina un Diffusion Transformer (DiT) de 5,6B parámetros con un codificador de texto basado en Qwen3-VL-4B, del que esta conversión conserva únicamente las capas 1-32, y un VAE para codificar y decodificar imágenes. La variante Klein Base se ha destilado mediante una LoRA de 4 pasos (Muinez/flux3-klein-distil-4step) que se fusiona en los pesos del DiT antes de la conversión.

El proceso de esta publicación no incluye entrenamiento adicional: se parte de los pesos base, se fusiona la LoRA de destilación, se convierte el grafo a OpenVINO IR y se aplica cuantización INT4 con NNCF. La configuración de muestreo por defecto, tomada de la model card de la LoRA, es de 4 pasos Euler con shift 3 y CFG 1, lo que implica una única pasada condicional por paso y elimina la necesidad de prompt negativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en el modelo base.

## Capacidades

- Generación de imágenes a partir de texto (text-to-image).
- Edición de imágenes con hasta 10 imágenes de referencia.
- Inferencia en CPU gracias a la conversión a OpenVINO IR y la cuantización INT4.
- Generación en 4 pasos de muestreo, lo que reduce el coste computacional por imagen.
- Integración con FastSDCPU para su uso en aplicaciones de escritorio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Generación de ilustraciones en estaciones de trabajo sin GPU: el paquete de 5,6 GB en OpenVINO INT4 permite ejecutar el modelo en CPU con 4 pasos de muestreo, adecuado para prototipado y creación de contenido en equipos de oficina.
- Edición de imágenes con referencias múltiples: al admitir hasta 10 imágenes de referencia, se puede usar para mantener la consistencia de personajes o productos en variaciones de una misma escena.
- Automatización de assets para marketing: generación por lotes de banners y variaciones visuales en servidores sin acelerador dedicado, aprovechando el bajo coste por imagen de la destilación a 4 pasos.
- Herramientas de escritorio integradas con FastSDCPU: la conversión está pensada para este frontend, lo que facilita empaquetar un generador de imágenes local en aplicaciones de usuario final.
- Pruebas de concepto de pipelines de difusión en entornos con restricciones de hardware: sirve para validar flujos de text-to-image y edición antes de escalar a GPUs con los pesos completos.
- Educación y experimentación: el tamaño reducido y el formato OpenVINO permiten estudiar el comportamiento de un DiT de la familia FLUX.3 en laboratorios con hardware modesto.
- Generación de imágenes con latencia predecible: los 4 pasos fijos con CFG 1 simplifican la planificación de recursos en servicios por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica de forma directa, ya que la conversión está orientada a CPU; el paquete completo ocupa 5,6 GB en disco (3,37 GB DiT + 2,07 GB text encoder + 0,17 GB VAE).
- GPU recomendadas: no especificadas en la información disponible; al ser OpenVINO IR, puede ejecutarse en CPU Intel y, potencialmente, en iGPU o GPU Intel compatibles con OpenVINO.
- ¿Cabe en GPU consumer? No se documenta; el objetivo declarado es la inferencia en CPU.
- Opciones de despliegue: OpenVINO Runtime y FastSDCPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo de difusión de imagen.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Formato | Cuantización | Licencia | Orientación |
|---|---|---|---|---|---|
| rupeshs/flux3-image-klein-int4-ov | DiT 5,6B + Qwen3-VL-4B | OpenVINO IR | INT4 / FP16 | flux-kommunity-license | CPU |
| black-forest-labs/flux-3-image-klein-base | DiT 5,6B + Qwen3-VL-4B | no disponible | pesos originales (20,5 GB) | flux-kommunity-license | GPU |
| Muinez/flux3-klein-distil-4step | DiT 5,6B + Qwen3-VL-4B | no disponible | LoRA de destilación | no disponible | GPU |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: no está hecha, respaldada ni validada por Black Forest Labs.
- Licencia flux-kommunity-license: impone restricciones específicas al uso comercial; es necesario revisar el archivo LICENSE.md antes de desplegar en producción.
- La cuantización INT4 puede degradar la calidad visual frente a los pesos originales en FP16/BF16; no se han publicado evaluaciones de fidelidad.
- El codificador de texto conserva solo las capas 1-32 de Qwen3-VL-4B, lo que puede limitar la comprensión de prompts complejos.
- No se documentan idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación visual y de artefactos propios de modelos de difusión; no hay métricas publicadas.
- El muestreo fijo de 4 pasos con CFG 1 reduce el control fino sobre el resultado (no hay prompt negativo).
- No hay información sobre latencia real ni sobre el hardware mínimo recomendado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rupeshs/flux3-image-klein-int4-ov
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein-base
- LoRA de destilación a 4 pasos: https://huggingface.co/Muinez/flux3-klein-distil-4step
- FastSDCPU: https://github.com/rupeshs/fastsdcpu
- Licencia: LICENSE.md en el repositorio del modelo
