# sSANCHESs/WanTransformer3DModel-sm120-cu130-raa

## Resumen

Este repositorio no contiene un modelo de lenguaje, sino un artefacto de compilación anticipada (ahead-of-time, AoT) del transformador 3D del modelo de generación de vídeo Wan2.2-I2V-A14B, desarrollado originalmente por Alibaba Wan-AI y empaquetado aquí por el usuario sSANCHESs (a partir de un job reproducible de cbensimon). El artefacto contiene binarios precompilados de PyTorch del `WanTransformer3DModel` orientados a las arquitecturas SM120 (Blackwell) y CUDA 13.0, con el objetivo de eliminar la necesidad de `torch.compile` en tiempo de ejecución.

El problema que resuelve es de infraestructura: la compilación JIT de modelos de difusión de vídeo es lenta y costosa, y este tipo de repositorios AoT permiten arranques rápidos, compatibilidad con ZeroGPU de Hugging Face Spaces y una aceleración medida de 1,53x en el job de referencia. No es un modelo entrenado ni ajustado, sino un artefacto de despliegue derivado de Wan2.2-I2V-A14B (un modelo de image-to-video de 14B parámetros basado en transformer de difusión).

Es relevante para desarrolladores que despliegan pipelines de generación de vídeo en hardware Blackwell y quieren reducir la latencia de arranque y el tiempo de inferencia sin recompilar. El repositorio está vacío en cuanto a pesos (0,0 GB), por lo que solo contiene metadatos y la configuración del job.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión 3D (WanTransformer3DModel) del pipeline Wan2.2-I2V-A14B |
| Parametros totales | no disponible (el modelo base Wan2.2-I2V-A14B se denomina A14B; el artefacto no declara recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión vídeo, no aplica contexto de texto) |
| Tipos de cuantizacion | El job usa bf16 para el transformer y cuantización float8 (Float8DynamicActivationFloat8WeightConfig de torchao) para los bloques; text encoder en int8 vía bitsandbytes |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Binarios precompilados AoT de PyTorch (no safetensors ni GGUF); el repo no contiene pesos (0,0 GB) |

## Arquitectura y entrenamiento

El artefacto corresponde al transformer 3D del pipeline `WanImageToVideoPipeline` de Wan2.2-I2V-A14B, un modelo de difusión para generación de vídeo a partir de imagen. El pipeline utiliza dos instancias del transformer (`transformer` y `transformer_2`), un text encoder cuantizado en int8 y el scheduler `FlowMatchEulerDiscreteScheduler` con `shift=8.0`. La compilación AoT se aplica sobre los bloques de ambos transformers tras cuantizarlos a float8 dinámico con torchao.

No se proporciona información sobre datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación (RLHF/DPO). El repositorio es un artefacto de compilación reproducible generado por un HF Job con PyTorch 2.12.0+cu130, CUDA 13.0, sobre una NVIDIA RTX PRO 6000 Blackwell Server Edition. La innovación técnica destacable es la compilación ahead-of-time con `spaces.aoti_load`, que evita `torch.compile` en tiempo de ejecución y habilita ZeroGPU.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) mediante el pipeline Wan2.2-I2V-A14B.
- Inferencia acelerada por binarios AoT precompilados para SM120 y CUDA 13.0.
- Compatibilidad con ZeroGPU de Hugging Face Spaces.
- Cuantización float8 dinámica de activaciones y pesos en los bloques del transformer.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingües: no disponible; el modelo base es de difusión vídeo y no se documentan idiomas.

## Casos de uso

- Despliegue de generación de vídeo image-to-video en Spaces con ZeroGPU: el artefacto AoT permite cargar el transformer sin compilación JIT, reduciendo el arranque en entornos efímeros.
- Producción de vídeo en hardware Blackwell (SM120): al estar compilado para esta arquitectura y CUDA 13.0, se aprovecha la aceleración específica sin recompilar.
- Prototipado rápido de pipelines de vídeo: el job reproducible permite regenerar el artefacto con otro flavor o imagen si cambia el hardware.
- Reducción de latencia en serving: la aceleración medida de 1,53x (193,05 s a 125,85 s en el job) justifica su uso en pipelines con requisitos de tiempo ajustados.
- Integración en flujos de cuantización float8: sirve como referencia para combinar torchao float8 con compilación AoT en modelos de difusión.
- Reproducibilidad de entornos: el job.py y las variables de entorno documentadas permiten recrear el artefacto en CI o en local con Docker.

## Benchmarks y rendimiento

| Metrica | Antes de compilacion | Despues de compilacion |
|---|---|---|
| Tiempo de generacion (job de referencia) | 193,05 s | 125,85 s |
| Speedup | 1,00x | 1,53x |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no aplican a un artefacto de compilación de un modelo de difusión vídeo. El autor advierte que el speedup puede no reflejar siempre la ganancia real de rendimiento.

## Requisitos de hardware

- GPU de compilación de referencia: NVIDIA RTX PRO 6000 Blackwell Server Edition (SM120).
- VRAM estimada para inferencia: no disponible; el modelo base Wan2.2-I2V-A14B con dos transformers en bf16 y cuantización float8 requiere hardware de gama alta, pero no se documenta la cifra exacta.
- GPU recomendadas: arquitecturas SM120 (Blackwell) y CUDA 13.0; el artefacto está compilado específicamente para esa combinación.
- Compatibilidad con consumer GPU: no disponible; la compilación está orientada a SM120 y CUDA 13.0, por lo que no se garantiza en GPUs anteriores.
- Opciones de despliegue: `spaces.aoti_load` con diffusers, `WanImageToVideoPipeline`, torchao para cuantización float8, bitsandbytes para el text encoder; también ejecutable vía `hf jobs uv run` o Docker.
- Latencia y throughput: 125,85 s por generación en el job de referencia (frente a 193,05 s sin compilar).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WanTransformer3DModel-sm120-cu130-raa (este artefacto) | no disponible | no aplica | 1,53x speedup en job de referencia | no disponible | Hugging Face, 0 descargas |
| Wan2.2-I2V-A14B (modelo base) | A14B (denominación) | no aplica | no disponible | no disponible en esta ficha | Hugging Face (Wan-AI) |
| WanTransformer3DModel-sm120-cu130-raa de cbensimon (origen) | no disponible | no aplica | mismo job de referencia | no disponible | Hugging Face (cbensimon) |

No se dispone de datos de benchmarks comparativos con otras alternativas de generación de vídeo en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está vacío (0,0 GB): no contiene pesos ni binarios descargables, solo metadatos y configuración del job.
- Es un artefacto de compilación, no un modelo entrenado; no debe evaluarse como modelo de lenguaje ni de razonamiento.
- La compilación está ligada a SM120 y CUDA 13.0; en otras arquitecturas o versiones de CUDA puede no funcionar o no aportar aceleración.
- El speedup de 1,53x es una medida puntual del job de referencia y el propio autor advierte que puede no reflejar el rendimiento real.
- Licencia no disponible: no se puede confirmar el uso comercial del artefacto ni del modelo base.
- Riesgo de sesgos y alucinación: no aplica en el sentido de LLM, pero el modelo base de difusión vídeo puede generar contenido no fiel a la imagen de entrada.
- Sin soporte documentado de idiomas ni de contexto de texto; no apto para tareas de NLP.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sSANCHESs/WanTransformer3DModel-sm120-cu130-raa
- Repositorio de origen (cbensimon): https://huggingface.co/cbensimon/WanTransformer3DModel-sm120-cu130-raa
- Modelo base Wan2.2-I2V-A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Transformer bf16 de referencia: https://huggingface.co/cbensimon/Wan2.2-I2V-A14B-bf16-Diffusers
- Documentación de HF Jobs (variables de entorno): https://hf.co/docs/hub/en/jobs-configuration
- Instalador de hf CLI: https://hf.co/cli/install.sh
- Muestras before/after: https://huggingface.co/cbensimon/WanTransformer3DModel-sm120-cu130-raa/resolve/main/samples/before/video.mp4 y https://huggingface.co/cbensimon/WanTransformer3DModel-sm120-cu130-raa/resolve/main/samples/after/video.mp4
