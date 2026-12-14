# senanurcetin/aptos-retinopathy-grader

## Resumen

APTOS retinopathy grader es un modelo de clasificación de imágenes médicas desarrollado por senanurcetin que asigna un grado de retinopatía diabética (escala ICDRSS de 0 a 4) a fotografías de fondo de ojo en color y emite una decisión de derivación clínica. Se trata de un ensemble de cinco pliegues de EfficientNet-B0 entrenado sobre el conjunto público APTOS-2019 y exportado a ONNX para servir en CPU sin dependencias de PyTorch. El repositorio ocupa 0,1 GB y la licencia es MIT.

El modelo resuelve un problema concreto de cribado: priorizar qué pacientes requieren revisión por un especialista. Su interés técnico no reside en la arquitectura, relativamente convencional, sino en la documentación exhaustiva de su validación externa y de sus fallos, algo poco habitual en modelos publicados en Hugging Face. El autor reporta métricas sobre tres conjuntos (APTOS, IDRiD y Messidor-2) y describe explícitamente los atajos aprendidos y la deriva de calibración entre poblaciones.

La relevancia actual es doble: por un lado, como referencia metodológica de cómo reportar validación externa en imagen médica; por otro, como ejemplo de modelo que no debe desplegarse clínicamente. El propio autor declara que no es un dispositivo médico, no tiene validación clínica ni aprobación regulatoria, y recomienda no usarlo para la atención de ningún paciente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0, ensemble de 5 pliegues |
| Parametros totales | no disponible (EfficientNet-B0 base: ~5,3 M por pliegue) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión original) |
| Idiomas soportados | no aplica (clasificación de imagen, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tarea | Clasificación de imagen (5 clases, ICDRSS 0-4) más flag de derivación |
| Entrada | Fotografía de fondo de ojo en color |
| Dataset de entrenamiento | APTOS-2019 |
| Salida | Grado, flag de derivable, puntuación bruta y dispersión entre pliegues |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un ensemble de cinco clasificadores EfficientNet-B0, uno por pliegue de validación cruzada, entrenados sobre APTOS-2019 para predecir cinco grados de retinopatía diabética según la escala ICDRSS. EfficientNet-B0 es una CNN con escalado compuesto de profundidad, anchura y resolución, de aproximadamente 5,3 millones de parámetros por instancia. La exportación a ONNX se verificó contra los modelos originales de PyTorch: diferencia máxima de puntuación bruta de 3,1e-05 sobre 40 imágenes reservadas y cero discrepancias de grado. El fichero `export.json` del repositorio registra esa comprobación junto con los umbrales y la configuración de preprocesamiento esperada.

No se detalla en la información disponible el número de tokens ni la composición completa del dataset más allá de APTOS-2019, ni si hubo ajuste fino con RLHF o DPO (no aplicable en un clasificador de imagen). La innovación destacable no es arquitectónica sino de proceso: la publicación de la dispersión entre pliegues (`fold_spread`, desviación estándar de las puntuaciones de los cinco modelos) como señal de incertidumbre, y la documentación de un clasificador de control entrenado solo con metadatos de fichero (resolución, relación de aspecto, brillo, tamaño) que alcanza QWK 0,652 en APTOS, demostrando un atajo de adquisición en los datos.

## Capacidades

- Clasificación de retinopatía diabética en cinco grados (ICDRSS 0-4) a partir de fotografías de fondo de ojo en color.
- Emisión de una decisión binaria de derivación clínica (referable / no referable) con puntuación bruta y umbral configurable.
- Cuantificación de incertidumbre mediante la dispersión entre los cinco pliegues del ensemble.
- Servicio en CPU sin GPU, gracias a la exportación ONNX.
- API HTTP con endpoints `POST /predict`, `GET /model-card` y `GET /health`.
- No soporta tool calling, agentes, razonamiento multi-paso, generación de texto, código ni matemáticas: es un clasificador de imagen puro.
- No soporta múltiples idiomas ni modalidades adicionales (audio, vídeo, texto).

## Casos de uso

- Cribado poblacional en investigación: el modelo permite procesar lotes de retinografías y priorizar casos derivables para revisión especializada, con la advertencia de que solo debe emplearse en contextos de estudio y nunca en atención real.
- Evaluación de pipelines de imagen médica: sirve como referencia reproducible para comparar preprocesamiento, calibración y umbrales en un clasificador de fondo de ojo ya entrenado.
- Docencia y formación en validación externa: el repositorio documenta métricas en tres conjuntos y el análisis de atajos, lo que lo convierte en material didáctico sobre deriva de dominio y calibración.
- Despliegue en entornos sin GPU: al ser ONNX y funcionar en CPU, puede integrarse en servicios ligeros o en el navegador mediante el Space de demostración, donde la imagen no sale del dispositivo.
- Investigación sobre incertidumbre: la dispersión entre pliegues permite estudiar estrategias de rechazo o de derivación a revisión humana cuando los pliegues discrepan.
- Prototipado de interfaces clínicas: la API sencilla (grado, flag, puntuación, dispersión) facilita construir demos de triaje sin infraestructura de inferencia compleja.
- Auditoría de sesgos de adquisición: el clasificador de metadatos descrito en la model card puede reutilizarse para detectar atajos de cámara o resolución en otros conjuntos de retinografía.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card:

| Métrica | APTOS test | IDRiD (externo) | Messidor-2 (externo) |
|---|---|---|---|
| QWK | 0,9091 | 0,8045 | 0,4928 |
| ROC AUC (derivable) | 0,983 | 0,984 | 0,819 |
| Sensibilidad (derivable) | 0,956 | 0,885 | 0,328 |
| Especificidad (derivable) | 0,917 | 0,987 | 0,990 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, por no ser aplicables a este modelo.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se sirve en CPU. El repositorio completo ocupa 0,1 GB, por lo que la inferencia cabe holgadamente en memoria RAM convencional.
- GPU recomendadas: no necesarias. Cualquier GPU serviría para acelerar el preprocesamiento, pero el diseño está orientado a CPU.
- Cabe en GPU de consumo: sí, aunque no es el objetivo; también en CPU de instancias gratuitas (el autor sirve una demo en una instancia CPU gratuita de Render).
- Opciones de despliegue: ONNX Runtime en servidor propio, el servidor HTTP incluido en el repositorio, y un Space de Hugging Face que ejecuta la inferencia en el navegador.
- Latencia y throughput: no disponible. El autor advierte que la instancia de demostración en Render duerme cuando está inactiva y la primera petición tras una pausa tarda aproximadamente un minuto.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este modelo se distingue de otros clasificadores de retinopatía publicados por su documentación explícita de validación externa en dos conjuntos independientes (IDRiD y Messidor-2), por la publicación de la dispersión entre pliegues como medida de incertidumbre y por el análisis del atajo de metadatos de adquisición. Frente a modelos con licencias restrictivas, aquí la licencia MIT facilita la reutilización, aunque la ausencia de validación clínica limita su uso a investigación.

| Criterio | APTOS retinopathy grader | Alternativas comparables |
|---|---|---|
| Arquitectura | EfficientNet-B0 x5 (ensemble) | no disponible |
| Parámetros | ~5,3 M por pliegue | no disponible |
| Contexto | no aplica (imagen) | no disponible |
| Validación externa | IDRiD y Messidor-2 documentadas | no disponible |
| Licencia | MIT | no disponible |
| Disponibilidad | ONNX en Hugging Face | no disponible |

## Limitaciones y advertencias

- No es un dispositivo médico: no tiene validación clínica ni aprobación regulatoria; el autor prohíbe explícitamente su uso en la atención de pacientes.
- Enfermedad moderada sin exudados duros se infravalora: en Messidor-2, el 83% de los ojos moderados se clasificaron por debajo del grado 2. El flag de derivación debe leerse como "enfermedad de nivel exudativo o peor".
- Existe un atajo en los datos de entrenamiento: un clasificador basado solo en metadatos de fichero alcanza QWK 0,652 en APTOS sin ver la retina, porque la cámara correlaciona con la prevalencia de enfermedad.
- Las etiquetas son ruidosas: imágenes duplicadas presentan grados contradictorios el 29% de las veces, lo que sitúa la exactitud de una etiqueta individual cerca del 84%.
- El grado deriva en poblaciones nuevas: en IDRiD emitió 8 predicciones de grado 4 donde había 64, comprimiendo la parte alta de la escala; el grado de cinco clases no debe confiarse fuera de la distribución de entrenamiento.
- Calibración deficiente fuera de APTOS: el error de calibración sube de 0,03 en APTOS a 0,12 en IDRiD y 0,15 en Messidor-2; un umbral fijado para sensibilidad 0,90 en APTOS dio 0,82 en IDRiD, y un umbral reajustado en un conjunto externo no transfirió al otro.
- No se ofrece mapa de atención: Grad-CAM se implementó y midió, pero los pliegues discrepan sobre dónde mira el modelo tanto como pesos entrenados y no entrenados, por lo que un mapa de calor resultaría engañoso.
- Diferencia de preprocesamiento: las subidas se preprocesan desde el origen mientras el entrenamiento leyó imágenes cacheadas en JPEG, lo que puede alterar ligeramente las puntuaciones brutas.
- Restricciones de licencia: MIT permite uso comercial, pero las limitaciones clínicas y de validación hacen desaconsejable cualquier aplicación en producción sanitaria.
- Idiomas: no aplica, pero la ausencia de metadatos de idioma refleja que el modelo no produce texto ni interactúa en lenguaje natural.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senanurcetin/aptos-retinopathy-grader
- Repositorio de código y análisis: https://github.com/senanurcetin/APTOS-2019-diabetic-retinopathy
- Demo en navegador (Space): https://huggingface.co/spaces/senanurcetin/aptos-retinopathy-referral
- Demo en servidor (Render): https://aptos-2019-diabetic-retinopathy.onrender.com
- Actualización de investigación de octubre: https://github.com/senanurcetin/APTOS-2019-diabetic-retinopathy/tree/8f1a26f472b9b0f5547e89f220d1ad5c808a703d
- Cuaderno de investigación en Kaggle: https://www.kaggle.com/code/senanuretin/aptos-three-predictions-i-wrote-before-the-data
