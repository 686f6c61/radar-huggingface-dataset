# tartaru5/204-parameter-model

## Resumen

El modelo `tartaru5/204-parameter-model` es un transformer mínimo de 204 parámetros desarrollado por el usuario tartaru5 y publicado en Hugging Face el 28 de diciembre de 2026. Su única tarea es generar palíndromos de cuatro caracteres chinos a partir de un contexto de dos caracteres, empleando un vocabulario cerrado de ocho tokens ("起", "山", "水", "风", "月", "花", "雪", "止", donde "起" actúa como BOS y "止" como EOS).

No pretende competir con modelos de lenguaje de propósito general: es un ejercicio didáctico y de ingeniería extrema de compresión que demuestra cómo construir un transformer funcional (con RMSNorm, RoPE, SwiGLU y weight tying) en 204 parámetros. El espacio de entrada posible es de 36 combinaciones (6×6), y el corpus de entrenamiento cubre exhaustivamente todas ellas, por lo que el modelo es esencialmente una tabla de búsqueda aprendida.

Su relevancia es educativa: sirve como caso límite para estudiar arquitecturas modernas con presupuesto de parámetros ínfimo, y su inferencia se ejecuta íntegramente en un navegador mediante un archivo HTML y un `weights.json`. La licencia MIT facilita su reutilización y estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de una sola capa, sin multi-head attention (attention de un solo head), con RMSNorm, RoPE, SwiGLU y weight tying (sin LM Head dedicado) |
| Parámetros totales | 204 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (en la práctica, 2 tokens de contexto de entrada) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | chino (zh), restringido a un vocabulario de 8 tokens |
| Licencia | MIT |
| Formato de pesos | `weights.json` (JSON plano) |
| Vocabulario | 8 tokens: 起 (BOS), 山, 水, 风, 月, 花, 雪, 止 (EOS) |
| Framework | PyTorch |

## Arquitectura y entrenamiento

El modelo implementa un transformer de una sola capa con decisiones arquitectónicas modernas pero extremadamente reducidas: normalización RMSNorm, codificación posicional rotatoria (RoPE), feed-forward con activación SwiGLU y una única cabeza de atención (sin multi-head attention). Para minimizar el recuento de parámetros, la proyección de salida reutiliza los pesos de embedding (weight tying), eliminando la capa LM Head convencional. El resultado son 204 parámetros en total.

El entrenamiento utiliza un corpus exhaustivo y determinista: como el contexto de entrada son dos caracteres elegidos entre seis posibles, existen exactamente 6 × 6 = 36 combinaciones, todas incluidas en el conjunto de entrenamiento. No se reporta número de tokens, composición del dataset más allá de esta cobertura total, ni uso de RLHF, DPO o técnicas de alineación. La tarea aprendida es una función determinista: dado `[x, y]`, devolver `[x, y, y, x]`.

## Capacidades

- Generación de palíndromos de cuatro caracteres chinos a partir de un contexto de dos caracteres.
- Manejo de tokens especiales BOS ("起") y EOS ("止").
- Ejecución íntegra en navegador web mediante un archivo HTML autocontenido con los pesos embebidos.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingüe: su vocabulario está limitado a 8 tokens en chino.
- No dispone de visión, audio, modo de pensamiento ni capacidades de chat.
- Inferencia determinista sobre un espacio de entrada finito de 36 casos.

## Casos de uso

- Docencia de arquitecturas transformer: el modelo permite mostrar en una sola capa los componentes modernos (RMSNorm, RoPE, SwiGLU, weight tying) con un número de parámetros tan bajo que puede inspeccionarse manualmente de principio a fin.
- Material de laboratorio para clases de deep learning: los estudiantes pueden reproducir el entrenamiento en CPU en segundos y analizar los pesos para entender cómo se aprende una función determinista con cobertura total del espacio de entrada.
- Demostración de inferencia en navegador: el archivo HTML con los pesos embebidos permite ilustrar cómo se puede servir un modelo sin infraestructura de backend, útil en talleres y charlas introductorias.
- Estudio de compresión extrema de modelos: como caso límite de 204 parámetros, sirve de referencia para investigaciones sobre eficiencia paramétrica y minimalismo arquitectónico.
- Ejemplo de licencia MIT y publicación abierta: puede reutilizarse libremente como plantilla de repositorio para modelos didácticos con pesos en JSON y página de inferencia integrada.
- Prueba de conceptos de weight tying: permite comparar empíricamente el comportamiento de un modelo sin LM Head dedicado frente a implementaciones con capa de salida separada en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB; el modelo cabe en cualquier dispositivo.
- GPU recomendadas: no requiere GPU; funciona en CPU y en navegador.
- Cabe en cualquier GPU consumer y en microcontroladores; también se ejecuta en un navegador web sin aceleración.
- Opciones de despliegue: apertura directa del archivo HTML de inferencia en un navegador; los pesos están en `weights.json` y pueden cargarse desde PyTorch.
- Latencia y throughput estimados: no disponibles como medición publicada; dado el tamaño de 204 parámetros y un vocabulario de 8 tokens, la inferencia es instantánea en cualquier hardware.

## Comparativa con modelos similares

No hay modelos comparables de propósito general en la información disponible, ya que se trata de un modelo didáctico de 204 parámetros con vocabulario cerrado de 8 tokens y tarea única, sin parangón en el ecosistema de modelos de lenguaje.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| tartaru5/204-parameter-model | 204 | no disponible (2 tokens de entrada) | MIT | JSON | Hugging Face |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo no es un modelo de lenguaje de propósito general: no comprende chino, solo opera sobre un vocabulario de 8 tokens.
- No debe utilizarse en producción para atención al cliente, generación de código ni ninguna tarea real.
- Cualquier entrada fuera del vocabulario o fuera de las 36 combinaciones de dos tokens no tiene comportamiento definido.
- No hay información sobre sesgos, pero al ser un modelo con cobertura exhaustiva de 36 casos y tarea determinista, el riesgo de alucinación se limita a entradas fuera de dominio.
- No se han publicado datos de contexto máximo, entrenamiento en número de tokens ni métricas de evaluación.
- La licencia MIT no impone restricciones de uso comercial, pero el alcance práctico del modelo es exclusivamente educativo.
- Al publicarse con descargas 0 y 2 likes en la información disponible, el soporte de la comunidad y la documentación adicional son mínimos.

## Enlaces

- Hugging Face: https://huggingface.co/tartaru5/204-parameter-model
- Inferencia HTML (ModelScope): https://modelscope.cn/models/tartaru5/palindrome-204/resolve/master/推理.html
- Licencia MIT: https://huggingface.co/tartaru5/204-parameter-model/blob/main/LICENSE
- Repositorio ModelScope: https://modelscope.cn/models/tartaru5/palindrome-204
