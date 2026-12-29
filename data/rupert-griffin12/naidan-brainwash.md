# Rupert-Griffin12/Naidan-Brainwash

## Resumen

Naidan-Brainwash es un LoRA de imagen texto-a-imagen publicado por el usuario Rupert-Griffin12 dentro de su serie de arte "Naidan". No es un modelo base, sino un adaptador de bajo rango que se aplica sobre checkpoints de difusion concretos (Krea 2 y MOSS Image) para inducir una estetica muy especifica: personas con la mirada vacia frente a pantallas brillantes, con eslogan y patrones hipnoticos en la pantalla. El paquete se distribuye en dos ficheros safetensors de un solo archivo (uno por checkpoint), con pesos de 234,7 MB y 148,7 MB respectivamente.

La relevancia es acotada: se trata de un artefacto de nicho orientado a ComfyUI y a la generacion de imagenes de tematica adulta, con etiquetas explicita de contenido no apto para todos los publicos y de tematica madura. No aporta innovaciones de arquitectura ni benchmarks; su interes reside en la reproducibilidad de un estilo concreto mediante un token de activacion (`bwash`) y en la documentacion de ajustes de muestreo de los ejemplos publicados.

Ambas variantes comparten el mismo token de disparo y se diferencian por el checkpoint objetivo, los ajustes recomendados (8 pasos y CFG 1 en Krea 2 frente a 50 pasos y CFG 3 en MOSS Image) y el tamano del fichero. El repositorio ocupa aproximadamente 0,4 GB en total y fue creado y actualizado el mismo dia, el 29 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelos de difusion texto-a-imagen (checkpoints Krea 2 y MOSS Image); no se especifica la arquitectura subyacente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de generacion de imagen) |
| Tipos de cuantizacion | no disponible; se distribuyen pesos safetensors en precision no especificada (los ejemplos usan checkpoints en bf16) |
| Idiomas soportados | zh, en |
| Licencia | no disponible |
| Formato de pesos | safetensors (fichero unico, libreria diffusion-single-file) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo. Se han publicado dos ficheros, `bwash_krea2--v3498448.safetensors` (234,7 MB) y `bwash--v3438603.safetensors` (148,7 MB), pensados para cargarse respectivamente sobre checkpoints de la familia Krea 2 y MOSS Image dentro de ComfyUI. La model card no detalla la arquitectura interna del checkpoint base, la dimension del LoRA, el rango empleado ni la precision de los pesos.

No se publica informacion sobre el conjunto de datos de entrenamiento, el numero de imagenes o pasos, el metodo de captura (automatic captioning con tokens de activacion) ni si hubo procesos de refinado tipo RLHF/DPO o similar. La unica guia practica disponible es la del prompt: comenzar con `bwash,`, especificar la situacion de la persona y el tipo de pantalla (televisor, tres monitores, pantalla lateral de casco, movil), describir la expresion ("glassy vacant eyes, slack open mouth, drooling") y describir la pantalla en una frase aparte con su eslogan entre comillas. El autor advierte de que mezclar dos tipos distintos de elementos en la misma pantalla tiende a fusionarlos.

La model card documenta ademas ajustes de ejemplo por version: Krea 2 con checkpoint `darkbeast5C_K2T_bf16`, fuerza de LoRA 1, 8 pasos, CFG 1, muestreador Euler con planificador simple; MOSS Image con checkpoint `pornmasterMoss_v1`, fuerza de LoRA 0,8, 50 pasos, CFG 3, Euler con planificador sgm_uniform. Ambos ejemplos llevan otros LoRA adicionales cargados.

## Capacidades

- Generacion de imagenes texto-a-imagen con estetica controlada: personas de mirada vacia, mandibula caida y babeo frente a una pantalla luminosa.
- Composicion de escenas con pantallas de distintos tipos: televisores de salon, escritorios con tres monitores, cascos de laboratorio, proyectores, telefonos, visores de realidad virtual y paneles de secuencia antes/despues.
- Inscripcion de texto legible en la pantalla generada (eslogan entre comillas), como "OBEY", "OBEY LIKE A SOLDIER" o marcadores de progreso ("BRAINWASH PROGRESS 70%").
- Control de la iluminacion de la escena: lamparas apagadas y resplandor frio de la pantalla como unica fuente de luz.
- Variante de contenido seguro (espirales, ojos y "OBEY") y variante de contenido adulto con el texto que se programe en la pantalla.
- Compatibilidad con ComfyUI mediante la carga de un fichero LoRA en un solo archivo y el token `bwash`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision entrada ni audio: es un generador de imagen puro.

## Casos de uso

- Ilustracion de portada para narrativa de ciencia ficcion y distopia: el LoRA fija la estetica de control mental mediante pantallas y eslogan, de modo que el modelo base no tiene que inferirla desde cero; util para editoriales y fanzines.
- Creacion de paneles secuenciales de antes y despues: la model card menciona explicitamente secuencias de tres paneles, lo que permite mostrar la progresion de un personaje mediante cambios en el texto y las imagenes de la pantalla.
- Banners y escenografia tematica para videojuegos o proyectos transmedia: escenas de entorno salon, aula, laboratorio o ascensor con el resplandor frio de una pantalla dominante, coherente con una direccion de arte concreta.
- Produccion de arte conceptual para proyectos con tematica adulta: la variante con etiqueta "mature" permite generar escenas de dominacion y programacion de conducta con control de la composicion mediante prompt y eslogan.
- Exploracion de prompt engineering sobre checkpoints Krea 2 y MOSS Image: los ajustes de muestreo documentados (8 pasos con CFG 1 en Krea 2; 50 pasos con CFG 3 en MOSS Image) sirven como configuracion de partida replicable para experimentar con el peso del LoRA y el efecto del token `bwash`.
- Generacion de material de humor negro o satira sobre medios y propaganda: la capacidad de inscribir cualquier eslogan en la pantalla permite recrear parodias de mensajes de obediencia; requiere revision manual por el riesgo de texto deformado.
- Control combinado con otros LoRA: la model card documenta combinaciones con el LoRA "Lenovo" a fuerza 0,3 en Krea 2, lo que abre un flujo de composicion por capas para ajustar accesorios y entorno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los ficheros LoRA ocupan 234,7 MB (Krea 2) y 148,7 MB (MOSS Image); el requisito real de VRAM lo marca el checkpoint base sobre el que se aplican, no el adaptador.
- No se especifica la VRAM estimada para inferencia ni las GPU recomendadas; no disponible.
- No se indica si el checkpoint base cabe en GPUs de consumo (RTX 4090 y similares); no disponible.
- Opciones de despliegue documentadas: ComfyUI con la libreria diffusion-single-file; no se mencionan otras (Diffusers, A1111, Forge, etc.).
- Latencia y throughput: no disponibles. Los ajustes de ejemplo usan 8 pasos en Krea 2 y 50 pasos en MOSS Image, lo que implica coste de muestreo bastante distinto entre ambas variantes.
- Precaucion practica: el checkpoint `darkbeast5C_K2T_bf16` citado en los ejemplos se carga en bf16, lo que en modelos de difusion de gran tamano suele implicar mas de 16 GB de VRAM solo para pesos; dato no confirmado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Checkpoints objetivo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Naidan-Brainwash (este) | LoRA texto-a-imagen | Krea 2, MOSS Image | no disponible | no aplica | sin benchmarks | no disponible | HF + Civitai (modelo 3027526) |
| Naidan-Outfit-Control | LoRA del mismo autor | no disponible | no disponible | no aplica | sin benchmarks | no disponible | HF (Rupert-Griffin12) |
| Naidan-Home-CCTV-HD | LoRA del mismo autor | no disponible | no disponible | no aplica | sin benchmarks | no disponible | HF (Rupert-Griffin12) |
| Naidan-Hidden-View | LoRA del mismo autor | no disponible | no disponible | no aplica | sin benchmarks | no disponible | HF (Rupert-Griffin12) |

No se dispone de datos para comparar con alternativas de otros autores de la misma categoria porque la informacion proporcionada solo cubre este repositorio y los enlaces a la serie del mismo autor.

## Limitaciones y advertencias

- Contenido marcado como "not-for-all-audiences" y de tematica madura: no es apto para menores y puede no ser adecuado para plataformas o productos con politicas de contenido adulto restringido.
- Licencia no disponible: sin terminos explicados en el repositorio, el uso comercial y la redistribucion de imagenes generadas quedan sujetos a los terminos de Civitai (modelo 3027526) y a la licencia del checkpoint base, que tampoco se detalla; hay que verificar ambos antes de usar el modelo en produccion.
- El LoRA esta ligado a checkpoints concretos: usarlo sobre otro modelo base distinto de Krea 2 o MOSS Image previsiblemente degradara el resultado.
- Es un adaptador de nicho: no se documenta rendimiento cuantitativo, comparativas ni datos de entrenamiento, por lo que no es posible evaluar su generalizacion.
- Riesgo de artefactos en texto: los eslogans entre comillas dependen de la capacidad de renderizado de texto del checkpoint base; cabe esperar ortografia deformada en frases largas o en chino.
- La model card advierte de fusiones indeseadas al describir dos tipos de elementos distintos sobre la misma pantalla; conviene mantener un solo tipo por pantalla.
- Riesgo de sesgos y de alucinacion visual: no hay informacion sobre la distribucion del dataset de entrenamiento ni sobre filtros de seguridad, por lo que no consta que existan salvaguardas frente a contenido dañino generado en la pantalla.
- Idiomas soportados limitados a chino e ingles segun las etiquetas; no consta el comportamiento con prompts en castellano.
- Repositorio con 0 descargas y 0 me gusta en el momento de la consulta: no hay evidencia comunitaria de estabilidad ni de resultados fuera de los ejemplos del autor.
- La serie incluye varios LoRA del mismo autor; combinarlos (como sugiere el ejemplo con Lenovo 0,3) exige ajuste manual de fuerzas y puede disparar el coste de iteracion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash
- Fichero Krea 2: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/resolve/main/bwash_krea2--v3498448.safetensors
- Fichero MOSS Image: https://huggingface.co/Rupert-Griffin12/Naidan-Brainwash/resolve/main/bwash--v3438603.safetensors
- Coleccion Naidan 12 Mature: https://huggingface.co/collections/Rupert-Griffin12/naidan-12-mature-6b339e2043183f8dc7ae89bb
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Series Mature: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/mature
- Guia de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Version Krea 2 en Civitai: https://civitai.com/models/3027526?modelVersionId=3498448
- Version MOSS Image en Civitai: https://civitai.com/models/3027526?modelVersionId=3438603
- Terminos de uso: https://civitai.com/models/3027526
- Estadisticas de descargas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3027526
- LoRA relacionado Naidan-Outfit-Control: https://huggingface.co/Rupert-Griffin12/Naidan-Outfit-Control
- LoRA relacionado Naidan-0p5x-Ultra-Wide-Selfie: https://huggingface.co/Rupert-Griffin12/Naidan-0p5x-Ultra-Wide-Selfie
- LoRA relacionado Naidan-Home-CCTV-HD: https://huggingface.co/Rupert-Griffin12/Naidan-Home-CCTV-HD
- LoRA relacionado Naidan-Hidden-View: https://huggingface.co/Rupert-Griffin12/Naidan-Hidden-View
- LoRA relacionado Naidan-Backyard-Hot-Tub: https://huggingface.co/Rupert-Griffin12/Naidan-Backyard-Hot-Tub
- LoRA relacionado Naidan-Male-Parasite-Concept: https://huggingface.co/Rupert-Griffin12/Naidan-Male-Parasite-Concept
