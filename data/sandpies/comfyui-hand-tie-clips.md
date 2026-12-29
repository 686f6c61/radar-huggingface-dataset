# sandpies/ComfyUI-Hand-Tie-Clips

## Resumen

Hand Tie Clips es un conjunto de nodos personalizados para ComfyUI, desarrollado por el usuario sandpies, que funciona como un estudio multi-plano para el modelo de generacion de video MiniMax H3. No es un modelo de lenguaje ni de vision en si mismo, sino una capa de orquestacion que expone el pipeline de MiniMax H3 dentro de ComfyUI con una interfaz asistida, tarjetas de plano, una pista de referencias y una cache sin perdidas entre saltos de generacion.

El proyecto resuelve el problema de encadenar planos de video generados por IA de forma coherente: permite retakes parciales de una sola toma, conversaciones que cruzan los empalmes entre saltos, tomas largas de una sola vez y un reescalado a 2 MP. La version 5.0 anade un asistente en lenguaje natural que conoce los nodos y el estado del film, cambios aplicables con deshacer, edicion selectiva de fragmentos y soporte para "Sand Tie" (tomas continuas sin cortes).

Es relevante ahora porque MiniMax H3 es un generador de video texto-a-video e imagen-a-video de referencia, y este repositorio facilita su uso practico en flujos de produccion dentro de ComfyUI sin necesidad de escribir el grafo manualmente. El repositorio ocupa 0,3 GB y esta publicado bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nodos personalizados para ComfyUI (capa de orquestacion sobre MiniMax H3); arquitectura del modelo subyacente no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el contexto se gestiona por saltos/hops de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,3 GB con nodos e imagenes/videos de ejemplo; libreria minimax-h3) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino un conjunto de nodos de ComfyUI (`comfyui-nodes`, `custom-nodes`) etiquetados bajo `minimax-h3`. La arquitectura real de generacion corresponde a MiniMax H3, mientras que Hand Tie Clips implementa la logica de composicion: tarjetas de plano, pista de referencias, cache sin perdidas entre saltos ("lossless per-hop cache"), retakes selectivos ("solo retakes") y tomas largas de una sola vez.

La version 5.0 introduce un asistente que interpreta peticiones en lenguaje natural y las traduce en tarjetas de cambio aplicables con deshacer, ademas de "Fix a part", que redibuja una porcion pequena de un plano terminado, permite cambiar una palabra hablada indicandola entre comillas, y ofrece un modo "Sound only" que modifica solo el audio dejando intacta la imagen. En los films de tipo "Sand Tie" el dialogo puede atravesar los empalmes entre saltos sin pausa. No se dispone de informacion sobre datos de entrenamiento, tokens ni tecnicas de RLHF, ya que no es un modelo entrenado por el autor.

## Capacidades

- Generacion de video texto-a-video e imagen-a-video mediante MiniMax H3 dentro de ComfyUI.
- Encadenado multi-plano con tarjetas de plano y pista de referencias para mantener coherencia de cast y estilo.
- Retakes parciales ("Fix a part") limitados a una pequena porcion de un plano ya generado.
- Edicion de una palabra hablada indicandola entre comillas, y modo "Sound only" para modificar solo el audio.
- Tomas largas de una sola vez ("one-take long shots") y reescalado a 2 MP.
- Films "Sand Tie" con conversaciones que cruzan los empalmes entre saltos sin corte visible.
- Asistente en lenguaje natural que conoce los nodos y el estado del proyecto, con cambios aplicables y deshacer.
- Interfaz de demo en navegador para probar la UI sin instalar ComfyUI.
- Gestion de una sola tarjeta grafica: un escritor local se suspende mientras el film se renderiza y se reanuda al terminar.

## Casos de uso

- Produccion de videoclips con cortes sincronizados a la musica: usando `motion_context` con cortes `restart`, el nodo permite alinear planos a los beats de la cancion, como muestran los ejemplos de 2:14 en el repositorio.
- Anuncios publicitarios de formato corto: el ejemplo "Editorial Ad Studio" demuestra un anuncio de 20 s con cortes por beat, util para creatividades de redes sociales.
- Tomas continuas de larga duracion: la demo "Sand Tie" de 65 s en estilo selfie caminando y el videoclip de 2:03 sin cortes encajan en vlogs, recorridos inmersivos o piezas de una sola toma.
- Correccion de dialogos sin regenerar el plano: cambiar una palabra hablada con "Fix a part" y modo de cambio de texto evita repetir el render completo, ahorrando tiempo de GPU en produccion.
- Retakes de detalle: dibujar una caja para redibujar solo una cara u objeto permite corregir artefactos localizados sin alterar el resto del plano.
- Prototipado rapido en ComfyUI: la demo en navegador y el asistente en lenguaje natural permiten a disenadores sin experiencia en grafos construir y ajustar escenas multi-plano.
- Postproduccion de audio sobre video generado: el modo "Sound only" permite sustituir o ajustar la voz de un personaje manteniendo intacta la imagen.
- Flujos en una sola GPU: la suspension del escritor local durante el render hace viable este pipeline en estaciones con una unica tarjeta grafica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (depende del modelo MiniMax H3 subyacente, no documentado en la ficha).
- GPU recomendadas: no disponible; la model card indica que "una tarjeta grafica es suficiente" para ejecutar el nodo y el escritor local.
- Cabe en GPU consumer: la model card afirma que una sola tarjeta grafica basta, pero no detalla modelos concretos.
- Opciones de despliegue: ComfyUI (nodos personalizados), con libreria `minimax-h3`; demo de UI en navegador mediante GitHub Pages.
- Latencia y throughput: no disponibles; se mencionan ejemplos de videos de 20 s a 2:14 renderizados por saltos, sin tiempos explicitos.

## Comparativa con modelos similares

| Herramienta | Tipo | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|
| Hand Tie Clips | Nodos ComfyUI | Estudio multi-plano sobre MiniMax H3 | MIT | Hugging Face + GitHub |
| Otros nodos ComfyUI para video | Nodos ComfyUI | Nodos individuales para modelos de video | Variable | Comunidad ComfyUI |
| Herramientas de edicion de video IA | SaaS | Generacion y edicion de video gestionada | Propietaria | Nube |

No disponible informacion sobre rendimiento comparativo frente a otras herramientas de generacion de video, al no haber benchmarks publicados.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere ComfyUI y el modelo MiniMax H3 para funcionar.
- No hay datos sobre arquitectura, parametros, contexto, cuantizacion ni idiomas del modelo subyacente.
- La model card contiene humor y notas informales ("don't ask questions i'm dumb, also i'm on holiday for a week") que no deben interpretarse como documentacion tecnica.
- Riesgo de alucinacion y sesgos del modelo de video subyacente no cuantificados en la informacion disponible.
- La licencia MIT cubre los nodos, pero el uso comercial de MiniMax H3 puede tener sus propias restricciones que conviene revisar por separado.
- El repo incluye videos e imagenes de ejemplo pesados (0,3 GB), lo que puede afectar la descarga en entornos con ancho de banda limitado.
- No se especifican requisitos minimos reales de GPU, solo la afirmacion generica de que una tarjeta basta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips
- Demo de interfaz en navegador: https://sandpies.github.io/ComfyUI-Hand-Tie-Clips/demo.html
- Documentacion de prompting: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/PROMPTING.md
- Documentacion de modelos: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/docs/MODELS.md
- Changelog: https://huggingface.co/sandpies/ComfyUI-Hand-Tie-Clips/blob/main/CHANGELOG.md
- Repositorio GitHub (referenciado en la model card): https://github.com/sandpies/ComfyUI-Hand-Tie-Clips
