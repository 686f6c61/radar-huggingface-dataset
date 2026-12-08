# nmilian/pii-wsp-ettin-7m

## Resumen

`pii-wsp-ettin-7m` es un modelo de clasificación de tokens (token-classification) para la detección y el redactado de información personal identificable (PII) en inglés. Lo publica el desarrollador independiente nmilian como parte del proyecto `tiny-pii-redactor`, una herramienta de línea de comandos escrita en Rust sobre Candle que se ejecuta íntegramente en CPU, sin necesidad de intérprete de Python. El modelo deriva del checkpoint `kalyan-ks/ettin-17m-nemotron-pii` (16,89 M de parámetros, 33,0 MB), del que conserva la arquitectura y el cabezal de clasificación.

La propuesta es la compresión agresiva: se mantiene intacto el backbone transformer (7 capas ModernBERT, 4,00 M de parámetros) y las 107 filas BIO del clasificador, y se comprime únicamente la tabla de embeddings, que en el modelo original concentra el 76,3 % de los parámetros (12,89 M de 16,89 M). El resultado son 6,93 M de parámetros y 6,69 MB de pesos en el formato por defecto, con una ventana de fragmentación de 1.024 tokens y un vocabulario podado de 50.368 a 19.764 entradas.

Su relevancia práctica está en el despliegue: con ~53 MB de RSS y una latencia mediana de ~37 ms por documento en un Ryzen 5 5600X con 4 hilos, permite redactar PII en local y de forma offline en entornos donde no es viable enviar texto a un servicio externo. El modelo declara 96,76 de F1 micro en las 35 entidades principales y 92,56 en las 55 entidades del dataset Nemotron-PII.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder-only), 7 capas con atención global cada 3 capas |
| Parametros totales | 6.965.418 (6,93 M: 4,00 M backbone + 2,93 M embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana deslizante de 128 tokens; ventana de fragmentación por defecto de 1.024 tokens con solapamiento para documentos largos |
| Tipos de cuantizacion | INT8 por fila (variantes por defecto y `lossless-9m`), INT4 en embeddings + INT8 en cuerpo (`ultra-5mb`); el cargador expande todo a `f32` en tiempo de ejecución |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors con formato cuantizado propio y disposición híbrida de embeddings; no cargable con `transformers.AutoModelForTokenClassification` |
| Cabezas de atencion | 4 |
| Tamano oculto | 256 |
| Tamano intermedio | 384 (GeGLU) |
| Vocabulario | 19.764 (podado desde 50.368) |
| Etiquetas | 107 etiquetas BIO (55 tipos de entidad, 35 principales por defecto) |
| Memoria en ejecucion (RSS) | ~53 MB (por defecto) / ~61 MB (`lossless-9m`) |
| Latencia mediana en CPU | ~37 ms por documento (Ryzen 5 5600X, 4 hilos); ~60-70 ms en arranque en frío |
| Tamano del repo | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 7 capas con atención global en cada tercera capa, 4 cabezas de atención, tamaño oculto 256 e intermedio 384 con activación GeGLU, y una ventana deslizante de 128 tokens. La salida es una clasificación token a token sobre 107 etiquetas BIO que cubren 55 tipos de entidad, de las cuales 35 forman el conjunto principal por defecto. No es un modelo generativo: no produce texto libre, sino etiquetas y offsets sobre el texto de entrada.

El entrenamiento original corresponde al modelo base `kalyan-ks/ettin-17m-nemotron-pii`, entrenado sobre el dataset `nvidia/Nemotron-PII`. La compresión a esta variante se realizó sin fine-tuning ni pasos de gradiente: se podó el vocabulario, se compactó la tabla de embeddings y se cuantizaron los pesos para almacenamiento. La model card indica que las decisiones de compresión y decodificación se validaron sobre una partición separada, y que las estadísticas de tokens y auditorías provienen del split `train`. La cuantización solo reduce el tamaño de descarga: el cargador de referencia expande todos los tensores a `f32` al arrancar, por lo que la memoria y la latencia son prácticamente idénticas entre variantes.

## Capacidades

- Detección de PII en texto inglés con spans tipados, offsets en bytes y caracteres, y puntuación de confianza por span.
- Cobertura de 55 tipos de entidad en modo completo y 35 entidades principales en el modo por defecto.
- Redactado configurable: etiquetas tipadas (`[EMAIL]`), marcadores indexados reversibles (`<EMAIL_1>`), máscaras de longitud fija o preservando longitud, eliminación del span y salida JSON.
- Procesamiento de documentos de cualquier longitud mediante fragmentación con solapamiento en ventanas de 1.024 tokens.
- Ejecución local en CPU mediante CLI en Rust sobre Candle, sin dependencia de Python ni de red.
- No soporta tool calling, function calling, razonamiento multi-paso ni generación de texto: es exclusivamente un clasificador de tokens.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Redactado de PII en pipelines de registro: el CLI procesa lotes de documentos en CPU con ~37 ms por documento y salida JSON, lo que permite integrarlo como etapa previa al almacenamiento de logs sin enviar datos a terceros.
- Cumplimiento y privacidad en entornos aislados: al ejecutarse offline con ~53 MB de RSS, encaja en máquinas sin GPU y en redes segmentadas donde el texto no puede salir del perímetro.
- Anonimización de datasets para entrenamiento: la sustitución por marcadores indexados reversibles permite mantener la correlación entre menciones de la misma entidad dentro de un corpus.
- Preprocesado de tickets de soporte: la detección de nombres, correos, SSN, fechas de nacimiento e IPv4 permite enmascarar conversaciones antes de reutilizarlas en analítica o evaluación de modelos.
- Filtrado en herramientas de desarrollo: la model card ejemplifica la detección de CVV y claves de API, útil para bloquear secretos en commits, issues o telemetría antes de su persistencia.
- Escaneo de documentos largos: la fragmentación con solapamiento en ventanas de 1.024 tokens permite recorrer contratos o expedientes completos de extremo a extremo.
- Integración en servicios de borde o dispositivos con recursos limitados: el tamaño de 6,69 MB de pesos y la ejecución en CPU lo hacen desplegable en contenedores pequeños o equipos de escritorio.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) sobre 20.000 documentos sintéticos en inglés de `nvidia/Nemotron-PII` (split `test`, formatos de EE. UU. e internacionales):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Deteccion de PII (35 entidades principales) | nvidia/Nemotron-PII (test sellado de 20k) | F1 micro exact-span (Core-35) | 96,76 |
| Deteccion de PII (35 entidades principales) | nvidia/Nemotron-PII (test sellado de 20k) | Precision (Core-35) | 96,92 |
| Deteccion de PII (35 entidades principales) | nvidia/Nemotron-PII (test sellado de 20k) | Recall (Core-35) | 96,60 |
| Deteccion de PII (55 entidades) | nvidia/Nemotron-PII (test sellado de 20k) | F1 micro exact-span (All-55) | 92,56 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas generativas, que no aplican a este modelo.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con ~53 MB de RSS en la variante por defecto y ~61 MB en `lossless-9m`.
- GPU recomendadas: no aplica; el runtime de referencia es un CLI en Rust sobre Candle orientado a CPU.
- GPU de consumo: irrelevante para el despliegue previsto; cualquier CPU x86 moderna sirve.
- Despliegue: CLI en Rust sobre Candle (runtime oficial); no es cargable directamente con `transformers.AutoModelForTokenClassification` por su formato cuantizado propio y su disposición híbrida de embeddings, por lo que no hay soporte directo documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: ~37 ms mediana por documento en Ryzen 5 5600X con 4 hilos; ~60-70 ms de arranque en frío.
- Almacenamiento: 6,69 MB de pesos por defecto más ~639 KB de tokenizer; 8,72 MB en `lossless-9m` y 5,44 MB en `ultra-5mb`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 PII | Licencia | Formato y ejecucion |
|---|---|---|---|---|---|
| `pii-wsp-ettin-7m` (por defecto) | 6,93 M | Ventana 128, fragmentacion 1.024 | 96,76 (Core-35) / 92,56 (All-55) | MIT | Safetensors cuantizado propio, CLI Rust en CPU |
| `lossless-9m` (variante incluida) | 9,06 M | Ventana 128, fragmentacion 1.024 | No disponible por variante | MIT | Safetensors cuantizado propio, CLI Rust en CPU |
| `kalyan-ks/ettin-17m-nemotron-pii` (base) | 16,89 M | No disponible | No disponible | No disponible en la informacion | BF16, 33,0 MB, cargable con transformers |

No se dispone en la información proporcionada de resultados de benchmarks de alternativas comparables de la misma categoría, por lo que la comparación de rendimiento se limita al modelo base y a las variantes del propio repositorio.

## Limitaciones y advertencias

- Solo inglés: el modelo declara el idioma `en` y no cubre otros idiomas.
- Es un clasificador, no un generador: no puede resumir, reescribir ni razonar sobre el texto; únicamente etiqueta spans.
- Ventana de atención de 128 tokens: los documentos largos dependen de la fragmentación con solapamiento, lo que puede introducir errores en fronteras de fragmento.
- Formato propietario: la cuantización y la disposición híbrida de embeddings impiden la carga directa con la API estándar de transformers, lo que limita la portabilidad a otros runtimes.
- La cuantización no reduce memoria ni latencia en ejecución, solo el tamaño de descarga; no debe esperarse una ganancia de velocidad por usar `ultra-5mb`.
- Los resultados de benchmarks están declarados por el autor con `verified: false` y proceden de documentos sintéticos; el rendimiento en texto real puede diferir.
- Riesgo de falsos negativos y positivos inherente a la detección de PII: la cobertura de 55 entidades no garantiza la captura de formatos locales o entidades fuera del esquema.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base y del dataset `nvidia/Nemotron-PII` para el caso de uso concreto.
- El repositorio figura con 0.0 GB de tamaño y 46 descargas, con nula tracción comunitaria; no hay evidencia de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nmilian/pii-wsp-ettin-7m
- Repositorio GitHub del proyecto: https://github.com/nelsonmilian/tiny-pii-redactor
- Releases del CLI: https://github.com/nelsonmilian/tiny-pii-redactor/releases
- Informe de experimentos: https://huggingface.co/nmilian/tiny-pii-redactor-7m/blob/main/docs/EXPERIMENT_REPORT.md
- Modelo base: https://huggingface.co/kalyan-ks/ettin-17m-nemotron-pii
- Dataset: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Candle (runtime): https://github.com/huggingface/candle
- Licencia: https://github.com/nelsonmilian/tiny-pii-redactor/blob/main/LICENSE
