# stdlogits/drowse-web-gpt2-base

## Resumen

`stdlogits/drowse-web-gpt2-base` es una conversión a float16 de GPT-2 base de OpenAI, publicada por el usuario stdlogits como artefacto de pesos para [drowse.ai](https://drowse.ai), una aplicación que ejecuta el modelo en el navegador mediante WebGPU y lo inspecciona y dirige durante la generación leyendo el residual stream. No es un modelo nuevo ni un fine-tuning: es el checkpoint original de GPT-2 (124 millones de parámetros, contexto de 1024 tokens) reempaquetado junto con el tokenizador y un "core geometry pack" de estadísticas neutrales y variedades de concepto por defecto.

Su relevancia no está en el rendimiento, sino en el caso de uso: sirve como base para experimentos de interpretabilidad mecanicista y steering en el navegador, con inferencia local sin servidor. El repositorio incluye pesos en safetensors en float16, el tokenizador y los artefactos de geometría; el motor de ejecución es [melatonin](https://github.com/stdlogits/melatonin), el engine WebGPU de drowse.

La licencia es mixta por componente (`mixed-artifact-licenses`), con un fichero `LICENSES.md` que detalla las condiciones de cada artefacto. El modelo base es `openai-community/gpt2`, por lo que hereda las restricciones del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2) |
| Parametros totales | 124.439.808 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | float16 (pesos) con computo en float32 |
| Idiomas soportados | No disponible (el modelo base GPT-2 es principalmente ingles) |
| Licencia | `mixed-artifact-licenses` (por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers en float16) |

## Arquitectura y entrenamiento

La arquitectura es la de GPT-2 base: transformer decoder-only con 12 capas, 12 cabezas de atención, dimensión de embedding de 768 y 124 millones de parámetros. El contexto máximo es de 1024 tokens. El modelo original fue entrenado por OpenAI sobre WebText (aproximadamente 40 GB de texto en inglés) con objetivos de modelado de lenguaje autorregresivo; no se documenta en esta ficha información sobre RLHF, DPO ni ajuste por instrucciones, ya que se trata de un modelo base de completado.

La innovación de este repositorio no está en el entrenamiento, sino en el empaquetado para interpretabilidad: incluye un "core geometry pack" con estadísticas neutrales y variedades de concepto por defecto, ajustadas sobre melatonin mediante `webui/scripts/build-hosted-whitener.mjs`. drowse lee el residual stream del modelo para inspeccionar y dirigir la generación. No incluye "lens" ni "units packs". La conversión a float16 se realiza con `browser-runtime/convert_f16_artifacts.py` del repositorio `stdlogits/drowse.ai`.

## Capacidades

- Generación de texto por completado autoregresivo (modelo base, sin ajuste por instrucciones).
- Razonamiento básico y coherencia textual limitada al contexto de 1024 tokens.
- Generación de código y matemáticas de forma limitada, propia de GPT-2 base.
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes ni razonamiento multi-paso estructurado.
- Capacidades multilingües limitadas; el modelo original está entrenado principalmente en inglés.
- Capacidad especial: ejecución en el navegador vía WebGPU con el motor melatonin, con lectura y steering del residual stream para interpretabilidad.
- No dispone de modo de razonamiento (etiquetas think) ni de visión o audio.

## Casos de uso

- Experimentos de interpretabilidad mecanicista en el navegador: drowse lee el residual stream del modelo y permite inspeccionar activaciones y variedades de concepto sin infraestructura de servidor, lo que facilita prototipado rápido de hipótesis sobre representaciones internas.
- Steering de generación en tiempo real: al exponer el residual stream, se pueden aplicar intervenciones (por ejemplo, sumar vectores de concepto) durante la decodificación para observar cambios en la salida, útil en investigación de control de modelos.
- Demos educativas de modelado de lenguaje: el modelo cabe en un navegador con WebGPU y permite mostrar cómo un transformer genera texto token a token, con contexto de 1024 tokens suficiente para ejemplos didácticos.
- Prototipado de aplicaciones de completado local sin backend: para casos donde la privacidad o la ausencia de red impiden usar APIs, el modelo se ejecuta íntegramente en el cliente.
- Evaluación de pipelines de cuantización y empaquetado: el repositorio documenta la conversión a float16 y los digests SHA-256, lo que sirve como referencia reproducible para validar artefactos de pesos.
- Benchmarking de motores WebGPU: melatonin puede compararse con otras implementaciones (llama.cpp Web, transformers.js) usando este checkpoint como carga de trabajo estandarizada de 124 millones de parámetros.
- Base para fine-tuning ligero: al ser un checkpoint Transformers estándar en safetensors, puede cargarse con la librería `transformers` para ajustes posteriores en tareas de completado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 250 MB en float16 para los pesos (124,4 millones de parámetros × 2 bytes), más overhead de activaciones y KV cache; el cómputo se realiza en float32 según la model card.
- GPU recomendadas: cualquier GPU con soporte WebGPU (integrada o dedicada); para el motor melatonin en navegador, se requiere un navegador con WebGPU habilitado.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en GPUs integradas, dado el tamaño reducido del modelo.
- Opciones de despliegue: motor melatonin (WebGPU, navegador); al ser un checkpoint Transformers estándar, también es compatible con `transformers`, y por su tamaño puede ejecutarse con llama.cpp, Ollama o TGI tras la conversión oportuna, aunque no se documentan recetas específicas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| stdlogits/drowse-web-gpt2-base | 124,4 M | 1024 | mixed-artifact-licenses | Hugging Face, catálogo de drowse.ai | Conversión float16 de GPT-2 base con geometry pack para interpretabilidad |
| openai-community/gpt2 | 124,4 M | 1024 | MIT (modelo original) | Hugging Face | Modelo base original; sin artefactos de interpretabilidad ni motor WebGPU |
| GPT-2 medium | 355 M | 1024 | MIT (modelo original) | Hugging Face | Misma familia, mayor tamaño; no incluye geometry pack |
| DistilGPT-2 | 82 M | 1024 | MIT (modelo original) | Hugging Face | Destilado más pequeño y rápido; sin soporte de interpretabilidad |

## Limitaciones y advertencias

- Sesgos conocidos: al derivar de GPT-2, hereda los sesgos de género, raza y estereotipos presentes en WebText; no se documenta ninguna mitigación en este repositorio.
- Riesgo de alucinación: alto, propio de un modelo base de 124 millones de parámetros sin ajuste por instrucciones; no debe usarse para tareas factuales sin verificación.
- Limitaciones de contexto e idioma: contexto de 1024 tokens y entrenamiento predominantemente en inglés; el rendimiento en castellano será limitado.
- Restricciones de licencia: la licencia es `mixed-artifact-licenses` y se aplica por componente; es obligatorio revisar `LICENSES.md` antes de cualquier uso comercial, ya que los artefactos de geometría pueden tener condiciones distintas a las del modelo base.
- Caveat para producción: es un modelo base de completado, no un asistente; no soporta tool calling, agentes ni instrucciones estructuradas. Su uso previsto es investigación e interpretabilidad, no despliegue en producción como chatbot.
- Dependencia del ecosistema drowse: la funcionalidad de lectura y steering del residual stream requiere el motor melatonin y el formato de geometry pack; fuera de ese ecosistema, el repositorio se comporta como un GPT-2 base estándar en float16.
- Reproducibilidad: los pesos se verifican por SHA-256 y se fijan a revisiones inmutables en el catálogo de drowse.ai; fuera de ese catálogo, la verificación de integridad queda a cargo del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-gpt2-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-gpt2-base/blob/main/LICENSES.md
- Modelo base GPT-2: https://huggingface.co/openai-community/gpt2/tree/607a30d783dfa663caf39e06633721c8d4cfcd7e
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Aplicación drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
