# quynhphuong1209/2D-Machine-Learning-Computer-Vision

## Resumen

2D-Machine-Learning-Computer-Vision es un modelo de clasificación tabular publicado por quynhphuong1209 (Đinh Lê Quỳnh Phương, Universidad de Salud Pública de Hanói, HUPH) que evalúa ventanas de 16 poses corporales 2D en formato H36M-17 (canales x, y y confianza) y devuelve la probabilidad de tres clases: FAIL, NEAR y PASS. El modelo no es una red neuronal: es una regresión logística multinomial (411 parámetros) sobre un vector de 136 características estandarizadas, por lo que se ejecuta en microsegundos en CPU y es completamente inspeccionable.

Está diseñado como línea base transparente para la evaluación de ejercicios de rehabilitación de hombro (péndulo de Codman y ejercicios con bastón o polea), y se publica junto al modelo 3D del repositorio hermano `3D-Computer-Vision`. Su relevancia es metodológica: demuestra un enfoque clásico y ligero frente a modelos profundos, con resultados débiles (58,0 % de precisión media en validación leave-one-patient-out), por lo que debe tratarse como referencia y no como herramienta clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística multinomial sobre vector de características estandarizado (sin red neuronal) |
| Parametros totales | 411 parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada fija: ventana de 16 poses x 17 articulaciones x 3 canales) |
| Tipos de cuantizacion | No aplica (pesos en precisión estándar, sin cuantización publicada) |
| Idiomas soportados | Inglés (etiquetas y documentación) |
| Licencia | Apache 2.0 (con etiqueta adicional "research-only" en la model card) |
| Formato de pesos | safetensors (acompañado de config.json) |

## Arquitectura y entrenamiento

El modelo transforma cada ventana de 16 poses en 136 características: para cada una de las 17 articulaciones se calculan la media y la desviación estándar de `x*conf` y `y*conf`, más la media y la desviación estándar de la velocidad entre fotogramas consecutivos (17 articulaciones x 2 coordenadas x 4 estadísticas). Las coordenadas se normalizan como `x*2-1` y `(y*2-1)*height/width`, y las articulaciones con confianza inferior a 0,5 se ponen a cero. Sobre ese vector se aplica una regresión logística multinomial con 411 parámetros.

El entrenamiento usó 863 ventanas solapadas procedentes de 8 grabaciones de 4 pacientes (217 FAIL, 79 NEAR, 567 PASS), con grabaciones duplicadas eliminadas. Las etiquetas son proxy, derivadas del sistema de puntuación basado en reglas del estudio, no valoraciones clínicas independientes. No se incluyen imágenes, vídeo ni identificadores de pacientes. Los pesos publicados se ajustaron con los cuatro pacientes, por lo que no existe una puntuación de validación para estos pesos exactos.

## Capacidades

- Clasificación de ventanas temporales de poses 2D en tres clases (FAIL, NEAR, PASS) con probabilidades por clase.
- Extracción automática de características estadísticas (media, desviación estándar y velocidad) a partir de secuencias de poses.
- Inferencia en CPU en microsegundos, con dependencias mínimas (numpy y safetensors; sin pickle, joblib ni scikit-learn).
- Inspección completa de los 411 pesos del modelo, lo que facilita la auditoría y la reproducibilidad.
- No soporta tool calling, agentes, razonamiento multi-paso, visión directa sobre imágenes ni audio.

## Casos de uso

- Línea base en investigación de reconocimiento de acciones basado en esqueleto: sirve para comparar modelos profundos (GCN, transformers de pose) contra un método clásico y transparente en el mismo conjunto de datos.
- Evaluación de ejercicios de rehabilitación de hombro en entorno de laboratorio: el modelo procesa ventanas de 16 poses (unos 3 segundos con paso de muestreo de 6 fotogramas) y devuelve la probabilidad de ejecución correcta, incorrecta o intermedia.
- Prototipado rápido de pipelines de pose 2D: al requerir solo numpy y safetensors, permite validar la cadena completa (estimador de pose, normalización, ventana, clasificación) antes de invertir en modelos más pesados.
- Docencia y formación en machine learning clásico aplicado a visión por computador: el modelo ilustra el ciclo completo de ingeniería de características y regresión logística multinomial con pesos inspeccionables.
- Sistema de alerta temprana en estudios piloto: puede integrarse en un script que detecte ventanas con alta probabilidad de FAIL para revisión manual del investigador.
- Comparación 2D frente a 3D: al existir un modelo hermano en 3D, permite cuantificar la ganancia de usar coordenadas tridimensionales en la misma tarea de clasificación.

## Benchmarks y rendimiento

Evaluación leave-one-patient-out sobre 863 ventanas (hiperparámetros fijados de antemano, cada paciente excluido una vez):

| Paciente excluido | Ventanas | Accuracy % | Balanced accuracy % | Macro-F1 |
|---|---:|---:|---:|---:|
| P1 | 209 | 60,3 | 47,5 | 0,450 |
| P2 | 154 | 35,7 | 37,6 | 0,307 |
| P3 | 262 | 65,3 | 52,9 | 0,508 |
| P4 | 238 | 70,6 | 38,9 | 0,440 |
| Media | | 58,0 | 44,2 | No disponible |

Una predicción constante obtiene un 33,3 % de balanced accuracy. El modelo supera ese valor, pero el rendimiento es débil e inestable entre pacientes y claramente inferior al modelo 3D en la misma tarea. No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el modelo ocupa unos pocos kilobytes (411 parámetros).
- GPU recomendadas: ninguna; está pensado para ejecutarse en CPU.
- Cabe en cualquier GPU consumer y en cualquier CPU moderna, incluidos dispositivos embebidos.
- Opciones de despliegue: inferencia directa en Python con numpy y safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de regresión logística).
- Latencia y throughput: microsegundos por ventana en CPU según la model card; no se publican cifras exactas de throughput.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto/entrada | Rendimiento | Licencia |
|---|---|---|---|---|---|
| 2D-Machine-Learning-Computer-Vision | Regresión logística multinomial | 411 | Ventana fija de 16 poses x 17 articulaciones | 58,0 % accuracy media (LOPO) | Apache 2.0 (research-only) |
| 3D-Computer-Vision (repositorio hermano) | No disponible | No disponible | No disponible | Superior al modelo 2D según la model card | No disponible |
| Modelos de GCN o transformers de esqueleto | Redes profundas | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos detallados de los modelos alternativos en la información proporcionada; la única comparación explícita es la del modelo 3D hermano, que supera a este 2D en la misma tarea.

## Limitaciones y advertencias

- Uso exclusivamente de investigación; no es un dispositivo médico y no debe emplearse para diagnóstico, feedback al paciente ni decisiones de tratamiento.
- Entrenado con solo 4 pacientes, 2 ejercicios y una única configuración de cámara; la generalización es muy limitada.
- Etiquetas desequilibradas (217 FAIL, 79 NEAR, 567 PASS) y derivadas de reglas, no de valoraciones clínicas independientes.
- Rendimiento débil e inestable entre pacientes (balanced accuracy entre 37,6 % y 52,9 %).
- Predice una etiqueta por ventana de 16 poses (unos 3 segundos con paso de muestreo de 6 fotogramas), no por fotograma.
- Los pesos publicados se ajustaron con los cuatro pacientes, por lo que no hay métrica de validación para estos pesos exactos.
- La licencia Apache 2.0 convive con la etiqueta "research-only" de la model card, lo que genera ambigüedad sobre el uso comercial.
- Depende de la calidad del estimador de pose externo que genere las coordenadas 2D de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/quynhphuong1209/2D-Machine-Learning-Computer-Vision
- Repositorio hermano mencionado: `3D-Computer-Vision` (no se proporciona URL)
- Resultado de búsqueda web sin relación con el modelo: https://games.dailymail.co.uk/games/bridge
