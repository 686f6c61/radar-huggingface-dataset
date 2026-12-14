# xiali2000/GuYun-Motion-1.0

## Resumen

GuYun-Motion-1.0 (骨韵) es un adaptador de investigacion para la generacion de movimiento esqueletico 2D editable, desarrollado por el usuario xiali2000. Dado un esqueleto de personaje exportado de Spine 3.8 y una etiqueta de accion, el modelo predice la duracion de la animacion y las pistas locales de hasta 48 huesos en 16 puntos temporales, incluyendo rotacion, traslacion, escala y cizalladura. La salida se puede exportar como JSON de Spine 3.8 o fusionar en un esqueleto nuevo.

El modelo se construye como un adaptador sobre el codificador congelado Google UMT5-XXL, concretamente sobre sus 24 capas Transformer. De los 17.384.961 parametros entrenables publicos, 12.582.912 corresponden a LoRA de rango 32 sobre las proyecciones de query y value; el resto son capas de caracteristicas de entrada, prediccion de pose y duracion. Contando las capas congeladas, el total asciende a 4.648.146.433 parametros, sin incluir la tabla de embeddings independiente.

Es relevante porque aborda un problema poco cubierto en IA generativa open source: la produccion de animacion esqueletica 2D directamente editable en un formato de produccion (Spine), en lugar de video o imagenes. No obstante, el propio autor advierte que el checkpoint es de investigacion y que el movimiento predicho es a menudo mucho menor que el movimiento autorado, con un error de posicion ligeramente peor que mantener la pose de reposo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador sobre codificador UMT5-XXL congelado (24 capas Transformer) con LoRA de rango 32 |
| Parametros totales | 4.648.146.433 (incluyendo capas congeladas, sin tabla de embeddings) |
| Parametros activos | No aplica (no es MoE); 17.384.961 parametros entrenables publicos |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el codificador requiere FP8 escalado) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | MIT (adaptador, codigo y esqueleto de ejemplo); el codificador UMT5-XXL mantiene Apache-2.0 |
| Formato de pesos | safetensors (adaptador de 69,55 MB); codificador externo de 6,74 GB en safetensors FP8 |

## Arquitectura y entrenamiento

La arquitectura consiste en un adaptador personalizado de PyTorch que se apoya en un codificador UMT5-XXL congelado, del que se utilizan 24 capas Transformer. El modelo codifica conjuntamente una instruccion corta, los nombres de hueso, las partes del cuerpo y caracteristicas geometricas, y predice directamente la linea temporal completa de la animacion. La salida abarca hasta 48 huesos en 16 puntos temporales con cuatro canales por hueso (rotacion, traslacion, escala y cizalladura), ademas de la duracion del clip.

El entrenamiento original utilizo 784 clips de 193 esqueletos para entrenamiento y 123 clips de 28 esqueletos para validacion. La metrica de validacion selecciono el paso 360. La evaluacion se realizo sobre 438 clips de 96 esqueletos no vistos, agrupados en 80 familias, y solo se publican metricas agregadas; los resultados por accion estan en `evaluation.json`. No se documenta en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO. El adaptador requiere el codificador FP8 escalado exacto de Comfy-Org (Wan-2.1) y comprueba ambos ficheros contra `config.json` antes de cargar; un cargador estandar de Transformers o PEFT no puede ejecutar esta red por si solo.

## Capacidades

- Generacion de movimiento esqueletico 2D: predice pistas locales de hasta 48 huesos en 16 puntos temporales, con rotacion, traslacion, escala y cizalladura.
- Prediccion de duracion: estima la longitud del clip de animacion junto con las pistas de hueso.
- Exportacion editable: produce JSON compatible con Spine 3.8, fusionable en un esqueleto existente bajo la clave `animations.guyun_<accion>`.
- Acciones soportadas: `jump1`, `jump2`, `victory`, `win_1`, `win_2`, `into`, `show`, `skill0`, `skill1`, `skill2` y `skill4`, cada una mapeada a un prompt corto en chino en `config.json`.
- Perfiles de estilo: el parametro `--profile` (0 o 1) permite comparar dos estilos de proyecto de entrenamiento.
- Mapeo de nombres de hueso: `--roles` permite adaptar huesos de esqueletos no estandar a las categorias del modelo.
- Soporte multilingue limitado: instrucciones en chino e ingles.
- No incluye rigging automatico, skinning ni renderizado desde una imagen plana; tampoco predice cambios de attachment, deformacion de malla, VFX ni pistas de eventos.

## Casos de uso

- Prototipado rapido de animaciones en Spine: un animador puede generar un clip base para acciones como `victory` o `skill1` a partir del esqueleto ya montado y usarlo como punto de partida editable, reduciendo el tiempo de bloqueo inicial antes del pulido manual.
- Estudio de generacion de movimiento esqueletico: investigadores pueden usar el adaptador y el codigo de entrenamiento incluido para experimentar con nuevas caracteristicas de entrada, funciones de perdida o esquemas de representacion de pistas de hueso.
- Fine-tuning sobre un estudio propio: dado que se publican instrucciones de entrenamiento y el formato de datos, un equipo puede reentrenar el adaptador con su propia biblioteca de animaciones y estilo de proyecto.
- Generacion de variantes de accion para pruebas de juego: util para producir clips de relleno en fases tempranas de desarrollo, siempre con revision frame a frame de contactos de pie, escalas invertidas e intersecciones.
- Investigacion sobre representaciones de animacion 2D: el modelo sirve como banco de pruebas para evaluar la prediccion directa de lineas temporales frente a metodos por keyframes o por difusion.
- Educacion y demostraciones tecnicas: el esqueleto de prueba incluido y el GIF de vista previa permiten mostrar el flujo completo de inferencia en CPU o GPU sin material de terceros.

## Benchmarks y rendimiento

Los unicos datos publicados son la evaluacion original del autor, normalizada por la altura de la pose de reposo de cada personaje y medida en el runtime de Spine 3.8 alineando 16 fases de accion. Se toma la mediana de fragmentos dentro de cada clase de accion y luego la media equitativa entre clases.

| Evaluacion original | Error de posicion de hueso (%) | Desplazamiento medio entre muestras adyacentes (%) |
|---|---:|---:|
| Pose de reposo estatica | 14,87 | 0,00 |
| Generacion directa GuYun | 14,94 | 0,81 |
| Movimiento autorado original | 0,00 | 7,54 |

El error medio por accion del modelo es ligeramente peor que mantener la pose de reposo, y el desplazamiento entre muestras es mucho menor que el del movimiento autorado, lo que confirma la escasa amplitud del movimiento generado. El extractor de caracteristicas JSON simplificado publicado no ha sido revalidado de forma independiente sobre el conjunto de personajes anterior. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) por tratarse de un modelo de generacion de movimiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador ocupa 69,55 MB y el codificador externo 6,74 GB en FP8, por lo que se necesita espacio adicional para activaciones.
- GPU recomendadas: no especificadas; se indica compatibilidad con PyTorch CUDA o ROCm con soporte BF16.
- CPU: modo soportado mediante `--device cpu`, que expande las matrices de proyeccion una a una; util para pruebas pero mas lento.
- GPU de consumo: no se confirma que quepa en tarjetas consumer concretas; el codificador de 6,74 GB en FP8 sugiere que una GPU con 8-12 GB de VRAM podria ser suficiente, pero no se documenta.
- Opciones de despliegue: script propio `guyun.py` con PyTorch; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de generacion de movimiento esqueletico 2D editables en el material proporcionado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GuYun-Motion-1.0 | 17,4 M entrenables (4,65 B con congelados) | No disponible | MIT (adaptador) | Hugging Face |
| Alternativas | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El movimiento predicho es a menudo mucho menor que el movimiento autorado; el error medio de posicion por accion es ligeramente peor que mantener la pose de reposo.
- Es un checkpoint de investigacion: el autor recomienda inspeccionar contacto de pies, escalas invertidas, intersecciones y temporizacion antes de usarlo en un juego.
- No predice cambios de attachment, deformacion de malla, VFX ni pistas de eventos.
- No realiza rigging automatico, skinning ni renderizado desde imagen plana; solo acepta JSON exportado de Spine 3.8, no ficheros binarios `.spine`, `.skel` ni imagenes.
- Los esqueletos complejos pueden perder drivers en el limite de 48 huesos.
- Las acciones `walk`, `run` e `idle` no fueron entrenadas en este checkpoint; `--prompt` es experimental.
- El modelo requiere el codificador FP8 escalado exacto de Comfy-Org y no funciona con cargadores estandar de Transformers o PEFT.
- Solo se publican metricas agregadas; no hay evaluacion independiente del extractor de caracteristicas JSON simplificado.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible, aunque al ser un modelo generativo de movimiento puede producir animaciones fisicamente implausibles.
- Licencia MIT para el adaptador y el codigo, pero el codificador UMT5-XXL mantiene Apache-2.0 y debe cumplirse por separado; el repositorio no incluye Spine ni material de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/xiali2000/GuYun-Motion-1.0
- Codificador UMT5-XXL: https://huggingface.co/google/umt5-xxl
- Codificador FP8 escalado (Comfy-Org, Wan-2.1): https://huggingface.co/Comfy-Org/Wan-2.1/blob/d6258323e18f14c60d37899da97ca555f3118259/split_files/text_encoders/umt5_xxl_fp8_e4m3fn_scaled.safetensors
- Guia de entrenamiento: TRAINING.md (incluido en el repositorio)
- Resultados de evaluacion: evaluation.json (incluido en el repositorio)
- Licencia: LICENSE (MIT, incluida en el repositorio)
