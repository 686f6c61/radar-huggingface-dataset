# Sph3inxz/faintline

## Resumen

Faintline es un modelo pequeño (380.658 parámetros) desarrollado por el usuario Sph3inxz que actúa como "world model" para la búsqueda de objetos transneptunianos en imágenes de la misión TESS (Transiting Exoplanet Survey Satellite) de la NASA. El problema que aborda es la detección de objetos del Sistema Solar exterior demasiado tenues para ser visibles en una sola imagen: el modelo predice el ruido residual por píxel y una medida de confianza que permite combinar ("stackear") muchas imágenes a lo largo de órbitas reales, mejorando la relación señal-ruido respecto al método PCA clásico.

La arquitectura es híbrida: una red convolucional pequeña procesa el campo estelar y un transformer modela el estado del telescopio a lo largo del tiempo. Antes de entrenar, el modelo reproduce exactamente el resultado de PCA, de modo que cualquier mejora es ganancia neta sobre esa línea base. Se publican dos checkpoints, cada uno entrenado dejando fuera un campo de cielo concreto (Sector 13 y Sector 18, cámara 1, CCD 4), y el cargador rechaza evaluar sobre campos que el modelo haya visto durante el entrenamiento.

Es relevante ahora porque demuestra que un modelo minúsculo y entrenado con pérdida orientada directamente a la tarea final (fuerza de detección tras el pipeline completo de limpieza, ponderación, desplazamiento y suma) puede superar a un método estadístico clásico en un problema astronómico real, con ganancias medidas de entre +0,19 y +0,41 magnitudes en el límite de detección al 50 % a 6,5σ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: red convolucional (campo estelar) + transformer (estado del telescopio en el tiempo) |
| Parametros totales | 380.658 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana temporal sobre cubos de medias TESS de 2 horas) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo combina dos módulos: una red convolucional pequeña que lee el campo estelar de cada parche de imagen TESS y un transformer que procesa la evolución temporal del estado del telescopio. La salida son dos cantidades por píxel: la predicción del ruido residual y una ponderación de confianza para ese píxel. La inicialización está construida de forma que, antes de entrenar, el modelo reproduce exactamente el resultado del método PCA, por lo que toda ganancia es atribuible al aprendizaje.

La función de pérdida no es un error de reconstrucción al uso, sino la fuerza de detección de objetos simulados tras ejecutar el pipeline completo de búsqueda: limpieza, ponderación, desplazamiento y suma a lo largo de órbitas reales. Los objetos simulados se inyectan sobre las imágenes crudas, lo que hace que el modelo aprenda directamente el objetivo final de la tarea. Cada checkpoint se entrenó durante 1.000 pasos con una única semilla. Los datos de entrenamiento son cubos de medias de 2 horas construidos a partir del archivo público de TESS mediante `scripts/build_cubes.py`. No se indica el número total de tokens ni la composición detallada del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Predicción de ruido residual por píxel en imágenes TESS de 2 horas de integración.
- Estimación de una ponderación de confianza por píxel para el apilado (stacking) de imágenes.
- Mejora de la relación señal-ruido en búsquedas ciegas de objetos transneptunianos al combinar múltiples imágenes a lo largo de órbitas reales.
- Evaluación generalizable a campos de cielo no vistos, con control explícito en el cargador (`unseen`) para impedir fugas de datos de entrenamiento.
- Integración con el pipeline de búsqueda del repositorio (`scripts/blind_search.py --arm world`).
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión general, tool calling ni agentes.

## Casos de uso

- Búsqueda ciega de objetos transneptunianos en datos públicos de TESS: se construyen cubos de medias de 2 horas con `scripts/build_cubes.py` y se ejecuta `scripts/blind_search.py --arm world --checkpoint <ruta>`, usando el modelo para ponderar los píxeles antes del apilado orbital; es adecuado porque la pérdida se optimizó directamente para la fuerza de detección tras ese pipeline.
- Validación de pipelines de detección astronómica: el modelo sirve como referencia de línea base frente a PCA, permitiendo medir ganancias en magnitudes de detección con objetos simulados inyectados en imágenes crudas.
- Procesado de campos muy poblados (Sector 13, cámara 1, CCD 4): el checkpoint `world_tess-s013-c1-4.safetensors` está entrenado excluyendo ese campo, por lo que es el adecuado para evaluar en regiones de alta densidad estelar donde el ruido de fondo es más complejo.
- Evaluación sobre campos no vistos fuera de los sectores 7, 13, 18 y 19: cualquiera de los dos checkpoints puede emplearse, ya que el modelo no ha visto esos campos durante el entrenamiento.
- Reproducción de resultados de investigación: el repositorio y los checkpoints permiten replicar la comparativa frente a PCA con 600 objetos simulados por campo y el umbral de 6,5σ.
- Exploración interactiva de resultados: el repositorio incluye un explorador 3D que puede alimentarse con las salidas del modelo para inspeccionar detecciones y órbitas.

## Benchmarks y rendimiento

Búsqueda ciega sobre el campo dejado fuera, con 600 objetos simulados por campo. La métrica es la magnitud TESS a la que se detecta el 50 % de los objetos a 6,5σ (mayor es más tenue, por tanto mejor).

| Campo | PCA | Este modelo | Ganancia (intervalo 95 %) | Falsas alarmas, PCA / modelo |
|---|---|---|---|---|
| Sector 13 | 19,91 | 20,32 | +0,41 (0,31 a 0,52) | 0 / 0 |
| Sector 18 | 20,91 | 21,09 | +0,19 (0,14 a 0,26) | 1 / 0 |

Con ambos métodos ajustados al mismo número de falsas alarmas, la ganancia conjunta sobre los dos campos es de +0,28 magnitudes (intervalo 0,22 a 0,34).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 380.658 parámetros el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer, aunque no se publica una cifra concreta.
- GPU recomendadas: no se especifican modelos concretos; el ejemplo de la model card usa `device="cuda"`.
- Cabe en GPU consumer: sí, por tamaño de parámetros (menos de 1 MB en precisión estándar), aunque no se detalla el consumo real con los cubos de datos.
- Opciones de despliegue: carga mediante la librería propia `faintline` (`load_world`) y ejecución con `scripts/blind_search.py`; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Faintline (este modelo) | Híbrido CNN + transformer para predicción de ruido en TESS | 380.658 | no disponible | +0,28 mag sobre PCA en búsqueda ciega | no disponible | Hugging Face + GitHub |
| PCA (línea base) | Método estadístico clásico | no aplica | no aplica | Referencia (0 mag de ganancia) | no aplica | Implementado en el repositorio |
| Otros modelos de denoising astronómico | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada otros modelos comparables de la misma categoría (world models para denoising de imágenes TESS orientados a detección de objetos transneptunianos).

## Limitaciones y advertencias

- Cada checkpoint debe evaluarse únicamente sobre el campo indicado en su nombre; el cargador rechaza campos de entrenamiento si se pasa `unseen`, pero el usuario debe respetar la restricción.
- Entrenamiento muy corto (1.000 pasos) y con una sola semilla, lo que limita la caracterización de la varianza entre ejecuciones.
- Los resultados se basan en objetos simulados inyectados en imágenes crudas; el rendimiento sobre objetos reales no está cuantificado en la información disponible.
- Licencia no especificada: no hay garantía de uso comercial ni de redistribución.
- No se documentan sesgos, riesgos de alucinación ni limitaciones idiomáticas porque no es un modelo de lenguaje.
- No se publican requisitos de hardware, latencias ni cifras de cuantización, lo que dificulta planificar despliegues en producción.
- El modelo depende de un repositorio de código externo (`github.com/Sph3inz/Faintline`) y de scripts concretos (`build_cubes.py`, `blind_search.py`) para su uso completo.

## Enlaces

- Hugging Face: https://huggingface.co/Sph3inxz/faintline
- Repositorio de código, método y explorador 3D: https://github.com/Sph3inz/Faintline
