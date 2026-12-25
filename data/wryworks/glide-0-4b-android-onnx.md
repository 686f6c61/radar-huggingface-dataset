# wryworks/GLiDE-0.4B-Android-ONNX

## Resumen

GLiDE-0.4B-Android-ONNX es una conversión a ONNX cuantizada en 4 bits del modelo fastino/GLiDE-0.4B, un modelo de decisión (decision model) de 0,4B parámetros especializado en responder preguntas de opción múltiple en una sola pasada y devolver una probabilidad para cada opción. La conversión la ha realizado WryWorks Labs y no es una publicación oficial de Fastino, desarrollador del modelo original.

El objetivo de esta variante es la ejecución completamente local en dispositivos Android, sin conexión a servidor: un único archivo de 292 MB que corre en la CPU de un móvil con ONNX Runtime. Se apoya en ModernBERT como arquitectura base (heredada de Ettin-encoder-400m) y emplea cuantización GPTQ con capas QKV de atención en 8 bits y el resto de capas lineales en 4 bits simétricos en bloques de 32, el diseño para el que ONNX Runtime tiene sus kernels más rápidos en teléfono.

Es relevante por su perfil de despliegue: en un Samsung Galaxy S10 5G (Snapdragon 855, Android 12) procesa una pregunta de 185 tokens (mediana) en 0,68 s, con 1,2 s de carga y 528 MB de memoria en ejecución (771 MB de pico), manteniendo el 97,1 % de las respuestas principales idénticas al modelo fp32 en 969 prompts de PC y el 98,8 % en 160 de teléfono. No se ha reentrenado: la pérdida de fidelidad respecto al original se mitiga solo con la cuantización y las capas QKV a 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder (ModernBERT / Ettin-encoder-400m), exportado a ONNX |
| Parametros totales | ~0,4B (0,4B según el nombre del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit simétrico en bloques de 32 para capas lineales; capas QKV de atención en 8 bits; tabla de tokens (word table) en 4 bits; salida final (readout) en precisión completa |
| Idiomas soportados | en (inglés) |
| Licencia | fastino-community (Fastino Community License, misma que el original) |
| Formato de pesos | ONNX (un archivo de 292 MB + tokenizer de 2 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura encoder de ModernBERT a partir de Ettin-encoder-400m (Johns Hopkins University CLSP, licencia MIT), carga los pesos originales de fastino/GLiDE-0.4B en la implementación estándar de ModernBERT y verifica las probabilidades frente a las publicadas en la model card de Fastino (diferencia máxima de 0,0044). A continuación se exporta a ONNX y se cuantiza con GPTQ usando 320 prompts de ajuste que no pertenecen al conjunto de test.

No hubo reentrenamiento. La cuantización reduce el tamaño de 0,3 GB en el repositorio y la fidelidad de la respuesta principal frente a fp32 se mide sobre los mismos 969 prompts: 4 bits simple alcanza el 94,7 %, GPTQ en 4 bits el 96,0 % y GPTQ en 4 bits con QKV en 8 bits el 97,3 % (97,1 % en la medición real en PC). El prompt wrapper de decide.py debe usarse exactamente tal cual está escrito; la entrada es solo `input_ids`, una pregunta a la vez y sin padding, y la salida son 255 puntuaciones de las que se usan las primeras, una por opción, aplicando softmax para obtener probabilidades.

## Capacidades

- Clasificación de texto en formato de pregunta de opción múltiple, con una probabilidad por opción en una sola pasada.
- Selección de la opción ganadora a partir de las probabilidades devueltas.
- Sensibilidad a objetivos (goals) en el prompt: con un objetivo explícito acertó 57 de 60 veces; sin él, 8 de 60 (10 decisiones de juego de cartas, cada una con las opciones en 6 órdenes distintos).
- Inferencia sobre dominios cotidianos en inglés: listas de tareas, reglas de planificación, menús y decisiones diarias (el conjunto de test de 969 prompts lo escribió WryWorks Labs con respuestas propias).
- Ejecución en dispositivo con ONNX Runtime, tanto en escritorio como en Android mediante `com.microsoft.onnxruntime:onnxruntime-android`.
- No dispone de generación de texto libre, código, matemáticas, visión, audio, tool calling ni razonamiento multi-turno: es un modelo de decisión, no un modelo generativo.

## Casos de uso

- Asistentes de productividad en móvil: elegir entre opciones de una to-do list o una regla de planificación directamente en el terminal, con 0,68 s por consulta y sin red, lo cual evita latencia de servidor y problemas de privacidad.
- Recomendación dentro de juegos o aplicaciones lúdicas en Android: seleccionar la mejor carta o acción entre las disponibles (el ejemplo de la model card devuelve probabilidades para Pommel Strike, Shrug It Off y Carnage), aprovechando la capacidad de reordenar las opciones sin degradar la elección.
- Filtrado y enrutado de soporte en primer nivel: clasificar una entrada del usuario entre categorías predefinidas con su probabilidad y escalar a un humano cuando el margen entre la primera y la segunda opción sea pequeño.
- Automatización de encuestas y cuestionarios offline: procesar respuestas de opción múltiple en dispositivos sin conectividad, con 528 MB de memoria en ejecución y 771 MB de pico, viable en móviles de gama media-alta.
- Clasificación de contenido en la propia app para moderación ligera: al devolver probabilidades por opción, permite fijar umbrales y marcar casos dudosos (la propia card advierte de tratar como empate los márgenes estrechos).
- Punto de decisión local en pipelines sin conexión: un motor de reglas puede consultar el modelo para resolver ambigüedades entre opciones definidas por el desarrollador, manteniendo el tráfico y los datos en el dispositivo.
- Evaluación comparativa de cuantización: el repositorio incluye el script decide.py y el procedimiento de validación frente a fp32, útil como referencia para medir el impacto de GPTQ en otros modelos encoder pequeños.

## Benchmarks y rendimiento

| Medida | Resultado |
|---|---|
| Misma respuesta principal que el original fp32 (969 prompts, PC) | 97,1 % |
| Misma respuesta principal que el original fp32 (160 prompts, teléfono) | 98,8 % |
| Velocidad en teléfono de 2019 | 0,68 s por pregunta (mediana, 185 tokens) |
| Tiempo de carga y memoria en teléfono | 1,2 s, 528 MB en ejecución, 771 MB de pico |
| Tamaño | 292 MB + 2 MB de tokenizer |
| Acierto frente a las respuestas de WryWorks Labs (969 prompts) | Original 78,3 %; esta versión 78,8 % |
| Con objetivo en el prompt / sin objetivo | 57/60 / 8/60 |

| Redondeo (simulación, 969 prompts) | Misma respuesta principal que fp32 |
|---|---|
| 4 bits simple | 94,7 % |
| GPTQ 4 bits | 96,0 % |
| GPTQ 4 bits + QKV 8 bits | 97,3 % |

Teléfono de prueba: Samsung Galaxy S10 5G (Snapdragon 855, Android 12), ONNX Runtime 1.32.0, 4 hilos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Inferencia en móvil: 528 MB de memoria en ejecución y 771 MB de pico medidos en un Galaxy S10 5G con 4 hilos de CPU; el archivo de modelo ocupa 292 MB.
- Sobremesa y servidor: la card indica 969 prompts evaluados en PC sin especificar GPU; al ser un modelo de 0,4B cuantizado a 4 bits, la inferencia puede hacerse en CPU y, con cuantización fp32, cabe holgadamente en cualquier GPU consumer de 4–8 GB de VRAM.
- GPU recomendadas: no disponible (no hay datos de GPU concretas en la información proporcionada).
- Opciones de despliegue: ONNX Runtime en escritorio (Python, `onnxruntime` + `tokenizers` + `numpy`) y `com.microsoft.onnxruntime:onnxruntime-android` en Android. No hay mención de vLLM, llama.cpp, Ollama ni TGI, coherente con que el formato es ONNX y no GGUF.
- Latencia y throughput: 0,68 s por pregunta en Snapdragon 855; no se han publicado cifras de throughput ni de latencia en GPU o escritorio.
- Telemetría: el paquete Android de ONNX Runtime envía uso a Microsoft por defecto; desactivarlo con `ORT_DISABLE_TELEMETRY=1` antes de la carga y eliminando el proveedor `ai.onnxruntime.TelemetryInitializer` del manifiesto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiDE-0.4B-Android-ONNX (este) | ~0,4B, 4-bit ONNX (292 MB) | no disponible | 97,1 % de coincidencia con fp32; 78,8 % de acierto en el test de WryWorks | fastino-community | Hugging Face, solo inglés |
| fastino/GLiDE-0.4B (fp32) | ~0,4B | no disponible | 78,3 % de acierto en el mismo test | fastino-community | Hugging Face, solo inglés |
| Ettin-encoder-400m | 400m | no disponible | no disponible | MIT | Hugging Face |
| fastino/GLiDE-0.4B en formato GGUF | no disponible | no disponible | no disponible | fastino-community | no disponible |

El único comparable directo con datos es el modelo original fp32, del que esta versión hereda licencia, idioma y comportamiento con una pérdida de fidelidad del 2,9 % en PC (97,1 % de coincidencia). Para despliegue en móvil no se han documentado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de decisión, no un generador: no produce texto libre, solo puntuaciones por opción; usarlo fuera de ese formato requiere adaptar el prompt wrapper de decide.py.
- Solo inglés: la model card declara `language: en` y todos los tests se hicieron en inglés.
- Dependencia fuerte del contexto: sin un objetivo explícito en el prompt, el acierto cae de 57/60 a 8/60; el wrapper debe usarse exactamente como está escrito.
- Los resultados de precisión (78,8 % frente a 78,3 % del original) se midieron contra respuestas escritas por el propio WryWorks Labs, no contra un benchmark público independiente.
- Riesgo de respuestas dudosas en márgenes estrechos: la card recomienda tratar como empate las diferencias pequeñas entre la primera y la segunda opción.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un modelo base encoder entrenado mayoritariamente en inglés, se esperan los sesgos propios de esos datos.
- Alucinación: el formato de opción múltiple restringe la salida a opciones dadas, pero las probabilidades pueden estar mal calibradas; no es apto para decisiones médicas, legales, financieras o de seguridad, según la propia card.
- Licencia: Fastino Community License, no estándar; las organizaciones con ingresos anuales superiores a 10 M USD necesitan un acuerdo propio con Fastino para uso comercial en producción, y los productos comerciales deben mostrar "Built with Fastino GLiDE".
- Base subyacente bajo MIT (Ettin-encoder-400m, © 2025 Johns Hopkins University CLSP) y pesos GLiDE © 2026 Fastino Inc.; la conversión y cuantización son de WryWorks Labs LLC.
- Telemetría activada por defecto en ONNX Runtime para Android, tal como se detalla en los requisitos de hardware.
- Repositorio con escasa tracción: 82 descargas y 0 likes en el momento de la consulta; conviene validar la reproducibilidad de la conversión antes de integrarla en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX
- Modelo base: https://huggingface.co/fastino/GLiDE-0.4B
- Script de ejemplo: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/decide.py
- Licencia: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/LICENSE
- Licencia de la base Ettin-encoder-400m: https://huggingface.co/wryworks/GLiDE-0.4B-Android-ONNX/blob/main/licenses/Ettin-encoder-400m-LICENSE
- Paper de GLiDE: https://arxiv.org/abs/2611.26509
