# vectorade/palette-contrast-regressor

## Resumen

Palette-contrast-regressor es un modelo de regresión tabular publicado por el usuario vectorade bajo el identificador `vectorade/palette-contrast-regressor`. No es una red neuronal ni un transformer: se trata de un árbol de decisión supervisado entrenado sobre 640 ejemplos sintéticos generados con semilla fija 1729, cuyo objetivo es aproximar el ratio de contraste WCAG a partir de dos valores de luminancia relativa (fondo y primer plano). Los parámetros ajustados se serializan como JSON portable, y la inferencia se ejecuta con Python 3 estándar, sin dependencias de terceros ni acceso a red.

El modelo resuelve un problema muy acotado dentro del ámbito de accesibilidad visual: estimar de forma rápida el contraste entre dos colores para tareas de previsualización o filtrado. Es relevante únicamente como prototipo educativo o como componente ligero en pipelines de validación de paletas, no como sustituto de la ecuación oficial WCAG. El propio autor advierte que para cumplimiento normativo debe usarse la ecuación exacta.

Por su naturaleza, no dispone de ventana de contexto, tokenizador ni capacidades generativas. Es un artefacto de regresión de propósito específico, con métricas de evaluación obtenidas sobre 160 ejemplos de test del mismo dominio sintético.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Árbol de decisión supervisado (parámetros serializados en JSON) |
| Parametros totales | no disponible (árbol de decisión; no aplica recuento de parámetros neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo tabular, sin contexto textual) |
| Tipos de cuantizacion | no aplica (parámetros en JSON portable) |
| Idiomas soportados | en (etiqueta de la model card; el modelo no procesa texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | JSON portable (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un árbol de decisión de regresión entrenado mediante aprendizaje supervisado sobre 640 ejemplos generados de forma determinista a partir de muestreo aleatorio con semilla 1729 sobre rangos de entrada documentados. La variable objetivo se construye aplicando la ecuación de contraste WCAG sobre los valores de luminancia relativa, de modo que el árbol aprende a aproximar esa función. No hay fase de RLHF, DPO ni ajuste por preferencias, ni tampoco un corpus textual: el "dataset" es tabular y sintético, publicado como `vectorade/palette-contrast-regressor-data`.

La innovación técnica es la simplicidad extrema: los parámetros ajustados se serializan como JSON y la inferencia se realiza con Python 3 puro, sin red ni dependencias. Esto lo hace trivial de auditar y desplegar, pero también implica que no se beneficia de ninguna técnica moderna de modelado (atención, decodificación especulativa, etc.). El autor indica explícitamente que no es compatible con los pipelines automáticos de Transformers.

## Capacidades

- Regresión tabular: estima un ratio de contraste a partir de dos entradas numéricas (`foreground_luminance` y `background_luminance`).
- Inferencia local sin dependencias: requiere únicamente Python 3, sin red ni librerías de terceros.
- Determinismo: al derivarse de una semilla fija y un árbol ajustado, las predicciones son reproducibles.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa lenguaje natural).
- No dispone de modo thinking, visión, audio ni generación de texto.

## Casos de uso

- Previsualización de contraste en editores de paletas: el modelo puede estimar rápidamente el ratio entre dos colores mientras el usuario ajusta luminancias, ofreciendo una aproximación inmediata antes de aplicar la ecuación WCAG exacta.
- Filtrado preliminar de combinaciones de color: en un pipeline que genere muchas parejas de fondo y primer plano, el regresor puede descartar rápidamente las que se alejen de un umbral de contraste, reduciendo el número de candidatas que pasan a validación exacta.
- Docencia y demostraciones de accesibilidad: sirve como ejemplo mínimo de cómo aproximar una función normativa con un árbol de decisión y de las limitaciones de esa aproximación frente a la fórmula cerrada.
- Pruebas unitarias de infraestructura de inferencia: al ser JSON + Python puro, es útil como caso de prueba para validar entornos de despliegue sin dependencias.
- Componente embebido en herramientas offline: dado que no requiere red ni librerías, puede integrarse en utilidades de escritorio o scripts de validación que operen en entornos restringidos.
- Prototipado de sistemas de recomendación de contraste: como paso intermedio en la construcción de un recomendador de paletas accesibles, aportando una señal aproximada antes de la verificación normativa.

## Benchmarks y rendimiento

Evaluación sobre 160 ejemplos de test retenidos del mismo dominio sintético (excluidos del entrenamiento):

| Metrica | Valor |
|---|---|
| MAE | 0.27214378 |
| RMSE | 0.49364234 |
| Ejemplos de test | 160 |
| Predicción de ejemplo | 1.6310113333333334 |

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo es un árbol de decisión serializado en JSON y no requiere GPU.
- GPU recomendadas: ninguna; la inferencia es en CPU con Python 3.
- Cabe en cualquier equipo con Python 3 instalado, incluidos sistemas embebidos y entornos sin aceleración.
- Opciones de despliegue: ejecución directa del módulo `inference.py` del repositorio; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un árbol de decisión, la latencia esperada es de microsegundos a milisegundos por predicción en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (regresión tabular ligera para estimación de contraste WCAG).

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos generados por muestreo aleatorio con semilla fija; las métricas no evidencian generalización al mundo real.
- El propio autor advierte que para cumplimiento normativo debe usarse la ecuación WCAG exacta, no este modelo.
- Entradas fuera de los rangos o temáticas documentadas pueden producir predicciones poco fiables.
- No debe usarse para decisiones consecuentes sin validación independiente.
- No procesa texto ni lenguaje natural; la etiqueta de idioma "en" es meramente administrativa.
- Licencia Apache-2.0: permite uso comercial y modificación, pero sin garantías implícitas.
- Al ser un prototipo pequeño (640 ejemplos de entrenamiento), su capacidad de aproximación está acotada por el tamaño y la cobertura del muestreo sintético.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectorade/palette-contrast-regressor
- Dataset de entrenamiento: `vectorade/palette-contrast-regressor-data` (referenciado en la model card; no se proporciona URL directa en la información disponible)
