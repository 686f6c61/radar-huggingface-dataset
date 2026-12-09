# RohitAttriDev/wan2.2-i2v-14b-backup

## Resumen

Wan 2.2 I2V A14B es un modelo de generacion de video a partir de imagen (image-to-video, I2V) desarrollado originalmente por Wan-AI (Alibaba). Este repositorio concreto, `RohitAttriDev/wan2.2-i2v-14b-backup`, no es un modelo nuevo ni un fine-tuning: es un espejo de respaldo personal que contiene copias sin modificar de los ficheros oficiales del modelo Wan 2.2 I2V A14B, tal y como se emplean en flujos de trabajo de ComfyUI y musubi-tuner.

El modelo pertenece a la familia Wan 2.2, orientada a la generacion de video con arquitectura de difusion basada en transformers (DiT) y un esquema de "expertos" separados (variante A14B, con aproximadamente 14.000 millones de parametros por experto). El repositorio incluye los pesos de difusion en fp16/bf16/fp8-scaled, el text encoder (umT5-XXL) y el VAE, ademas del fichero `models_t5_umt5-xxl-enc-bf16.pth`.

Su relevancia es practica: sirve como copia de seguridad accesible de los pesos oficiales para quien trabaje con pipelines de generacion de video en ComfyUI. No aporta mejoras, entrenamiento adicional ni modificaciones respecto al original, y el credito corresponde integramente a los autores originales bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion basada en transformer (DiT), variante de expertos A14B (image-to-video) |
| Parametros totales | aproximadamente 14.000 millones (A14B, por experto); dato exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusion, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | fp16, bf16, fp8-scaled (pesos de difusion); text encoder en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (split_files) y .pth (text encoder umT5-XXL) |

## Arquitectura y entrenamiento

Wan 2.2 I2V A14B es un modelo de difusion para generacion de video condicionada por imagen. La familia Wan 2.2 emplea una arquitectura de difusion con backbone transformer (DiT) y una organizacion en "expertos" de difusion separados, de ahi la denominacion A14B. El pipeline combina un text encoder umT5-XXL (fichero `models_t5_umt5-xxl-enc-bf16.pth`) para la codificacion de las instrucciones textuales, un VAE para la compresion y reconstruccion de fotogramas, y los pesos de difusion repartidos en `split_files/` en precisiones fp16, bf16 y fp8-scaled.

Este repositorio no documenta el proceso de entrenamiento: no se indica numero de tokens, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineacion. Tampoco se describen innovaciones tecnicas propias, ya que se trata de una copia sin modificar de los ficheros oficiales de Wan-AI y del repackaging de Comfy-Org. Cualquier detalle de arquitectura o entrenamiento debe consultarse en las fuentes originales.

## Capacidades

- Generacion de video a partir de una imagen de entrada (image-to-video), condicionada por una instruccion textual.
- Codificacion de texto mediante el text encoder umT5-XXL incluido en el repositorio.
- Compatibilidad con flujos de trabajo de ComfyUI y musubi-tuner para generacion de video.
- Pesos disponibles en varias precisiones (fp16, bf16, fp8-scaled) para adaptarse a distintos presupuestos de memoria.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de video a partir de imagenes fijas en produccion creativa: se introduce una imagen de referencia y una instruccion textual para obtener un clip animado, usando los pesos fp16/bf16 en ComfyUI.
- Prototipado rapido de animaciones para storyboards: el flujo image-to-video permite convertir ilustraciones o fotogramas clave en secuencias animadas para validar una idea antes de producir.
- Integracion en pipelines de ComfyUI: el repositorio replica la estructura de `split_files/` que espera ComfyUI, de modo que puede conectarse directamente como fuente de pesos.
- Experimentacion con cuantizacion fp8-scaled: los pesos en fp8 permiten probar la generacion de video en GPUs con menos VRAM que la requerida por fp16.
- Copia de seguridad y continuidad: al ser un espejo de los ficheros oficiales, sirve para restaurar el entorno de generacion si el repositorio original no esta disponible.
- Investigacion sobre difusion de video: permite reproducir los resultados del modelo oficial con musubi-tuner para estudiar el comportamiento de la variante A14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el tamano del repo (132,7 GB) incluye todas las precisiones. Los pesos fp8-scaled reducen el requisito frente a fp16/bf16, pero no se especifican cifras.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; depende de la precision y del pipeline empleado.
- Opciones de despliegue: ComfyUI y musubi-tuner (segun la model card); otros entornos no documentados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones comparables de otros modelos de generacion de video.

## Limitaciones y advertencias

- Este repositorio es un espejo de respaldo personal, no un modelo oficial; no debe citarse como fuente primaria de Wan 2.2 I2V A14B.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo de generacion de video, puede producir contenido visual inexacto o no fiel a la imagen de entrada.
- No se especifican limitaciones de idioma ni de contexto.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar los terminos en el repositorio oficial de Wan-AI, ya que este espejo no anade garantias.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; conviene comprobar la integridad de los ficheros antes de usarlos en produccion.
- El tamano del repo (132,7 GB) implica un coste de almacenamiento y descarga considerable.

## Enlaces

- Repositorio del espejo: https://huggingface.co/RohitAttriDev/wan2.2-i2v-14b-backup
- Fuente original Wan-AI: https://huggingface.co/Wan-AI
- Repackaging para ComfyUI: https://huggingface.co/Comfy-Org/Wan_2.2_ComfyUI_Repackaged
