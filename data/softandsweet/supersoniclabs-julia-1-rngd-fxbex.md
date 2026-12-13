# softandsweet/supersoniclabs-julia-1-rngd-fxbex

## Resumen

Julia-1 RNGD FXBEX es un paquete de despliegue para el modelo de decisión SupersonicLabs/Julia-1, publicado por el usuario softandsweet. No se trata de un modelo de lenguaje generativo al uso, sino de un perfil de decisión acotado: recibe un estado y un conjunto de preguntas con tres opciones y devuelve la elección y sus probabilidades. El paquete está etiquetado como `text-classification`, `decision-model` y `furiosa-rngd`, y su función es ejecutar el modelo base sobre aceleradores NPU de Furiosa mediante el runtime fxbx.

El repositorio no contiene una copia de los pesos. En su lugar incluye un plan de ejecución (`julia.fxbx`) que mapea cada tensor directamente al checkpoint original de SupersonicLabs/Julia-1 (revisión 9c4e0c58), descargándolo desde la caché de Hugging Face y verificando su SHA-256 antes de convertirlo a BF16 y cargarlo en la NPU. Solo se añaden cuatro frecuencias de embeddings posicionales rotatorios que no están en el original.

La relevancia de este paquete es de infraestructura: demuestra una ruta de despliegue de un modelo de decisión sobre hardware NPU con una mejora notable de latencia y número de ejecuciones respecto a la versión FP32 previa. Está pensado para un caso de uso muy concreto (decisiones de atención al cliente con preguntas de opción múltiple) y con un límite estricto de 40 tokens por petición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de decisión; el paquete es un plan de ejecución NPU) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 40 tokens por petición (límite del perfil de decisión) |
| Tipos de cuantizacion | BF16 en NPU (conversión desde el checkpoint original); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la model card está en coreano, pero no se declaran idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | plan de ejecución `.fxbx` (no incluye pesos; referencia `model.safetensors` del modelo base) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base SupersonicLabs/Julia-1: no se detallan tipo de transformer, número de capas, dimensión oculta ni volumen de datos de entrenamiento. Lo que sí se documenta es el mecanismo de empaquetado: el plan de ejecución `julia.fxbx` enlaza cada peso del checkpoint original por nombre de tensor, incluyendo el rango de filas de las proyecciones q/k/v empaquetadas, y añade únicamente cuatro frecuencias de embeddings posicionales rotatorios ausentes en el original. La tokenización y la normalización de probabilidades se ejecutan en el host, no en la NPU.

El paquete incorpora un binario de ejecución fusionado con 144 grupos de operaciones, lo que reduce las invocaciones a la NPU de 2.047 a 162 por lote de prueba. La validación se realizó el 2026-11-19 en un servidor RNGD con fxbx 0.9.4, comparando contra la release FP32 anterior (`2026.4.0-choice40-fxbx1-compat1`) sobre seis consultas: coincidencia total en la opción elegida y diferencia máxima de probabilidad de 0,012, con un error L2 relativo de 0,0115 respecto a la referencia FP32 en CPU.

## Capacidades

- Clasificación de decisión: dado un estado y un conjunto de preguntas con tres opciones, devuelve la opción seleccionada y las probabilidades asociadas.
- Perfil acotado a 40 tokens por petición, incluyendo estado y opciones.
- Tokenización y cálculo de probabilidades en el host mediante el adaptador Python incluido.
- Ejecución sobre NPU Furiosa RNGD a través del runtime fxbx.
- Servicio HTTP mediante `fxbx serve` con endpoint `/predict` que acepta JSON con `state` y `questions`.
- Modo de muestreo de ejemplo mediante `fxbx run ... --sample`.
- No se documentan capacidades de generación libre, razonamiento multi-paso, tool calling, visión ni audio.

## Casos de uso

- Enrutamiento de consultas de atención al cliente: el modelo recibe el estado de la conversación y un conjunto de preguntas de clasificación con tres opciones para decidir la siguiente acción (por ejemplo, derivar a facturación, pedir aclaración o cerrar el caso). El límite de 40 tokens obliga a estados muy compactos.
- Clasificación de intención en formularios de soporte: con un estado resumido y opciones predefinidas, el modelo devuelve la categoría más probable, apto para preclasificar tickets antes de un agente humano.
- Triage de incidencias en pipelines internos: integrado vía `/predict`, permite etiquetar automáticamente eventos o mensajes cortos con una de tres categorías.
- Despliegue en hardware NPU dedicado: adecuado para entornos donde se quiere descargar la CPU y ejecutar la inferencia en aceleradores Furiosa RNGD, con latencias de decenas de milisegundos.
- Evaluación de modelos de decisión en investigación: sirve como referencia para comparar implementaciones FP32 frente a BF16 en NPU, dado que la model card publica métricas de fidelidad numérica.
- Prototipado de asistentes de decisión con opciones cerradas: útil cuando el problema se puede formular como elección entre tres alternativas y no requiere generación de texto libre.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas de validación de la implementación:

| Metrica | Resultado |
|---|---|
| Coincidencia de elección (6 consultas, BF16 NPU vs FP32) | 6 de 6 |
| Diferencia máxima de probabilidad | 0,012 |
| Error L2 relativo del plan de ejecución vs FP32 CPU | 0,0115 |
| Invocaciones a NPU por lote | 162 (antes 2.047) |
| Tiempo por petición (mediana) | 16,5 ms (antes 245 ms) |

## Requisitos de hardware

- Acelerador NPU Furiosa RNGD (validado en el servidor RNGD número 5).
- SDK Furiosa Torch/TCC 2026.4.0 y PyTorch 2.10.0+cpu en el entorno Python del SDK.
- Paquete `fxbx[weights]>=0.9.4` y `transformers==5.20.2`.
- Tamaño del repositorio: 1,3 GB (incluye plan de ejecución, binario fusionado y adaptadores; los pesos se descargan aparte desde la caché de Hugging Face).
- No se documenta despliegue en GPU convencional (A100, H100, RTX 4090) ni en vLLM, llama.cpp, Ollama o TGI; el paquete está atado al runtime fxbx y a la NPU Furiosa.
- Latencia medida: 16,5 ms de mediana por petición en el servidor de validación.
- Herramienta de diagnóstico: `fxbx doctor` para verificar SDK y NPU.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (modelos de decisión empaquetados para NPU Furiosa) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- Alcance muy restringido: una pregunta, tres opciones y un máximo de 40 tokens por petición; entradas más largas requieren recortar el estado o las descripciones.
- No es un modelo generativo: no produce texto libre, razonamiento multi-paso ni código.
- Dependencia de hardware específico: requiere NPU Furiosa RNGD y el SDK Furiosa Torch/TCC 2026.4.0; no se documenta ejecución en GPU de propósito general.
- El repositorio no contiene los pesos: la ejecución depende de la disponibilidad del checkpoint original en Hugging Face y de la verificación SHA-256 en la caché.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones al respecto; al ser un clasificador de opciones cerradas, el riesgo se limita a elecciones incorrectas dentro del conjunto de opciones.
- Idiomas soportados no declarados; la model card está en coreano y no se especifica cobertura multilingüe.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar la licencia del modelo base SupersonicLabs/Julia-1 antes de producción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/softandsweet/supersoniclabs-julia-1-rngd-fxbex
- Modelo base: https://huggingface.co/SupersonicLabs/Julia-1
- Revisión del checkpoint original: https://huggingface.co/SupersonicLabs/Julia-1/tree/9c4e0c5870f7841fb74a23033eab723b3fea7bd7
