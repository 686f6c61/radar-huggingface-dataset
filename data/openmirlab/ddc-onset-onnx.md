# openmirlab/ddc-onset-onnx

## Resumen

`openmirlab/ddc-onset-onnx` es una conversión verificada a ONNX del modelo de detección de onsets (inicios de nota) de Dance Dance Convolution, una CNN ligera desarrollada originalmente por Chris Donahue. Lo mantiene OpenMIRLab, que además publica el frontend JavaScript reutilizable para ejecutarlo en navegador. No es un modelo de seguimiento de tempo ni de transcripción completa: su única tarea es producir una curva de saliencia de onsets a partir de audio.

El artefacto principal es un grafo ONNX de 1,3 MB en FP32 (opsets 17) que acepta características log-mel de forma dinámica `[frames, 80, 3]` y devuelve una saliencia por frame con valores en 0..1. El frontend JavaScript se encarga del preprocesado exacto a tres resoluciones sobre PCM mono float32 a 44,1 kHz y del peak picking nativo, con una tasa de frames de 100 Hz.

Su relevancia es práctica: ofrece un pipeline de análisis musical en el navegador (CPU WASM con ONNX Runtime Web) con hashes verificables, licencia MIT y trazabilidad completa del código fuente. Está pensado para aplicaciones web de música, no para cargas de trabajo de IA generativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (Dance Dance Convolution onset CNN, exportada desde TorchScript) |
| Parametros totales | no disponible (peso del ONNX: 1.296.035 bytes en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de análisis por frame con contexto denso de 7 frames en la capa dense0 |
| Tipos de cuantizacion | solo FP32 (la exportación no cuantiza) |
| Idiomas soportados | no aplica (modelo de audio) |
| Licencia | MIT |
| Formato de pesos | ONNX (opsets 17, exportador TorchScript legacy con `dynamo=False`); assets auxiliares `frontend.json`, `verification.json`, `source.tar.gz` |

## Arquitectura y entrenamiento

Es una red convolucional ligera originalmente implementada en PyTorch y entrenada por Chris Donahue sobre anotaciones de audio y colocación de pasos de Dance Dance Revolution, según la publicación de 2017 en ICML. La conversión vectoriza la CNN original por chunks, expresa el contexto de siete frames de la capa `dense0` como una `Conv1d` y pliega el one-hot fijo de dificultad CHALLENGE en el sesgo. No modifica los valores aprendidos ni aplica cuantización.

La entrada al grafo son características log-mel float32 de forma `[frames, 80, 3]` con número de frames dinámico; la salida es `salience` float32 de forma `[frames]`, con sigmoide en 0..1. El frontend JavaScript calcula el número de frames como `ceil((samples+512)/441)` para preservar los frames finales nativos. La verificación se realizó comparando contra una sesión DDC nativa sin parchear, con error máximo de saliencia ≤ 1e-4 e idénticos frames de onset seleccionados en fixtures de percusión generada y silencio, además de dos grabaciones con licencia a 6, 12 y 36 segundos. No se ha publicado una nueva evaluación de precisión de detección de onsets.

## Capacidades

- Detección de onsets en audio musical: produce una saliencia por frame a 100 Hz.
- Preprocesado de audio en el navegador: frontend JavaScript con tres resoluciones exactas sobre PCM mono float32 a 44,1 kHz.
- Peak picking nativo incluido en el frontend JS, con umbral configurable (por defecto 0,20 en 0..1).
- Ejecución en navegador mediante ONNX Runtime Web (ruta CPU WASM verificada en Chromium con ORT-Web 1.23.2).
- Dificultad fija CHALLENGE integrada en el grafo.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio generativo ni capacidades multilingües: es un modelo de señal de audio especializado.

## Casos de uso

- Anotación de onsets en editores de música web: el frontend JS procesa PCM en el navegador y devuelve índices de frame que se convierten a segundos con `index/100`, útil para marcar inicios de nota en una línea de tiempo.
- Juegos rítmicos y herramientas de creación de niveles: el modelo se entrenó con anotaciones de Dance Dance Revolution, por lo que encaja en pipelines de generación o validación de patrones de pasos a partir de audio.
- Análisis offline en el cliente sin servidor: al ejecutarse en CPU WASM con un ONNX de 1,3 MB, permite procesar audio localmente sin enviar datos a un backend.
- Sincronización de visualizaciones reactivas al ritmo: la saliencia a 100 Hz sirve para disparar efectos, partículas o cambios de escena en aplicaciones web.
- Segmentación previa en pipelines de MIR: como etapa de detección de onsets antes de tareas posteriores (transcripción, alineación), con la ventaja de ser determinista y verificable por hash.
- Integración en herramientas de edición de audio para navegador: el frontend JS y las instrucciones de instalación permiten incrustar el detector en una aplicación web existente sin publicar en npm.
- Validación de reproducibilidad en entornos de investigación: los hashes SHA256 de `ddc.onnx`, `frontend.json` y `source.tar.gz` permiten auditar exactamente qué artefacto se ejecuta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las pruebas realizadas son fixtures de paridad de implementación (error máximo de saliencia ≤ 1e-4 e idénticos frames de onset seleccionados), no una evaluación de precisión de detección de onsets.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo pesa 1,3 MB en FP32 y está pensado para ejecución en CPU.
- GPU recomendadas: no disponible; la ruta verificada es CPU WASM en Chromium con ONNX Runtime Web 1.23.2.
- Cabe en cualquier equipo con navegador moderno; no requiere GPU de consumo.
- Opciones de despliegue: ONNX Runtime Web (WASM) en navegador, según el frontend JS del snapshot de código; ONNX Runtime nativo en servidor no está verificado en la documentación.
- Latencia y throughput: no disponibles. La model card no publica mediciones de latencia ni de throughput.
- Rutas no verificadas: móvil, otros navegadores, WebGPU, conversión de tasas de muestreo arbitrarias y streaming.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openmirlab/ddc-onset-onnx | CNN de onsets en ONNX | no disponible (1,3 MB FP32) | ventana por frame con contexto de 7 frames | MIT | Hugging Face + snapshot de código |
| DDC onset original (chrisdonahue/ddc_onset) | CNN de onsets en PyTorch | no disponible | igual que la conversión | MIT | GitHub |
| Modelos de beat tracking (p. ej. madmom) | Redes de seguimiento de tempo/beat | no disponible | no disponible | varía | pip / GitHub |
| Otros detectores de onsets en ONNX | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. La diferencia principal frente al DDC original es el formato (ONNX frente a PyTorch) y la inclusión de un frontend JS verificado para navegador.

## Limitaciones y advertencias

- Es detección de onsets, no seguimiento de beat ni transcripción; no debe usarse para tareas de tempo.
- La salida `salience` no es una confianza calibrada, sino una sigmoide en 0..1.
- El umbral por defecto de 0,20 en el frontend JS proviene de un conjunto de datos pequeño y no está optimizado universalmente.
- Los índices de frame se mapean a segundos con `index/100`; la ventana de análisis no implica localización precisa de eventos ni un retardo garantizado.
- Dificultad fija CHALLENGE; no se puede cambiar sin reexportar.
- Solo está verificada la ruta CPU WASM en Chromium; móvil, otros navegadores, WebGPU, conversión de tasas y streaming no están verificados.
- Los pesos se entrenaron con audio de Dance Dance Revolution; el repositorio no redistribuye ese audio ni grabaciones de test.
- No se publican datos de sesgo, alucinación ni evaluación de precisión en onsets.
- La licencia MIT exige preservar LICENSE y la atribución de la fuente; el uso comercial está permitido bajo esos términos.
- La publicación en Hugging Face aloja ficheros, no un servicio de inferencia HTTP; hay que fijar el commit completo y verificar SHA256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openmirlab/ddc-onset-onnx
- Snapshot de código fuente: https://huggingface.co/openmirlab/ddc-onset-onnx/resolve/90989c84f4caf7167f5aa817eb825ad505c3b247/source.tar.gz
- Repositorio de conversión: https://github.com/openmirlab/ddc-onset-infer
- Guía de instalación JS: https://github.com/openmirlab/ddc-onset-infer/blob/243fc81f3b99d6cd99b3243bdb03c87b2a06c1c1/js/README.md
- Commit de exportación: https://github.com/openmirlab/ddc-onset-infer/tree/4c8d685103c91c9a129504638d5898b2e319ccc7
- Repositorio original de Chris Donahue: https://github.com/chrisdonahue/ddc_onset
- Paper Dance Dance Convolution (ICML 2017): Donahue, Lipton, McAuley, ICML 2017
