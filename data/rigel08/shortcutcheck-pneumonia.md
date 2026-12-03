# rigel08/shortcutcheck-pneumonia

## Resumen

ShortcutCheck es un clasificador de imágenes de radiografía de tórax pediátrica que distingue entre neumonía y normal, desarrollado por el usuario rigel08 como proyecto de investigación sobre atajos espurios (shortcut learning) en modelos médicos. Se trata de una ResNet18 exportada a ONNX con pesos en FP16 (22 MB), entrenada y evaluada sobre el conjunto PneumoniaMNIST de Kermany et al. 2018, con imágenes de 224 × 224 píxeles procedentes de un único hospital de Guangzhou.

El hallazgo central del proyecto no es su rendimiento (0,991 ROC-AUC en la media de 5 semillas sobre 624 imágenes de test), sino la demostración de que el modelo depende de información fuera de los pulmones: al ennegrecer únicamente el borde de la imagen, la especificidad cae de 0,93 a un rango de 0,11 a 0,36 en todas las semillas. Es, por tanto, un modelo didáctico y de auditoría, no una herramienta clínica.

El modelo es relevante ahora como ejemplo reproducible de por qué las métricas agregadas en imagen médica pueden ocultar dependencias no clínicas, y como banco de pruebas para técnicas de evaluación de robustez y atribución (Grad-CAM mediante la salida `layer4`). El autor lo etiqueta explícitamente como modelo de investigación, no como dispositivo médico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ResNet18 (CNN convolucional con conexiones residuales) |
| Parámetros totales | no disponible (ResNet18 estándar, del orden de 11,7 M; no confirmado en la información) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | FP16 (pesos del ONNX); no se documentan otras |
| Idiomas soportados | no aplica (clasificación de imágenes) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`model_fp16.onnx`) y PyTorch checkpoint (`model.pt`) |

## Arquitectura y entrenamiento

La arquitectura es una ResNet18 estándar adaptada a entrada de 3 canales y 224 × 224 píxeles, con dos salidas en el grafo ONNX: `logit` (puntuación de neumonía) y `layer4` (mapas de activación para Grad-CAM). El preprocesado aplica normalización con media y desviación estándar de ImageNet, y la decisión se toma contra un umbral configurable recogido en `config.json`.

El entrenamiento se realizó sobre PneumoniaMNIST / Kermany et al. 2018, un conjunto de radiografías pediátricas de niños de 1 a 5 años procedentes de un único hospital de Guangzhou, redimensionadas a 224 × 224. No se documentan en la información disponible el número de tokens ni la composición detallada del dataset, ni si hubo ajuste fino con RLHF/DPO (no aplicable en un clasificador de visión). La innovación metodológica destacable es la prueba del borde: enmascarar solo el marco de la imagen y medir la caída de especificidad como diagnóstico de dependencia de atajos.

## Capacidades

- Clasificación binaria de radiografía de tórax pediátrica: neumonía frente a normal, con probabilidad calibrada mediante umbral.
- Generación de mapas de activación para interpretabilidad (Grad-CAM) a partir de la salida `layer4`.
- Inferencia en CPU y GPU mediante ONNX Runtime, sin dependencia de frameworks pesados.
- Auditoría de atajos: permite reproducir el experimento de enmascarado de borde y comparar especificidad con y sin él.
- Ejecución en navegador a través de la demo de Hugging Face Spaces.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de imagen puro.

## Casos de uso

- Docencia en aprendizaje automático médico: sirve para ilustrar cómo un modelo con 0,991 ROC-AUC puede basarse en el marco de la imagen en lugar del parénquima pulmonar, usando el script `example.py` que puntúa las dos imágenes de test con y sin borde enmascarado.
- Auditoría de pipelines de imagen médica: integrar la prueba del borde como test de regresión para detectar dependencias espurias antes de desplegar cualquier clasificador de radiografías.
- Investigación en shortcut learning: banco de pruebas reproducible para comparar técnicas de mitigación (enmascarado, aumento de datos, regularización) contra una línea base conocida.
- Desarrollo de herramientas de interpretabilidad: usar la salida `layer4` para generar Grad-CAM y verificar si las activaciones se concentran en regiones clínicamente relevantes.
- Evaluación de robustez entre dominios: el autor cita un modelo hermano (SecondSite) que cae de 0,991 a 0,682 AUC en radiografías de adultos de otro centro, útil como referencia de generalización.
- Prototipado de demos interactivas: el ONNX de 22 MB se ejecuta en el navegador vía Hugging Face Spaces, adecuado para talleres y formación sin infraestructura GPU.
- Validación de pipelines de preprocesado: comprobar que la normalización ImageNet y el redimensionado a 224 × 224 se aplican de forma consistente entre entrenamiento e inferencia.

## Benchmarks y rendimiento

| Métrica | Valor | Condiciones |
|---|---|---|
| ROC-AUC | 0,991 | Media de 5 semillas, 624 imágenes de test |
| Especificidad (imagen completa) | 0,93 | Media de 5 semillas |
| Especificidad (borde enmascarado) | 0,11–0,36 | Rango en todas las semillas |
| ROC-AUC en otro centro (modelo hermano SecondSite) | 0,682 | Radiografías de adultos de otro hospital |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible (no aplicables a un clasificador de imagen). No se documentan métricas de sensibilidad ni F1 en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16; el modelo ONNX ocupa 22 MB en disco.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (A100, H100, RTX 4090, RTX 3060 o inferiores); no requiere GPU dedicada.
- Cabe en GPU de consumo y también en CPU: la inferencia en CPU es viable para imágenes individuales.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), Hugging Face Spaces para demo web, y PyTorch con el checkpoint `model.pt` mediante `build_model()` del repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | ROC-AUC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ShortcutCheck (este) | ResNet18 | no disponible | no aplica | 0,991 (test interno) | CC BY 4.0 | ONNX + PyTorch en HF |
| SecondSite (modelo hermano del autor) | no disponible | no disponible | no aplica | 0,682 (otro centro) | no disponible | citado en la model card |
| Alternativas clínicas tipo CheXNet | DenseNet-121 | no disponible | no aplica | no disponible | no disponible | no disponible en la información |

No se dispone de datos suficientes en la información proporcionada para una comparativa cuantitativa con modelos de clasificación de neumonía de referencia; las cifras de CheXNet y similares no están confirmadas en las fuentes consultadas.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo médico: entrenado y evaluado solo con datos retrospectivos públicos; no debe usarse para diagnóstico ni decisiones de tratamiento.
- Dependencia demostrada de atajos: usa información fuera de los pulmones; enmascarar el borde hace caer la especificidad de 0,93 a 0,11–0,36, por lo que su puntuación no es fiable sin la prueba del borde.
- Sesgo de población y centro: solo niños de 1 a 5 años de un único hospital de Guangzhou; la generalización a adultos u otros centros es dudosa (el modelo hermano cae a 0,682 AUC).
- Riesgo de falsos positivos y negativos no cuantificado en la información disponible: no se documentan sensibilidad ni matrices de confusión.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero la advertencia del autor prohíbe explícitamente el uso clínico; verificar la compatibilidad con normativa sanitaria antes de cualquier despliegue.
- Sin soporte multilingüe ni de texto: no es un modelo de lenguaje y no admite tool calling ni agentes.
- Cualquier uso en producción sanitaria requeriría validación prospectiva multicéntrica, calibración y aprobación regulatoria, ninguna de las cuales está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rigel08/shortcutcheck-pneumonia
- Demo interactiva (incluye prueba del borde): https://huggingface.co/spaces/rigel08/shortcutcheck-pneumonia
- Código y resultados: https://github.com/rigel08/pneumonia-xray-classifier
- Perfil del autor en GitHub: https://github.com/rigel08
- Portafolio del autor: https://rigel08.github.io/portfolio-site/
- Resto de modelos y demos del autor: https://huggingface.co/rigel08
