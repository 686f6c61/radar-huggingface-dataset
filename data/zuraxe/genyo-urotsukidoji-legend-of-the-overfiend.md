# zuraxe/genyo-urotsukidoji-legend-of-the-overfiend

## Resumen

Genyo - Urotsukidōji: Legend of the Overfiend es un adaptador LoRA de personaje para modelos de difusion de la familia SDXL, concretamente entrenado sobre la base AnyIllustrious XL v0.1.1 (variante de Illustrious, un fine-tune de SDXL con arquitectura epsilon). Lo desarrolla NSFWstudio y se distribuye a traves de la plataforma Renderoverse; el repositorio de Hugging Face es un espejo que preserva los pesos de la version 1.0.0 sin modificarlos. El modelo resuelve un problema muy acotado: reproducir de forma consistente el personaje Genyo del universo Urotsukidōji en generaciones text-to-image, junto con un token de vestuario independiente.

No es un modelo base ni un checkpoint autonomo: es un adaptador de aproximadamente 185,7 MB (unos 0,2 GB de repositorio) que debe cargarse sobre un checkpoint SDXL compatible. Su relevancia es de nicho, orientada a ilustracion de personajes con control fino de identidad y vestuario mediante dos tokens de activacion. No se dispone de informacion sobre parametros totales, longitud de contexto ni idiomas, ya que en el pipeline de difusion esas magnitudes no aplican del mismo modo que en un LLM.

La licencia declarada es MIT, aunque la propia model card advierte que esa licencia no concede derechos sobre personajes, nombres o marcas de terceros. El repositorio esta marcado como no apto para todas las audiencias porque los metadatos embebidos describen imagenes de entrenamiento con y sin ropa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre SDXL / Illustrious, prediccion epsilon |
| Parametros totales | no disponible (adaptador de 185.719.336 bytes en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en difusion text-to-image) |
| Tipos de cuantizacion | no disponible; el archivo distribuido es safetensors en el precision del entrenamiento |
| Idiomas soportados | no disponible (los prompts dependen del codificador de texto de la base, CLIP) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador sigue el esquema clasico de LoRA aplicado a un UNet de SDXL: matrices de bajo rango insertadas en las capas de atencion y proyeccion, que se suman a los pesos congelados del checkpoint base. Los metadatos embebidos identifican la base de entrenamiento como AnyIllustrious XL v0.1.1 con prediccion epsilon, lo que implica compatibilidad preferente con checkpoints de la familia Illustrious y, en general, con SDXL. El tamano del archivo (unos 185 MB) es coherente con un LoRA de rango moderado sobre el UNet completo.

No se ha publicado informacion sobre el numero de imagenes de entrenamiento, la composicion del dataset, el numero de pasos, la tasa de aprendizaje ni si se aplicaron tecnicas como regularizacion por clase o captions automaticos. La model card unicamente indica que el conjunto incluia imagenes vestidas y desnudas del personaje, lo que explica la clasificacion de contenido. Se definen dos tokens de activacion: `genyo_renderoverse` para el personaje y `Genyooutfit` para el vestuario, un patron habitual para desacoplar identidad y ropa.

## Capacidades

- Generacion text-to-image de un personaje concreto (Genyo) mediante el token `genyo_renderoverse`, con identidad consistente entre generaciones.
- Control separado del vestuario mediante el token `Genyooutfit`, lo que permite combinar el personaje con o sin su atuendo canonico.
- Integracion como capa LoRA sobre checkpoints SDXL e Illustrious, con fuerza ajustable para modular la intensidad del efecto.
- Compatibilidad con flujos de trabajo de ComfyUI mediante el nodo Load LoRA, y con otras interfaces que acepten LoRA en formato safetensors (AUTOMATIC1111, Forge, etc.).
- Capacidad de composicion con otros LoRA y con prompts negativos o de estilo, al comportarse como un adaptador adicional.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es exclusivamente un modelo de difusion para imagen.
- Capacidades multilingues: no documentadas; dependen del codificador de texto CLIP del checkpoint base y de la calidad de los prompts en ingles.

## Casos de uso

- Ilustracion de fan art del personaje: cargar el LoRA con fuerza en torno a 0,7-1,0 sobre un checkpoint Illustrious y usar `genyo_renderoverse` en el prompt para obtener variaciones consistentes del personaje en distintas poses y escenas.
- Creacion de hojas de personaje: generar multiples vistas (frontal, perfil, expresiones) manteniendo la identidad gracias al token dedicado, util para documentacion de proyectos de comics o juegos.
- Variaciones de vestuario: activar o desactivar `Genyooutfit` para producir al personaje con su atuendo canonico o en ropa alternativa, sin perder el parecido facial.
- Prototipado de ilustraciones para publicaciones de nicho: generar bocetos rapidos de escenas con el personaje antes de encargar arte final a un ilustrador.
- Composicion con LoRA de estilo: apilar este adaptador junto a un LoRA de estilo artistico (linea anime, acuarela) para integrar al personaje en una direccion visual concreta.
- Pruebas de concepto para merchandising o contenido editorial: explorar composiciones y encuadres de forma barata antes de producir material definitivo, siempre verificando los derechos del personaje.
- Experimentacion en investigacion de personalizacion: usar el adaptador como caso de estudio de LoRA de personaje con tokens separados de identidad y vestuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que este espejo no incluye evaluacion de calidad de imagen ni metricas comparativas.

## Requisitos de hardware

- VRAM estimada: el adaptador en si ocupa unos 0,2 GB, pero requiere cargar el checkpoint SDXL base completo. En fp16, un SDXL ocupa aproximadamente 6,5-7 GB de VRAM solo para los pesos del UNet y los codificadores.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso en consumer; A100 o H100 para generacion por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando fp16 y atencion eficiente; con 6 GB puede requerir offload a CPU o cuantizacion del base.
- Opciones de despliegue: ComfyUI (ruta `ComfyUI/models/loras` con nodo Load LoRA), AUTOMATIC1111 WebUI, Forge, Diffusers con `load_lora_weights`, y servidores de inferencia como ComfyUI API o Replicate para lotes.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del checkpoint base, la resolucion (tipicamente 1024x1024), el sampler y los pasos.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Tokens | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Genyo - Urotsukidōji (este) | LoRA de personaje | AnyIllustrious XL v0.1.1 / SDXL | `genyo_renderoverse`, `Genyooutfit` | MIT | Hugging Face (espejo) y Renderoverse |
| LoRA de personaje generico en Illustrious | LoRA de personaje | Illustrious / SDXL | variable | variable segun autor | Civitai, Hugging Face |
| Checkpoint Illustrious XL base | Modelo completo | SDXL | no aplica | variable | Hugging Face |
| SDXL 1.0 base | Modelo completo | SDXL | no aplica | CreativeML Open RAIL++-M | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un checkpoint autonomo: sin un modelo base SDXL/Illustrious compatible no genera nada.
- Los resultados dependen fuertemente del checkpoint base, del prompt y de la fuerza del LoRA; la model card no ofrece ajustes recomendados mas alla de "ajustar la fuerza".
- Riesgo de sobreajuste al estilo del dataset de entrenamiento, con posible degradacion de la composicion cuando se combina con otros LoRA.
- Contenido para adultos: el repositorio esta marcado como no apto para todas las audiencias porque el dataset incluia imagenes sin ropa. Requiere control de acceso en cualquier despliegue publico.
- La licencia MIT cubre el artefacto, pero no concede derechos sobre el personaje Genyo, Urotsukidōji ni marcas asociadas; el uso comercial del personaje puede infringir derechos de terceros.
- No hay evaluacion de sesgos ni de calidad publicada; el comportamiento con prompts en idiomas distintos del ingles no esta documentado.
- Riesgo de alucinacion visual: el modelo puede generar atributos incorrectos del personaje o mezclar rasgos con otros LoRA apilados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/zuraxe/genyo-urotsukidoji-legend-of-the-overfiend
- Listado original en Renderoverse: https://renderoverse.com/model/genyo-urotsukidoji-legend-of-the-overfiend
- Renderoverse (plataforma): https://renderoverse.com/
- ComfyUI (repositorio): https://github.com/comfyanonymous/ComfyUI
- Diffusers (documentacion de LoRA): https://huggingface.co/docs/diffusers
