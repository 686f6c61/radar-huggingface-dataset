# zicomg/pi05-piper-wipe-A-step3000

## Resumen

zicomg/pi05-piper-wipe-A-step3000 es un checkpoint de inferencia para robotica derivado de OpenPI π₀.₅ Base, desarrollado por el usuario zicomg. El modelo resuelve una tarea concreta de manipulacion con un brazo robotico Piper: recoger un borrador, limpiar la escritura de una pizarra blanca y devolver el borrador a su posicion. La policy usa tres entradas: una camara RGB cenital, una camara RGB de la muneca izquierda y la propiocepcion del brazo; no emplea observaciones tactiles.

El checkpoint se ha afinado completamente sobre 71 demostraciones reales (31.929 fotogramas alineados a una frecuencia nominal de 20 Hz, medida aproximadamente 18,75 Hz) durante 3.000 actualizaciones de optimizador con batch efectivo de 128 y tasa de aprendizaje maxima de 2e-5. El repositorio ocupa 12,4 GB y contiene pesos en formato Orbax/OCDBT propios de JAX/Flax, junto con los activos de normalizacion de OpenPI.

Es relevante ahora porque ejemplifica el flujo de trabajo actual de robotica con modelos fundacionales de vision-lenguaje-accion (VLA) en codigo abierto: un modelo base preentrenado (π₀.₅) reutilizado mediante fine-tuning de bajo coste con datos recolectados en laboratorio. No obstante, el autor no publica tasas de exito ni metricas de rendimiento en bucle cerrado, y la licencia no esta disponible, lo que limita su evaluacion y uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy VLA derivada de OpenPI π₀.₅ (JAX/Flax, checkpoint Orbax/OCDBT); arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos nativos JAX/Flax; no se mencionan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible (prompt en ingles fijado por la tarea) |
| Licencia | no disponible |
| Formato de pesos | Orbax/OCDBT (estructura de directorio OpenPI JAX/Flax) |

## Arquitectura y entrenamiento

El modelo es un checkpoint de inferencia de OpenPI π₀.₅ Base adaptado a una tarea de manipulacion de brazo unico con el robot Piper. La configuracion de inferencia indicada es `Pi0Config(pi05=True, action_horizon=50)` junto con el adaptador de dos vistas de 7 dimensiones de `LeRobotLiberoDataConfig`, usando `repo_id="piper/wipe_full_v2"`, `prompt_from_task=True` y `extra_delta_transform=True`. El horizonte de accion es de 50 pasos, y la accion propuesta consiste en desplazamientos articulares relativos al estado actual (J1–J6 en radianes) mas un comando absoluto de pinza en metros.

El entrenamiento consistio en fine-tuning completo durante 3.000 actualizaciones de optimizador, con batch efectivo de 128, calentamiento de 500 pasos y tasa de aprendizaje maxima de 2e-5, sobre 71 demostraciones y 31.929 fotogramas alineados. Todas las demostraciones se usaron para entrenamiento, sin particion de validacion indicada. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. Las entradas de imagen se registraron en RGB uint8 HWC a 480 × 640; la vista de muneca derecha debe enmascararse. El prompt fijo de la tarea es "Pick up the eraser, wipe the writing off the whiteboard, and put the eraser back.".

## Capacidades

- Generacion de acciones de manipulacion roboticas de 7 dimensiones (6 articulaciones mas pinza) con un horizonte de 50 pasos.
- Condicionamiento multimodal con dos vistas RGB (cenital y muneca izquierda) mas propiocepcion (posiciones articulares J1–J6 y realimentacion de pinza).
- Condicionamiento por prompt de texto en ingles (prompt fijado por la tarea).
- Ejecucion de una tarea especifica: coger el borrador, limpiar la pizarra y devolver el borrador.
- Salida con desplazamientos articulares relativos al estado actual y comando absoluto de pinza, recuperables como objetivos absolutos de 7 dimensiones aplicando la normalizacion por cuantiles de OpenPI.
- Soporte de tool calling: no aplica (modelo de politica robotica).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (unico prompt en ingles).
- Vision: si (dos camaras RGB); audio y tacto: no (el autor indica explicitamente que no usa observaciones tactiles).

## Casos de uso

- Demostracion de limpieza de pizarra en laboratorio: el modelo ejecuta la secuencia completa coger borrador, frotar la escritura y devolver el borrador, usando las dos vistas RGB para localizar el borrador y la pizarra, con un chunk de accion de 50 pasos.
- Plataforma de investigacion en VLA: sirve como referencia reproducible para evaluar el pipeline OpenPI sobre un brazo Piper real, comparando politicas afinadas con distinto numero de pasos o datos.
- Prototipo de automatizacion de tareas de limpieza en entornos controlados: la policy puede integrarse en una celda de trabajo con pizarra y borrador fijos para medir tiempos de ciclo, siempre que se verifiquen previamente signos y limites de la pinza.
- Generacion de datos sinteticos o ampliacion de datasets: las acciones generadas pueden usarse como propuestas para teleoperacion asistida o para anotar nuevas trayectorias en el mismo dominio.
- Banco de pruebas de fine-tuning: dado que el autor documenta el coste de entrenamiento (3.000 actualizaciones, batch 128, lr 2e-5), es un caso concreto para reproducir experimentos de adaptacion de π₀.₅ a robots de bajo coste.
- Evaluacion de robustez ante cambios de escena: al documentarse diversidad limitada de escena, escritura y posiciones iniciales, el modelo es util como linea base para medir perdida de rendimiento cuando se varian dichos factores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se hace ninguna afirmacion de tasa de exito independiente ni de rendimiento en bucle cerrado para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de pesos ocupa 12,4 GB en formato Orbax/OCDBT sin optimizador, lo que da una cota inferior orientativa del espacio de memoria requerido, pero no se detalla el pico de inferencia.
- GPU recomendadas: no disponible; el autor no especifica GPU. Al requerir JAX/Flax, se recomienda una GPU NVIDIA compatible con JAX, sin modelo concreto indicado.
- Compatibilidad con GPU de consumo: no disponible; no se confirma si cabe en tarjetas como RTX 4090.
- Opciones de despliegue: infraestructura de inferencia de OpenPI en JAX/Flax; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato Orbax/OCDBT no es compatible con esas herramientas tal cual.
- Latencia y throughput: no disponible; solo se documenta la frecuencia de los datos (20 Hz nominal, ~18,75 Hz medida).
- Nota adicional: hay que descargar el repositorio completo conservando la estructura de directorios, ejecutar `sha256sum -c SHA256SUMS` y mantener `params/` junto a `assets/piper/wipe_full_v2/norm_stats.json`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zicomg/pi05-piper-wipe-A-step3000 | Policy VLA (fine-tune de π₀.₅) | no disponible | no disponible | no disponible | no disponible | Hugging Face (repo 12,4 GB) |
| OpenPI π₀.₅ Base | Modelo base VLA | no disponible | no disponible | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Repositorio OpenPI |
| π₀.₅ con adaptador LeRobotLiberoDataConfig | Configuracion/pipeline | no disponible | no disponible | no disponible | no disponible | Codigo de OpenPI |

Solo se dispone de datos del modelo base y del adaptador de pipeline como referencias directas; no hay enlaces ni datos de otros modelos en la informacion proporcionada para comparar aperturas de camaras, horizonte de accion o licencias. Por tanto, la equivalencia cuantitativa con alternativas no esta disponible.

## Limitaciones y advertencias

- Sesgos conocidos: la escena, la escritura y las posiciones iniciales tienen diversidad limitada segun el autor, por lo que la generalizacion fuera de ese dominio no esta caracterizada.
- Riesgo de alucinacion: no aplica en el sentido de texto generativo, pero no hay garantia de exito en la tarea; el autor no publica tasa de exito ni rendimiento en bucle cerrado.
- Limitaciones de entrada: la policy usa solo camara cenital, camara de muneca izquierda y propiocepcion; la vista de muneca derecha debe enmascararse. No usa observaciones tactiles, lo que puede afectar al agarre del borrador.
- Ajuste de la pinza: las demostraciones incluyen objetivos de cierre negativos y la apertura medida difiere de la solicitada durante el agarre; hay que verificar el signo, las unidades y los limites del controlador antes de usar en hardware.
- Restricciones de licencia: no disponible; no se puede confirmar el uso comercial sin informacion adicional del autor.
- Caveats de produccion: es un checkpoint de inferencia sin estado de optimizador, datos de entrenamiento ni logs; el dataset no se distribuye aqui y la normalizacion depende de los activos `assets/piper/wipe_full_v2/norm_stats.json`, que deben mantenerse en la ruta correcta.
- Aviso de seguridad: no se recomienda su ejecucion en robots reales sin controles de parada, validacion de articulaciones y pruebas en entorno aislado.

## Enlaces

- Hugging Face: https://huggingface.co/zicomg/pi05-piper-wipe-A-step3000
- OpenPI (referencia del pipeline JAX/Flax y de `Pi0Config`): no disponible en la informacion proporcionada
- Repositorio de datos `LeRobotLiberoDataConfig` / `piper/wipe_full_v2`: no disponible (el dataset no se distribuye)
- Paper, blog y demo: no disponibles en la informacion proporcionada.
