# tysirai/UrFound-IDRiD-DR

## Resumen
UrFound-IDRiD-DR es un clasificador multiclase de retinopatía diabética derivado de UrFound, un modelo fundacional de retina presentado en MICCAI 2024 (Yu et al.). Lo publica tysirai y se distribuye como modelo "hosted" de su librería tysirai: el grafo carga el encoder original desde yyyyk/UrFound y añade una cabeza lineal propia para predecir el grado de retinopatía diabética de IDRiD (clases 0 a 4).

El modelo no se ha entrenado de cero: el encoder UrFound se congela y sobre sus características se ajusta una regresión logística con regularización C = 0,1, usando únicamente las 413 imágenes del split oficial de entrenamiento de IDRiD. Los pesos de la cabeza se publican en safetensors; los del encoder no se copian en el repositorio, se referencian por commit y se verifican por SHA-256.

Es relevante por su valor como referencia reproducible en un tablero de evaluación de retinopatía diabética sobre IDRiD (protocolo retina/idrid-dr@v1) y por su enfoque de empaquetado: interfaz estandarizada de entrada (imagen) y salida (logits, probabilidades y etiqueta), con pruebas de fidelidad numérica frente al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder UrFound (modelo fundacional de retina con masked modeling guiado por conocimiento) congelado + cabeza lineal de regresión logística estandarizada (scikit-learn), C = 0,1 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrada exclusivamente de imagen) |
| Licencia | MIT (código y pesos); datos de entrenamiento: varios (datasets públicos del paper FLAIR) y CC-BY-4.0 (IDRiD) |
| Formato de pesos | safetensors (repositorio con la cabeza lineal); el encoder se carga desde yyyyk/UrFound en el commit 44c2700f |

## Arquitectura y entrenamiento
La pieza visual es UrFound, un modelo fundacional de retina descrito en "UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling" (MICCAI 2024). Sobre ese encoder preentrenado con los datasets de FLAIR (más tysirai/RFMiD-Cls@v1 en la fase de preentrenamiento del paquete) se congela y se extraen las características `enc:features`.

La cabeza es una regresión logística de scikit-learn ajustada sobre características estandarizadas (la estandarización se pliega dentro de la cabeza). Se ajustaron 413 filas del split oficial de entrenamiento de tysirai/IDRiD-Cls@v1 en una GPU NVIDIA L4 (CUDA 13.0, PyTorch 2.14.1+cu130, Python 3.12.16), con búsqueda de C en el rango 1e-05 a 10 y selección de C = 0,1 mediante quadratic kappa sobre el 10 % de las filas de entrenamiento (41 filas, kappa 0,8935, semilla 0), ya que el split oficial de IDRiD no tiene partición de validación. El encoder permanece congelado y no se copia en el repositorio: se carga desde yyyyk/UrFound en el commit 44c2700f9225518259cc18d1e3246478f20af8d0, con comprobación de SHA-256.

## Capacidades
- Clasificación multiclase de imágenes de retina en cinco grados de retinopatía diabética (0 a 4) según IDRiD.
- Exposición de logits `cls:logits` (Tensor B x C), probabilidades `cls:probs` (opcional) y etiqueta `cls:label` (int64, opcional).
- Extracción de características del encoder retina (`enc:features`) reutilizable para otras tareas retinológicas.
- Entrada única de imagen (`images`, tipo image); carga del modelo mediante `tysirai.load("hf://tysirai/UrFound-IDRiD-DR@v1")`.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multimodalidad texto-imagen.
- No se declaran capacidades multilingües (el modelo opera sobre píxeles, no sobre texto).

## Casos de uso
- Clasificación de grado de retinopatía diabética en imágenes de fondo de ojo: el modelo devuelve una etiqueta 0-4 y probabilidades por clase, apropiado como paso automático en una canalización de cribado de retina.
- Referencia reproducible en evaluación: sirve para replicar el protocolo retina/idrid-dr@v1 y comparar nuevas cabezas sobre el mismo encoder congelado mediante quadratic kappa, accuracy, balanced accuracy y F1 macro.
- Extracción de características para tareas derivadas: usando `enc:features` y congelando las mismas características, otro equipo puede ajustar clasificadores para lesiones o actividades distintas sin reentrenar el backbone.
- Explotación de la interfaz estandarizada en servicios de inferencia: los tensores de salida (logits y probabilidades) permiten integrar el modelo en un servicio HTTP o por lotes sin lógica específica de retina.
- Auditoría de fidelidad numérica: los umbrales definidos (atol 0,01 para logits y 0,001 para probabilidades) permiten usarlo como caso de prueba para verificar que una implementación de despliegue reproduce los resultados del entorno original.
- Estudio comparativo de cabezas lineales frente a ajuste fino completo: con C = 0,1 y 413 imágenes de entrenamiento, el modelo documenta el rendimiento alcanzable con una cabeza sencilla sobre UrFound en IDRiD.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test de IDRiD (protocolo retina/idrid-dr@v1) y sobre el promedio del tablero TysirAI retina-idrid board 2026.1 (run 41e90f935f65664b). Ninguno de los valores está marcado como verificado.

| Metrica | Valor (IDRiD test) | Valor (promedio tablero) |
|---|---|---|
| Quadratic kappa | 0,67 (0,669 en la model card; IC 95 % 0,519 a 0,791) | 0,67 |
| Accuracy | 57,28 | 57,28 |
| Balanced accuracy | 43,46 | 43,46 |
| F1 macro | 44,59 | 44,59 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas: el modelo es exclusivamente de clasificación de imágenes médicas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible (no se declara tamaño del encoder ni de la cabeza).
- GPU recomendadas: no disponible; el ajuste de la cabeza se realizó en una NVIDIA L4, lo que sugiere que la inferencia es viable en GPUs de gama media de centro de datos.
- Cabeza lineal: los pesos publicados ocupan 0,0 GB en el repositorio, por lo que el coste dominante es el del encoder cargado desde yyyyk/UrFound.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: librería tysirai (carga vía `tysirai.load` con URI `hf://`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se dispone de datos comparables de parámetros, contexto ni rendimiento de alternativas en la información proporcionada.

| Modelo | Tarea | Parametros | Contexto | Rendimiento en IDRiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tysirai/UrFound-IDRiD-DR | Clasificación de retinopatía diabética (0-4) | no disponible | no disponible | quadratic kappa 0,67; accuracy 57,28 | MIT | Hugging Face (hosted, requiere encoder externo) |
| UrFound (yyyyk/UrFound) | Modelo fundacional de retina | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de clasificación en IDRiD | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Investigación únicamente: la model card indica explícitamente "not for diagnosis"; la imagen de ejemplo incluso advierte de que la salida no es un diagnóstico.
- Riesgo de alucinación \/ error de clasificación: la accuracy en test es de 57,28 y la balanced accuracy de 43,46, valores bajos para un uso clínico; el F1 macro de 44,59 indica bajo rendimiento en clases minoritarias.
- Selección de hiperparámetros sesgada: C se eligió con solo 41 imágenes del propio entrenamiento, sin split de validación oficial, lo que puede sobreestimar el kappa de selección (0,8935) frente al test (0,669).
- Sesgos conocidos: no disponible; no se documenta análisis de sesgo por edad, sexo, etnia o equipo de captura.
- Limitaciones de idioma \/ entrada: el modelo no procesa texto ni tiene ventana de contexto; solo acepta imágenes de retina compatibles con el corpus de entrenamiento.
- Dependencia externa: el encoder no está alojado en el repositorio; la disponibilidad del commit 44c2700f de yyyyk/UrFound y la comprobación SHA-256 son requisitos para cargar el modelo.
- Licencias de datos: los datos de entrenamiento son de distintos orígenes (datasets públicos del paper FLAIR y CC-BY-4.0 para IDRiD); conviene revisar las condiciones de cada dataset antes de un uso comercial, pese a que código y pesos sean MIT.
- No hay resultados de benchmarks estándar ni estimaciones de latencia y VRAM publicadas, lo que dificulta dimensionar despliegues en producción.

## Enlaces
- Hugging Face: https://huggingface.co/tysirai/UrFound-IDRiD-DR
- Dataset de resultados del tablero: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DR-Leaderboard-results/tree/2026.1
- Encoder original: https://huggingface.co/yyyyk/UrFound (commit 44c2700f9225518259cc18d1e3246478f20af8d0)
- Pesos del encoder: https://huggingface.co/yyyyk/UrFound/resolve/44c2700f9225518259cc18d1e3246478f20af8d0/urfound_mm.pth
- Código original: https://github.com/yukkai/UrFound
- Receta de ajuste: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/urfound-idrid-dr-v1.yaml
- Ejemplos de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Paper: Yu et al., UrFound: Towards Universal Retinal Foundation Models via Knowledge-Guided Masked Modeling, MICCAI 2024
