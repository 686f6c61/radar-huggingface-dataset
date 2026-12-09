# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ6e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ6e es una cuantización mixta del modelo LFM2.5-1.2B-Instruct, publicada por el usuario TiGa-RCE. No se trata de un modelo entrenado desde cero, sino de una conversión de pesos a formato MLX con cuantización de precisión mixta realizada mediante la herramienta oQ de oMLX (versión v0.8.6rc1), orientada a la inferencia eficiente en hardware Apple Silicon. El checkpoint resultante ocupa 0,913 GiB y pesa una media efectiva de 6,700 bits por peso.

El modelo base pertenece a la familia LFM2.5, de la que no se proporciona información adicional en la model card más allá del nombre y el tamaño (1.170 millones de parámetros). La relevancia de esta publicación es fundamentalmente práctica: ofrece una versión de 6 bits lista para ejecutarse con la librería MLX en equipos con memoria unificada, reduciendo el espacio en disco y el consumo de memoria frente al checkpoint original en BF16.

La información disponible es muy limitada: la model card solo documenta el proceso de cuantización y el desglose de bits por tensor. No se detallan la arquitectura, los datos de entrenamiento, los idiomas, la licencia ni los benchmarks del modelo base, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5, detalles no publicados en la card) |
| Parametros totales | 1.170.340.608 (1,170B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta MLX: affine 6-bit grupo 64 (90,044% de los pesos), affine 8-bit grupo 64 (9,945%), BF16 (0,011%); media efectiva 6,700 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base LFM2.5-1.2B-Instruct en la documentación proporcionada. La model card únicamente describe el proceso de cuantización: los pesos se convirtieron con oQ (oMLX v0.8.6rc1) aplicando una política de precisión mixta en la que el 90,044% de los pesos lógicos (1,054B parámetros) se almacenan en affine 6-bit con grupo de 64, el 9,945% (0,116B) en affine 8-bit con grupo de 64, y un 0,011% residual permanece en BF16. El resultado es un checkpoint de 0,913 GiB con una media efectiva de 6,700 bits por peso.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF, DPO u otras etapas de alineación. La única innovación técnica descrita es el propio esquema de cuantización mixta de oQ, que asigna mayor precisión (8 bits) a un subconjunto reducido de tensores presumiblemente más sensibles y 6 bits al resto, equilibrando tamaño y fidelidad numérica. La card indica además que el modelo fue re-cuantizado el 2026-12-09 con oMLX v0.8.6rc1 y recomienda volver a descargarlo si se tenía una copia anterior.

## Capacidades

- Generación de texto instructivo: el sufijo "Instruct" del modelo base indica ajuste para seguir instrucciones, aunque no se detallan las capacidades concretas en la card.
- Razonamiento, código y matemáticas: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución nativa en Apple Silicon mediante MLX: es la capacidad verificable de esta publicación, al estar empaquetada en formato MLX cuantizado.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint de 0,913 GiB cabe holgadamente en equipos Apple Silicon de gama media (por ejemplo, 8 GB de memoria unificada), permitiendo ejecutar un modelo de 1,2B en local sin GPU dedicada mediante la librería MLX.
- Prototipado rápido de aplicaciones de chat: al ser una variante "Instruct" de pequeño tamaño, sirve para iterar sobre prompts y flujos conversacionales en un portátil antes de escalar a modelos mayores.
- Pruebas de cuantización y evaluación de calidad: útil para investigadores que quieran medir la degradación de un modelo de 1,2B al pasar de BF16 a una media de 6,7 bits/peso con el esquema mixto de oQ.
- Asistentes embebidos en herramientas de desarrollo para macOS: al integrarse con MLX, puede incorporarse en scripts y utilidades locales que requieran generación de texto sin conexión a servicios externos.
- Filtrado y clasificación de texto en local: tareas de etiquetado o resumen de documentos cortos donde el coste de un modelo grande no está justificado y se prioriza la privacidad de los datos.
- Docencia y experimentación con cuantización: el desglose explícito de bits por tensor de la card lo convierte en un ejemplo didáctico de cómo se distribuye la precisión en una cuantización mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 0,913 GiB de pesos en disco; en memoria, el checkpoint MLX cuantizado ronda 1 GB más las activaciones y la caché KV, que dependen de la longitud de contexto (no documentada).
- GPU recomendadas: hardware Apple Silicon con soporte MLX (familias M1, M2, M3, M4 y posteriores). No aplica a GPU NVIDIA o AMD en su formato actual, al estar empaquetado para MLX.
- ¿Cabe en consumer GPU? Cabe en cualquier Mac con memoria unificada de 8 GB o superior; en el ecosistema NVIDIA requeriría reconversión a otro formato (no incluida en este repo).
- Opciones de despliegue: librería MLX y herramientas compatibles con MLX (por ejemplo, mlx-lm). No se proporcionan pesos GGUF para llama.cpp u Ollama, ni formato para vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-oQ6e (este) | 1,170B | no disponible | safetensors MLX, 6,7 bits/peso efectivos | no disponible | Hugging Face (0 descargas) |
| Modelo base LFM2.5-1.2B-Instruct | 1,170B (presumible) | no disponible | no disponible | no disponible | no disponible en la informacion |
| Otras cuantizaciones MLX de la familia LFM2.5 | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría; la información proporcionada no incluye benchmarks ni especificaciones del modelo base más allá del recuento de parámetros.

## Limitaciones y advertencias

- La model card no declara licencia; no puede asumirse uso comercial sin verificar la licencia del modelo base LFM2.5-1.2B-Instruct en su repositorio original.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- La cuantización a una media de 6,7 bits/peso puede introducir degradación de calidad respecto al checkpoint original en BF16; no se aportan métricas que cuantifiquen esa pérdida.
- El formato es exclusivamente MLX: no es directamente utilizable en llama.cpp, Ollama, vLLM o TGI sin conversión adicional.
- Repositorio sin descargas ni likes en el momento de la consulta y publicado por un usuario individual (TiGa-RCE), no por el equipo del modelo base; conviene contrastar la integridad de los pesos con el checkpoint oficial.
- La card advierte de que hubo una re-cuantización el 2026-12-09; copias anteriores pueden diferir y deberían descartarse.
- No hay información sobre longitud de contexto, lo que impide planificar aplicaciones con ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ6e
- Repositorio de la herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
