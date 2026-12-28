# Richard-ZZZZZ/Photon

## Resumen

Photon es un conjunto de checkpoints preentrenados que modela el vídeo como un flujo continuo de partículas gaussianas espacio-temporales. Lo desarrolla Richard-ZZZZZ (repositorio de código en GitHub bajo Richard-Zhang-AI) y se publica en Hugging Face bajo licencia Apache 2.0. El modelo aborda la representación y la predicción de estados del mundo en vídeo, cubriendo reconstrucción mediante autoencoder (PAE), generación de vídeo condicionada por cámara (PhotonWM), control predictivo (PhotonJEPA) y estimación geométrica y de correspondencias (PhotonReader).

El paquete no es un único modelo de lenguaje, sino una familia de componentes acoplados por una representación común de partículas: autoencoders para secuencias de 17, 33 y 66 fotogramas a 144 × 256, un modelo del mundo bidireccional y otro autorregresivo causal, checkpoints de control por tarea (PushT, Cube, Reacher, TwoRoom) y cabezas de lectura para síntesis de vistas novedosas, profundidad densa, segmentación de objetos en vídeo y seguimiento de puntos. El repositorio ocupa 22,5 GB e incluye comprobaciones SHA-256 de los 64 ficheros de checkpoints y auxiliares.

Su relevancia actual radica en que combina en un mismo marco tareas que habitualmente se resuelven con modelos separados (generación de vídeo, control predictivo y estimación de correspondencias), con una pipeline de descarga y verificación reproducible mediante scripts. La información publicada no detalla el número de parámetros ni la longitud de contexto en tokens, por lo que esos datos figuran como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo del mundo basado en flujos de partículas gaussianas espacio-temporales; autoencoders (PAE), modelo generativo de vídeo condicionado por cámara (PhotonWM) y predictor de control (PhotonJEPA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en tokens; las variantes procesan 17, 33 y 66 fotogramas a resolución 144 × 256 |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`) |
| Idiomas soportados | no disponible (modelo de vídeo e imagen, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pt`) |
| Tamaño del repositorio | 22,5 GB (64 ficheros de checkpoints y auxiliares con SHA-256) |
| Librería | PyTorch |
| Tareas declaradas | world-model, video-generation, particle-flow, predictive-control, novel-view-synthesis, depth-estimation, video-object-segmentation, point-tracking |
| Pipeline de Hugging Face | depth-estimation |

## Arquitectura y entrenamiento

Photon representa el vídeo como un flujo continuo de partículas gaussianas espacio-temporales y organiza el sistema en cuatro bloques. El primero es PAE (Photon Autoencoder), con variantes para 17, 33 y 66 fotogramas a 144 × 256, que reconstruye la secuencia desde esa representación de partículas. El segundo es PhotonWM, un modelo del mundo condicionado por cámara disponible en dos configuraciones: bidireccional de 33 fotogramas (`photonwm_bidir_cam_33f.pt`) y autorregresiva causal de 66 fotogramas (`photonwm_causal_ar_66f.pt`). El tercero es PhotonJEPA, con checkpoints por tarea y por semilla, encoders y adaptadores/cabezas auxiliares para PushT, Cube, Reacher y TwoRoom, y dos contratos de entrenamiento (`contract_a` y `contract_b_longwin`). El cuarto es PhotonReader, con cabezas de lectura para síntesis de vistas novedosas, profundidad densa, segmentación de objetos en vídeo y seguimiento de puntos.

La información disponible no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO, que en cualquier caso no son habituales en modelos de vídeo de este tipo. Los detalles de innovación técnica se reducen a lo declarado en la model card: la formulación de flujo de partículas espacio-temporales, la doble variante bidireccional y causal de PhotonWM, los contratos de ventana larga (`contract_b_longwin`) en PhotonJEPA y la verificación SHA-256 de todos los checkpoints. El código y la metodología completos están en el repositorio de GitHub y en la página del proyecto.

## Capacidades

- Reconstrucción y representación de vídeo mediante autoencoders de partículas gaussianas espacio-temporales (17, 33 y 66 fotogramas a 144 × 256).
- Generación de vídeo condicionada por cámara con PhotonWM, en modo bidireccional (33 fotogramas) y autorregresivo causal (66 fotogramas).
- Control predictivo en entornos simulados para cuatro tareas: PushT, Cube, Reacher y TwoRoom, con checkpoints por tarea, por semilla y adaptadores auxiliares.
- Síntesis de vistas novedosas (novel-view synthesis) desde los lectores entrenados.
- Estimación de profundidad densa.
- Segmentación de objetos en vídeo (VOS).
- Seguimiento de puntos (point tracking).
- Descarga selectiva por componente (`pae`, `wm`, `reader`) o por tarea de control, con verificación de integridad SHA-256.
- No se declaran capacidades de texto, tool calling, razonamiento multi-paso en lenguaje ni soporte multilingüe; el modelo no es un modelo de lenguaje.

## Casos de uso

- Simulación y planificación robótica en laboratorio: PhotonJEPA permite entrenar y evaluar políticas predictivas en entornos de control como PushT (empuje de un cuerpo en 2D), Cube (manipulación en 3D), Reacher (alcance de objetivos) y TwoRoom (navegación entre salas) usando checkpoints separados por tarea y semilla.
- Generación de vídeo condicionado por trayectoria de cámara: PhotonWM en modo bidireccional puede generar secuencias de 33 fotogramas a 144 × 256 dadas las condiciones de cámara, útil para prototipado de planos virtuales y aumentación de datos de vídeo.
- Predicción autorregresiva de larga duración: la variante causal de 66 fotogramas (`photonwm_causal_ar_66f.pt`) sirve para estudiar estabilidad de predicciones extendidas y para rollouts de modelos del mundo, al operar sin acceso a fotogramas futuros.
- Síntesis de vistas novedosas para reconstrucción 3D: el lector `nvs_u3_step8000.pt` genera vistas desde cámaras no observadas a partir de la representación de partículas, aplicable a captura de espacios y reconstrucción de escenas.
- Estimación de profundidad densa en pipelines de percepción: el lector `depth_v6j_head8000.pt` se corresponde con el pipeline declarado `depth-estimation` y permite obtener mapas de profundidad por píxel en secuencias de vídeo.
- Segmentación y seguimiento de objetos en vídeo: `vos_reader_v3_b5_e8.pt` y `track_reader_v2.pt` cubren máscaras de objetos a lo largo del tiempo y seguimiento de puntos, útiles para anotación automática y análisis de movimiento.
- Investigación sobre modelos del mundo: la combinación de PAE, PhotonWM y PhotonJEPA con una representación común de partículas permite comparar decodificación bidireccional frente a causal y evaluar contratos de ventana larga (`contract_b_longwin`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 22,5 GB y está dividido en componentes descargables por separado, por lo que la VRAM necesaria depende del componente seleccionado; la información publicada no detalla la asignación de VRAM por checkpoint.
- No se publican GPU recomendadas ni cifras estimadas de VRAM por cuantización.
- Las variantes principales son `.pt` en formato PyTorch y no se ofrecen conversiones declaradas a GGUF ni otros formatos cuantizados.
- Para ejecutar los lectores de profundidad, segmentación y seguimiento con la cabeza correspondiente se necesita cargar también el autoencoder PAE del que dependen; la model card no indica el desglose de requisitos.
- Opciones de despliegue: la descarga y uso se plantean desde el repositorio de código (`pip install -e .` y `scripts/download_weights.py`); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se informan latencias ni throughput.

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables (por ejemplo, otros modelos del mundo de vídeo o autoencoders de partículas) en la información proporcionada, por lo que no es posible construir una comparativa con cifras verificables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Photon (este modelo) | no disponible | no disponible (17/33/66 fotogramas a 144 × 256) | no disponible | Apache 2.0 | Hugging Face y GitHub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay datos sobre sesgos; al ser un modelo de vídeo entrenado con datos cuyo origen no se detalla, puede heredar sesgos visuales del dataset no especificado.
- Riesgo de alucinación visual: en generación de vídeo condicionada por cámara y en rollouts autorregresivos de 66 fotogramas pueden aparecer inconsistencias geométricas o temporales; la model card no reporta métricas de fidelidad.
- Resolución y duración limitadas: las variantes trabajan a 144 × 256 y en ventanas de 17, 33 o 66 fotogramas, lo que restringe aplicaciones que requieran alta definición o secuencias largas.
- No soporta tareas de lenguaje, instrucciones en texto ni tool calling; no debe evaluarse como modelo multimodal general.
- El alcance del control se limita a cuatro tareas declaradas (PushT, Cube, Reacher, TwoRoom) con checkpoints específicos; no hay evidencia publicada de generalización a otros entornos.
- Licencia Apache 2.0: permite uso comercial, pero deben revisarse las notificaciones de terceros en `THIRD_PARTY_NOTICES.md` del repositorio de código.
- El repositorio presenta 0 descargas y 0 likes en Hugging Face y se creó el 28 de diciembre de 2026, por lo que no hay validación independiente publicada ni evaluaciones de terceros.
- No se publica información sobre el número de parámetros, el dataset de entrenamiento ni la duración del entrenamiento, lo que dificulta la reproducibilidad y la estimación de costes de despliegue.
- La descarga de los 22,5 GB completos requiere espacio en disco y verificación mediante `scripts/verify_release.py`; se recomienda usar la descarga selectiva por componente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Richard-ZZZZZ/Photon
- Código en GitHub: https://github.com/Richard-Zhang-AI/Photon
- Página del proyecto: https://richard-zhang-ai.github.io/Photon-Project/
- Licencia: https://github.com/Richard-Zhang-AI/Photon/blob/main/LICENSE
- Notificaciones de terceros: https://github.com/Richard-Zhang-AI/Photon/blob/main/THIRD_PARTY_NOTICES.md
