# RobbinWang123/demofoundry-h3

## Resumen

DemoFoundry H3 es un adaptador LoRA de rango 32 que especializa el renderizador Ref2VA de MiniMax-H3 en la generacion de demostraciones roboticas fotorrealistas. Desarrollado por RobbinWang123, el adaptador transforma una imagen de referencia real capturada por la camara del robot y un video proxy simulado en observaciones RGB coherentes con el movimiento simulado, resolviendo el problema del gap sim-to-real en pipelines de aprendizaje por imitacion.

El modelo se publica como adaptador sobre MiniMaxAI/MiniMax-H3 (revision 42ed227) y actualiza las proyecciones query, key, value y output del transformer Ref2VA mediante matrices de bajo rango en FP32. El checkpoint corresponde al paso 7.000 de un entrenamiento de 158 fotogramas. Es relevante porque permite generar datos de entrenamiento visualmente realistas a partir de simulaciones baratas, reduciendo la necesidad de teleoperacion fisica costosa.

El repositorio ocupa 0,3 GB y se distribuye bajo la MiniMax H3 Community License. La informacion disponible sobre arquitectura interna, idiomas y benchmarks es limitada, por lo que varios campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer Ref2VA de MiniMax-H3 |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (matrices LoRA en FP32; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible (tarea video-to-video, no textual) |
| Licencia | MiniMax H3 Community License (minimax-h3-community) |
| Formato de pesos | safetensors (DemoFoundry-H3.safetensors) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 cuyas matrices de bajo rango en FP32 modifican las proyecciones query, key, value y output del transformer Ref2VA del modelo base MiniMax-H3. La tarea es reference-conditioned video-to-video: dada una imagen de referencia real de la camara del robot y un video proxy simulado, el renderizador genera observaciones RGB que siguen el movimiento del proxy pero adoptan la apariencia de la referencia.

El checkpoint publicado es el paso 7.000 de un entrenamiento de 158 fotogramas. No se detallan en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El ejemplo mostrado en la model card corresponde a una demostracion de AgiBot World en la que el gripper levanta una rebanada de tostada. El adaptador debe usarse con la revision 42ed227 de MiniMax-H3.

## Capacidades

- Generacion de video reference-conditioned: renderiza observaciones RGB a partir de una imagen de referencia y un video proxy simulado.
- Transferencia de apariencia: la imagen de referencia aporta la apariencia visual mientras el proxy aporta el movimiento.
- Video-to-video con seguimiento de movimiento: el renderizador sigue la trayectoria del proxy simulado.
- Especializacion en demostraciones roboticas: entrenado sobre datos de manipulacion (ejemplo AgiBot World).
- Integracion como adaptador LoRA: se carga sobre MiniMax-H3 sin modificar los pesos base.
- No se reportan capacidades de generacion de texto, codigo, matematicas, tool calling, agentes ni multilingues.

## Casos de uso

- Generacion de datos de entrenamiento sim-to-real: a partir de simulaciones baratas (proxy) y unas pocas imagenes reales por camara, el adaptador produce observaciones RGB realistas para entrenar politicas de imitacion sin teleoperacion masiva.
- Aumento de datasets de robotica: ampliar conjuntos de demostraciones existentes renderizando nuevas trayectorias simuladas con apariencia real, aumentando la diversidad de datos.
- Validacion de politicas en simulacion: renderizar observaciones realistas para evaluar politicas entrenadas en simulador antes de desplegarlas en hardware.
- Reproduccion de escenas de manipulacion: recrear visualmente tareas como levantar objetos (ejemplo de la tostada en AgiBot World) para analisis cualitativo.
- Prototipado rapido de pipelines de robotica: sustituir capturas reales costosas por renders condicionados durante el desarrollo de un pipeline de percepcion.
- Investigacion en aprendizaje por imitacion: generar pares observacion-accion sinteticos para estudiar tecnicas de domain randomization y adaptacion de dominio.
- Benchmarking de renderizadores: comparar la fidelidad de distintos adaptadores o revisiones del base sobre el mismo proxy y referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion. El adaptador LoRA ocupa 0,3 GB, pero la inferencia depende del modelo base MiniMax-H3, cuyo tamano no se detalla.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el adaptador se carga sobre MiniMax-H3 (revision 42ed227) mediante safetensors; el codigo de inferencia esta en el repositorio de GitHub del proyecto. No se especifican frameworks de servicio (vLLM, TGI, etc.) para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada (no disponible).

## Limitaciones y advertencias

- El adaptador depende de una revision concreta del modelo base (MiniMax-H3 revision 42ed227); usar otra revision puede romper la compatibilidad.
- Es un adaptador especializado en demostraciones roboticas; no es un modelo de proposito general para texto, codigo o razonamiento.
- El checkpoint corresponde al paso 7.000 de un entrenamiento de 158 fotogramas; no se reporta si es el mejor checkpoint ni su curva de convergencia.
- La licencia MiniMax H3 Community License impone restricciones de uso comercial que deben revisarse antes de produccion.
- No se reportan datos sobre sesgos, riesgo de alucinacion visual, fidelidad fisica de los renders ni evaluacion cuantitativa.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta; se trata de un adaptador reciente y poco validado por la comunidad.
- No se especifican requisitos de hardware ni latencias, lo que dificulta planificar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RobbinWang123/demofoundry-h3
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Revision del base: https://huggingface.co/MiniMaxAI/MiniMax-H3/tree/42ed227ee7df40d41602854ae760620d6eb651fe
- Pagina del proyecto: https://robbinw.github.io/DemoFoundry-Web/
- Paper: https://arxiv.org/abs/2611.34671
- Codigo de inferencia: https://github.com/RobbinW/DemoFoundry/tree/main/inference/h3
- Licencia: https://huggingface.co/RobbinWang123/demofoundry-h3/blob/main/LICENSE.model
