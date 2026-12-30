# yeapps/WhaleSense-EchoNet

## Resumen

WhaleSense EchoNet WS98 es un pequeño modelo de procesamiento de señal para audio orientado a la validación de ecos en un sistema de sonar acústico de rango (acoustic ranging) que funciona en un escáner móvil para Android e iOS. Lo desarrolla yeapps y se distribuye en el repositorio `yeapps/WhaleSense-EchoNet`. Su propósito no es generar texto ni reconocer objetos, sino evaluar si un eco candidato es coherente en frecuencia y tiempo antes de que la aplicación muestre una distancia.

El modelo recibe perfiles de respuesta compleja normalizados respecto a la llegada directa, los convierte en dos canales (magnitud y magnitud residual respecto a una referencia calibrada) y produce una puntuación por retardo de tiempo. Concretamente, la entrada `env` tiene forma 1 × 2 × 781 y la salida `prob` tiene forma 1 × 781. La arquitectura de red, el número de parámetros y los pesos no se publican: el repositorio contiene únicamente la interfaz, el contrato de entrada/salida y código de ejemplo; los parámetros entrenados se suministran de forma privada en el momento de compilar la aplicación.

Es relevante ahora por su enfoque de seguridad en la inferencia: el modelo WS98 exige soporte en al menos dos bandas del perfil completo y en al menos tres bloques temporales, y no puede promover una devolución DSP no confirmada ni anular un veto de calibración. Aun así, el propio autor advierte de que el modelo se entrenó con señales simuladas y no se reclama precisión física, por lo que la distancia debe tratarse como experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de inferencia en ONNX; estructura interna no publicada) |
| Parametros totales | no disponible (los pesos se distribuyen de forma privada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo basado en contexto; entrada fija 1 × 2 × 781, salida 1 × 781) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (etiqueta de idioma declarada; el modelo no es de lenguaje natural) |
| Licencia | MIT (cubre el código de ejemplo publicado; no se distribuyen pesos ni grabaciones) |
| Formato de pesos | ONNX (los pesos no son públicos; el ejemplo usa un ONNX privado) |
| Modalidad | audio / sonar |
| Entradas | `env` float32 1 × 2 × 781 (magnitud y magnitud residual) |
| Salida | `prob` float32 1 × 781 (puntuaciones por retardo) |
| Frecuencias | bandas 12–16, 16–20 y 18–21 kHz; bins 60–840 a 48 kHz |
| Resolucion temporal | rango en cm = `(indice + 60) × 34300 / 96000` |
| Preprocesado | `abs(profile)` y `abs(profile - reference)`, normalización `(log10(amplitud + 1e-4) + 4) / 4` |
| Entrada de referencia | `reference` float32 3 × 841 |
| Entrada de perfil | `profiles` float32 5 × 3 × 841 (fila 0 agregada, filas 1–4 bloques cronológicos) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo: solo se define el contrato de inferencia. La entrada `env` combina dos canales de 781 valores cada uno, que corresponden a la magnitud del perfil recibido y a la magnitud de su diferencia respecto a una referencia calibrada del teléfono. Ambos canales se normalizan con la transformación logarítmica `(log10(amplitud + 1e-4) + 4) / 4`. La salida es un vector de 781 puntuaciones, una por retardo temporal, que se traduce a distancia en centímetros mediante la fórmula `(indice + 60) × 34300 / 96000`, asumiendo una velocidad de propagación del sonido de 34300 cm/s y una frecuencia de muestreo de 96000 Hz.

La innovación declarada respecto a la versión 0.22 es el paso de un único canal residual a dos canales: se observa tanto la fuerza del perfil recibido como su diferencia frente a la referencia calibrada. El modelo evalúa tres bandas de frecuencia (12–16, 16–20 y 18–21 kHz) tanto sobre la captura completa como sobre cuatro bloques temporales más cortos. Para emitir un resultado válido, WS98 exige soporte en al menos dos bandas en el perfil completo y en al menos tres bloques temporales; no puede promocionar una devolución DSP no confirmada ni anular un veto de calibración, y una devolución rechazada no produce distancia. La puntuación no es una probabilidad calibrada de que la trayectoria esté libre.

Sobre entrenamiento solo se indica que "esta exportación de entrenamiento WS98 se entrenó con señales simuladas" y que no se reclama ninguna calificación de precisión física. No se detallan el número de tokens o muestras, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelo). Los pesos y las grabaciones no se distribuyen.

## Capacidades

- Evaluación de coherencia de ecos candidatos en frecuencia y tiempo, produciendo una puntuación por retardo y una distancia estimada en centímetros.
- Procesamiento de señal acústica en tres bandas de alta frecuencia (12–21 kHz) y cinco vistas temporales (perfil agregado más cuatro bloques cronológicos).
- Integración en la aplicación móvil WhaleSense para Android e iOS como paso de validación antes de mostrar un rango.
- Combinación con comprobaciones DSP independientes: el modelo solo emite resultado si se marca `--confirmed` cuando las comprobaciones independientes han pasado.
- Aplicación de vetos de calibración mediante el parámetro `--veto-cm`, de modo que el modelo no puede anular exclusiones de calibración.
- Verificación del contrato de interfaz sin pesos mediante `python inference.py --check`.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling; no identifica objetos ni determina azimut.

## Casos de uso

- **Validación de distancia en un escáner móvil**: en la aplicación WhaleSense, el modelo recibe el perfil de 5 × 3 × 841 y determina si el eco candidato es coherente en al menos dos bandas y tres bloques temporales antes de mostrar una distancia al usuario. Es adecuado porque filtra devoluciones DSP no confirmadas y no puede anular vetos de calibración.
- **Control de calidad de calibración**: integrar el modelo en el flujo de calibración del teléfono para rechazar retornos que se desvíen de la referencia calibrada, usando el canal residual `abs(profile - reference)`. Útil porque compara explícitamente contra la referencia en lugar de evaluar solo la energía recibida.
- **Filtrado de falsos positivos en pipelines de sonar experimental**: emplear la puntuación por retardo (1 × 781) como etapa intermedia que descarte ecos con soporte insuficiente antes de un estimador de rango más costoso. Reduce el número de candidatos que llegan a las etapas posteriores.
- **Banco de pruebas con señales simuladas**: el modelo se entrenó con señales simuladas, por lo que resulta adecuado para validar el contrato de entrada/salida y el flujo de integración en entornos de desarrollo con datos sintéticos, antes de disponer de grabaciones reales.
- **Despliegue ONNX optimizado para dispositivos móviles**: al distribuirse en formato ONNX y procesar tensores fijos de 1 × 2 × 781, puede embeberse en la aplicación móvil con un runtime ONNX y latencia determinista por fotograma. Adecuado cuando se requiere inferencia local sin dependencia de red.
- **Verificación de integración en CI**: el comando `python inference.py --check` valida el contrato (`contract.json`) sin pesos, por lo que puede ejecutarse en integración continua para detectar regresiones en formas, tipos y nombres de tensores antes de compilar la aplicación con los pesos privados.
- **Investigación en ecorreferenciación con preprocesado reproducible**: la normalización, las bandas y la fórmula de conversión a centímetros están completamente especificadas, lo que permite reproducir el preprocesado en otros experimentos de rango acústico con teléfonos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor no reporta métricas de precisión, latencia ni throughput, y advierte explícitamente de que no se reclama precisión física porque el entrenamiento se realizó con señales simuladas.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible. El número de parámetros no se publica; por la forma de los tensores (entrada 1 × 2 × 781 y salida 1 × 781) cabe esperar un modelo de muy pequeño tamaño, pero no hay cifras confirmadas.
- **GPU recomendadas**: no disponibles. Dado el tamaño reducido de los tensores, no se requieren GPUs de datacenter (A100, H100) ni de gama alta (RTX 4090); la inferencia está pensada para ejecutarse localmente en teléfonos Android e iOS dentro de la aplicación WhaleSense.
- **Compatibilidad con GPU de consumo**: no disponible como dato confirmado; por la forma de los tensores es esperable que funcione en CPU y en GPU de gama baja, aunque no se publica ninguna medición.
- **Opciones de despliegue**: runtime ONNX (el repositorio entrega `EchoNet-WS98.onnx` de forma privada), con código de inferencia en Python (`inference.py`) para pruebas locales. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- **Latencia y throughput**: no disponibles. Se ejecuta un único tensor fijo por captura, sin cifras publicadas de tiempo por inferencia.
- **Requisitos de entorno**: instalar las dependencias de `requirements.txt` y disponer de un archivo NumPy local (`scan.npz`) con dos arrays complejos, `profiles` (5 × 3 × 841) y `reference` (3 × 841).

## Comparativa con modelos similares

No hay información disponible sobre modelos comparables en la documentación proporcionada. No se especifican alternativas de la misma categoría (validación de ecos en sonar acústico) ni modelos de procesamiento de señal con los mismos tensores de entrada y salida, por lo que no se puede elaborar una tabla comparativa con datos verificados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WhaleSense EchoNet WS98 | no disponible | no disponible (entrada fija 1 × 2 × 781) | no disponible | MIT (código) | Interfaz pública; pesos privados |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Entrenamiento con señales simuladas**: el autor indica que esta exportación se entrenó con señales simuladas y que no se reclama ninguna calificación de precisión física. La distancia estimada debe tratarse como experimental.
- **Pesos no distribuidos**: el repositorio solo contiene la interfaz, el contrato y código de ejemplo; los parámetros entrenados se suministran de forma privada en el momento de compilar la aplicación. No es posible reproducir la inferencia sin esos archivos.
- **La puntuación no es una probabilidad calibrada**: el valor de salida no debe interpretarse como la probabilidad de que la trayectoria esté libre; es una puntuación de coherencia por retardo.
- **No identifica objetos ni determina azimut**: solo evalúa coherencia de eco y produce un rango; no hay clasificación del blanco ni dirección.
- **Condiciones de aceptación estrictas**: requiere soporte en al menos dos bandas del perfil completo y en al menos tres bloques temporales; un eco que no cumpla estos criterios se rechaza y no produce distancia. Esto puede generar falsos negativos en capturas con relación señal-ruido baja.
- **Dependencia de comprobaciones externas**: el modelo no promueve devoluciones DSP no confirmadas ni anula vetos de calibración; la validez final depende de que las comprobaciones independientes de señal y la calibración se hayan configurado correctamente.
- **Sesgos conocidos**: no se documentan sesgos específicos, pero el uso de señales simuladas introduce un sesgo de dominio frente a grabaciones reales de campo.
- **Restricciones de licencia**: la licencia MIT cubre el código de ejemplo publicado; no se distribuyen pesos ni grabaciones, por lo que los términos de uso de los parámetros privados no están disponibles.
- **Advertencia de privacidad en el ejemplo**: el propio autor indica que no se deben subir mediciones ni archivos del modelo al ejecutar el ejemplo.
- **Sin datos de rendimiento**: no hay benchmarks, latencias ni tasas de acierto publicadas, lo que impide evaluar su comportamiento frente a alternativas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/yeapps/WhaleSense-EchoNet
- Repositorio de la aplicación móvil (Android e iOS): https://github.com/yeappz/whalesense
- Contrato de interfaz: `contract.json` (incluido en el repositorio del modelo)
- Código de inferencia de ejemplo: `inference.py` (incluido en el repositorio del modelo)
- Dependencias: `requirements.txt` (incluido en el repositorio del modelo)
