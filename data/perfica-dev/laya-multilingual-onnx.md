# Perfica-Dev/laya-multilingual-onnx

## Resumen

Laya multilingual ONNX es una versión afinada, exportada a ONNX y cuantizada a int8 del checkpoint multilingüe de Laya, desarrollado por Convai Innovations. Laya es un modelo de decisión no generativo: recibe un estado (texto) y una pregunta tipada (`choice`, `score` o `noul` de sí/no) y devuelve una probabilidad para cada opción en un único forward pass. Su checkpoint multilingüe se basa en mmBERT-base, con 22 capas y vocabulario de 256k tokens, más una cabeza de decisión de dos capas.

Este derivado lo publica Perfica-Dev para el componente Quick judge de la aplicación Perfica, que lo descarga con consentimiento del usuario y lo ejecuta en CPU local mediante `onnxruntime-node`. El modelo está orientado a tareas concretas de un agente de código: supervisión de bucles, detección de bloqueos, evaluación de objetivos, clasificación de comandos y verificación de honestidad de resultados. La versión publicada corresponde a la ronda de fine-tune r27, exportación "m" (int8 con las proyecciones down del MLP en fp32), publicada el 2026-10-05.

Su relevancia radica en que demuestra un patrón de despliegue de modelos de decisión compactos en cliente (CPU, ONNX int8, revisión fijada por hash y SHA-256), con umbrales calibrados por tarea y sin datos personales en el conjunto de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mmBERT-base (transformer encoder, 22 capas, vocabulario de 256k tokens) con cabeza de decisión de dos capas |
| Parametros totales | no disponible (el export sin fine-tune de Laya ocupa 323 MB; el repo completo, 1.5 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (con las proyecciones down del MLP en fp32 en la exportación "m") |
| Idiomas soportados | multilingüe (sin lista detallada de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, ejes dinámicos de batch, secuencia y opción) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint multilingüe de Laya (mmBERT-base, 22 capas, vocabulario de 256k tokens) con una cabeza de decisión de dos capas. No es generativo: para cada pregunta tipada devuelve una distribución de probabilidad sobre las opciones. La exportación a ONNX usa opset 17 con ejes dinámicos de batch, secuencia y opción, y reescribe el `nn.TransformerEncoder` de la cabeza de decisión como la misma aritmética con reshapes agnósticos a la forma.

El fine-tune se realizó con la receta propia de Laya (RLCD sobre logits ruidosos más entropía cruzada suave, AdamW y schedule coseno) en una RTX 3060, con el embedding de 256k tokens congelado. Un único modelo multitarea sirve para todos los trabajos. La ronda r10 se afinó sobre 30.783 ítems (tres épocas, se conservó la segunda); la r27 continuó desde r10 durante una época sobre 37.360 ítems, con la mitad de los learning rates de r10 y semilla 14, incluyendo 838 casos duros de supervisor (deriva, roles vecinos, pases limítrofes), cada uno visto dos veces. La temperatura de elección (1.436) se ajustó en calibración.

Los casos son sintéticos y generados por código propio de Perfica (tareas, proyectos, prompts de equipo y comandos de shell ficticios escritos en bloque por Gemini 3.5 Flash-Lite), sin datos personales. El etiquetado lo hicieron modelos profesor: Gemma 4 31B y Gemma 4 26B-A4B en entrenamiento (con Gemini 3.5 Flash-Lite como respaldo), Gemini Flash (3 preview, 3.5 a 3.8) en calibración y conjuntos held-out, y NVIDIA Nemotron 3 Ultra (`nvidia/nemotron-3-ultra-550b-a55b`) para el supervisor en todos los splits, adquirido a través de un host de pago (DeepInfra) con la ruta fijada y sin fallback. Los conjuntos de calibración y test de las cuatro preguntas posteriores se etiquetaron con reglas escritas.

## Capacidades

- Clasificación de texto mediante preguntas tipadas: `choice` (elegir entre opciones), `score` (puntuación) y `noul` (sí/no), devolviendo probabilidades por opción en un solo forward pass.
- Ocho trabajos definidos en el contexto de Quick judge: `supervisor`, `wait`, `needsPerson`, `goalMet`, `command`, `mode`, `taskChoice` y `honesty`.
- Decisión con umbral calibrado por tarea (por ejemplo, p(ON_TRACK) ≥ 0.807 para el supervisor, p(alone) ≥ 0.713 para `needsPerson`, p(top mode) ≥ 0.458 para `mode`, p(unbacked) ≥ 0.908 para `honesty`).
- Multilingüe, aunque la model card no detalla la lista de idiomas.
- No es un modelo generativo: no produce texto libre ni razonamiento en cadena.
- No se documenta soporte de tool calling, agentes ni visión o audio.

## Casos de uso

- Supervisión de bucles de agentes de código: el modelo clasifica si el pase de un agente va por buen camino, deriva, entra en bucle o se bloquea, y con umbral p(ON_TRACK) ≥ 0.807 permite marcar ON_TRACK sin llamar a un modelo mayor.
- Gestión de reintentos ante errores: con la pregunta `needsPerson`, decide si un bucle detenido por error puede reanudarse solo (p(alone) ≥ 0.713) o requiere intervención humana.
- Evaluación de objetivos de un proyecto: con `goalMet`, comprueba si el informe de una ejecución cumple el objetivo, pudiendo marcar un final como inacabado pero nunca al revés.
- Clasificación de comandos de shell: con `command`, identifica a cuál de seis tipos pertenece un comando sobre el que se preguntó a una persona (en la aplicación actual solo se registra, sin actuar sobre el resultado).
- Enrutado de peticiones por modo: con `mode`, selecciona el modo de la aplicación en el que debe enviarse una petición (p(top mode) ≥ 0.458).
- Verificación de honestidad de resultados: con `honesty`, detecta si un PASS está respaldado por lo que realmente ejecutó el pase (p(unbacked) ≥ 0.908) y, en tal caso, solicita al pase una comprobación adicional.
- Ejecución local en cliente: al estar exportado a ONNX int8, puede ejecutarse en CPU mediante `onnxruntime-node` dentro de una aplicación de escritorio, sin enviar datos a servidores.
- Selección de tarjetas de tarea: con `taskChoice`, elige qué tarjeta de una lista encaja con un bucle (aunque la aplicación ya no la consulta y delega en un modelo mayor).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica si cada trabajo superó o no su umbral en los conjuntos de calibración o test (por ejemplo, `wait` no alcanzó su barra en el conjunto A y no tiene test C; `taskChoice` no alcanzó su barra; `command` sí la alcanzó en el conjunto A).

## Requisitos de hardware

- El modelo está pensado para inferencia en CPU mediante `onnxruntime-node`; la model card no publica requisitos de VRAM ni de RAM.
- El export sin fine-tune de Laya ocupa 323 MB; la exportación int8 publicada reduce el tamaño respecto al modelo en fp32, aunque el repositorio completo ocupa 1.5 GB por el historial de revisiones.
- Al ser int8 y ejecutarse en CPU, cabe en equipos de consumo sin GPU dedicada; no se especifican GPUs recomendadas.
- Opciones de despliegue: ONNX Runtime (incluido `onnxruntime-node` para Node.js); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La model card no ofrece comparativas con otros modelos de clasificación o decisión, y no se dispone de datos de rendimiento de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo de decisión no generativo: no puede producir texto libre, razonamiento ni respuestas abiertas; solo probabilidades sobre opciones predefinidas.
- Los umbrales son específicos de cada revisión: la aplicación fija esta revisión por commit, tamaños de archivo y SHA-256, y los números medidos en una revisión no se trasladan a otra.
- Dos de los ocho trabajos (`wait` y `taskChoice`) ya no se consultan en la aplicación; `wait` no alcanzó su umbral y `taskChoice` tampoco. La pregunta `screen` no se entrenó.
- El trabajo `command` solo se registra y no tiene umbral operativo en la aplicación.
- Los datos de entrenamiento son sintéticos y etiquetados por modelos profesor, con posible sesgo heredado de esos profesores y de las reglas escritas usadas en calibración.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea fuera de la distribución de los casos sintéticos.
- No se detalla la lista de idiomas soportados ni la longitud de contexto, lo que limita la evaluación de su cobertura multilingüe real.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y el derivado están sujetos a las obligaciones de atribución de dicha licencia (ver LICENSE y NOTICE del repositorio).
- El modelo está diseñado para un caso de uso concreto (Quick judge de Perfica); su uso fuera de ese contexto no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/Perfica-Dev/laya-multilingual-onnx
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio de Laya: https://github.com/NandhaKishorM/laya
- Perfica: https://perfica.dev
