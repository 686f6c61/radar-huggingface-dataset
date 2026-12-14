# Sony/SoundReactor

## Resumen

SoundReactor es un modelo de generación de audio condicionada por vídeo (*video-to-audio*, V2A) desarrollado por Sony Research, presentado en el artículo "SoundReactor: Frame-level Streaming Video-to-Audio Generation" publicado en Transactions on Machine Learning Research (2026). El modelo toma un vídeo de entrada y genera la banda sonora correspondiente (efectos de sonido, ambiente) de forma sincronizada con el contenido visual, con un enfoque explícito en generación por flujos (*streaming*) a nivel de fotograma.

La arquitectura combina un codificador de vídeo DINOv2 ViT-S/14 con registros, un VAE de audio (con variantes causal y no causal) y un modelo de difusión entrenado en dos fases: preentrenamiento por difusión y posterior entrenamiento ECT (probablemente *Error Correction Training* o similar, según la nomenclatura del autor). El repositorio incluye dos checkpoints: uno entrenado con OGameData y otro con VGGSound, cada uno con su VAE emparejado.

Es relevante porque aborda la generación de audio en tiempo de flujo con un número de evaluaciones de función (NFE) muy bajo —por defecto 4, y admite 1 y 2—, lo que reduce el coste computacional de la inferencia y lo hace apto para escenarios de vídeo en directo o casi en directo. La licencia Apache 2.0 facilita su uso comercial y su integración en productos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión condicionado por vídeo, con VAE de audio (causal/no causal) y codificador visual DINOv2 ViT-S/14 con registros |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (genera audio para clips de al menos 8 segundos; duración controlada por `--duration`) |
| Tipos de cuantización | no disponible (checkpoints en `ema.pt` y VAE en `vae.ckpt`, sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (la salida es audio no lingüístico: efectos y ambiente) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`ema.pt`, `vae.ckpt`, `pca.pth`, `z_stats.pt`); no se ofrecen safetensors ni GGUF |
| Tamaño del repositorio | 3,8 GB |
| Checkpoints incluidos | `ogame/` (OGameData) y `vggsound/` (VGGSound) |
| NFE por defecto | 4 (soporta 1 y 2) |
| Entrada mínima | vídeo de al menos 8 segundos |

## Arquitectura y entrenamiento

SoundReactor es un modelo generativo de difusión para audio condicionado por vídeo. La entrada visual se procesa con DINOv2 ViT-S/14 con registros (*registers*), que extrae representaciones por fotograma; el audio se modela en un espacio latente mediante un VAE con variantes causal y no causal según el checkpoint. El repositorio incluye los dos VAEs emparejados: `vae/noncausal_causal/` (codificador no causal, decodificador causal) para OGameData y `vae/causal/` (ambos causales) para VGGSound. Esta elección de decodificador causal es coherente con el objetivo de generación en flujo a nivel de fotograma.

El entrenamiento consta de dos etapas: un preentrenamiento por difusión seguido de un entrenamiento ECT. Los checkpoints publicados corresponden al paso 200.000 del modelo GNSE-T2 ECT. Cada directorio de checkpoint incluye `ema.pt` (los pesos usados en inferencia, sin necesidad de un checkpoint base separado), `pca.pth` (proyección PCA), `z_stats.pt` (estadísticas de normalización del espacio latente) y `profile.json`. La documentación insiste en mantener cada checkpoint emparejado con su propio PCA, estadísticas y VAE, lo que indica que estos componentes no son intercambiables entre datasets.

La innovación principal declarada es la generación en flujo (*streaming*) a nivel de fotograma con muy pocas evaluaciones de función: el valor por defecto es NFE=4, y se admiten NFE=1 y NFE=2, lo que sugiere destilación o un esquema de muestreo acelerado. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta de OGameData o VGGSound, ni si se empleó RLHF o DPO (poco probable en un modelo de audio no lingüístico).

## Capacidades

- Generación de audio condicionada por vídeo: produce efectos de sonido y ambiente sincronizados con el contenido visual de un clip.
- Generación en flujo a nivel de fotograma, orientada a vídeo en directo o cuasi-directo.
- Inferencia con muy bajo NFE (1, 2 o 4), lo que reduce el coste por clip.
- Dos dominios especializados mediante checkpoints separados: OGameData (videojuegos) y VGGSound (sonidos generales de vídeo).
- Control de duración de la generación mediante el parámetro `--duration` (mínimo 8 segundos de vídeo de entrada).
- Medición opcional de velocidad de inferencia con `--measure-speed`.
- No se documentan capacidades de *tool calling*, agentes, razonamiento multietapa, visión descriptiva ni audio lingüístico (voz); el modelo es específicamente V2A.

## Casos de uso

- **Postproducción de vídeo y doblaje de efectos**: generar automáticamente la capa de efectos de sonido y ambiente de un clip rodado sin audio de referencia, usando el checkpoint VGGSound para escenas generales y ajustando la duración con `--duration`.
- **Prototipado de videojuegos**: el checkpoint OGameData está entrenado sobre datos de videojuegos, por lo que permite generar efectos para cinemáticas o capturas de gameplay sin diseñar cada sonido manualmente.
- **Retransmisión en directo y streaming**: gracias a la generación a nivel de fotograma y a NFE bajo, puede integrarse en pipelines que necesitan audio sincronizado con latencia reducida, midiendo el coste con `--measure-speed`.
- **Accesibilidad y descripción sonora de vídeo**: generar una pista de ambiente que acompañe a vídeos sin audio para mejorar la percepción de contenido visual en contextos de accesibilidad.
- **Generación de datos sintéticos para entrenamiento**: producir pares vídeo-audio para aumentar datasets de modelos de audio o de sincronización audiovisual, usando los VAEs incluidos para codificar y decodificar de forma independiente.
- **Investigación en generación audiovisual**: el repositorio incluye el toolkit de evaluación `soundreactor_v2a_eval` y el código del VAE, lo que facilita reproducir métricas y comparar variantes causales frente a no causales.
- **Edición rápida de contenido para redes sociales**: añadir ambiente y efectos a clips cortos (8 segundos o más) de forma automatizada dentro de un pipeline de publicación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (FAD, KL, IS, sincronización audiovisual u otras) ni comparaciones numéricas con modelos alternativos; únicamente referencia el artículo de OpenReview y el toolkit de evaluación para obtenerlas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 3,8 GB e incluye dos checkpoints de difusión más dos VAEs; una estimación conservadora sitúa la inferencia en torno a 8-16 GB de VRAM según el checkpoint y la resolución de vídeo, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponibles. El script de inferencia acepta `--gpu 0`, lo que implica ejecución en una sola GPU; por el tamaño del modelo, una RTX 4090 (24 GB) o una A100/H100 son opciones razonables, aunque no hay validación publicada.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas con 12-24 GB, pero no hay datos oficiales de consumo de memoria.
- Opciones de despliegue: el flujo documentado es el repositorio de código de SoundReactor con `scripts/download_assets.py` y `scripts/infer.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de audio de este tipo).
- Latencia y throughput: no disponibles. El autor solo indica que la medición de velocidad es opcional (`--measure-speed`) y que NFE bajo (1, 2, 4) reduce el coste, sin cifras concretas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de video-to-audio (como MMDisino, FoleyCrafter, See2Sound u otros) ni métricas que permitan una comparación rigurosa. Se indica esta limitación de forma explícita en lugar de inferir cifras.

## Limitaciones y advertencias

- **Datos de benchmarks ausentes**: no hay métricas publicadas en la información disponible, por lo que la calidad objetiva frente a alternativas no puede verificarse sin ejecutar el toolkit de evaluación.
- **Entrada mínima de 8 segundos**: los vídeos más cortos no son compatibles según la documentación.
- **Emparejamiento estricto de componentes**: cada checkpoint debe usarse con su PCA, estadísticas y VAE correspondientes; mezclarlos produce resultados inválidos.
- **Salida no lingüística**: el modelo genera efectos y ambiente, no voz ni diálogo; no debe emplearse para síntesis de habla.
- **Sesgos de dominio**: los checkpoints están entrenados sobre OGameData y VGGSound, por lo que el rendimiento fuera de esos dominios (por ejemplo, escenas reales complejas o audio musical) no está garantizado.
- **Riesgo de alucinación sonora**: como modelo generativo, puede producir sonidos plausibles pero no presentes en la escena; requiere revisión humana en producción.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los datasets subyacentes (OGameData, VGGSound) y de DINOv2, que pueden imponer condiciones adicionales.
- **Madurez**: el repositorio se creó en diciembre de 2026 y no registra descargas ni likes en el momento de la consulta; la comunidad y el soporte son aún incipientes.
- **Formato de pesos**: solo PyTorch; no hay versiones cuantizadas ni GGUF, lo que limita el despliegue en entornos con restricciones de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sony/SoundReactor
- Artículo (OpenReview): https://openreview.net/forum?id=Fi3Wob8YyE
- Código del VAE: https://github.com/SonyResearch/soundreactor_vae
- Toolkit de evaluación V2A: https://github.com/SonyResearch/soundreactor_v2a_eval
- Guía del VAE en el repositorio: https://huggingface.co/Sony/SoundReactor/blob/main/vae/README.md
