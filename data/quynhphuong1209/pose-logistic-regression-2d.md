# quynhphuong1209/pose-logistic-regression-2d

## Resumen

RehabMotion Lite 2D (Kinematic LR) es un clasificador de regresión logística publicado por el usuario quynhphuong1209 en Hugging Face, orientado al análisis de ejercicios de rehabilitación de hombro a partir de ventanas de pose 2D. No es un modelo de lenguaje ni una red neuronal profunda: el artefacto `model.safetensors` contiene cuatro tensores F32 (2.660 bytes en disco, 593 valores almacenados), de los cuales 354 son coeficientes logísticos y tres interceptos, y los 236 restantes son la media y la escala de 118 características.

El pipeline declarado es `video-classification`. El modelo recibe ventanas de 16 poses (extraídas con MediaPipe, 33 puntos, convertidas a formato H36M) y las transforma en 118 características cinemáticas para emitir una de tres etiquetas: `FAIL`, `NEAR` o `PASS`, que describen la concordancia con una referencia de ángulos de hombro y codo. El muestreo del pipeline es de 5 Hz (0,2 s por muestra), de modo que cada ventana cubre 3,2 s y avanza 0,8 s.

Su relevancia es acotada y experimental: se presenta explícitamente como "research only", con un cohorte de evaluación de 4 pacientes, 8 vídeos y 863 ventanas en validación leave-one-patient-out (LOPO). La licencia declarada es Apache 2.0, aunque la model card incluye la etiqueta `research-only` y advierte de que las etiquetas provienen de una regla de ángulos sin valoración clínica independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresion logistica sobre 118 caracteristicas cinematicas derivadas de ventanas de 16 poses 2D |
| Parametros totales | 354 coeficientes + 3 interceptos (clasificador); 593 valores almacenados en total, incluyendo 236 valores de media y escala de caracteristicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de 16 poses a 5 Hz (3,2 s), con avance de 0,8 s |
| Tipos de cuantizacion | No disponible (pesos F32) |
| Idiomas soportados | Ingles (etiqueta `en`); el modelo no procesa texto |
| Licencia | Apache 2.0 (con etiqueta `research-only` en la model card) |
| Formato de pesos | safetensors (F32, 2.660 bytes en disco) |

## Arquitectura y entrenamiento

El modelo no emplea un transformer ni una red convolucional: es una regresión logística multinomial entrenada sobre características cinemáticas extraídas de poses 2D. El pipeline completo parte de MediaPipe, que extrae un esqueleto de 33 puntos; esos puntos se convierten al formato H36M mediante `mediapipe_to_h36m`, y cada ventana de 16 poses se transforma en 118 características. Sobre esas características se aplican los coeficientes logísticos almacenados en `model.safetensors`, junto con la normalización (media y escala) incluida en el mismo fichero.

El entrenamiento se realizó sobre el cohorte "Shoulder Rehab Cohort" (4 pacientes, 8 vídeos únicos, 863 ventanas) con validación LOPO. La model card indica que reajustar el modelo desde las ocho grabaciones originales reproduce exactamente los pesos publicados. Las etiquetas de referencia se generaron mediante una regla de ángulos de hombro y codo, sin calificación clínica independiente. Solo los ejercicios Codman y de palo (stick) cuentan con etiquetas de referencia del estudio; para abducción, escalada en pared y rotación externa el Space muestra únicamente medidas descriptivas.

## Capacidades

- Clasificación de ventanas de movimiento en tres clases (`FAIL`, `NEAR`, `PASS`) según la concordancia con una referencia angular de hombro y codo.
- Procesamiento de secuencias de pose 2D extraídas con MediaPipe (33 puntos) convertidas a H36M.
- Extracción de 118 características cinemáticas por ventana de 16 poses a 5 Hz.
- Cálculo de la frecuencia de movimiento a partir de ciclos completos en la línea temporal original, independiente de la velocidad de reproducción.
- Soporte de dos ejercicios con etiquetas de referencia: Codman y ejercicio de palo (`pulley`).
- Medidas descriptivas adicionales en el Space para abducción, escalada en pared y rotación externa (sin etiquetas de referencia).
- Generación de vídeo con esqueleto superpuesto (`*_overlay.mp4`), fotogramas anotados (`*_frames.zip`), CSV y JSON con comparación frente a una referencia angular separada y marcado de discrepancias.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Análisis exploratorio de vídeos de rehabilitación de hombro grabados con móvil: el pipeline `pipeline.py` acepta un MP4 y devuelve predicciones por ventana junto con un vídeo de esqueleto superpuesto y CSV/JSON, útil para investigar la viabilidad de la evaluación automática de ejercicios.
- Prototipado de investigación en reconocimiento de acciones basado en esqueleto: el modelo sirve como línea base ligera (354 coeficientes) para comparar frente a arquitecturas más complejas sobre ventanas de pose 2D.
- Demostración interactiva en el Space RehabMotion Playground: permite cargar un vídeo y observar las probabilidades por ventana del clasificador logístico junto a las medidas angulares, sin infraestructura de GPU.
- Validación reproducible de pipelines de pose: al incluir 16 poses sintéticas de ejemplo (`example-poses.json`) y reproducir los pesos exactamente desde las ocho grabaciones originales, sirve para verificar la cadena MediaPipe → H36M → características → clasificador en CPU.
- Estudio de casos de fallo en clasificación de movimiento: la model card documenta que en Codman la precisión balanceada fue del 32,20 % y que 5 de 5 ventanas `FAIL` se etiquetaron como `PASS`, lo que convierte al modelo en un caso de análisis de errores en sistemas de evaluación de ejercicios.
- Integración en herramientas de fisioterapia como componente de investigación: el pipeline genera ficheros CSV y JSON con banderas de discrepancia frente a una referencia angular, aprovechables para revisión manual por un fisioterapeuta en un entorno de estudio.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Metrica | Valor | Conjunto |
|---|---|---|
| Balanced accuracy media LOPO (%) | 61,63 | Shoulder Rehab Cohort (4 pacientes, 8 videos, 863 ventanas) |
| Balanced accuracy agrupada LOPO (%) | 64,83 | Shoulder Rehab Cohort |
| Accuracy agrupada LOPO (%) | 75,67 | Shoulder Rehab Cohort |
| Macro-F1 agrupado LOPO | 0,6226 | Shoulder Rehab Cohort |
| Balanced accuracy en Codman (%) | 32,20 | Codman (dato de la model card) |

La model card añade que el clasificador etiquetó 5 de 5 ventanas `FAIL` como `PASS` en Codman. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo pesa 2.660 bytes y se ejecuta en CPU sin checkpoints adicionales.
- GPU recomendadas: no requiere GPU. El ejemplo de la model card se ejecuta en CPU.
- Cabe en cualquier GPU consumer (y en CPU), dado el tamaño del clasificador; el coste real está en la extracción de pose con MediaPipe, que también puede ejecutarse en CPU.
- Opciones de despliegue: ejecución directa en Python con `ml2d` (clase `ML2D`) y `pipeline.py`; el repositorio incluye `requirements.txt` y `requirements-pipeline.txt`; existe un Space de Hugging Face (RehabMotion Playground) como demo interactiva. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este artefacto.
- Latencia y throughput: no disponibles. El muestreo del pipeline es de 5 Hz (0,2 s por muestra) y cada ventana cubre 3,2 s con avance de 0,8 s.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada. El autor referencia otro modelo propio, RehabMotion Fusion 3D, pero no se incluyen sus especificaciones ni resultados en los datos disponibles.

| Modelo | Parametros | Contexto/ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RehabMotion Lite 2D | 354 coeficientes + 3 interceptos | 16 poses a 5 Hz (3,2 s) | Balanced accuracy LOPO 61,63 %; accuracy agrupada 75,67 % | Apache 2.0 (`research-only`) | Hugging Face + Space |
| RehabMotion Fusion 3D | No disponible | No disponible | No disponible | No disponible | Hugging Face (referenciado) |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo declarado "research only": las etiquetas provienen de una regla de ángulos sin valoración clínica independiente, por lo que las salidas `FAIL`/`NEAR`/`PASS` no establecen calidad clínica del ejercicio.
- Cohortes muy pequeño: 4 pacientes, 8 vídeos y 863 ventanas en validación LOPO, lo que limita la generalización a otros pacientes, cámaras y condiciones de grabación.
- Rendimiento bajo en Codman: balanced accuracy del 32,20 % y 5 de 5 ventanas `FAIL` clasificadas como `PASS`, un fallo crítico desde el punto de vista de seguridad si se usara como cribado.
- Métricas no verificadas (`verified: false`) en el `model-index`.
- Cobertura funcional limitada: solo Codman y el ejercicio de palo tienen etiquetas de referencia; abducción, escalada en pared y rotación externa solo producen medidas descriptivas.
- Dependencia de MediaPipe para la extracción de pose y de una conversión específica a H36M; errores en la detección de puntos afectan directamente a las 118 características.
- Sensibilidad a la vista 2D: la model card describe una vista fija de cámara y una proyección de ángulo; no se documenta robustez ante cambios de perspectiva, oclusiones o ropa.
- Licencia Apache 2.0 pero con etiqueta `research-only` en la model card: existe ambigüedad sobre el uso comercial y clínico; conviene tratar el artefacto como no apto para producción sanitaria.
- Riesgo de interpretación errónea por parte del usuario final: las etiquetas describen concordancia con una referencia de vídeo, no calidad del ejercicio.
- No apto para tareas de lenguaje, visión general ni agentes; no dispone de tool calling ni capacidades multilingües.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quynhphuong1209/pose-logistic-regression-2d
- Pesos (safetensors): https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/model.safetensors
- Demo interactiva (Space): https://huggingface.co/spaces/quynhphuong1209/RehabMotion-Playground
- Modelo relacionado (RehabMotion Fusion 3D): https://huggingface.co/quynhphuong1209/RehabMotion-Fusion-3D
- Coleccion del autor: https://huggingface.co/collections/quynhphuong1209/shoulder-rehabilitation
- Perfil del autor: https://huggingface.co/quynhphuong1209
- Sitio del proyecto: https://rehab-ai-monitor.com
- Guia tecnica y metodo de revision: GUIDE.md (referenciado en el repositorio; sin URL absoluta en la informacion disponible)
- GIF de demostracion: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/motion.gif
- Diagrama de esqueleto: https://huggingface.co/quynhphuong1209/RehabMotion-Lite-2D/resolve/main/skeleton.png
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
