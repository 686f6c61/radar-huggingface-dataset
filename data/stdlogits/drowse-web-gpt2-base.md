# stdlogits/drowse-web-gpt2-base

## Resumen

`stdlogits/drowse-web-gpt2-base` es una redistribución de los pesos de GPT-2 Base de OpenAI (124.439.808 parámetros) preparada por stdlogits para el proyecto drowse.ai, una aplicación que ejecuta el modelo en el navegador mediante WebGPU y permite leer y dirigir el flujo residual durante la generación. El repositorio contiene los pesos en `float16` (con cómputo en `float32`), el tokenizador y un paquete de geometría central con estadísticas neutras y variedades de concepto por defecto para cada contexto.

No es un modelo nuevo ni un ajuste fino de dominio: es el GPT-2 Base original con una conversión de precisión y artefactos auxiliares de interpretabilidad. Su relevancia es de infraestructura más que de capacidad: sirve como referencia reproducible para ejecutar inferencia en el dispositivo (navegador) con una ventana de contexto de 1024 tokens y para estudiar la activación interna del modelo sin necesidad de servidores.

El modelo está orientado a generación de texto en modo completado crudo ("raw-completion base model"), no a instrucciones ni a chat, y su licencia es compuesta (`mixed-artifact-licenses`), aplicada por componente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parámetros totales | 124.439.808 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantización | `float16` (pesos), `float32` (cómputo); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-artifact-licenses` (por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint de Transformers en `float16`) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 Base: transformer decoder-only con atención causal completa, sin mecanismos de atención lineal ni decodificación especulativa. El autor no aporta datos de entrenamiento propios; los pesos proceden del checkpoint `openai-community/gpt2` en la revisión `607a30d783dfa663caf39e06633721c8d4cfcd7e` y se convierten a `float16` mediante el script `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`. No se documenta ningún proceso de RLHF, DPO o ajuste posterior.

El elemento diferencial es el paquete de geometría central: contiene estadísticas neutras y variedades de concepto ("concept manifolds") por defecto para cada contexto, ajustadas con el motor `melatonin` mediante `webui/scripts/build-hosted-whitener.mjs`. El modelo se lee en el flujo residual, lo que permite extraer y manipular representaciones internas durante la generación; el repositorio no incluye lentes ni paquetes de unidades ("no lens or units packs"). La instalación en drowse.ai fija cada descarga a una revisión inmutable y verifica el digest SHA-256 de cada fichero.

## Capacidades

- Generación de texto autoregresiva en modo completado crudo (no está ajustado para seguir instrucciones ni para formato de chat).
- Lectura y direccionamiento del flujo residual mediante el paquete de geometría central (estadísticas neutras y variedades de concepto por contexto).
- Ejecución en el dispositivo a través de WebGPU con el motor `melatonin`.
- Compatibilidad con el pipeline `text-generation` de Transformers y con `text-generation-inference` (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Interpretabilidad en el navegador: cargar el modelo con WebGPU y registrar el flujo residual en cada capa para analizar cómo se forman las predicciones del siguiente token, sin depender de un servidor GPU.
- Investigación educativa sobre transformers: usar el checkpoint `float16` en un portátil para estudiar atención causal, embeddings y logits con un modelo de 124 millones de parámetros y 0,8 GB de repositorio.
- Prototipado de aplicaciones de completado de texto offline: integrar el modelo en una web que autocomplete frases o genere continuaciones sin enviar datos a la nube, aprovechando la ventana de 1024 tokens.
- Experimentos de dirección de activaciones: aplicar las variedades de concepto incluidas para inducir o suprimir conceptos concretos y medir el efecto sobre la distribución de salida.
- Referencia reproducible en pipelines de evaluación: fijar la revisión inmutable y verificar los digests SHA-256 para garantizar que las comparativas de interpretabilidad se ejecutan sobre los mismos pesos.
- Servir el modelo con `text-generation-inference` como endpoint compatible con la API de Hugging Face para pruebas de integración de bajo coste, dado su tamaño reducido.
- Generación de texto en entornos con recursos limitados: al ser un modelo de 124 millones de parámetros en `float16`, cabe en GPUs de consumo y en CPU con latencias bajas para cargas de completado cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,25 GB solo para pesos en `float16` (124,4 M de parámetros); con caché KV para 1024 tokens y activaciones, el consumo real es de alrededor de 0,5-1 GB.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el motor `melatonin`; para servidor, GPUs de gama baja como T4, L4 o incluso integradas son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1-2 GB de VRAM (GTX 1050 Ti, RTX 3050, RTX 4090, etc.), y también en CPU.
- Opciones de despliegue: motor `melatonin` (WebGPU, vía drowse.ai), Transformers con `text-generation`, `text-generation-inference` (etiqueta `endpoints_compatible`); no se documenta soporte de GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `stdlogits/drowse-web-gpt2-base` | 124,4 M | 1024 tokens | `mixed-artifact-licenses` | Hugging Face, catálogo de drowse.ai | Pesos GPT-2 Base en `float16` con paquete de geometría para interpretabilidad y WebGPU |
| `openai-community/gpt2` | 124,4 M | 1024 tokens | MIT (según el repositorio original; no verificado en esta ficha) | Hugging Face | Checkpoint fuente; sin artefactos de interpretabilidad ni conversión `float16` |
| GPT-2 Medium (`openai-community/gpt2-medium`) | 355 M | 1024 tokens | MIT (según el repositorio original; no verificado en esta ficha) | Hugging Face | Misma familia, mayor tamaño y calidad; no incluye soporte WebGPU ni lectura del flujo residual |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a prompts de tipo pregunta-respuesta ni mantiene formato de chat de forma fiable.
- Riesgo de alucinación y de continuaciones incoherentes propio de GPT-2 Base; no hay datos de evaluación que cuantifiquen este riesgo en este checkpoint.
- Ventana de contexto limitada a 1024 tokens, lo que restringe tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Idiomas soportados no documentados; el modelo original está entrenado predominantemente en inglés.
- Licencia compuesta (`mixed-artifact-licenses`): los términos varían por componente (pesos, tokenizador, paquete de geometría). Es necesario revisar `LICENSES.md` antes de cualquier uso comercial.
- El repositorio no incluye lentes ni paquetes de unidades; las funciones de interpretabilidad dependen del paquete de geometría central y del motor `melatonin`.
- La ejecución en navegador requiere WebGPU; en navegadores o dispositivos sin soporte, no es viable el despliegue previsto por el autor.
- No se documentan métricas de latencia, throughput ni calidad, por lo que no hay garantías de rendimiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gpt2-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gpt2-base/blob/main/LICENSES.md
- Checkpoint base: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
