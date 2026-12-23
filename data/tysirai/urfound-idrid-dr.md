# tysirai/UrFound-IDRiD-DR

## Resumen

UrFound-IDRiD-DR v1 es un modelo de clasificación multiclase de retinopatía diabética publicado por TysirAI sobre el encoder de visión UrFound (Yu et al., MICCAI 2024). No es un modelo de lenguaje: recibe imágenes de fondo de ojo y devuelve logits, probabilidades y una etiqueta entera en el rango 0 a 4, correspondiente a los cinco grados de retinopatía diabética definidos en el conjunto IDRiD.

El modelo combina el encoder preentrenado `yyyyk/UrFound` (congelado y cargado desde su repositorio original en el commit `44c2700f`) con una cabeza de regresión logística de scikit-learn ajustada sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. La cabeza es lo único que TysirAI aloja en su repositorio; los pesos del encoder no se copian.

Su relevancia es acotada pero clara: demuestra un patrón de empaquetado reproducible (encoder externo verificado por SHA-256 más cabeza ligera) para tareas médicas de clasificación, con métricas publicadas y trazabilidad completa del linaje. Está marcado explícitamente como uso de investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de visión UrFound (masked modeling guiado por conocimiento) congelado + cabeza de regresión logística scikit-learn |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el repositorio solo contiene la cabeza lineal) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (entrada de imagen; salida numérica) |
| Licencia | MIT (código y pesos); datos de entrenamiento con licencias variadas, IDRiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal); encoder externo en `.pth` cargado desde `yyyyk/UrFound` |

## Arquitectura y entrenamiento

El componente principal es el encoder UrFound, un modelo fundacional de retina descrito en "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (MICCAI 2024). El preentrenamiento emplea masked modeling guiado por conocimiento sobre los conjuntos públicos utilizados por FLAIR, más los datasets `tysirai/RFMiD-Cls@v1` y `tysirai/IDRiD-Cls@v1`. El encoder se mantiene congelado en esta versión.

Sobre las características extraídas se ajusta una regresión logística de scikit-learn con estandarización plegada dentro de la cabeza y regularización C = 0,1. El ajuste usa las 413 imágenes del split oficial de entrenamiento de IDRiD; como ese split no tiene partición de validación, la selección de C se hizo por quadratic kappa sobre 41 de esas imágenes con semilla 0. La cabeza es el único artefacto almacenado en el repositorio del modelo; el grafo carga `urfound_mm.pth` desde `yyyyk/UrFound` en el commit `44c2700f` y verifica su SHA-256.

## Capacidades

- Clasificación multiclase de retinopatía diabética en cinco grados (0 a 4) a partir de imágenes de fondo de ojo.
- Salida de logits (`cls:logits`, tensor B×C), probabilidades (`cls:probs`, opcional) y etiqueta entera (`cls:label`, int64, opcional).
- Interfaz declarativa con un único slot de entrada `images` de tipo imagen y lote configurable (dimensión B).
- Ejecución hospedada mediante el paquete `tysirai` (`tysirai.load("hf://tysirai/UrFound-IDRiD-DR@v1")`).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto: es un clasificador de imagen puro.
- Sin capacidades multilingües ni modos especiales (thinking, visión generalista, audio).

## Casos de uso

- Tamizado preliminar de retinopatía diabética en investigación: el modelo asigna un grado 0-4 a cada imagen de fondo de ojo, útil para estudios epidemiológicos y validación de pipelines de cribado, siempre fuera de entorno clínico.
- Evaluación comparativa de encoders fundacionales de retina: al fijar el encoder y variar solo la cabeza, sirve como línea base reproducible para medir la calidad de representaciones de UrFound frente a otros encoders.
- Prototipado rápido de clasificadores médicos: el patrón encoder congelado más regresión logística permite sustituir la cabeza por otra tarea (por ejemplo, edema macular) sin reentrenar el backbone.
- Docencia y reproducción de resultados: las métricas publicadas (quadratic kappa 0,669 en el split de test oficial) permiten verificar la fidelidad de la implementación en un entorno nuevo.
- Integración en pipelines de análisis de imagen médica: la salida en logits y probabilidades se puede encadenar con umbrales de decisión o curvas de calibración en sistemas de investigación.
- Auditoría de linaje de modelos: el repositorio documenta commits, SHA-256 del encoder externo y licencias de cada componente, lo que facilita revisiones de procedencia en proyectos regulados de I+D.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test oficial de IDRiD (protocolo `retina/idrid-dr@v1`):

| Metrica | Valor |
|---|---|
| Quadratic kappa | 0,669 (IC 95 %: 0,519 a 0,791) |
| Accuracy | 0,573 |
| Balanced accuracy | 0,435 |
| Macro F1 | 0,446 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,0 GB porque solo contiene la cabeza lineal; el encoder `urfound_mm.pth` se descarga aparte desde `yyyyk/UrFound` y su tamaño no se indica en la información proporcionada.
- GPU recomendadas: no disponible. Al tratarse de un encoder de visión congelado más una regresión logística, la inferencia es ligera en comparación con modelos generativos, pero no hay cifras publicadas.
- Cabeza lineal: el ajuste se hizo con scikit-learn sobre 413 imágenes; el entrenamiento de la cabeza es trivial en CPU.
- Opciones de despliegue: paquete `tysirai` con carga desde Hugging Face (`hf://tysirai/UrFound-IDRiD-DR@v1`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia estructural, el propio encoder `yyyyk/UrFound` (MIT) es el componente base sobre el que se construye esta cabeza; no se dispone de métricas de otras cabezas de clasificación de retinopatía diabética para comparar.

## Limitaciones y advertencias

- Marcado explícitamente como "research use only; not for diagnosis": no debe usarse en decisiones clínicas.
- El split de test tiene solo métricas moderadas (quadratic kappa 0,669, balanced accuracy 0,435), lo que indica un rendimiento limitado en clases minoritarias.
- El ajuste de la cabeza se hizo con 413 imágenes y sin split de validación oficial; la selección de C sobre 41 imágenes introduce riesgo de sobreajuste en la elección de hiperparámetro.
- El encoder está congelado y no se ha afinado para la tarea, lo que limita el techo de rendimiento.
- Los pesos del encoder no están alojados en el repositorio del modelo: la inferencia depende de la disponibilidad de `yyyyk/UrFound` en el commit `44c2700f` y de la verificación SHA-256.
- Sesgos conocidos: no disponibles en la información proporcionada; los datasets de fondo de ojo suelen tener sesgos de población y de dispositivo de captura que no se documentan aquí.
- Licencias de datos de entrenamiento mixtas (varias de los conjuntos de FLAIR y CC-BY-4.0 para IDRiD); conviene revisar su compatibilidad antes de un uso comercial, aunque código y pesos sean MIT.
- Sin soporte multilingüe ni de texto: cualquier uso fuera de clasificación de imágenes de retina requiere otro componente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DR
- Encoder original: https://huggingface.co/yyyyk/UrFound
- Pesos del encoder (commit fijado): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Código original de UrFound: https://github.com/yukkai/UrFound
- Paper: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
