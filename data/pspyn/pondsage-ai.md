# pspyn/PondSage-AI

## Resumen

PondSage-AI es un clasificador tabular de scikit-learn publicado por el autor pspyn como parte de un flujo de trabajo de registros acuícolas orientado a la evidencia. El artefacto liberado predice una etiqueta binaria histórica (`Is WQ in range?`) procedente del programa Alliance for Responsible Aquaculture de Fish Welfare Initiative, a partir de variables de calidad del agua de estanques. No es un modelo de lenguaje ni un sistema multimodal: es un clasificador RandomForest serializado con joblib.

El modelo se distribuye bajo licencia CC BY 4.0 con un objetivo estrictamente de investigación. Su relevancia radica en que documenta de forma reproducible métricas de evaluación sobre un conjunto de test agrupado por estanque (98,11 % de exactitud, 97,09 % de exactitud balanceada y 0,9692 de macro-F1), así como una comparación explícita con líneas base (macro-F1 de 0,4478 para la línea base mayoritaria y 0,7081 para regresión logística). El autor advierte de que estas cifras miden la reproducción de una etiqueta operativa específica del programa, no la salud real de los peces ni la seguridad universal del agua.

El repositorio también documenta que no se ha producido ningún modelo de lenguaje ajustado ni checkpoint LoRA: una ejecución previa de Adaption Adaptive Data fue rechazada para fine-tuning tras una auditoría que detectó respuestas que omitían o contradecían las etiquetas fuente. El único modelo entrenado y liberado es el clasificador RandomForest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RandomForest (scikit-learn), clasificacion tabular |
| Parametros totales | no disponible (el repo ocupa 0.0 GB y no se detalla el numero de arboles ni de nodos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo secuencial; la entrada es una fila tabular) |
| Tipos de cuantizacion | no aplica (artefacto joblib de scikit-learn) |
| Idiomas soportados | en, kn (segun metadatos del repositorio); las etiquetas y documentacion estan en ingles |
| Licencia | CC BY 4.0 |
| Formato de pesos | joblib (artefacto scikit-learn en `fwi-range-classifier/`) |

## Arquitectura y entrenamiento

El modelo es un clasificador RandomForest de scikit-learn serializado con joblib, orientado a clasificación tabular sobre variables de calidad del agua. El directorio `fwi-range-classifier/` incluye el artefacto entrenado, métricas de evaluación completas, una pequeña muestra de entrada y un script de predicción reproducible. El objetivo que predice es únicamente la etiqueta histórica `Is WQ in range?` registrada por el programa Alliance for Responsible Aquaculture de Fish Welfare Initiative. No hay información disponible sobre número de árboles, profundidad máxima, número exacto de características, hiperparámetros ni procesos de validación cruzada más allá de la partición de test agrupada por estanque.

Los datos derivan del conjunto FWI Farm Data — India, bajo CC BY 4.0, con el dataset retractado de Nellore excluido explícitamente. La procedencia y el preprocesado se documentan en `docs/FWI_DATASET_CARD.md` del repositorio del proyecto, según la model card. No se indica uso de RLHF, DPO ni técnicas de ajuste por preferencias; el autor confirma que no existe un LLM ajustado ni un checkpoint LoRA, después de que una ejecución de Adaption Adaptive Data completara 7.833 de 7.833 filas pero con puntuación del proveedor descendente de 9,0 a 8,6 (-4,4 %) y anomalías detectadas por auditoría.

## Capacidades

- Clasificación binaria tabular de la etiqueta `Is WQ in range?` a partir de registros de calidad del agua de estanques acuícolas.
- Predicción reproducible mediante script incluido en `fwi-range-classifier/`, con muestra de entrada reducida para validación local.
- Evaluación documentada con métricas de exactitud, exactitud balanceada y macro-F1 sobre test agrupado por estanque.
- Comparación incorporada con líneas base (mayoritaria y regresión logística) para contextualizar el rendimiento.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto.
- No soporta visión, audio ni capacidades multimodales.
- No es un agente ni tiene modo de pensamiento ni etiquetas think.
- Uso multilingüe limitado: los metadatos declaran `en` y `kn`, pero el modelo opera sobre características numéricas tabulares y la documentación está en inglés; no traduce ni genera texto.

## Casos de uso

- Reproducción de métricas de investigación: ejecutar el script incluido sobre la muestra y el test agrupado para verificar las cifras publicadas (98,11 % de exactitud, 0,9692 de macro-F1) antes de citarlas en trabajos o evaluaciones internas.
- Auditoría de un flujo de registros acuícolas: usar el clasificador como línea base programática sobre datos históricos del programa FWI para detectar diferencias entre la etiqueta operativa registrada y la predicción del modelo.
- Estudio de deriva de etiquetas: comparar la predicción del clasificador con etiquetas actuales de nuevos lotes de estanques para evaluar si la definición operativa de `Is WQ in range?` ha cambiado con el tiempo.
- Enseñanza de buenas prácticas de evaluación agrupada: el repositorio sirve como ejemplo reproducible de validación con partición por estanque, incluyendo línea base mayoritaria y regresión logística como referencias.
- Investigación sobre reproducibilidad en acuicultura: documentar procedencia de datos (FWI Farm Data — India, exclusión de Nellore retractado) y trazar preprocesado en `FWI_DATASET_CARD.md` para estudios comparativos.
- Base para desarrollos posteriores supervisados por expertos: el artefacto puede servir como punto de partida para proyectos que requieran revisión experta y validación prospectiva en campo antes de cualquier uso operativo, siempre que se respete la prohibición de disparar intervenciones en granja.
- Referencia metodológica para rechazo de datos sintéticos: la auditoría de la ejecución Adaption (7.833 filas, caída de 9,0 a 8,6) puede citarse como caso práctico de control de calidad antes de fine-tuning de modelos de lenguaje.

## Benchmarks y rendimiento

| Modelo | Exactitud | Exactitud balanceada | Macro-F1 |
|---|---|---|---|
| PondSage RandomForest (test agrupado por estanque) | 98,11 % | 97,09 % | 0,9692 |
| Regresión logística (línea base) | no disponible | no disponible | 0,7081 |
| Línea base mayoritaria | no disponible | no disponible | 0,4478 |

Las métricas miden la reproducción de la etiqueta operativa histórica `Is WQ in range?` del programa Alliance for Responsible Aquaculture. No son una medida de precisión de salud de los peces ni de seguridad universal del agua.

## Requisitos de hardware

- Al ser un artefacto scikit-learn en joblib, la inferencia se ejecuta en CPU sin necesidad de GPU dedicada.
- VRAM estimada para inferencia: 0 GB (no requiere GPU).
- GPU recomendadas: no aplica; cualquier CPU estándar es suficiente para el clasificador RandomForest.
- Cabe en consumer GPU y en cualquier equipo portátil o servidor modesto; el tamaño del repositorio es de 0.0 GB según los metadatos.
- Opciones de despliegue: script Python con scikit-learn y joblib incluido en `fwi-range-classifier/`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la carga de un RandomForest tabular pequeño suele ser del orden de milisegundos por fila en CPU, pero no se aporta medición concreta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PondSage-AI | RandomForest tabular | no disponible | no aplica | Macro-F1 0,9692 en test agrupado | CC BY 4.0 | Hugging Face (`pspyn/PondSage-AI`), 0 descargas |
| Regresión logística (línea base interna) | Clasificador lineal tabular | no disponible | no aplica | Macro-F1 0,7081 | interna al estudio | referenciada en la model card |
| Línea base mayoritaria | Predicción constante | no disponible | no aplica | Macro-F1 0,4478 | interna al estudio | referenciada en la model card |
| Modelos comparables de terceros | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos externos comparables de la misma categoría (clasificación tabular de calidad del agua en acuicultura).

## Limitaciones y advertencias

- La etiqueta objetivo es operativa y específica del programa Alliance for Responsible Aquaculture; no constituye diagnóstico, disparador de tratamiento ni clasificación universal de seguridad del agua.
- Riesgo de interpretación errónea: el 98,11 % de exactitud mide reproducción de etiquetas históricas, no salud real de los peces; no debe usarse como evidencia de bienestar animal.
- Uso en granja no aprobado: la model card indica que el artefacto de investigación no debe desencadenar intervenciones en granja y que ningún uso orientado al agricultor está aprobado sin revisión experta y validación prospectiva de campo.
- Sesgos posibles por la procedencia de los datos (FWI Farm Data — India), con representatividad geográfica limitada a ese contexto; no hay validación externa documentada.
- El dataset retractado de Nellore está excluido, lo que reduce el volumen de datos disponible.
- Idiomas declarados `en` y `kn`, pero el modelo es tabular numérico y la documentación está en inglés; no cubre escenarios de texto multilingüe.
- Licencia CC BY 4.0 permite uso comercial con atribución, pero la restricción operativa (no disparar intervenciones sin revisión experta) es un caveat de despliegue independiente de la licencia.
- El aviso del propio autor indica que la aplicación pública orientada al agricultor sigue siendo un prototipo determinista, no el modelo liberado.
- No existe LLM ni LoRA ajustado asociado: cualquier expectativa de generación de texto o razonamiento conversacional debe descartarse.
- Tamaño del repositorio indicado como 0.0 GB por redondeo; conviene verificar el artefacto real antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/pspyn/PondSage-AI
- Documentación local en el repo: `fwi-range-classifier/README.md` (runtime y limitaciones)
- Documento de procedencia de datos: `docs/FWI_DATASET_CARD.md` en el repositorio del proyecto
- Auditoría de la ejecución Adaption: `reports/adaption_output_audit.md` en el repositorio GitHub del proyecto
- Fuente de datos citada: Fish Welfare Initiative's FWI Farm Data — India (CC BY 4.0)
- Programa de referencia: Fish Welfare Initiative — Alliance for Responsible Aquaculture
