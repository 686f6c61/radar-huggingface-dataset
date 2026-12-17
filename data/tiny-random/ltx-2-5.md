# tiny-random/ltx-2-5

## Resumen

`tiny-random/ltx-2-5` es una version reducida y con inicializacion aleatoria del modelo de generacion de video y audio Lightricks/LTX-2.5, publicada por el usuario `tiny-random` con fines de prueba y depuracion. No es un modelo utilizable en produccion: su proposito es validar pipelines, cargadores y flujos de integracion sin necesidad de descargar el checkpoint completo de 70,12 GB.

El repositorio conserva la estructura de ficheros del paquete original de ComfyUI (transformer de difusion, text encoder, VAE de video y VAE de audio) y anade un `config.json` y un `ltx2_loader.py` que permiten reconstruir las componentes reducidas en Diffusers. El transformer tiene 4 capas y un ancho interno de 64, frente a las 48 capas y 4.096 de ancho del modelo original, con un total de 4,68M de elementos tensoriales en BF16.

Su relevancia es practica: permite a desarrolladores verificar la carga de checkpoints divididos, la decodificacion de las ramas de video y audio y la API del pipeline en un entorno de menos de 50 MB, antes de abordar el modelo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion multimodal (video + audio) con text encoder, VAE de video y VAE de audio |
| Parametros totales | 4,68M en BF16, 8,45K en F32 y 32,18M en U8 (tokenizer y assets) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para pesos, FP32 para tablas de modulacion; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (4 ficheros, 41,65 MB en total) |

## Arquitectura y entrenamiento

El modelo replica a escala minima la arquitectura de LTX-2.5: un transformer de difusion con 4 capas y ancho interno de 64 para la rama de video (2 cabezas de dimension 32), y una rama de audio con ancho interno de 64, 2 cabezas y dimension de cabeza 32. La anchura de cross-attention video/audio es de 64/64. El text connector tiene 2 bloques y 4 registros, con un factor de proyeccion de texto de 3 (capas + 1). El text encoder tiene 2 capas, ancho 8 y dimension de cabeza 32, manteniendo una cabeza de atencion de 32 sobre una anchura residual de 8 para preservar la dimension minima de cabeza.

Los VAE conservan los canales latentes del modelo original: 128 canales y patch size 4 en video, 8 canales y 4 mel bins en audio (frente a 64 en el original). El vocoder tiene ancho oculto de 32. El tokenizer esta embebido como tensores U8 en el fichero del text encoder y proviene de la release fijada de `google/gemma-4-12b-it`, con un vocabulario de 262.144 filas. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO, ya que los pesos son inicializados aleatoriamente.

## Capacidades

- Generacion de video a partir de texto (text-to-video), imagen (image-to-video), video (video-to-video) y audio (audio-to-video).
- Generacion de audio a partir de texto (text-to-audio), video (video-to-audio) y audio (audio-to-audio).
- Generacion conjunta de audio y video a partir de texto, imagen o imagen mas texto.
- Decodificacion de la rama de audio en paralelo a la de video en el pipeline de Diffusers.
- Soporte de inferencia con pocos pasos (el ejemplo verificado usa 2 pasos de inferencia).
- No dispone de tool calling, capacidades de agente ni razonamiento multi-paso: es un modelo de difusion, no un modelo de lenguaje.
- No hay capacidades multilingues documentadas.

## Casos de uso

- Pruebas de integracion de pipelines de Diffusers: permite validar el flujo completo de carga, inferencia y decodificacion de video y audio en menos de 50 MB, sin necesidad de descargar el checkpoint de 70 GB.
- Desarrollo de cargadores personalizados: el repositorio incluye `ltx2_loader.py`, que sirve como referencia para mapear checkpoints divididos de ComfyUI a componentes de Diffusers.
- Depuracion de configuraciones de inferencia: permite probar parametros como `guidance_scale`, `stg_scale`, `modality_scale` y sus equivalentes de audio con una ejecucion rapida.
- Validacion de entornos de CI/CD: al ocupar 41,65 MB y ejecutarse en CPU o GPU de gama baja, es adecuado para tests automatizados de regresion en pipelines de integracion continua.
- Pruebas de compatibilidad con ComfyUI: al conservar el layout de ficheros del paquete original (transformer, text encoder, VAE de video y VAE de audio), permite verificar la carga de checkpoints divididos en ese entorno.
- Formacion y documentacion: util como ejemplo didactico de la estructura interna de un modelo de difusion multimodal con ramas de video y audio separadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con los pesos en BF16 (41,65 MB de safetensors mas activaciones minimas para 64x64 y 9 frames).
- GPU recomendadas: cualquier GPU consumer, integrada o incluso CPU; no requiere A100, H100 ni RTX 4090.
- Cabe en cualquier GPU consumer y en la mayoria de entornos CPU.
- Opciones de despliegue: Diffusers con el `ltx2_loader.py` incluido (verificado); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; el ejemplo de la model card ejecuta 2 pasos de inferencia a 64x64 con 9 frames y semilla fija, pero no se reportan tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-random/ltx-2-5 | 4,68M BF16 | No disponible | No disponible | No disponible | Hugging Face, 0 descargas |
| Lightricks/LTX-2.5 | 35,03B BF16 (checkpoint original) | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion directa disponible es con el modelo base Lightricks/LTX-2.5, del que este repositorio es una version reducida con inicializacion aleatoria: el original tiene 48 capas y ancho 4.096 en el transformer, 70,12 GB de pesos en 4 ficheros, y un text encoder de 48 capas, ancho 3.840 y dimension de cabeza 256.

## Limitaciones y advertencias

- Los pesos estan inicializados aleatoriamente: el modelo no produce resultados coherentes y no debe usarse para generar video o audio real.
- No es apto para produccion bajo ninguna circunstancia; su unico proposito es testing y debugging.
- La licencia no esta disponible, por lo que no se puede asumir uso comercial.
- Los idiomas soportados no estan documentados.
- El tokenizer proviene de `google/gemma-4-12b-it` y no del checkpoint original de LTX-2.5, lo que puede introducir diferencias en la tokenizacion respecto al modelo real.
- El repositorio esta generado por DeepSeek-V4.1-Flash, segun indica la propia model card, lo que conviene tener en cuenta al evaluar su procedencia.
- No se documentan sesgos conocidos ni tasas de alucinacion, pero al ser un modelo de difusion con pesos aleatorios esas metricas carecen de sentido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tiny-random/ltx-2-5
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Release del tokenizer: https://huggingface.co/google/gemma-4-12b-it
- Ficheros auxiliares del repositorio: `.meta/create_model.py`, `.meta/model.log`, `.meta/env.json` (dentro del propio repositorio)
