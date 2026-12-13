# NTRanch/HunyuanVideo-vae-diffusers

## Resumen

HunyuanVideo-vae-diffusers es un espejo sin modificaciones del VAE (autoencoder variacional) del modelo de generación de vídeo HunyuanVideo de Tencent, reempaquetado en el formato de la librería diffusers. No se trata de un modelo de lenguaje ni de un generador completo, sino del componente de compresión latente que codifica y descodifica fotogramas de vídeo entre el espacio de píxeles y el espacio latente que consume el transformer de difusión. El autor del repositorio es NTRanch (Nice Thoughts Ranch estate), que lo publica con fines de archivo y redistribución verificado.

El interés de esta ficha es acotado: sirve a quien necesite reconstruir el pipeline de HunyuanVideo en diffusers y quiera descargar el VAE desde un origen alternativo byte a byte idéntico al original. El peso del repositorio es de 1,0 GB y contiene un único archivo de pesos en safetensors (`vae/diffusion_pytorch_model.safetensors`), verificado por hash sha256 contra el archivo LFS publicado por el repositorio upstream.

La relevancia práctica del VAE radica en que determina la resolución temporal y espacial del vídeo generado, el coste de memoria del pipeline completo y la calidad de reconstrucción de los fotogramas. Al ser un espejo exacto, sus prestaciones son las del VAE original de HunyuanVideo; este repositorio no introduce ninguna modificación técnica ni reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VAE (autoencoder variacional) para vídeo, en layout diffusers |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16; no confirmado) |
| Idiomas soportados | no disponible (componente no linguistico) |
| Licencia | Tencent Hunyuan Community License Agreement |
| Formato de pesos | safetensors (`vae/diffusion_pytorch_model.safetensors`) |
| Tamano del repositorio | 1,0 GB |
| Libreria | diffusers |
| Modelo base | hunyuanvideo-community/HunyuanVideo |
| Verificacion de integridad | sha256 contra el hash LFS publicado por el repositorio upstream |

## Arquitectura y entrenamiento

El repositorio contiene exclusivamente el VAE del pipeline HunyuanVideo, no el transformer de difusión ni el codificador de texto. Se trata de un autoencoder variacional orientado a vídeo que comprime fotogramas (con compresión espacial y temporal) a un espacio latente de menor dimensionalidad, y que reconstruye los fotogramas a partir de ese latente durante la fase de decodificación del pipeline de difusión. El empaquetado en layout diffusers implica la estructura de directorio `vae/` con el archivo `diffusion_pytorch_model.safetensors` y su configuración asociada, de modo que puede cargarse con las clases de diffusers para VAEs.

No hay información sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o fotogramas vistos, ni sobre si se aplicaron técnicas de regularización o fine-tuning específicas. El autor declara explícitamente que el archivo es byte a byte idéntico al upstream y que no ha introducido modificaciones; por tanto, cualquier detalle arquitectónico debe consultarse en la documentación y el paper de HunyuanVideo de Tencent, no en este repositorio.

## Capacidades

- Codificación de fotogramas de vídeo desde el espacio de píxeles al espacio latente.
- Decodificación de latentes a fotogramas de vídeo (reconstrucción).
- Compresión espacial y temporal, componente necesaria para que el transformer de difusión opere sobre secuencias latentes manejables.
- Integración con la librería diffusers mediante el layout estándar de VAE.
- No realiza generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No tiene capacidades multilingües ni modo de pensamiento.
- No procesa audio ni texto; su única modalidad es vídeo/imagen.

## Casos de uso

- Reconstrucción del pipeline completo de HunyuanVideo: descargar este VAE junto con el transformer y el codificador de texto del repositorio upstream para ejecutar generación de vídeo texto-a-vídeo en diffusers, usando este espejo como origen alternativo del componente VAE.
- Archivo y reproducibilidad de experimentos: al ser byte a byte idéntico y estar verificado por sha256, permite fijar un origen estable para reproducir resultados de investigación sin depender de la disponibilidad del repositorio original.
- Auditoría de integridad en entornos regulados: equipos que necesiten verificar el hash del VAE antes de desplegarlo en producción pueden usar este espejo como referencia de comparación.
- Investigación sobre compresión latente de vídeo: cargar el VAE de forma aislada en diffusers para estudiar la calidad de reconstrucción, las tasas de compresión espacial y temporal, y el impacto en la fidelidad de fotogramas.
- Fine-tuning de adaptadores sobre el pipeline: entrenar LoRAs o adaptadores para HunyuanVideo requiere el VAE original como componente fijo; este repositorio proporciona ese componente en formato diffusers.
- Despliegue de demostraciones de generación de vídeo: integrar el VAE en un servicio que reciba latentes generados por el transformer y devuelva vídeo decodificado, siempre que se cumplan los términos de la licencia de Tencent.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de reconstrucción (PSNR, SSIM, LPIPS), latencia de codificación/decodificación ni comparaciones con otros VAEs de vídeo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del tamaño de los fotogramas, la longitud temporal y la precisión de los pesos. El repositorio ocupa 1,0 GB en disco, lo que da una cota inferior orientativa para cargar los pesos.
- GPU recomendadas: no especificadas por el autor; al ser un componente de un pipeline de difusión de vídeo, en la práctica requiere GPU con memoria suficiente para el pipeline completo, no solo para el VAE.
- Cabe en GPU de consumo: no confirmado; el VAE por sí solo es un componente pequeño en comparación con el transformer, pero el pipeline completo de HunyuanVideo excede habitualmente la VRAM de GPU de consumo.
- Opciones de despliegue: al estar en layout diffusers, se carga con la librería diffusers; no se indica soporte para llama.cpp, Ollama ni TGI (no aplicables a un VAE).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano del repo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HunyuanVideo-vae-diffusers (este) | VAE de vídeo (espejo) | 1,0 GB | safetensors / diffusers | Tencent Hunyuan Community | Hugging Face |
| hunyuanvideo-community/HunyuanVideo (upstream) | Pipeline completo (VAE + transformer + texto) | no disponible | diffusers | Tencent Hunyuan Community | Hugging Face |
| Otros VAEs de vídeo (p. ej. de pipelines de difusión de vídeo) | VAE de vídeo | no disponible | safetensors | variable | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La licencia Tencent Hunyuan Community License Agreement no se aplica en la Unión Europea, el Reino Unido ni Corea del Sur, y las obras no pueden usarse, reproducirse, distribuirse ni mostrarse fuera de ese territorio. Esto afecta directamente a usuarios en España.
- Las obras y sus salidas no pueden usarse para mejorar ningún otro modelo de IA distinto de Tencent Hunyuan o sus derivados.
- El uso debe cumplir la Política de Uso Aceptable (Exhibit A) del acuerdo.
- El espejo redistribuye el acuerdo y el aviso tal como exige la Sección 3, pero el usuario sigue siendo responsable de cumplir los términos.
- Al ser un espejo sin modificaciones, no hay garantía del autor sobre el funcionamiento del modelo; la responsabilidad técnica recae en el upstream de Tencent.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones en lenguaje natural.
- No hay información sobre sesgos, alucinaciones o limitaciones idiomáticas porque el componente no procesa lenguaje.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria del espejo; se recomienda verificar el sha256 antes de usarlo en producción.
- No se especifican requisitos de hardware ni latencias, lo que dificulta la planificación de capacidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NTRanch/HunyuanVideo-vae-diffusers
- Modelo base upstream: https://huggingface.co/hunyuanvideo-community/HunyuanVideo
- Licencia de Tencent Hunyuan: https://github.com/Tencent-Hunyuan/HunyuanVideo/blob/main/LICENSE.txt
- Repositorio de Tencent HunyuanVideo en GitHub: https://github.com/Tencent-Hunyuan/HunyuanVideo
