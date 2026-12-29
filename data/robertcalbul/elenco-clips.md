# RobertCalbul/elenco-clips

## Resumen

`RobertCalbul/elenco-clips` es un repositorio de empaquetado, no un modelo entrenado desde cero. Reúne en una sola ubicación seis archivos ya publicados por Comfy-Org, correspondientes al modelo de generación de vídeo a partir de imagen Wan 2.2 I2V A14B (14 000 millones de parámetros en su versión original), junto con dos LoRA de destilación de 4 pasos (LightX2V) y los componentes auxiliares necesarios para la inferencia: el codificador de texto UMT5-XXL y el VAE de Wan 2.1. Todos los archivos están organizados en carpetas con los nombres que espera ComfyUI (`diffusion_models/`, `loras/`, `text_encoders/`, `vae/`).

El valor práctico del repositorio es operativo: permite descargar desde un único punto de origen los pesos en FP8 escalado (formato `safetensors`), el codificador de texto en `fp8_e4m3fn` escalado y el VAE, con hashes SHA-256 y revisiones exactas documentadas para cada archivo. El repositorio ocupa 38,0 GB y se distribuye bajo licencia Apache 2.0, heredada de los modelos base (Wan-AI/Wan2.2-I2V-A14B, lightx2v/Wan2.2-Lightning y google/umt5-xxl).

No hay información sobre entrenamiento propio, benchmarks ni evaluación: el autor declara explícitamente que es una "copia sin cambios" de archivos de terceros. Cualquier uso en producción debe remitirse a la documentación de los modelos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para imagen-a-vídeo (Wan 2.2 I2V A14B), con codificador de texto UMT5-XXL y VAE Wan 2.1 |
| Parametros totales | 14B (modelo de difusión base, según el nombre del modelo base); parámetros del codificador de texto no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 escalado (`fp8_scaled`) para los modelos de difusión; `fp8_e4m3fn` escalado para el codificador de texto; VAE en `safetensors` (precisión no especificada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica ningún modelo: es un agregado de archivos de terceros. El componente principal es el modelo de difusión Wan 2.2 I2V A14B, un modelo de generación de vídeo condicionada por imagen con 14 000 millones de parámetros, distribuido en dos variantes de ruido (`high_noise` y `low_noise`) que se usan en fases distintas del proceso de muestreo. Los pesos están en FP8 escalado, lo que reduce el tamaño en disco y la VRAM necesaria frente a BF16.

Junto al modelo de difusión se incluyen dos LoRA de destilación de 4 pasos (`wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise` y `..._low_noise`), procedentes de lightx2v/Wan2.2-Lightning, que permiten reducir el número de pasos de muestreo de decenas a cuatro. El codificador de texto es UMT5-XXL en FP8 escalado y el VAE es el de Wan 2.1. No se dispone de datos sobre el dataset de entrenamiento original, el número de tokens, ni si hubo ajuste por preferencias o refuerzo; esa información corresponde a la documentación de Wan-AI/Wan2.2-I2V-A14B.

## Capacidades

- Generación de vídeo a partir de una imagen de entrada (pipeline `image-to-video`).
- Condicionamiento por texto mediante el codificador UMT5-XXL.
- Muestreo acelerado a 4 pasos gracias a los LoRA de destilación LightX2V.
- Integración directa en ComfyUI mediante la estructura de carpetas del repositorio.
- Uso de pesos en FP8 escalado para reducir requisitos de memoria.
- No se documentan capacidades de tool calling, agentes, visión sobre imagen fija ni audio: el modelo es exclusivamente de generación de vídeo.

## Casos de uso

- Generación de clips cortos para redes sociales: a partir de una imagen fija (fotografía de producto, retrato, ilustración) se genera un vídeo animado con el pipeline image-to-video y los LoRA de 4 pasos para reducir el tiempo de inferencia.
- Prototipado rápido de vídeo publicitario: se parte de un fotograma clave aprobado por el cliente y se generan variantes animadas para presentar antes de rodar.
- Animación de ilustraciones y storyboards: conversión de viñetas estáticas en planos animados para previsualización de proyectos audiovisuales.
- Creación de contenido para catálogos de e-commerce: animación de fotografías de producto para fichas y anuncios.
- Flujos de trabajo en ComfyUI: al estar las carpetas con los nombres que espera ComfyUI, el repositorio se puede usar como fuente única de descarga para montar un pipeline I2V completo (difusión + LoRA + text encoder + VAE).
- Reproducibilidad de entornos: los hashes SHA-256 y las revisiones exactas documentadas permiten reconstruir un entorno de inferencia determinista y auditable.
- Experimentación e investigación en generación de vídeo: base para probar configuraciones de muestreo, LoRA y cuantización sin depender de múltiples descargas dispersas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa, el repositorio ocupa 38,0 GB en disco y los modelos de difusión están en FP8 escalado, lo que reduce el requisito frente a BF16, pero no se documenta una cifra de VRAM concreta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI es el entorno objetivo explícito del repositorio (estructura de carpetas y nombres de archivo). No se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponible. Los LoRA de destilación de 4 pasos están pensados para reducir el número de pasos de muestreo, pero no se publican tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RobertCalbul/elenco-clips (agregado de Wan 2.2 I2V A14B) | 14B (modelo de difusión) | no disponible | no disponible | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| Wan-AI/Wan2.2-I2V-A14B | 14B | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) |
| Comfy-Org/Wan-2.2 | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (archivos originales empaquetados aquí) |
| lightx2v/Wan2.2-Lightning | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (LoRA de destilación) |

La comparativa relevante es con los propios orígenes: este repositorio no aporta mejoras de rendimiento, sino una agregación con hashes y revisiones fijadas. Para benchmarks y evaluación de calidad debe consultarse la documentación de Wan-AI/Wan2.2-I2V-A14B.

## Limitaciones y advertencias

- El repositorio no es un modelo propio ni una versión mejorada: es una copia sin cambios de archivos de terceros. No debe citarse como trabajo original de RobertCalbul.
- No hay benchmarks, evaluación de calidad ni métricas publicadas en este repositorio.
- No se documentan sesgos conocidos, pero al heredar los pesos de Wan 2.2 I2V A14B, los sesgos del modelo base aplican sin cambios.
- Riesgo de alucinación visual y artefactos propios de los modelos de difusión de vídeo: no evaluado en este repositorio.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base y de los LoRA de terceros en sus repositorios originales.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en la misma fecha (2026-12-29), lo que indica que no ha sido validado por la comunidad.
- No se especifica la precisión del VAE ni los parámetros del codificador de texto más allá del formato FP8.
- La fecha de creación registrada (2026-12-29) es posterior a la fecha actual; debe tratarse como dato no verificado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RobertCalbul/elenco-clips
- Modelo base Wan 2.2 I2V A14B: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B
- Origen de los archivos empaquetados (Comfy-Org/Wan-2.2): https://huggingface.co/Comfy-Org/Wan-2.2
- LoRA de destilación (lightx2v/Wan2.2-Lightning): https://huggingface.co/lightx2v/Wan2.2-Lightning
- Codificador de texto (google/umt5-xxl): https://huggingface.co/google/umt5-xxl
