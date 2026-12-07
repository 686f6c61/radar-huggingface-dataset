# Sapiensinteticos/Friends-POV-H3-LoRA

## Resumen

Friends-POV-H3-LoRA es un adaptador LoRA de estilo para el modelo de generación de vídeo MiniMax-H3, desarrollado por Sapiensinteticos (Sint.fyi) y publicado originalmente en Civitai. El adaptador reproduce la estética de un vídeo grabado por un amigo con el móvil: encuadre descuidado, sujeto desplazado hacia el borde del plano, luz plana de smartphone y cámara al hombro que tiembla con el movimiento de quien graba. Se activa con la palabra disparadora `celsint` y se aplica sobre la versión FL2VA pruned de MiniMax-H3.

El modelo resuelve un problema concreto de dirección de arte en text-to-video: conseguir un look amateur y realista que los modelos base tienden a estilizar en exceso. Con un peso de LoRA entre 0,65 y 0,8, el adaptador impone ese lenguaje de cámara sin que el prompt tenga que describir la captura. Es relevante para creadores que necesitan simular contenido de redes sociales, found footage o material documental de bajo presupuesto con coherencia estética.

El repositorio ocupa 0,6 GB y contiene un único fichero safetensors de 591 MB. La licencia es la MiniMax H3 Community License Agreement, que incluye sus propios términos territoriales y de uso aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3 |
| Parametros totales | no disponible (adaptador de 591 MB en safetensors) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible para el LoRA; probado sobre MiniMax H3 FL2VA pruned int8 ConvRot |
| Idiomas soportados | no disponible |
| Licencia | minimax-h3-community-license-agreement |
| Formato de pesos | safetensors (friends-pov-h3_h3-v1.safetensors) |

## Arquitectura y entrenamiento

Se trata de un LoRA de concepto y estilo, no de un modelo completo. El adaptador se entrena sobre la variante FL2VA pruned de MiniMax-H3, un modelo de generación de vídeo texto-a-vídeo, y se aplica como capa adicional en tiempo de inferencia. El fichero resultante pesa 591 MB, coherente con un adaptador de bajo rango sobre un modelo base de gran tamaño.

La model card no detalla el número de pasos de entrenamiento, la composición del dataset ni si se emplearon técnicas de preferencia (RLHF/DPO). El autor indica que el estilo es original y que el adaptador está pensado para ejecutarse solo, sin combinarlo con otros LoRA de anatomía o acción. La configuración de referencia probada es MiniMax H3 FL2VA pruned int8 ConvRot en ComfyUI, en modo texto-a-vídeo, con 20 pasos, sampler res_multistep, scheduler simple, resolución 768x1344 y 5 segundos de duración.

## Capacidades

- Generación de vídeo texto-a-vídeo con estética de grabación amateur de smartphone.
- Imposición de un lenguaje de cámara concreto: encuadre amplio, sujeto en el borde, luz plana, movimiento de mano y sacudidas por reacciones de quien graba.
- Coherencia de plano único y continuo, sin cortes, según los ejemplos de la model card.
- Integración con descripciones multimodales que incluyen paisaje sonoro (`overall_soundscape`) y música no diegética (`non_diegetic_music`).
- Control de intensidad mediante peso de LoRA (0,65 para rostros cercanos, hasta 0,8 para sujetos lejanos o de espaldas).
- Compatibilidad con ComfyUI y con la generación online en Civitai.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Contenido para redes sociales: generar clips que simulan vídeos grabados por un amigo en una fiesta o en la calle, con el encuadre y la inestabilidad propios de un móvil, adecuado para campañas que buscan autenticidad y no producción pulida.
- Found footage y falso documental: recrear material de archivo amateur para narrativas de terror, mockumentary o periodismo simulado, donde la estética descuidada es parte del contrato con el espectador.
- Publicidad de producto en formato UGC: producir anuncios con apariencia de recomendación espontánea de un amigo, con el sujeto descentrado y la cámara siguiéndole, sin necesidad de rodaje real.
- Previsualización de storyboards: generar referencias visuales de escenas con cámara al hombro antes de un rodaje, para comunicar el tono y el encuadre al equipo.
- Contenido generado por usuarios en plataformas: poblar un feed con vídeos de estilo casual y coherente entre sí, útil para prototipos de producto o demos de aplicaciones sociales.
- Escenas de fiesta y eventos: la model card cita explícitamente fiestas en casa, calles de noche y pasillos de supermercado como escenarios donde el adaptador rinde mejor, lo que lo hace idóneo para recrear eventos sociales con reacciones y movimiento.
- Experimentación artística: explorar el lenguaje del vídeo amateur como género estético dentro de proyectos de vídeo generativo, con control fino mediante el peso del LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El LoRA en sí ocupa 591 MB, por lo que el requisito real lo determina el modelo base MiniMax-H3, no el adaptador.
- VRAM estimada para inferencia: no disponible; depende de la variante de MiniMax-H3 y de su cuantización (la configuración probada usa FL2VA pruned int8 ConvRot).
- GPU recomendadas: no disponible en la información proporcionada; la configuración de referencia se ejecutó en ComfyUI, sin especificar GPU.
- ¿Cabe en GPU de consumo? No disponible; condicionado por el modelo base, no por el LoRA.
- Opciones de despliegue: ComfyUI (colocando el fichero en `models/loras` y cargándolo sobre MiniMax H3) y generación online en Civitai sin instalación.
- Latencia y throughput: no disponibles; la configuración probada usa 20 pasos, sampler res_multistep, scheduler simple, 768x1344 y 5 segundos de vídeo.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Friends-POV-H3-LoRA | LoRA de estilo vídeo | MiniMax-H3 | no disponible | MiniMax H3 Community License | Hugging Face, Civitai |
| LoRA de estilo genérico sobre MiniMax-H3 | LoRA de estilo vídeo | MiniMax-H3 | no disponible | según autor | no disponible |
| LoRA de cámara al hombro sobre otros modelos de vídeo | LoRA de estilo vídeo | otros modelos texto-a-vídeo | no disponible | según autor | no disponible |

No se dispone de datos de rendimiento comparativo entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está pensado para usarse solo; el autor desaconseja combinarlo con otros LoRA de anatomía o acción.
- Con pesos altos (cerca de 0,8) los rostros cercanos empiezan a derivar; con pesos bajos (0,65) el efecto se debilita en sujetos lejanos o de espaldas.
- No debe describirse la captura en el prompt (móvil, cámara en mano, grano, exposición): la palabra disparadora `celsint` ya la aporta, y duplicarla degrada el resultado.
- Rinde mejor en escenas cercanas con personas; su comportamiento en planos amplios sin figuras humanas no está documentado.
- La licencia MiniMax H3 Community License Agreement impone términos territoriales y de uso aceptable propios; es necesario revisar LICENSE y NOTICE antes de un uso comercial.
- El autor permite uso comercial de lo generado con el adaptador siempre que se acredite el estilo, pero esa permisología convive con la licencia del modelo base y debe verificarse en cada caso.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas; los idiomas soportados figuran como no disponibles.
- El modelo base puede requerir hardware considerable; el LoRA en sí no reduce esos requisitos.

## Enlaces

- Hugging Face: https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA
- Civitai (modelo original): https://civitai.com/models/3040960
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Sitio del autor (Sint.fyi): https://www.sapiensinteticos.com/
- Contacto del autor: https://www.sapiensinteticos.com/en/contact
- Telegram del autor: https://t.me/ariamaiven
- Perfil del autor en Civitai: https://civitai.com/user/AriaMaiven
- AItag: https://www.aitag.app
- Helen Ailith: https://helenai.wtf
- Instagram: https://www.instagram.com/sapiensinteticos/
