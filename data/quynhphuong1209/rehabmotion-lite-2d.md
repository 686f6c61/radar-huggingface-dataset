# quynhphuong1209/RehabMotion-Lite-2D

## Resumen

RehabMotion-Lite-2D es un clasificador ligero de calidad de movimiento para ejercicios de rehabilitación de hombro, desarrollado por el usuario quynhphuong1209. A diferencia de la mayoría de modelos publicados en Hugging Face, no es una red neuronal profunda: es una regresión logística multinomial (354 coeficientes y tres interceptores) que opera sobre 118 características cinemáticas extraídas de ventanas de 16 poses 2D. El artefacto completo en `model.safetensors` ocupa 2.660 bytes en F32, con 593 valores almacenados (354 coeficientes, tres interceptores y 236 valores de media y escala de las características).

El modelo resuelve un problema muy concreto: estimar si un ejercicio de hombro grabado con un móvil se ajusta a una referencia de ángulos de hombro y codo, devolviendo las etiquetas `FAIL`, `NEAR` o `PASS` por ventana. Se apoya en poses 2D convertidas al formato H36M desde MediaPipe y en un pipeline de muestreo a 5 Hz (ventanas de 3,2 s con avance de 0,8 s). Es relevante como ejemplo de enfoque "lite" para análisis de movimiento en el borde, con requisitos de cómputo mínimos y ejecución en CPU sin checkpoints adicionales.

El alcance es deliberadamente limitado: el autor lo etiqueta como `research-only`, los resultados se obtuvieron con solo cuatro pacientes y ocho vídeos (863 ventanas) en validación leave-one-patient-out, y las etiquetas provienen de una regla angular sin valoración clínica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica multinomial sobre 118 caracteristicas cinematicas extraidas de ventanas de 16 poses 2D (H36M) |
| Parametros totales | 357 parametros de clasificador (354 coeficientes + 3 interceptores); 593 valores almacenados en total incluyendo media y escala de las 118 caracteristicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses a 5 Hz (3,2 s) con avance de 4 muestras (0,8 s) |
| Tipos de cuantizacion | F32 (unico formato publicado; 2.660 bytes en disco) |
| Idiomas soportados | Ingles (etiquetas y documentacion) |
| Licencia | Apache 2.0 (con etiqueta adicional `research-only` en la model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo no emplea un transformer ni una red convolucional: es un clasificador lineal (regresion logistica multinomial) que recibe 118 características cinemáticas calculadas a partir de cada ventana de 16 poses 2D. El pipeline de entrada convierte poses de MediaPipe al espacio H36M mediante `mediapipe_to_h36m`, y el clasificador devuelve una de tres etiquetas (`FAIL`, `NEAR`, `PASS`) por ventana. El muestreo se realiza a 5 Hz (0,2 s por muestra), de modo que cada ventana cubre 3,2 s y avanza 0,8 s. La frecuencia de movimiento se calcula por separado a partir de ciclos completos en la línea temporal original, de forma que la velocidad de reproducción no la altera.

El entrenamiento se evaluó con validación leave-one-patient-out (LOPO) sobre una cohorte de cuatro pacientes, ocho vídeos únicos y 863 ventanas. Las etiquetas de referencia se generaron mediante una regla angular sobre hombro y codo, sin valoración clínica independiente. El repositorio incluye 16 poses sintéticas de ejemplo (`example-poses.json`) del ejercicio de elevación de bastón, que permiten ejecutar el clasificador en CPU sin checkpoints adicionales. No se documentan en la información disponible detalles sobre el número de épocas, la composición exacta del conjunto de entrenamiento ni técnicas de regularización más allá de la propia naturaleza lineal del modelo.

## Capacidades

- Clasificación de ventanas de movimiento de hombro en tres clases: `FAIL`, `NEAR` y `PASS`, describiendo la concordancia con una referencia de vídeo.
- Análisis de poses 2D convertidas desde MediaPipe al formato H36M mediante la utilidad `mediapipe_to_h36m`.
- Extracción de 118 características cinemáticas por ventana de 16 poses.
- Ejecución en CPU sin dependencias de checkpoints adicionales, con un artefacto de 2.660 bytes.
- Pipeline de vídeo incluido (`pipeline.py`) que procesa un vídeo de ejercicio, compara la predicción 2D con una referencia angular separada y marca discrepancias en CSV y JSON.
- Medidas descriptivas adicionales en el Space para abducción, escalada en pared y rotación externa.
- Soporte de ejercicios Codman y de bastón (pulley), los únicos con etiquetas de referencia del estudio.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Monitorización doméstica de ejercicios de hombro: el modelo procesa vídeos grabados con un móvil y devuelve etiquetas por ventana de 3,2 s, lo que permite generar informes de adherencia y concordancia con una referencia angular en un entorno de bajo coste computacional.
- Investigación en reconocimiento de acciones basado en esqueleto: sirve como línea base reproducible (regresión logística sobre 118 características) para comparar con modelos más complejos en tareas de clasificación de calidad de movimiento.
- Evaluación de pipelines de pose 2D: al incluir `mediapipe_to_h36m` y un pipeline de vídeo con comparación frente a una referencia angular, es útil para validar la cadena de extracción de poses antes de invertir en modelos mayores.
- Prototipado en el borde: con 2.660 bytes de pesos y ejecución en CPU, puede integrarse en aplicaciones móviles o dispositivos con recursos muy limitados para prefiltrar ventanas de movimiento antes de un análisis más costoso.
- Docencia y divulgación en biomecánica computacional: el ejemplo de 16 poses sintéticas y el Space interactivo permiten ilustrar el flujo completo pose 2D → características → clasificación sin infraestructura de GPU.
- Detección de discrepancias en anotación: el pipeline marca desacuerdos entre la predicción 2D y la referencia angular, lo que puede usarse para revisar manualmente ventanas dudosas en estudios de rehabilitación.
- Comparación con RehabMotion Fusion 3D: el autor publica una variante 3D del mismo proyecto, por lo que Lite 2D sirve como referencia ligera frente a la versión fusionada en 3D.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy media por fold (LOPO) | 61,63 % | Cohorte de hombro (4 pacientes, 8 vídeos, 863 ventanas) |
| Balanced accuracy agrupada (LOPO) | 64,83 % | Cohorte de hombro (4 pacientes, 8 vídeos, 863 ventanas) |
| Accuracy agrupada (LOPO) | 75,67 % | Cohorte de hombro (4 pacientes, 8 vídeos, 863 ventanas) |
| Macro-F1 agrupado (LOPO) | 0,6226 | Cohorte de hombro (4 pacientes, 8 vídeos, 863 ventanas) |

La model card añade un dato cualitativo relevante: en el ejercicio Codman la balanced accuracy fue del 32,20 % y el clasificador etiquetó 5 de 5 ventanas `FAIL` como `PASS`. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: prácticamente nula; el artefacto de pesos ocupa 2.660 bytes y el ejemplo de la model card se ejecuta en CPU sin checkpoints adicionales.
- GPU recomendadas: no se requiere GPU; cualquier CPU es suficiente para el clasificador. El coste real está en la extracción de poses 2D con MediaPipe, que también puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU; no se necesita VRAM dedicada.
- Opciones de despliegue: ejecución directa en Python con el módulo `ml2d` incluido en el repositorio; pipeline de vídeo con `pipeline.py`; Space interactivo en Hugging Face (Shoulder Motion Lab). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. El muestreo del Space es de 5 Hz (0,2 s por muestra), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados frente a otros modelos de la misma categoría en la información proporcionada. Como referencia interna del mismo autor existe RehabMotion Fusion 3D, una variante 3D del proyecto, pero no se han facilitado sus especificaciones ni resultados para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion-Lite-2D | 357 parametros de clasificador (593 valores almacenados) | Ventana de 16 poses a 5 Hz (3,2 s) | Balanced accuracy LOPO 61,63 % (media por fold) | Apache 2.0 (research-only) | Hugging Face |
| RehabMotion Fusion 3D | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Etiqueta `research-only` en la model card: el modelo no está pensado para uso clínico ni para producción sanitaria.
- Las etiquetas de referencia provienen de una regla angular sobre hombro y codo, sin valoración clínica independiente; las etiquetas `FAIL`, `NEAR` y `PASS` describen concordancia con un vídeo de referencia, no calidad clínica del ejercicio.
- Cohorte muy pequeña: cuatro pacientes, ocho vídeos únicos y 863 ventanas en validación LOPO, lo que limita la generalización a otras personas, cámaras y condiciones.
- Rendimiento desigual por ejercicio: balanced accuracy del 32,20 % en Codman, con 5 de 5 ventanas `FAIL` clasificadas como `PASS`; solo Codman y el ejercicio de bastón tienen etiquetas de referencia del estudio.
- Riesgo de falsos negativos en la detección de ejecución incorrecta, especialmente en Codman, donde el modelo confunde `FAIL` con `PASS`.
- Dependencia de la calidad de la pose 2D extraída con MediaPipe: oclusiones, ángulos de cámara desfavorables o ropa que dificulte el tracking degradan las características de entrada.
- El modelo solo maneja inglés en su documentación y etiquetas; no es multilingüe ni genera texto.
- La licencia Apache 2.0 permite uso comercial, pero la etiqueta `research-only` de la model card introduce una advertencia de alcance que conviene respetar en despliegues reales.
- No se han publicado tiempos de inferencia ni evaluaciones en conjuntos externos independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D
- Pesos: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Shoulder Motion Lab): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Variante 3D (RehabMotion Fusion 3D): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Coleccion del proyecto: https://huggingface.co/collections/quynhphuong1209/shoulder-rehabilitation
- Web del proyecto: https://rehab-ai-monitor.com
- Guia tecnica y metodo de revision: GUIDE.md (en el repositorio del modelo)
- Configuracion y evaluacion: config.json (en el repositorio del modelo)
- Poses de ejemplo: example-poses.json (en el repositorio del modelo)
- GIF de movimiento: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Perfil del autor: https://huggingface.co/quynhphuong1209
- Hilo de soporte de proveedor: https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/14324
