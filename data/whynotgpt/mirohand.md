# WhynotGPT/MiroHand

## Resumen

MiroHand 1.0 es un modelo de reconstruccion 3D de manos a partir de video egocentrico, desarrollado por WhynotGPT y publicado en Hugging Face bajo la etiqueta de pipeline `image-to-3d`. El modelo toma fotogramas RGB (y opcionalmente calibracion de camara y mapas de profundidad alineados) y devuelve vertices MANO y 21 articulaciones por mano en el sistema de coordenadas de la camara actual, expresadas en metros. Resuelve el problema de la captura de movimiento de manos en primera persona, un escenario especialmente dificil por la oclusion, el movimiento rapido y las variaciones de iluminacion.

La release actual se apoya en un checkpoint de 260K pasos procedente de una continuacion de entrenamiento sobre diez fuentes de datos. El modelo se distribuye como pesos `safetensors` junto con un tensor de condicionamiento fijo para el codificador Wan, lo que sugiere una arquitectura basada en un modelo de difusion o de flujo con adaptadores LoRA y un patch embedding especifico. El repositorio ocupa aproximadamente 1 GB e incluye tambien el checkpoint anterior de 240K pasos en la raiz.

Es relevante ahora porque combina reconstruccion parametrica MANO con condicionamiento multimodal (RGB, profundidad y calibracion) en un unico modelo, y porque su integracion con el ecosistema Wan permite reutilizar infraestructura de difusion existente. La ausencia de licencia explicita y de datos de benchmarks publicos limita su adopcion en produccion sin una evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con detalle; pesos en formato de difusion/flujo con LoRA y patch embedding de Wan (inferido de la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos `safetensors` sin cuantizar) |
| Idiomas soportados | No disponible (modelo no linguistico; la entrada es visual) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (`mirohand-260k.safetensors`, `mirohand-240k.safetensors`, `caption.safetensors`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de indicar que el modelo se apoya en un codificador Wan con un tensor de condicionamiento fijo (`caption.safetensors`) y que incorpora un LoRA entrenado junto con un patch embedding de Wan. Esto es coherente con un modelo generativo de difusion o de flujo adaptado a la regresion de parametros MANO, aunque no se confirma explicitamente. La salida son vertices MANO y 21 articulaciones por mano en metros, en el marco de la camara.

El checkpoint publicado corresponde a 260K pasos de una continuacion de entrenamiento sobre diez fuentes de datos; el release anterior de 240K pasos sigue disponible en la raiz del repositorio. No se especifican el numero de tokens, la composicion exacta del dataset, ni si hubo RLHF, DPO u otras tecnicas de alineacion. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconstruccion 3D de manos izquierda y derecha a partir de video egocentrico en RGB.
- Uso opcional de calibracion de camara y mapas de profundidad alineados para mejorar la precision.
- Salida de vertices MANO y 21 articulaciones por mano en metros, en el sistema de coordenadas de la camara actual.
- Procesamiento de fotogramas individuales o secuencias (la model card menciona video, aunque no detalla el manejo temporal).
- Integracion con el ecosistema Wan mediante un tensor de condicionamiento fijo.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision general, tool calling ni agentes.

## Casos de uso

- Captura de movimiento de manos en primera persona: el modelo reconstruye ambas manos desde video egocentrico, adecuado para animacion y teleoperacion en entornos donde no hay camaras externas.
- Realidad aumentada y virtual: superponer manos virtuales sobre la imagen de la camara usando los vertices MANO y las articulaciones devueltas en metros.
- Robotica de imitacion: traducir movimientos de manos humanas capturados con camaras montadas en la cabeza a trayectorias para manipuladores, aprovechando la salida en coordenadas de camara.
- Analisis de destreza manual: estudiar la cinematica de las manos en tareas de ensamblaje o cocina grabadas en primera persona para evaluar ergonomia o entrenar politicas.
- Anotacion automatica de datasets: generar etiquetas MANO y articulaciones sobre video egocentrico para entrenar otros modelos, reduciendo el coste de anotacion manual.
- Interaccion persona-ordenador sin mandos: usar la reconstruccion de manos como entrada de gestos en gafas inteligentes o visores, con soporte opcional de profundidad para mayor robustez.
- Postproduccion y VFX: extraer movimiento de manos de metraje en primera persona para integrarlo en pipelines de animacion facial y corporal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 1 GB, pero el consumo real depende del codificador Wan y del resto del pipeline.
- GPU recomendadas: no disponibles; por el uso del codificador Wan, es probable que se requiera una GPU con al menos 8-16 GB de VRAM, pero no se confirma.
- Compatibilidad con GPU de consumo: no confirmada; no se indica que quepa en tarjetas como RTX 3060, 4060 o 4090.
- Opciones de despliegue: el autor enlaza un repositorio de inferencia oficial en GitHub (`mirrorbloom/EgoNet`, rama `mirohand-official-release-1.0`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No se especifica licencia: no hay autorizacion explicita para uso comercial ni para redistribucion, lo que supone un riesgo legal en produccion.
- Los archivos MANO deben obtenerse por separado bajo la licencia de MANO, que restringe el uso comercial; es un requisito adicional fuera del modelo.
- No hay benchmarks publicados: el rendimiento real en precision de vertices y articulaciones es desconocido.
- El modelo esta disenado para video egocentrico; su comportamiento en otras perspectivas o dominios no esta documentado.
- Riesgo de fallo en condiciones de oclusion severa, motion blur o iluminacion adversa, habituales en primera persona, aunque no se cuantifica.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un modelo visual entrenado sobre fuentes no especificadas, pueden existir sesgos no declarados.
- La version 260K se describe como continuacion de entrenamiento; no se detalla que cambios introduce respecto a la 240K ni si corrige regresiones.
- No se documenta el manejo de secuencias largas ni la consistencia temporal entre fotogramas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WhynotGPT/MiroHand
- Codigo de inferencia e instrucciones: https://github.com/mirrorbloom/EgoNet/tree/mirohand-official-release-1.0
- Modelo MANO: https://mano.is.tue.mpg.de/
