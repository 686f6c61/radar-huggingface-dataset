# TigerFan69/Krea-2-Cam-v1

## Resumen

Krea 2 Cam v1 es un adaptador LoRA de personaje para generación de imágenes texto-a-imagen, desarrollado por el usuario TigerFan69 y publicado en Hugging Face. No se trata de un modelo base autónomo: es un conjunto de pesos que debe cargarse sobre el modelo Krea-2-Raw de Krea, del cual hereda la arquitectura y las capacidades de generación. Su función concreta es incorporar a un personaje ficticio adulto original llamado Cam en flujos de trabajo compatibles con Krea 2, controlando identidad facial, anatomía y escenas mediante el token de activación `camwoman`.

El adaptador es de tamaño reducido (0,3 GB de repositorio, 228,6 MB de pesos en fp16 repartidos en 512 tensores) y está entrenado durante 1.500 pasos hasta la época 49, según los metadatos del archivo safetensors. La model card indica que la etiqueta de modelo base en Civitai es Krea 2 Turbo, mientras que el campo `base_model` de Hugging Face apunta a Krea-2-Raw; esta discrepancia conviene tenerla en cuenta al emparejar el adaptador con el checkpoint base.

Su relevancia es acotada: se dirige a creadores que ya trabajan con el ecosistema Krea 2 y necesitan consistencia de personaje en retratos y escenas. No incluye imágenes de entrenamiento ni previsualizaciones generadas, y no aporta benchmarks propios. La licencia es la Krea 2 Community License, que restringe el uso comercial y la redistribución de pesos o fusiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base Krea-2-Raw; arquitectura del base no disponible en la informacion proporcionada |
| Parametros totales | no disponible (228.587.240 bytes en fp16, 512 tensores) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de imagen texto-a-imagen) |
| Tipos de cuantizacion | pesos en fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | en (ingles) |
| Licencia | krea-2-community-license (license_name: other, enlace a krea.ai/krea-2-licensing) |
| Formato de pesos | safetensors (`krea2_camwoman_1c64fa7ef06b.safetensors`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un transformer completo. Los metadatos del safetensors identifican Krea 2, 1.500 pasos de entrenamiento y época 49, con 512 tensores en fp16. El archivo original se corresponde con el SHA-256 publicado en Civitai (`c45a07c1ca8cbe8913fe23e6a162f8827f047e1f1a23883329e2a4a79212ff76`) antes del empaquetado, y la model card afirma que los pesos no se alteraron. No se documentan la composición del dataset de entrenamiento, el número de imágenes, la resolución de entrenamiento ni si se aplicaron técnicas de regularización o captions específicos.

La model card advierte explícitamente de que no se debe sustituir un flujo de trabajo FLUX.1 por este adaptador: requiere un pipeline compatible con Krea 2 y su text encoder y VAE correspondientes, que se obtienen por separado bajo sus propios términos. Tampoco se declara un rango de fuerza (strength) universalmente probado; se recomienda partir de un flujo Krea 2 funcional y comparar fuerzas con prompts y semillas fijas.

## Capacidades

- Generación de retratos y escenas de un personaje ficticio adulto original (Cam) sobre el modelo base Krea 2.
- Control de identidad del personaje mediante el token de activación `camwoman`.
- Compatibilidad con flujos de trabajo de ComfyUI a través de un cargador de LoRA para Krea 2.
- Ajuste de intensidad del adaptador (strength) para modular la influencia del personaje frente al prompt.
- Generación texto-a-imagen en inglés; no se documentan capacidades multilingües.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un adaptador de imagen.
- No se documentan capacidades de visión, audio ni edición de imagen.

## Casos de uso

- Consistencia de personaje en series de ilustración: cargar el LoRA en ComfyUI con el token `camwoman` y mantener la identidad de Cam a lo largo de varias imágenes variando prompt y semilla, útil para cómics o storyboards.
- Retratos de personaje para proyectos creativos: generar primeros planos con distintas expresiones e iluminaciones ajustando la fuerza del adaptador para equilibrar fidelidad al personaje y variedad.
- Escenas narrativas: combinar el token de activación con descripciones de entorno para situar al personaje en contextos distintos, evaluando en cada caso anatomía, fondos y artefactos.
- Pruebas de concepto de diseño de personaje: comparar el LoRA a varias intensidades con prompts y semillas fijas para decidir el punto de fuerza adecuado antes de producir un lote.
- Integración en pipelines de generación por lotes: al ser un safetensors de 228 MB, puede cargarse y descargarse rápidamente en flujos automatizados de ComfyUI para producir variaciones controladas.
- Prototipado de material para comunidades de creación: publicar muestras generadas con el adaptador en plataformas como Civitai, respetando los términos de la licencia y el crédito a TigerFan69.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que no se realizó ninguna generación nueva ni benchmark de calidad para esta sincronización.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del modelo base Krea-2-Raw y de su text encoder y VAE, cuyos requisitos no se detallan en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el adaptador en sí ocupa 228,6 MB, pero el coste real lo determina el modelo base.
- Opciones de despliegue: ComfyUI con un cargador de LoRA compatible con Krea 2 (ruta `ComfyUI/models/loras/`); no se documentan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Krea 2 Cam v1 (TigerFan69) | LoRA de personaje sobre Krea-2-Raw | 228,6 MB en fp16 | no aplica | krea-2-community-license | Hugging Face y Civitai |
| Krea-2-Raw (Krea) | Modelo base texto-a-imagen | no disponible | no aplica | krea-2-community-license | Hugging Face |
| Krea 2 Turbo (Krea) | Modelo base texto-a-imagen | no disponible | no aplica | krea-2-community-license | Citado como etiqueta de base en Civitai |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a tipo de artefacto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un adaptador, no un modelo autónomo: sin el modelo base Krea 2 y su text encoder y VAE no produce resultados.
- Discrepancia entre el campo `base_model` de Hugging Face (Krea-2-Raw) y la etiqueta de Civitai (Krea 2 Turbo); verificar la compatibilidad antes de usar.
- No se debe emplear con flujos de trabajo FLUX.1; la model card lo desaconseja explícitamente.
- No se declara un rango de fuerza probado ni se realizaron evaluaciones de calidad para esta versión.
- Riesgo de artefactos en identidad, anatomía y fondos; la model card recomienda evaluar intensidades y prompts intermedios.
- Solo documentado en inglés; el comportamiento con prompts en otros idiomas no está verificado.
- La licencia Krea 2 Community License restringe el uso comercial y prohíbe vender modelos o fusiones; la descarga gratuita no implica permiso de uso comercial sin restricciones.
- La licencia MIT del software LoRA Studio no se aplica a estos pesos.
- El personaje es ficticio y adulto; no se incluyen imágenes de entrenamiento ni previsualizaciones en el paquete.
- No se publican datos de sesgos, alucinación visual ni evaluaciones de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/TigerFan69/Krea-2-Cam-v1
- Modelo base en Hugging Face: https://huggingface.co/krea/Krea-2-Raw
- Fuente en Civitai: https://civitai.red/models/3019050?modelVersionId=3450641
- Licencia Krea 2: https://krea.ai/krea-2-licensing
- Perfil del autor en Civitai: https://civitai.red/user/TigerFan69
- Modelos del autor en Hugging Face: https://huggingface.co/TigerFan69
- Apoyo al autor (Ko-fi): https://ko-fi.com/tigerfan69/tiers
- Software LoRA Studio: https://github.com/TigerFan69/lora-studio
