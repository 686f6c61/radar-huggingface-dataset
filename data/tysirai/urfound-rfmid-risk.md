# tysirai/UrFound-RFMiD-Risk

## Resumen

UrFound-RFMiD-Risk es un modelo de clasificación multiclase de imágenes retinianas publicado por TysirAI bajo el identificador `tysirai/UrFound-RFMiD-Risk`. No es un modelo de lenguaje: es un clasificador visual médico que predice el riesgo de enfermedad retiniana (normal frente a anormal) a partir de una imagen de fondo de ojo, según el protocolo RFMiD. Se distribuye como un grafo alojado (`kind: hosted`) que combina un encoder congelado, UrFound, y una cabeza lineal de regresión logística entrenada específicamente para la tarea de riesgo.

El modelo resulta relevante porque reutiliza un foundation model retiniano (UrFound, presentado en MICCAI 2024) y le añade una cabeza ligera ajustada sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD, con selección de hiperparámetros mediante AUROC en el split de validación. El resultado declarado es un AUROC de 0,983 en el split de test de RFMiD, aunque con una advertencia importante: el encoder se preentrenó con imágenes de RFMiD, incluido el propio split de test, por lo que las métricas no son las de un modelo que nunca vio esas imágenes.

El repositorio de Hugging Face no contiene los pesos del encoder, sino solo la cabeza lineal; el grafo carga `urfound_mm.pth` desde el repositorio `yyyyk/UrFound` en un commit fijo y verifica su SHA-256. El modelo está marcado como de uso exclusivamente en investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UrFound (foundation model retiniano con masked modeling guiado por conocimiento) congelado + cabeza lineal de regresión logística estandarizada |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado y no debe inferirse el tamaño de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de clasificación de imágenes; no hay idiomas declarados) |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios (datasets públicos del paper FLAIR) y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors en el repo; el encoder externo se carga desde `urfound_mm.pth` (commit `44c2700f9225518259cc18d1e3246478f20af8d0`) |

## Arquitectura y entrenamiento

El modelo es un clasificador de imágenes médicas compuesto por dos piezas. La primera es el encoder UrFound, un foundation model retiniano descrito en el paper de Yu et al. (MICCAI 2024) que emplea masked modeling guiado por conocimiento; sus pesos se cargan externamente desde el repositorio `yyyyk/UrFound` en un commit concreto, con verificación de SHA-256. La segunda es una cabeza lineal: una regresión logística de scikit-learn sobre características estandarizadas, con la estandarización plegada dentro de la cabeza, hiperparámetro C = 0,001 y ajuste sobre las 1.920 imágenes del split oficial de entrenamiento de RFMiD. El valor de C se eligió maximizando AUROC en el split oficial de validación. El encoder permanece congelado durante el ajuste de la cabeza.

Los datos de entrenamiento declarados incluyen los datasets de preentrenamiento del paper FLAIR (para el preentrenamiento del encoder), el dataset `tysirai/RFMiD-Cls@v1` en fases de preentrenamiento, entrenamiento y validación, y el propio RFMiD con licencia CC-BY-4.0. La receta de ajuste se identifica como `probe/1` dentro del fichero `src/tysirai/packs/retina/recipes/urfound-rfmid-risk-v1.yaml`. No se detalla en la información disponible el número total de tokens ni la composición completa de los datasets de preentrenamiento, ni si hubo etapas de RLHF o DPO (no aplican a un clasificador visual).

## Capacidades

- Clasificación binaria de riesgo de enfermedad retiniana (normal o anormal) a partir de una imagen de fondo de ojo, en el marco del protocolo RFMiD.
- Salida de logits (`cls:logits`, tensor de forma B × C), probabilidades opcionales (`cls:probs`) y etiqueta opcional (`cls:label`, int64).
- Procesamiento por lotes: la interfaz acepta un lote B de imágenes y devuelve salidas con dimensión de lote.
- Integración mediante el paquete `tysirai` con carga desde Hugging Face (`tysirai.load("hf://tysirai/UrFound-RFMiD-Risk@v1")`).
- No es un modelo generativo: no hay generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni capacidades multilingües.
- No se declaran capacidades de visión general más allá de la clasificación retiniana; el modelo está especializado en la tarea RFMiD Risk.

## Casos de uso

- Cribado preliminar de retinopatía en investigación: el modelo clasifica una imagen de fondo de ojo como normal o anormal con AUROC declarado de 0,983 en RFMiD, adecuado para estudios de tamización en entornos controlados de investigación, nunca como diagnóstico clínico.
- Evaluación comparativa de foundation models retinianos: al reutilizar el encoder UrFound congelado y una cabeza lineal, sirve como línea base reproducible para medir cuánto aporta el preentrenamiento frente a cabezas entrenadas desde cero.
- Prototipado de pipelines de clasificación médica: la interfaz de lotes (`Tensor(B, C)`) y la carga vía `tysirai.load` permiten integrar el modelo en cuadernos de experimentación y scripts de evaluación sin reentrenar el encoder.
- Docencia y reproducción de resultados: el modelo documenta la receta exacta (regresión logística, C = 0,001, 1.920 imágenes de entrenamiento, selección por AUROC en validación), lo que facilita reproducir el experimento en cursos o talleres de IA médica.
- Auditoría de fugas de datos en benchmarks: la propia model card advierte del solapamiento entre el preentrenamiento del encoder y el split de test de RFMiD, por lo que el modelo es un caso de estudio útil para discutir cómo el preentrenamiento contamina las métricas reportadas.
- Selección de arquitecturas para clasificación retiniana: comparar el rendimiento de UrFound congelado más cabeza lineal frente a alternativas fine-tuneadas ayuda a decidir si merece la pena ajustar el encoder completo en un proyecto con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados en el split de test de RFMiD bajo el protocolo `retina/rfmid-risk@v1`:

| Metrica | Valor |
|---|---|
| AUROC | 0,983 (intervalo de confianza del 95 %: 0,974 a 0,990) |
| Accuracy | 0,944 |
| Balanced accuracy | 0,923 |
| Macro F1 | 0,916 |

Advertencia del autor: el encoder se preentrenó con imágenes de RFMiD, incluido el split de test, por lo que estas cifras no corresponden a un modelo que nunca vio las imágenes de test. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 0,0 GB porque solo contiene la cabeza lineal; los pesos del encoder se cargan externamente desde `yyyyk/UrFound` y no se declara su tamaño en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible; depende del tamaño del encoder UrFound, que no se especifica.
- Opciones de despliegue: carga mediante el paquete `tysirai` (`tysirai.load("hf://tysirai/UrFound-RFMiD-Risk@v1")`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador visual de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia cualitativa, el propio encoder UrFound (repositorio `yyyyk/UrFound`, licencia MIT) es el componente base sobre el que se construye este modelo; la diferencia es que UrFound-RFMiD-Risk añade una cabeza lineal específica para la tarea de riesgo de RFMiD. No se han encontrado en la información disponible otros clasificadores de riesgo retiniano con los que comparar parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- Uso exclusivamente en investigación; el autor indica explícitamente que no es para diagnóstico.
- Fuga de datos en la evaluación: el encoder se preentrenó con imágenes de RFMiD, incluido el split de test, de modo que el AUROC de 0,983 está inflado respecto a un escenario sin solapamiento.
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre RFMiD, el modelo hereda los sesgos de ese dataset (población, dispositivos de captura y criterios de etiquetado no documentados aquí).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación; el intervalo de confianza del AUROC (0,974 a 0,990) indica la variabilidad esperada.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto ni tiene ventana de contexto.
- Restricciones de licencia: código y pesos MIT, pero los datos de entrenamiento tienen licencias variadas (datasets públicos del paper FLAIR y CC-BY-4.0 para RFMiD), lo que puede condicionar el uso comercial de los derivados.
- Caveat de producción: el repositorio no aloja los pesos del encoder; el grafo los descarga desde `yyyyk/UrFound` en un commit fijo y verifica su SHA-256, por lo que la reproducibilidad depende de la disponibilidad de ese repositorio externo.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/UrFound-RFMiD-Risk
- Encoder original UrFound en Hugging Face: https://huggingface.co/yyyyk/UrFound
- Pesos del encoder (commit fijo): https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Código original: https://github.com/yukkai/UrFound
- Paper: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
