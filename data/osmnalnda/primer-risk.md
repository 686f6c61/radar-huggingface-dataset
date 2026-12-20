# osmnalnda/primer-risk

## Resumen

`primer-risk` es un clasificador tabular de muy pequeño tamaño desarrollado por el usuario osmnalnda para el juego educativo SE Primer. Su función es predecir la probabilidad de que un jugador elija la opción arriesgada en la siguiente decisión del juego, a partir de siete estadísticas de comportamiento de escenas anteriores. Si la probabilidad supera 0,60, el juego activa un modo de apoyo que muestra pistas, elimina la presión de tiempo y ofrece explicaciones más detalladas.

Técnicamente es un pipeline `StandardScaler` + `LogisticRegression(C=1.0)` de scikit-learn 1.9.0 exportado a ONNX con skl2onnx 1.21.0. El fichero resultante pesa 570 bytes y está pensado para ejecutarse íntegramente en el navegador del jugador mediante `onnxruntime-web`, sin enviar datos fuera del dispositivo. No es un modelo de lenguaje ni una red neuronal profunda: es un modelo lineal interpretable, con coeficientes publicados y entrenado únicamente con datos sintéticos.

Su relevancia es fundamentalmente educativa y metodológica: sirve como ejemplo de model card completa (siguiendo Mitchell et al. 2019) con umbrales de aceptación definidos antes del entrenamiento, trazabilidad de decisiones y advertencias explícitas sobre el alcance. No está pensado para uso general fuera del juego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Regresión logística lineal (`StandardScaler` + `LogisticRegression(C=1.0)`) exportada a ONNX |
| Parametros totales | 7 coeficientes + 7 medias + 7 desviaciones (escalador); fichero de 570 bytes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada tabular fija de 7 características) |
| Tipos de cuantizacion | No disponible (el modelo es float32 y no requiere cuantización) |
| Idiomas soportados | No disponible (entrada numérica; la documentación está en turco) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo es un clasificador binario lineal. Toma siete características numéricas en `float32` y en un orden fijo: `seviye` (nivel), `sahne_no` (número de escena), `onceki_riskli_sayisi` (número de elecciones arriesgadas previas), `onceki_ort_karar_suresi_sn` (tiempo medio de decisión previo en segundos), `onceki_secim_degistirme` (cambios de elección previos), `onceki_ipucu_sayisi` (número de pistas usadas) y `onceki_tutor_mesaj_sayisi` (número de mensajes al tutor). La salida es una matriz `probabilities` de forma `[N, 2]`, de la que se usa la columna 1 como probabilidad de riesgo.

Los coeficientes sobre las entradas estandarizadas son: nivel −0,12, escena −0,18, riesgo previo +0,69, tiempo medio de decisión −0,44, cambio de elección −0,29, pistas −0,09 y mensajes al tutor −0,09. La interpretación del autor es que elegir opciones arriesgadas en escenas previas y decidir muy rápido aumentan el riesgo, mientras que pensar más tiempo y dudar entre opciones lo reducen.

El entrenamiento se realizó exclusivamente con datos sintéticos: 400 sesiones y 1200 filas (800 tras eliminar la primera escena, donde no hay historial de comportamiento), generados con `data/uret_sentetik.py` y semilla 42. No se usaron sesiones reales (0 registros). La regla generadora del dato sintético hace depender tanto el comportamiento como la elección arriesgada de una variable latente de "prisa"; el propio autor advierte que el modelo aprende esa suposición y no demuestra nada sobre jugadores reales. No hubo RLHF, DPO ni ajuste por refuerzo.

## Capacidades

- Clasificación binaria tabular: estima `P(riesgo)` a partir de siete estadísticas de comportamiento.
- Inferencia en navegador mediante `onnxruntime-web`, sin salida de datos del dispositivo.
- Salida probabilística utilizable como señal de ordenación (no calibrada).
- Ejecución determinista y reproducible byte a byte con `python train.py`.
- Trazabilidad completa: `config.json` incluye hashes SHA-256 de modelo y datos, versiones de librerías, semilla y coeficientes.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso.
- No es multilingüe: la entrada es numérica y la documentación está en turco.

## Casos de uso

- Modo de apoyo adaptativo en el juego SE Primer: cuando `P(riesgo) ≥ 0,60` en las escenas 2 y 3, el juego muestra pistas, retira la presión de tiempo y despliega explicaciones detalladas. El modelo está diseñado específicamente para esta función.
- Ejecución local en el navegador del jugador: al pesar 570 bytes y usar `onnxruntime-web`, se integra en un cliente web sin backend ni envío de datos, lo que simplifica el cumplimiento de privacidad.
- Ejemplo docente de model card: el repositorio documenta propósito, contrato de entrada/salida, métricas, umbrales previos al entrenamiento y limitaciones, y sirve como plantilla para enseñar documentación de modelos.
- Ejemplo de reproducibilidad en pipelines de ML: el test que verifica que `train.py` regenera el ONNX byte a byte puede usarse como caso práctico de trazabilidad y control de versiones de modelos.
- Prototipado de clasificadores tabulares en ONNX: el flujo scikit-learn → skl2onnx con verificación de diferencia máxima (7,7e-8) es un ejemplo de integración de modelos lineales en entornos web.
- Auditoría de decisiones de diseño: el registro de cómo el primer diseño no superó el umbral (AUC 0,6589 < 0,70) y cómo se acotó el alcance en lugar de relajar el umbral constituye un caso de estudio de disciplina metodológica.

## Benchmarks y rendimiento

| Criterio | Valor | Umbral (definido antes del entrenamiento) |
|---|---|---|
| ROC-AUC (test, 200 filas, split por sesión del 25 %) | 0,7125 | ≥ 0,70 |
| Exactitud | 0,66 | Línea base (clase mayoritaria) 0,47; mejora +0,19 (umbral ≥ +0,05) |
| Diferencia máxima ONNX vs scikit-learn | 7,7e-8 | ≤ 1e-4 |
| Diferencia máxima navegador vs Python (oracle) | < 1e-8 (limitado a 8 decimales de representación) | ≤ 1e-4 |
| AUC en validación cruzada de 5 pliegues por sesión | 0,74 ± 0,05 | Informativo |

El autor documenta que el primer diseño (modelo operando en todas las escenas) no superó el umbral, con AUC 0,6589. Tras diagnosticar que la primera escena carece de historial de comportamiento, se acotó el alcance a escenas con historial en lugar de modificar el umbral. El test AUC de 0,7125 queda solo 0,0125 por encima del umbral y puede ser ligeramente optimista, ya que la decisión de acotar el alcance se tomó tras observar el resultado del primer diseño en el mismo split de test.

## Requisitos de hardware

- VRAM estimada para inferencia: despreciable (fichero de 570 bytes; el modelo cabe en cualquier memoria).
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU.
- Opciones de despliegue: `onnxruntime-web` en navegador (diseño previsto), `onnxruntime` en Python, o directamente scikit-learn con `train.py`.
- Latencia y throughput: no disponibles; por el tamaño del modelo se espera latencia mínima, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la información proporcionada; se trata de un clasificador tabular lineal específico de un juego educativo, sin alternativas documentadas en la búsqueda.

## Limitaciones y advertencias

- La precisión sobre jugadores reales es desconocida: el umbral solo se superó con datos sintéticos.
- El resultado de test está cerca del umbral; pequeños cambios en los datos podrían situarlo por debajo (en ese caso `train.py` bloquea la publicación).
- No debe usarse para evaluar, puntuar, filtrar ni tomar decisiones sobre personas; solo ajusta el comportamiento de ayuda dentro del juego.
- Las estadísticas de comportamiento varían según cultura, dispositivo (táctil o ratón), velocidad de lectura y discapacidad; el modelo no mide esas diferencias y puede clasificar erróneamente a jugadores lentos o que no usan ratón.
- Entrenado solo para las 3 escenas y 2 niveles de este juego; no es transferible a otros juegos o escenarios.
- La calibración de probabilidades no se midió: un valor de 0,83 no significa "83 % de riesgo", sino una señal de ordenación.
- No se realizó análisis de justicia o discriminación (no hay datos demográficos reales y su recogida se descartó por normativa KVKK).
- El coste de un error es bajo: un falso positivo muestra pistas innecesarias y un falso negativo omite la ayuda; ambos efectos quedan dentro del juego.
- Licencia MIT: permite uso comercial con atribución, pero el alcance funcional sigue limitado al juego para el que fue entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/osmnalnda/primer-risk
- Referencia metodológica citada: Mitchell et al. (2019), *Model Cards for Model Reporting*
- Referencia metodológica citada: Breck et al. (2017), *The ML Test Score*
