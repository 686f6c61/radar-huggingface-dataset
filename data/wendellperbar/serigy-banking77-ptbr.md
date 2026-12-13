# wendellperbar/serigy-banking77-ptbr

## Resumen

Serigy Banking77 PT-BR es un conjunto de pesos (un comité de cinco cabezas de clasificación) pensado para el triaje de mensajes de clientes bancarios en portugués de Brasil. Lo desarrolla wendellperbar y se apoya en un LLM congelado, maritaca-ai/S5-nano, como extractor de características: el texto se lee una sola vez y cada cabeza responde preguntas tipadas que el integrador formula libremente (elección entre opciones, índice en una escala ordenada y verdadero/falso), devolviendo confianza y una medida de incertidumbre entre cabezas.

El modelo no es un LLM completo ni redistribuye el modelo base: el repositorio contiene unos 23 MB de pesos entrenados (cinco ficheros safetensors de aproximadamente 1,15 M de parámetros cada uno) más un manifiesto y utilidades de uso. La inferencia se realiza a través de la SDK serigy, que descarga el S5-nano (4,7 B de parámetros, unos 9,3 GB en bf16) y un encoder MiniLM multilingüe desde sus repositorios originales.

Su relevancia práctica está en el enfoque: en lugar de un clasificador cerrado de 77 intenciones, ofrece primitivas tipadas con calibración de confianza y un modo de escape explícito, lo que permite adaptar las preguntas al flujo real de atención al cliente sin reentrenar. Está entrenado sobre c2d-usp/banking77-pt-br y se publica con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Comité de cinco cabezas de clasificación sobre LLM congelado (S5-nano) con encoder MiniLM multilingüe; paradigma "system-one" con lectura única del texto |
| Parametros totales | Aproximadamente 1,15 M por cabeza, cinco cabezas (unos 5,75 M en pesos entrenados); el modelo base S5-nano tiene 4,7 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para las cabezas; el modelo base se usa en bf16 o mediante backend MLX (fp32 en CPU, unos 19 GB) |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (membro_0..4.safetensors) más comite.json y ficheros .json auxiliares |

## Arquitectura y entrenamiento

El sistema combina un LLM congelado (S5-nano) que actúa como lector del mensaje y cinco cabezas ligeras entrenadas con semillas 42 a 46, cada una de aproximadamente 1,15 M de parámetros. El texto se procesa una sola vez y las cabezas responden a preguntas tipadas: `Escolha` (elección entre 2 y 6 opciones con claves y descripciones libres), `Indice` (posición en una escala ordenada, calculada como suma de k por su probabilidad) y `Verdadeiro` (probabilidad de que una proposición sea cierta). Cada respuesta incluye `confidence` para la decisión y `uncertainty` para medir el acuerdo entre cabezas.

El entrenamiento parte de tres preguntas originales (asunto, urgencia y si es solo una duda) y de un banco de paráfrasis con claves, descripciones variadas, polaridad invertida y opción de escape. El manifiesto comite.json incluye temperaturas y cuantiles de referencia de la incertidumbre. El modelo base no se redistribuye: la SDK lo descarga con revisión fijada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de intención bancaria en portugués mediante preguntas tipadas configurables por el usuario.
- Elección entre categorías (`Escolha`) con claves y descripciones libres, incluyendo opción de escape `nenhuma_das_anteriores`.
- Estimación de urgencia o prioridad en escalas ordenadas (`Indice`) de cuatro niveles.
- Respuestas booleanas (`Verdadeiro`) para proposiciones como si el cliente solo plantea una duda.
- Calibración de confianza por respuesta y medida de incertidumbre basada en la concordancia entre las cinco cabezas.
- Lectura única del texto por el LLM congelado, de modo que preguntas adicionales sobre el mismo mensaje tienen coste marginal bajo.
- Triaje sobre cinco áreas conocidas: tarjeta, transferencias y pagos, tasas y cobros, recarga y saldo, cuenta y registro.
- Soporte de backend torch (CUDA, MPS, CPU) y backend MLX opcional para GPU de Apple Silicon.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Triaje de bandeja de entrada bancaria: cada mensaje entrante se clasifica con `Escolha` en tarjeta, pagos, cobros, recarga o cuenta, y se enruta a la cola correspondiente; la lectura única del S5-nano permite procesar lotes con coste controlado.
- Priorización de tickets: con `Indice` se asigna urgencia en cuatro niveles (duda de rutina, solicitud sin perjuicio, cliente bloqueado o importe erróneo, posible fraude o pérdida) y se ordena la cola de atención.
- Detección de fraude preliminar: la combinación de la categoría de tarjeta y el nivel máximo de urgencia permite marcar mensajes que mencionan compras no reconocidas o robo de tarjeta para revisión humana inmediata.
- Filtrado de consultas simples: `Verdadeiro` responde si el cliente solo plantea una duda, lo que permite desviar esas consultas a respuestas automáticas o a base de conocimiento sin intervención de un agente.
- Enrutado con escape controlado: al incluir `nenhuma_das_anteriores`, los mensajes sobre préstamos o inversiones, fuera de las cinco áreas conocidas, se derivan a un flujo genérico en lugar de forzar una categoría incorrecta.
- Adaptación a la taxonomía propia del banco: el integrador renombra, agrupa o reduce las opciones sin reentrenar, usando descripciones cortas y concretas para mantener la precisión.
- Señalización para revisión humana: los casos con `uncertainty` alta (cabezas en desacuerdo) se escalan a un agente, lo que reduce el riesgo de clasificaciones erróneas en producción.
- Prototipado rápido en notebooks: el quick start incluido permite probar preguntas libres sobre mensajes reales antes de integrar el modelo en un servicio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona scorecards en la carpeta `figuras/` (preguntas libres y originales, y comparación con el Jev) y una versión multi-LLM con precisión similar dentro del intervalo de confianza del 95 %, pero no se incluyen cifras numéricas en la información proporcionada.

## Requisitos de hardware

- Pesos entrenados: unos 23 MB en disco; el grueso del coste está en el modelo base.
- Modelo base S5-nano: 4,7 B de parámetros; en bf16 ocupa unos 9,3 GB de memoria (valor por defecto en GPU) y en fp32 en CPU unos 19 GB.
- Encoder MiniLM multilingüe adicional, descargado por la SDK en la primera ejecución.
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el backend torch selecciona CUDA, MPS o CPU automáticamente.
- En GPU de consumo: no se confirma compatibilidad con tarjetas concretas; los 9,3 GB en bf16 sugieren que encaja en GPUs con al menos 12 GB de VRAM, pero este dato no está confirmado por el autor.
- Despliegue: SDK serigy (`pip install "serigy>=0.5"`), con extra `serigy[mlx]` para GPU de Mac con Apple Silicon. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serigy Banking77 PT-BR | 5 cabezas de ~1,15 M sobre S5-nano (4,7 B) | No disponible | Preguntas tipadas con calibración e incertidumbre | Apache 2.0 | Hugging Face, vía SDK serigy |
| Serigy Banking77 PT-BR multi | 3 LLMs congelados, sensores de ~21 GB | No disponible | Igual, con tres LLMs; precisión similar dentro del IC95 | No disponible | Hugging Face |
| Clasificadores BERT de intenciones | Típicamente 100-300 M | 512 tokens habituales | Clasificación cerrada de etiquetas fijas | Variable | Amplia |

La información disponible no permite comparar con alternativas de la misma categoría en términos de rendimiento numérico.

## Limitaciones y advertencias

- Solo reconoce cinco áreas de asunto (tarjeta, transferencias y pagos, tasas y cobros, recarga y saldo, cuenta y registro); temas como préstamos o inversiones no se identifican y deben canalizarse mediante la opción de escape.
- Claves y descripciones muy distintas de las del entrenamiento cuestan algunos puntos de precisión, según la propia model card.
- Niveles del `Indice` con un sentido distinto al aprendido (por ejemplo, "hoy"/"ahora") cuestan entre 12 y 15 puntos.
- Con nombres de escape que el modelo no ha visto, como `outros`, elige la opción de escape con menos frecuencia que con `nenhuma_das_anteriores`.
- El repositorio no contiene código de inferencia: el uso depende de la SDK serigy y de la descarga del modelo base y del encoder desde sus repositorios originales.
- El modelo base S5-nano requiere unos 9,3 GB en bf16 o unos 19 GB en fp32 en CPU, lo que limita el despliegue en entornos con poca memoria.
- No se han publicado cifras de benchmarks ni datos sobre sesgos en la información disponible; la incertidumbre entre cabezas debe usarse como señal de escalado a revisión humana.
- Idioma limitado al portugués; no se documenta soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base S5-nano y del encoder MiniLM, que se descargan por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wendellperbar/serigy-banking77-ptbr
- Versión multi-LLM: https://huggingface.co/wendellperbar/serigy-banking77-ptbr-multi
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Encoder MiniLM multilingüe: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset Banking77 PT-BR: https://huggingface.co/datasets/c2d-usp/banking77-pt-br
- SDK serigy en PyPI: https://pypi.org/project/serigy/
- Notebook de inicio rápido: https://huggingface.co/wendellperbar/serigy-banking77-ptbr/blob/main/notebook_quick_start_with_Serigy.ipynb
