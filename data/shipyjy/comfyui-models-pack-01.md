# shipyjy/comfyui-models-pack-01

## Resumen

`shipyjy/comfyui-models-pack-01` no es un modelo entrenado, sino un repositorio de respaldo (mirror) que agrupa en un solo lugar los 11 ficheros de pesos necesarios para ejecutar el flujo completo de generación y edición de imágenes de Qwen-Image-2.1 en ComfyUI, junto con los pesos de segmentación BiRefNet. Lo publica el usuario `shipyjy` como puente entre la salida de un Kaggle Notebook y Hugging Face, para sortear el límite de 20 GB por output de Kaggle. El repositorio ocupa 71,4 GB y se creó y actualizó el 22 de diciembre de 2026.

El paquete cubre toda la cadena de inferencia: codificador de texto Qwen3-VL de 8B (en BF16 e INT8 ConvRot), un codificador alternativo de 9B para mejora de prompts orientado a imagen-a-imagen, el backbone DiT de Qwen-Image-2.1 (BF16 e INT8), dos variantes de ControlNet union (BF16 e INT8), el VAE con decodificación de canal alfa RGBA, dos LoRA de aceleración (6 y 8 pasos) y el modelo de matting BiRefNet. Su relevancia es práctica: permite reproducir el pipeline completo sin depender de descargas fragmentadas, y documenta con detalle qué combinación de precisión cabe en cada GPU.

No hay información sobre arquitectura interna, número de parámetros del DiT ni longitud de contexto del codificador más allá de lo que indican los nombres de fichero y los tamaños en disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pack de pesos para pipeline de difusion: DiT + codificador de texto Qwen3-VL + VAE + ControlNet + LoRA) |
| Parametros totales | No disponible (el codificador de texto se identifica como Qwen3-VL 8B y la mejora de prompts como Qwen3.5 9B; el DiT no declara parametros) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 y INT8 ConvRot (ademas, FP32 en el modelo BiRefNet) |
| Idiomas soportados | No disponible (el codificador Qwen3-VL es multilingue, pero el repo no lo declara) |
| Licencia | other (remite a la licencia de Comfy-Org/Qwen-Image-2.1; BiRefNet es MIT) |
| Formato de pesos | safetensors (Qwen-Image-2.1 y componentes), .pth (BiRefNet) |

## Arquitectura y entrenamiento

El repositorio no entrena nada: redistribuye artefactos. El componente principal es el backbone DiT de Qwen-Image-2.1, un modelo de difusión basado en Diffusion Transformer que se acompaña de un codificador de texto Qwen3-VL de 8B y de un VAE con decodificación explícita del canal alfa para salidas RGBA. Se incluye además un codificador de 9B etiquetado como "PE" (prompt enhancement) especializado en imagen-a-imagen, que en la práctica reescribe o enriquece la instrucción antes de la generación.

Sobre el DiT se aplican dos tipos de complementos: ControlNet union (en variantes BF16 e INT8) para condicionamiento estructural, y dos LoRA de destilación de pasos que reducen el muestreo de 40 pasos a 6 u 8 pasos con CFG 1. El paquete se completa con BiRefNet-general-epoch_244, un modelo de segmentación de primer plano usado para matting. No se documentan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, porque el autor del repositorio no es el entrenador.

## Capacidades

- Generación de imágenes a partir de texto mediante el DiT de Qwen-Image-2.1 y el codificador Qwen3-VL.
- Edición de imágenes (imagen-a-imagen) con el codificador de mejora de prompts de 9B.
- Condicionamiento estructural mediante ControlNet union (bordes, profundidad, pose y otras modalidades combinadas).
- Salida con canal alfa RGBA gracias al VAE específico en BF16.
- Aceleración de muestreo con LoRA de 6 y 8 pasos a CFG 1, frente a los 40 pasos del modelo base.
- Recorte y segmentación de primer plano con BiRefNet-general-epoch_244.
- Dos niveles de precisión (BF16 e INT8 ConvRot) para adaptarse a GPU de 24 GB o a T4 de 16 GB.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso o capacidades de audio; el repositorio es un pack de pesos de difusión, no un modelo conversacional.

## Casos de uso

- Reproducción de un flujo ComfyUI completo en una máquina nueva: el pack concentra los 11 ficheros con la estructura de subdirectorios de ComfyUI (`text_encoders`, `diffusion_models`, `model_patches`, `loras`, `vae`), de modo que basta reorganizar las rutas para tener el pipeline operativo sin descargas parciales.
- Generación de imágenes en GPU de 16 GB: la combinación DiT INT8 (7,26 GB) más codificador INT8 (9,35 GB) es la que el autor reporta como ejecutable en Kaggle T4, lo que permite prototipar en hardware de gama baja.
- Generación de alta fidelidad en GPU de 24 GB o superior: la ruta BF16 (DiT 14,23 GB + codificador 17,53 GB) está pensada para 3090, 4090 o A10, donde el espacio de VRAM permite la precisión completa.
- Edición de imagen con instrucciones en lenguaje natural: el codificador PE de 9B en INT8 permite reescribir la instrucción del usuario antes de la difusión, útil en flujos de retoque y variación de producto.
- Condicionamiento estructural para diseño y arquitectura: ControlNet union en INT8 (3,78 GB) aporta control de composición sin disparar el consumo de VRAM.
- Recorte automático de sujetos para catálogos y fondos transparentes: BiRefNet (0,89 GB) genera máscaras de primer plano que se combinan con la salida RGBA del VAE.
- Aceleración de inferencia en producción: los LoRA de 6 y 8 pasos reducen el coste de muestreo de 40 pasos a 6-8 con CFG 1, lo que baja la latencia por imagen de forma sustancial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para la ruta INT8: DiT 7,26 GB + codificador 9,35 GB + VAE 0,68 GB, más ControlNet opcional de 3,78 GB. El autor indica que es la configuración máxima verificada en Kaggle 2×T4.
- VRAM estimada para la ruta BF16: DiT 14,23 GB + codificador 17,53 GB, con ficheros individuales por encima de los 14,9 GiB de una T4; requiere GPU de 24 GB o más.
- GPU recomendadas: T4 (solo INT8, con tensor cores INT8 nativos), 3090, 4090 y A10 para BF16.
- Cabe en GPU de consumo: sí, en 3090 y 4090 con la ruta BF16; en tarjetas de 16 GB solo con INT8.
- Requisito de software para INT8 real: torch ≥ 2.10 y CUDA 13.0 (cu130) para invocar los kernels INT8; sin ellos la cuantización se ejecuta de forma degradada.
- Opciones de despliegue: ComfyUI (destino declarado del pack), con soporte de carga de safetensors y ControlNet union; el repositorio está etiquetado como `diffusers`, pero no se documenta un pipeline de Diffusers listo para usar.
- Latencia y throughput: no disponibles. El único dato indirecto es la reducción de pasos de 40 a 6 u 8 con los LoRA incluidos.

## Comparativa con modelos similares

| Aspecto | comfyui-models-pack-01 | Comfy-Org/Qwen-Image-2.1 | BiRefNet (ZhengPeng7) |
|---|---|---|---|
| Tipo | Pack de respaldo (11 ficheros) | Repositorio upstream del pipeline | Modelo de segmentación |
| Tamano del repo | 71,4 GB | No disponible | 0,84 GB (fichero único) |
| Precisión | BF16 e INT8 ConvRot | No disponible | FP32 |
| Licencia | other (remite al upstream) | No disponible | MIT |
| Mantenimiento | Backup personal, 0 descargas y 0 likes | Fuente oficial | Release v1, 2024-07-28 |

No se dispone de datos de modelos comparables de la misma categoría (packs de pesos para ComfyUI) en la información proporcionada.

## Limitaciones y advertencias

- El repositorio es un respaldo personal, no un artefacto oficial: el autor declara explícitamente que la propiedad intelectual corresponde a los autores originales y que las licencias se listan al final de la model card.
- La licencia es `other` y remite a la de Comfy-Org/Qwen-Image-2.1; antes de uso comercial hay que verificar los términos de esa licencia, que no se detallan en la información disponible.
- El VAE no debe sustituirse por uno genérico: la decodificación precisa del canal alfa RGBA depende de la versión BF16 incluida.
- La ruta INT8 solo ofrece kernels reales con torch ≥ 2.10 y cu130; en versiones anteriores el rendimiento y la precisión pueden degradarse.
- La estructura de directorios conserva dos niveles de prefijo procedentes de la salida del Kaggle Notebook (`youngjingyu/notebook<hash>/models/...`), con ficheros del mismo tipo repartidos en varios prefijos; es necesario reorganizarlos manualmente.
- El repositorio no incluye documentación de arquitectura, datos de entrenamiento ni evaluación; cualquier afirmación sobre calidad de generación debe verificarse contra el repositorio upstream.
- Riesgo de alucinación y sesgos: no aplica en el sentido habitual de un LLM, pero no hay información sobre sesgos del generador de imágenes ni sobre contenido filtrado.
- 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de que los ficheros se hayan validado íntegramente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shipyjy/comfyui-models-pack-01
- Upstream del pipeline Qwen-Image-2.1: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- BiRefNet (release v1): https://github.com/ZhengPeng7/BiRefNet/releases/tag/v1
