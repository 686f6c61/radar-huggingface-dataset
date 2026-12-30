# vox-foundation/vox-mens-qwen3.5-9b

## Resumen

Vox Mens 9B es un ajuste fino (finetune) de Qwen/Qwen3.5-9B publicado por vox-foundation, orientado a la generacion y edicion de programas escritos en vox-lang, un lenguaje de programacion con comprobacion por compilador y objetivos de compilacion hacia Rust y TypeScript. El modelo se distribuye bajo licencia Apache 2.0 con pesos en safetensors y artefactos PEFT, y esta etiquetado como "gate-passed", es decir, supera el control de calidad del autor para su integracion en su ecosistema de modelos ("mens").

Su relevancia reside en que cubre una tarea muy especifica: la generacion de codigo `.vox` en flujos de trabajo multi-paso, maquinas de estado y errores de tipado complejos, tareas para las que el autor indica que los modelos de menor tamano fallan ocasionalmente. En la evaluacion held-out declarada por el autor de 52 elementos, el modelo pasa de un pass@1 de 9/52 (17,3 %) de la base a 40/52 (76,9 %) tras el ajuste. Ademas, en modo pensamiento conserva capacidades de razonamiento matematico (gsm8k_think: 82,81 %; math500_think: 62,5 %).

El tamano nominal es de 9B parametros, segun la nomenclatura del autor y el modelo base declarado; la model card no publica el numero de parametros activos ni especifica una arquitectura MoE. La longitud de contexto no figura en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3.5 (tag `qwen3_5_text`; tag de la model card: gated-delta-networks); detalles exactos no disponibles |
| Parametros totales | 9B (segun nomenclatura del autor; recuento no verificado, no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con artefactos PEFT, segun la model card) |

Datos adicionales de la ficha: libreria `transformers`, pipeline `text-generation`, tamano del repositorio 36,5 GB, 372 descargas, 0 likes, etiqueta `gate-passed` y `endpoints_compatible`. Revision del modelo base declarada: `c202236235762e1c871ad0ccb60c8ee5ba337b9a` de Qwen/Qwen3.5-9B.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como base y se obtiene mediante un ajuste fino supervisado con adaptadores de bajo rango. Las etiquetas de la model card mencionan `qlora`, `rslora` y `candle`, lo que indica que el entrenamiento se realizo con QLoRA/RSLoRA y pudo ejecutarse con el runtime `candle`. La model card respalda esta lectura con un dato medido de memoria en el entrenamiento: el pico de memoria de QLoRA del 9B fue de 45 865 MiB (`run_summary`). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset; si se enlazan los datasets `vox-foundation/vox-mens-data-vox-lang` (datos) y `vox-foundation/vox-mens-eval-vox-lang-bench` (evaluacion).

Una particularidad relevante es la gestion de modo: para generacion de codigo se desactiva el modo pensamiento (`enable_thinking=False` en el 9B), de modo que el modelo devuelve directamente codigo `.vox` limpio; para preguntas de planificacion se mantiene activado el razonamiento interno, que la model card describe mediante etiquetas think. Ademas, el modelo viene enmarcado como parte de una arquitectura "hub-and-spoke", en la que cada tamano (4B, 9B, 27B) se orienta a un escenario de uso distinto.

## Capacidades

- Generacion de codigo en vox-lang con sintaxis orientada a `.vox`, incluyendo funciones, tests anotados con `@test`, actividades y workflows.
- Edicion de codigo y correccion de errores de tipado en programas `.vox` de un solo archivo.
- Generacion de estado maquinas y flujos multi-paso, como el ejemplo de `fetch_and_save` con `activity` y `workflow`.
- Modo razonamiento activable (etiquetas think), verificado con evaluaciones de regresion en matemáticas (gsm8k, math500).
- Generacion de programas de perfil asistente con llamada a herramientas (`tool` en vox-lang).
- Reenvio hacia objetivos de compilacion Rust y TypeScript segun la model card.
- Compatibilidad con despliegue via vLLM, Ollama y endpoints de Hugging Face (router compatible con OpenAI, sufijos `:auto` y `:featherless-ai`).
- Capacidad de tool calling en sentido generico: no se documenta un protocolo de function calling fuera del lenguaje Vox; no disponible como capacidad verificada del servidor.
- Multilingue: no disponible; el modelo declara solo ingles.

## Casos de uso

- Generacion de tests unitarios en Vox: el modelo sabe producir funciones `@test` con `assert`, por ejemplo un test `smoke` que llama a `add(1, 2)` y comprueba el resultado; adecuado para el control de calidad sobre un repositorio `.vox`.
- Edicion asistida de maquinas de estado: cuando un archivo `.vox` crece y contiene flujos encadenados, el modelo, con su acierto held-out del 76,9 %, es util para refactorizar, dividir estados y proponer transiciones.
- Implementacion de herramientas y agentes en Vox: el modelo puede generar definiciones de `tool` con firmas tipadas y un pequeno motor de llamadas, como el ejemplo de asistente que suma y devuelve texto.
- Automatizacion de workflow de datos: para programas con actividades y workflows (`activity ... to Result[str]`, encadenando con `?`), Vox Mens 9B puede generar esqueletos de pipelines validos que el compilador comprueba.
- Asistencia conversacional de programacion en editor: los ejemplos `code` y `conversational` sugiere el uso en chats de IDE donde se solicita un `.vox` completo y se itera sobre errores de compilacion.
- Validacion de reglas de negocio con aserciones: el modelo puede generar expresiones complejas de `if`, `match` y listas que luego se exploran en la seccion de pruebas; el modelo base muestra una tasa held-out de acierto sustancialmente menor (17,3 %), lo que motiva el uso del 9B ya ajustado.
- Prototipado de interfaces de compilacion cruzada: segun la model card, los programas Vox se compilan a Rust y a TypeScript, de modo que el modelo sirve para ensayar estructuras de funciones compatibles con ambas salidas.

## Benchmarks y rendimiento

RESULTADOS DECLARADOS POR EL AUTOR (no verificados; campos `verified: false` en el model-index).

| Tarea | Conjunto | Metrica | Valor |
|---|---|---|---|
| Generacion de codigo Vox | Vox held-out bench (52 elementos) | pass@1 | 0,7692 |
| Razonamiento, modo thinking | gsm8k_think (128 elementos) | accuracy | 0,8281 |
| Razonamiento, modo thinking | math500_think (128 elementos) | accuracy | 0,6250 |
| Razonamiento, modo thinking | vox_think (128 elementos) | accuracy | 0,9141 |
| Comparacion base vs. finetune | Vox held-out bench | pass@1 | 9/52 (17,3 %) -> 40/52 (76,9 %) |

Nota: la model card presenta en su tabla el valor 9/52 como evidencia base y 40/52 como resultado tras el ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial; la model card no publica requisitos de inferencia. El unico dato de memoria declarado es el pico de entrenamiento QLoRA de 45 865 MiB.
- GPU recomendadas: no disponible expresamente; la model card situa el 9B en GPU de escritorio, portatiles de gran memoria y endpoints hospedados.
- Encaje en GPU consumer: no disponible con cifras; la model card senala explicitamente "desktop GPUs" y "high-memory laptops".
- Opciones de despliegue: vLLM, Ollama (ejemplo `ollama run hf.co/vox-foundation/vox-mens-qwen3.5-9b`), libreria transformers, y Hugging Face Inference Providers con endpoint compatible con OpenAI (`https://router.huggingface.co/v1`, sufijos `:auto` y `:featherless-ai`). Tambien hay runtime `candle` mencionado como tag.
- Latencia y throughput: no disponibles.
- Formato del repo: 36,5 GB, compatibles con safetensors y PEFT segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vox-mens-qwen3.5-9b | 9B (no verificado) | no disponible | 76,92 % pass@1 en Vox held-out; 82,81 % gsm8k_think | Apache 2.0 | HF; descargas 372, likes 0 |
| Qwen/Qwen3.5-9B (base) | 9B | no disponible | 17,3 % pass@1 en Vox held-out (9/52) | no disponible | HF (uso como base) |
| Vox Mens 4B (variante del autor) | 4B | no disponible | no disponible | no disponible | mencionado en la model card |
| Vox Mens 27B (variante del autor) | 27B | no disponible | no disponible | no disponible | mencionado en la model card |

La model card recomienda el 4B para turnos locales mas agiles, el 27B para servidores privados y reserva el 9B para flujos multi-paso y errores de tipado; no se publican cifras comparativas entre tamanos.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion sobre analisis de sesgos en la documentacion disponible.
- Riesgo de alucinacion: el modelo esta ajustado a un lenguaje concreto; fuera de vox-lang la calidad no esta documentada y el pass@1 de 0,7692 implica que aproximadamente una cuarta parte de las tareas held-out no se resuelven.
- Idioma: solo declara ingles; no hay soporte documentado de castellano sobre el modelo.
- Contexto: la longitud de contexto no se publica; no es posible dimensionar aplicaciones sobre documentos largos.
- Licencia: Apache 2.0 es permisiva, pero se recomienda verificar las obligaciones de atribucion y los terminos del modelo base Qwen3.5-9B antes de uso comercial.
- Caveat de produccion: los resultados del model-index marcan `verified: false` y las evaluaciones de razonamiento proceden de slices de 128 elementos; el pass@1 de codigo usa 52 elementos, muestras pequenas que pueden implicar alta varianza.
- El tamano de parametros esta sin verificar segun la propia ficha; no debe inferirse el uso de VRAM a partir de esas cifras.
- La descarga no esta verificada: 372 descargas y 0 likes indican una adopcion baja en el momento de la ficha, poco feedback empirico de terceros.
- Despliegue: no se documentan cuantizaciones GGUF/4-bit del finetune, por lo que el encaje en GPU consumer queda como afirmacion del autor no cuantificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vox-foundation/vox-mens-qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo (Space): https://huggingface.co/spaces/vox-foundation/vox-mens-playground?model=vox-foundation/vox-mens-qwen3.5-9b
- Documentacion de modelos Vox: https://voxlang.org/reference/mens-models/
- Sitio de vox-lang: https://voxlang.org
- Dataset de evaluacion: https://huggingface.co/datasets/vox-foundation/vox-mens-eval-vox-lang-bench
- Dataset de entrenamiento: https://huggingface.co/datasets/vox-foundation/vox-mens-data-vox-lang
