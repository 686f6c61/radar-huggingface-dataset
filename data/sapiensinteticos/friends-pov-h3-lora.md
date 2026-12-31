# Sapiensinteticos/Friends-POV-H3-LoRA

## Resumen
Friends-POV-H3-LoRA es un adaptador LoRA de estilo concebido para el modelo de generacion de video MiniMax-H3, desarrollado por Sapiensinteticos (Sint.fyi). Su proposito es reproducir la estetica de un video grabado por un amigo con un telefono movil: encuadre amplio, luz plana de movil, sujeto desplazado hacia el borde del plano y camara que tiembla mientras quien graba se rie. El adaptador actua sobre el modelo base mediante la palabra de activacion `celsint`.

Se publica como un unico archivo safetensors de 591 MB (el repositorio completo ocupa 0,6 GB), lo que apunta a un LoRA de rango bajo sobre el modelo base en lugar de un modelo independiente. La etiqueta del pipeline es text-to-video y el autor lo ha entrenado sobre la variante FL2VA pruned de MiniMax-H3. La relevancia practica esta en que permite obtener un look amateur realista en generacion de video sin describir en cada prompt recursos de captura como telefono, camara en mano o grano.

La ficha se apoya en la informacion publicada en Hugging Face y en la model card del autor; los datos que no aparecen alli se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre MiniMax-H3; el modelo base no detalla arquitectura en la informacion disponible |
| Parametros totales | No disponible (repositorio de 0,6 GB; archivo LoRA de 591 MB) |
| Parametros activos | No aplica (no es un modelo MoE; parametros activos del modelo base no disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador; el autor prueba sobre MiniMax H3 FL2VA pruned int8 ConvRot |
| Idiomas soportados | No disponible |
| Licencia | MiniMax-H3 Community License Agreement (license: other) |
| Formato de pesos | safetensors (`friends-pov-h3_h3-v1.safetensors`, 591 MB) |

## Arquitectura y entrenamiento
El artefacto es un LoRA orientado a conceptos y estilo que se carga sobre MiniMax-H3 mediante la libreria `minimax-h3`. El autor indica que fue entrenado sobre la variante FL2VA pruned del modelo base y que resuelve un unico concepto visual, activado con la palabra clave `celsint`. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset, pasos de optimizacion, rango del LoRA ni uso de tecnicas de ajuste por preferencias.

Las recomendaciones de uso del autor fijan un peso de 0,65 cuando hay rostros en primer plano y hasta 0,8 cuando las personas aparecen lejos, giradas o fuera de plano, con la advertencia de que los rostros cercanos empiezan a derivar en ese rango alto. La configuracion probada es text-to-video con 20 pasos, muestreador `res_multistep`, programador `simple`, resolucion 768x1344 y 5 segundos de duracion. El autor sugiere no encadenar otros LoRA de anatomia o accion y no describir el dispositivo de captura en el prompt, ya que el trigger se encarga del estilo.

## Capacidades
- Generacion de video text-to-video mediante MiniMax-H3 con el estilo fijado por la palabra clave `celsint`.
- Reproduccion de encuadres descuidados: plano mas ancho de lo habitual, sujeto en el tercio izquierdo o derecho, recortes por el borde del marco.
- Emulacion de camara en mano con sacudidas coherentes con la accion descrita (persecuciones, tirones de muneca, empujones en una fiesta).
- Generacion de audio y paisaje sonoro integrados en el prompt del modelo base (`overall_soundscape`), segun los ejemplos de la model card.
- Composicion de planos continuos sin cortes, coherente con el look de grabacion casera.
- Escenas con personas en interiores y exteriores nocturnos: fiestas en casa, pasillos de supermercado, calles.
- El adaptador en si no aporta razonamiento, tool calling, capacidades agente ni soporte multilingue documentado; esas funciones dependerian, en su caso, de MiniMax-H3.

## Casos de uso
- Publicidad y contenido de marca en formato UGC: generar piezas que imitan el video grabado por un cliente o un amigo, utiles para redes sociales, con encuadre amateur y luz plana de movil sin describir esos recursos en el prompt.
- Prototipado de escenas para cine o series: previsualizar secuencias de fiesta, persecuciones o situaciones comicas con estetica de video casero antes de rodar.
- Creacion de clips virales para redes: el autor incluye ejemplos como un carrito de la compra en un supermercado nocturno o un baile en una fiesta, escenarios que encajan con formatos cortos de 5 segundos.
- Simulacion de material de archivo personal: reconstruir recuerdos o situaciones cotidianas con apariencia de grabacion espontanea para proyectos documentales o narrativos.
- Generacion de video para juegos o interfaces: fondos y clips de contexto con acabado de grabacion real para menus, trailers internos o materiales promocionales.
- Investigacion sobre estilos de camara: estudiar como un LoRA de bajo rango transfiere caracteristicas de encuadre y movimiento sin condicionar la escena, con pesos ajustables entre 0,65 y 0,8.
- Flujos en ComfyUI: integrar el archivo en `models/loras` sobre MiniMax H3 para produccion automatica de clips con el estilo ya fijado, controlado por el prompt de escena.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la configuracion de inferencia probada (20 pasos, `res_multistep`, `simple`, 768x1344, 5 segundos) y el comportamiento cualitativo del peso del LoRA.

## Requisitos de hardware
- El adaptador pesa 591 MB, pero requiere cargar MiniMax-H3 como modelo base; el peso en VRAM lo determina el modelo base, cuyo tamano no se detalla en la informacion disponible.
- El autor menciona ejecucion probada sobre MiniMax H3 FL2VA pruned int8 ConvRot en ComfyUI, lo que indica que la version cuantizada a int8 del base es la referencia utilizada.
- GPU recomendadas: no disponibles en la informacion proporcionada. La cuantizacion int8 sugiere que puede ejecutarse en GPUs con memoria alta, pero no hay cifras confirmadas.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: ComfyUI (colocando el archivo en `models/loras` y cargandolo sobre MiniMax H3); generacion online mediante la pagina de Civitai y AItag Connect enlazadas por el autor.
- Latencia y throughput: no disponibles; la generacion de 5 segundos a 768x1344 requiere 20 pasos segun la configuracion probada.

## Comparativa con modelos similares
No disponible. En la informacion proporcionada no se enumeran otros LoRA de estilo comparables ni modelos alternativos de text-to-video con los que contrastar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias
- Los rostros cercanos tienden a derivar cuando el peso del LoRA sube a 0,8; el autor recomienda 0,65 en primeros planos.
- Mezclar el LoRA con otros adaptadores de anatomia o accion no esta recomendado por el autor.
- El adaptador esta disenado para escenas con personas en entornos cercanos; su comportamiento en planos amplios sin figuras humanas no esta documentado.
- No se documentan idiomas soportados ni evaluacion multilingue.
- Licencia MiniMax-H3 Community License Agreement: incluye terminos de territorio y uso aceptable; conviene revisar `LICENSE` y `NOTICE` antes de un uso comercial en produccion.
- Riesgo de alucinacion y sesgos: no se han publicado evaluaciones especificas del adaptador; como todo modelo generativo de video, puede producir artefactos visuales y contenido no solicitado.
- Los clips de muestra son generados por IA segun advierte el propio autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sapiensinteticos/Friends-POV-H3-LoRA
- Modelo base en Hugging Face: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Pagina en Civitai: https://civitai.com/models/3040960
- Demo en AItag Connect: https://www.aitag.app/connect/h3-friends-pov
- Web del autor (Sint.fyi): https://www.sapiensinteticos.com/
- Contacto del autor: https://www.sapiensinteticos.com/en/contact
- AItag: https://www.aitag.app
- Helen Ailith: https://helenai.wtf
- Instagram del autor: https://www.instagram.com/sapiensinteticos/
- Telegram del autor: https://t.me/ariamaiven
