# Sri-akshat5/Ageify

## Resumen

Ageify es un paquete de pesos en formato ONNX que implementa un sistema de estimacion y verificacion de edad facial, desarrollado por Akshat Srivastava (Sri-akshat5) como componente de inferencia de la plataforma homonima Ageify, alojada en GitHub. No se trata de un modelo de lenguaje, sino de un conjunto de cinco redes neuronales convolucionales especializadas que se combinan en un pipeline de vision por computador para detectar rostros, alinear puntos faciales y estimar la edad a partir de imagenes o fotogramas de webcam.

El paquete resuelve un problema concreto: ofrecer una alternativa autoalojada y de codigo abierto a los servicios comerciales de verificacion de edad (estimacion de edad por IA para control de acceso a contenido, comercio electronico o plataformas reguladas). Para ello combina un detector facial propio entrenado desde cero sobre WIDER FACE, un modelo de 68 puntos faciales para correccion de inclinacion, un regresor de edad de respaldo basado en ResNet18 entrenado sobre AgeDB y UTKFace, y dos estimadores adicionales de terceros (MiVOLO v2 en ONNX e InsightFace `genderage.onnx`) que actuan como ensemble.

La relevancia actual del paquete radica en su enfoque de ensemble multi-modelo con agregacion ponderada por calidad sobre cinco fotogramas, su empaquetado ligero (0,2 GB) y su integracion directa con un runtime FastAPI. Conviene senalar que el repositorio no registra descargas ni interacciones en Hugging Face en el momento de la consulta, y que la licencia del codigo es Apache-2.0 pero los pesos propios y los de InsightFace quedan sujetos a terminos de uso no comercial o de investigacion derivados de sus datasets de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de CNN: `CustomFaceDetectorCNN`, `CustomLandmarkCNN` (68 puntos), `CustomResNet18Age`, MiVOLO v2 ONNX e InsightFace `genderage.onnx` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no procesa texto; la salida es numerica y categorica) |
| Licencia | Apache-2.0 para codigo y MiVOLO v2 ONNX; pesos propios e InsightFace sujetos a terminos de investigacion/no comercial de WIDER FACE, AgeDB, UTKFace e InsightFace |
| Formato de pesos | ONNX (`.onnx` + ficheros `.onnx.data` asociados) |
| Tamano del repositorio | 0,2 GB |
| Pipeline declarado | `image-classification` |
| Entrada | imagen RGB (rostro completo o fotograma de webcam) |
| Salida | `estimatedAge` (numerico), `ageGroup` (13 categorias), `confidence`, `minimumAge` opcional |

## Arquitectura y entrenamiento

El paquete no es un unico modelo sino un pipeline de cinco componentes. El detector facial `CustomFaceDetectorCNN` se entrena desde cero sobre WIDER FACE para producir una unica caja delimitadora de rostro. El alineador `CustomLandmarkCNN` predice 68 puntos faciales y se usa para corregir el balanceo de la cabeza a partir de las coordenadas oculares antes de la inferencia de edad. El regresor de respaldo `CustomResNet18Age` es una ResNet18 entrenada desde cero sobre AgeDB y UTKFace. A estos se suman dos modelos de terceros: MiVOLO v2 ONNX (`Sam-Apostel/mivolo-v2-age-onnx`, Apache-2.0), que procesa simultaneamente el rostro recortado y el cuerpo completo, y `genderage.onnx` de InsightFace (paquete `buffalo_l`), que actua como estimador secundario para adultos de 12 anos o mas.

El pipeline de inferencia aplica primero puertas de calidad (deteccion de rostro unico, varianza laplaciana para desenfoque, brillo y encuadre), despues alineacion por puntos oculares, y finalmente un ensemble que combina MiVOLO v2 (con test-time augmentation de volteo horizontal) e InsightFace cuando el rostro esta alineado. Sobre webcam se agregan cinco fotogramas mediante mediana ponderada por calidad. No se documenta el numero de tokens ni un proceso de RLHF/DPO, ya que no es un modelo generativo de lenguaje; la innovacion tecnica destacable es el esquema de ensemble con TTA y agregacion multi-fotograma, no la arquitectura de red en si.

## Capacidades

- Deteccion de un unico rostro por imagen con caja delimitadora.
- Alineacion facial mediante 68 puntos de referencia y correccion de inclinacion por nivel de ojos.
- Estimacion de edad numerica (`estimatedAge`) con intervalo de incertidumbre de ±3 a ±5 anos segun la propia model card.
- Clasificacion en 13 grupos de edad: `0-2`, `3-7`, `8-12`, `13-17`, `18-21`, `22-25`, `26-30`, `31-35`, `36-40`, `41-45`, `46-50`, `51-60`, `61+`.
- Verificacion por umbral de edad minima (`minimumAge`) para control de acceso.
- Salida de confianza por prediccion.
- Agregacion multi-fotograma (5 frames) con mediana ponderada por calidad para uso en webcam.
- Puertas de calidad de imagen: deteccion de desenfoque (varianza laplaciana), brillo y encuadre.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje; es exclusivamente vision por computador.

## Casos de uso

- Control de acceso a contenido sensible: el modelo puede verificar si el usuario supera una edad minima (`minimumAge`) antes de mostrar contenido restringido, usando la salida `confidence` para decidir si se requiere verificacion adicional.
- Verificacion de edad en comercio electronico: integrado en el checkout, estima la edad a partir de una selfie o fotograma de webcam y aplica el umbral legal de la categoria de producto (alcohol, tabaco, videojuegos clasificados).
- Onboarding en plataformas reguladas: el pipeline de cinco fotogramas con mediana ponderada reduce el ruido de una unica captura y permite un alta de usuario con estimacion estable en condiciones de iluminacion variables.
- Moderacion de contenido en comunidades: clasificacion por grupos de edad para enrutar cuentas a espacios adecuados (por ejemplo, separar el grupo `13-17` del `18+`) sin almacenar imagenes biometricas, segun declara el autor.
- Investigacion en vision por computador: el paquete sirve como baseline reproducible en ONNX para comparar detectores faciales y regresores de edad sin dependencia de frameworks propietarios.
- Despliegue autoalojado en entornos con requisitos de privacidad: al ejecutarse en ONNX Runtime y no almacenar imagenes, encaja en organizaciones que no pueden enviar biometria a servicios en la nube.
- Kioscos y terminales de acceso fisico: estimacion de edad en tiempo real sobre webcam con el esquema de agregacion de cinco fotogramas para reducir falsos rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MAE (error absoluto medio) en AgeDB, UTKFace ni WIDER FACE, ni comparaciones cuantitativas con otros estimadores de edad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en GPUs de gama baja y en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien es viable en CPU con ONNX Runtime dado el tamano reducido de las redes (ResNet18 y CNN personalizadas).
- Cabe en GPU consumer: si, practicamente en cualquier modelo con al menos 2-4 GB de VRAM; el cuello de botella sera el detector facial y MiVOLO v2, no el regresor de edad.
- Opciones de despliegue: ONNX Runtime (via `onnxruntime` o `onnxruntime-gpu`), servidor FastAPI incluido en el repositorio (`uvicorn app.main:app`), y descarga de pesos mediante `huggingface_hub.snapshot_download`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ageify (este paquete) | Ensemble CNN ONNX para edad facial | no disponible | no aplica | Apache-2.0 (codigo y MiVOLO v2); pesos propios con terminos de investigacion | Hugging Face + GitHub |
| MiVOLO v2 (Sam-Apostel/mivolo-v2-age-onnx) | Estimador de edad rostro + cuerpo | no disponible | no aplica | Apache-2.0 | Hugging Face |
| InsightFace `buffalo_l` (`genderage.onnx`) | Deteccion + edad/genero | no disponible | no aplica | Terminos InsightFace (uso no comercial en modelos preentrenados) | GitHub / paquete InsightFace |
| DeepFace (referencia generica) | Framework con modelos de edad multiples | no disponible | no aplica | MIT (framework); pesos con licencias variables | GitHub / PyPI |

Ageify se diferencia de MiVOLO v2 e InsightFace en que no es un unico modelo sino un orquestador que los combina con deteccion y alineacion propias, ademas de agregacion multi-fotograma. Frente a frameworks como DeepFace, ofrece un pipeline cerrado y ligero con puertas de calidad integradas, a costa de menos flexibilidad para cambiar de backbone.

## Limitaciones y advertencias

- La edad estimada es probabilistica: la propia model card advierte de variaciones de ±3 a ±5 anos segun iluminacion, angulo de camara, vello facial u oclusion.
- No debe usarse como prueba legal de identidad sin verificacion de respaldo; el autor lo indica explicitamente.
- Sesgos potenciales no documentados: los datasets de entrenamiento (WIDER FACE, AgeDB, UTKFace) tienen distribuciones demograficas desiguales, lo que puede producir mayor error en determinados grupos etnicos, edades extremas o condiciones de iluminacion no representadas.
- Riesgo de alucinacion en el sentido de predicciones erroneas con alta confianza: el campo `confidence` no esta calibrado de forma documentada.
- Restricciones de licencia: aunque el codigo y MiVOLO v2 son Apache-2.0, los pesos propios (`face_detection`, `facial_landmarks`, `age_estimation`) y `genderage.onnx` de InsightFace quedan sujetos a terminos de investigacion o no comercial de sus datasets y modelos de origen; el uso comercial requiere revision legal caso por caso.
- El repositorio no registra descargas ni likes en Hugging Face, y las fechas de creacion y actualizacion son futuras (diciembre de 2026), lo que sugiere un paquete recien publicado o con metadatos anomalos; conviene validar su procedencia antes de integrarlo en produccion.
- No se documentan metricas de rendimiento ni validacion externa, por lo que no es posible comparar su precision con alternativas comerciales.
- El pipeline esta pensado para un unico rostro por imagen; no gestiona multitudes ni escenas con varias personas.

## Enlaces

- Hugging Face: https://huggingface.co/Sri-akshat5/Ageify
- Repositorio GitHub: https://github.com/Sri-Akshat5/Ageify
- Perfil GitHub del autor: https://github.com/sri-akshat5
- LinkedIn del autor: https://www.linkedin.com/in/sriakshat5/
- MiVOLO v2 ONNX (modelo base del ensemble): https://huggingface.co/Sam-Apostel/mivolo-v2-age-onnx
- InsightFace (origen de `genderage.onnx`): https://github.com/deepinsight/insightface
