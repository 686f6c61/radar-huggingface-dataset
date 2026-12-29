# nitpicky-app/grammar-open

## Resumen

Nitpicky grammar, open set es una familia de modelos de corrección gramatical en inglés publicada por nitpicky-app bajo licencia CC BY-SA 4.0, pensada para uso comercial. El repositorio reúne cinco componentes distintos: etiquetadores basados en arquitectura GECToR (carpetas `light/`, `standard/` y `thorough/`), un modelo verificador de correcciones dudosas en safetensors (`checker/`) y un adaptador LoRA para `google/gemma-4-12B` (`12b-adapter/`). Los checkpoints de partida declarados son `microsoft/deberta-base`, `microsoft/deberta-large`, `distilroberta-base` y `google/gemma-4-12B`.

La propuesta diferencial es la licencia: la colección principal de Nitpicky (Standard, Light, Thorough y 12B) solo es gratuita para uso no comercial, mientras que este conjunto abierto no arrastra restricciones no comerciales en filas de entrenamiento, checkpoints ni modelo profesor. El coste de esa libertad es rendimiento: F0.5 de 64.5 (Standard) y 67.4 (Thorough) en BEA-2019 frente a 72.3 y 73.9 de los modelos por defecto de la app.

El repo ocupa 4.1 GB. El modelo soporta únicamente inglés, procesa una frase cada vez, y la brecha frente a los modelos por defecto se concentra en recall sobre escritura de aprendices (artículos, preposiciones, tiempos verbales y comas). En ediciones recientes de Wikipedia, con texto más propio de nativos, las cifras se igualan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Etiquetadores tipo GECToR con checkpoints DeBERTa/DeBERTa-large/RoBERTa destilado; LoRA sobre un transformer decoder (gemma-4-12B); verificador auxiliar separado |
| Parametros totales | No disponible de forma agregada (Light: 346 MB en int8 ONNX; 12B: LoRA sobre gemma-4-12B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible; las etiquetas GECToR operan sobre una frase, y el adaptador 12B se usa con una sola frase por peticion |
| Tipos de cuantizacion | int8 ONNX (Light), 32-bit ONNX (Standard y Thorough), safetensors (checker y adaptador LoRA) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX, safetensors (LoRA) |

## Arquitectura y entrenamiento

Los componentes `light/`, `standard/` y `thorough/` funcionan como editores token a token al estilo GECToR: asignan una etiqueta de edición a cada palabra y el resultado se aplica de forma iterativa varias pasadas. `light/` es un modelo ONNX de 8 bits de 346 MB; `standard/` es un modelo ONNX de 32 bits y `thorough/` es un etiquetador grande de 32 bits que se ejecuta junto con `standard/`. `checker/` es un modelo safetensors pequeño que descarta correcciones dudosas, y está incluido en las puntuaciones de Standard y Thorough aunque la aplicación no lo ejecuta. Para `12b-adapter/`, el modelo se maneja con un prompt de corrección gramatical, decodificación greedy y detención en el primer salto de línea.

Los checkpoints de partida son `microsoft/deberta-base` y `microsoft/deberta-large` (MIT), `distilroberta-base` (Apache 2.0) y `google/gemma-4-12B` (Apache 2.0). Los datos de entrenamiento proceden de ediciones y textos de C4_200M (CC BY 4.0), C4 (ODC-BY), Stack Exchange (CC BY-SA), Wikipedia a través de WikEd (CC BY-SA), REALEC (CC BY-SA 4.0), ELLIPSE y PERSUADE 2.0 (CC BY 4.0), ErAConD, Wikinews (CC BY 2.5), Tatoeba (CC BY 2.0 FR), Project Gutenberg y errores generados por los propios scripts del autor. Parte de las respuestas correctas las generó el propio 12B y parte de los datos del 12B los generó `gpt-oss-20b` (Apache 2.0); las listas de ortografía provienen de SCOWL.

## Capacidades

- Corrección gramatical en inglés, una frase por petición, orientada a errores de escritura y de aprendices.
- Etiquetado de ediciones a nivel de token con aplicación iterativa (enfoque GECToR).
- Filtrado de sugerencias ambiguas mediante un modelo verificador (`checker/`).
- Corrección mediante modelo generativo instructivo vía adaptador LoRA sobre `google/gemma-4-12B`.
- Integración CLI con el motor `nitpicky-engine-cli` (operación `check`) para procesar lotes de frases en JSON.
- Procesamiento en entornos locales o de servidor con pesos ONNX de 8 y 32 bits.
- No dispone de tool calling, visión, audio, modo pensamiento ni capacidades de agente multietapa.

## Casos de uso

- Revisión ortográfica y gramatical integrada en un editor personal: el modelo `light/` (346 MB en int8 ONNX) puede ejecutarse embebido y marcar errores comunes de forma local, sin servicio externo ni restricción por licencia.
- Corrección en un editor colaborativo comercial: `standard/` y `thorough/` son los niveles indicados cuando la aplicación necesita cumplir una licencia abierta distinta de la no comercial de la colección principal de Nitpicky.
- Verificación previa de sugerencias en productos gratuitos: `checker/` reduce falsos positivos antes de mostrar la propuesta al usuario; las puntuaciones indican una tasa de frases correctas modificadas de 3.3 a 4.2%.
- Corrección en un sistema de publicación de contenidos para redactores no nativos: la brecha frente a los modelos por defecto se centra en artículos, preposiciones, tiempo verbal y comas, que es el patrón habitual de aprendices.
- Procesamiento por lotes de documentación interna en inglés: la CLI `nitpicky-engine-cli` permite pasar un JSON de frases con la operación `check` y obtener resultados de forma reproducible.
- Corrección generativa sobre un modelo instructivo: `12b-adapter/` aporta una alternativa generativa limitada a una frase por petición, útil cuando ya se dispone de `gemma-4-12B` y no se quiere añadir otro backbone.
- Marco base para investigación en GEC abierta: los componentes y sus licencias permiten derivar modelos sobre los mismos checkpoints DeBERTa/RoBERTa sin restricciones no comerciales.

## Benchmarks y rendimiento

Las puntuaciones publicadas evalúan la aplicación completa alrededor de cada modelo frente a la aplicación con el modelo por defecto. Métrica F0.5, mayor es mejor.

BEA-2019 test (Codabench, 2026-12-19):

| Modelo | F0.5 (P, R) | Modelo por defecto |
|---|---|---|
| Light | No medido | 71.4 |
| Standard, con checker | 64.5 (78.6, 37.6) | 72.3 |
| Thorough, con checker | 67.4 (79.2, 42.2) | 73.9 |
| 12B | 71.4 (80.6, 49.0) | 77.5 |

Ediciones recientes de Wikipedia (300 frases, 180 con corrección de editor, 120 correctas):

| Modelo | Puntuacion | Correcciones aplicadas | Frases correctas alteradas | Puntuacion del modelo por defecto |
|---|---|---|---|---|
| Light | 49.0% | 41.7% | 1.7% | 50.2% |
| Standard, con checker | 48.5% | 45.6% | 4.2% | 50.2% |
| Thorough, con checker | 49.0% | 46.7% | 3.3% | 49.6% |

El modelo por defecto corresponde a las versiones del 2026-12-15; las versiones actuales del 2026-12-29 puntúan 71.2 (Light), 72.1 (Standard), 73.9 (Thorough) y 76.8 (12B).

## Requisitos de hardware

- `light/`: 346 MB en int8 ONNX; diseña­do para ejecutarse en CPU o GPU modesta.
- `standard/` y `thorough/`: pesos de 32 bits en ONNX; el tamaño exacto no está disponible en la información proporcionada, pero el conjunto completo del repositorio ocupa 4.1 GB, lo que sugiere huellas de pocos cientos de MB a unos pocos GB por componente.
- `12b-adapter/`: es un adaptador LoRA, no un modelo completo; el requisito real depende de `google/gemma-4-12B`, no disponible en la información proporcionada.
- Opciones de despliegue: ejecución a través del motor `nitpicky-engine-cli` del repositorio `nitpicky-app/nitpicky`, con pesos ONNX y safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Contexto por peticion | BEA-2019 F0.5 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nitpicky grammar-open, Standard | Una frase | 64.5 | CC BY-SA 4.0 | Publico en Hugging Face |
| Nitpicky grammar-open, Thorough | Una frase | 67.4 | CC BY-SA 4.0 | Publico en Hugging Face |
| Nitpicky grammar Standard por defecto | Una frase | 72.3 | Solo no comercial, segun la model card | Coleccion `nitpicky-app/grammar` |
| Nitpicky grammar 12B por defecto | Una frase | 77.5 | Solo no comercial, segun la model card | Coleccion `nitpicky-app/grammar` |

No se dispone del inventario completo de modelos alternativos de GEC con los datos proporcionados.

## Limitaciones y advertencias

- Solo inglés; no está entrenado ni evaluado en otros idiomas.
- Solo procesa una frase por petición; no se describe manejo de contexto largo ni de documentos completos.
- Expectativa explícita del autor: puede dejar pasar más de la mitad de los errores en escritura de aprendices.
- La brecha frente a los modelos por defecto es de recall, no de precisión: los datos publicados muestran 78.6 y 79.2 de precisión pero 37.6 y 42.2 de recall.
- El modelo `checker/`, que reduce falsos positivos, está incluido en las puntuaciones de Standard y Thorough pero no lo ejecuta la aplicación.
- El componente `standard/` no incluye el detector de brechas de la aplicación original porque el detector vio mensajes de chat con una licencia poco clara.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y compartir bajo la misma licencia en obras derivadas; si el producto necesita otra licencia, hay que revisar esas obligaciones antes de integrarlo.
- Los datos de C4 provienen de texto recogido de la web; las páginas pertenecen a sus autores.
- Una parte de las respuestas correctas y de los datos del 12B se generaron con modelos (el propio 12B y `gpt-oss-20b`), lo que introduce falsos positivos y falsos negativos heredados de esos modelos.
- El 12B usa decodificación greedy con parada en el primer salto de línea: no gestiona frases con saltos de línea internos.
- No hay datos de latencia ni throughput publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nitpicky-app/grammar-open
- Colección de modelos Nitpicky: https://huggingface.co/collections/nitpicky-app/grammar-6b328164e5429899f96817d5
- Aplicación Nitpicky (código): https://github.com/nitpicky-app/nitpicky
- Licencias y fuentes de datos: https://github.com/nitpicky-app/nitpicky/blob/main/docs/DATA_LICENSES.md
- Conjunto C4_200M: https://github.com/google-research-datasets/C4_200M-synthetic-dataset-for-grammatical-error-correction
