# vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF

## Resumen

Ling-3.0-flash-TypeScript-Edition-GGUF es una cuantización GGUF especializada del modelo base inclusionAI/Ling-3.0-flash, publicada por el usuario vinnj. Se trata de un recorte de expertos (expert pruning) sobre la arquitectura MoE del modelo original: se reduce de 512 a 128 expertos por capa en las 40 capas MoE, manteniendo 8 expertos activos por token. El resultado es un archivo de 20,4 GB en cuantización Q4_K_M orientado específicamente a generación de código TypeScript.

El modelo está pensado para ejecutarse en Macs con Apple Silicon y 16 GB o más de memoria unificada, mediante el motor propietario Kraits 0.6.17, un plugin de inferencia para macOS 15 o superior. El autor reporta 47/48 en seis tareas de TypeScript, con velocidades de escritura de 19,6 a 20,7 tokens/s y lectura de 37 a 45 tokens/s en un Mac mini M4 de 16 GB.

La relevancia de esta ficha radica en que es un ejemplo de especialización agresiva por poda de expertos sobre un MoE grande, empaquetado para hardware de consumo. No obstante, conviene advertir que los datos de rendimiento proceden exclusivamente del tester del autor y no de una evaluación independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas MoE |
| Parámetros totales | 33.777.908.192 (modelo base en safetensors); el GGUF recortado no declara recuento propio |
| Parámetros activos | 8 expertos activos por token (recortado a 128 expertos por capa, frente a 512 del original) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (único archivo publicado) |
| Idiomas soportados | en (inglés) según la model card; el modelo base puede tener más, no confirmado |
| Licencia | MIT |
| Formato de pesos | GGUF (20.395.487.680 bytes, sha256 e9ae4335a36ed49e8262add1099459a807692edb18c6252ba855f0923c52f602) |

## Arquitectura y entrenamiento

El modelo base inclusionAI/Ling-3.0-flash es un transformer con mezcla de expertos (MoE). La edición TypeScript no reentrena el modelo: aplica una poda de expertos de 512 a 128 por capa en las 40 capas MoE, conservando 8 expertos activos por token. El archivo resultante se cuantiza a Q4_K_M y se empaqueta en GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

La innovación principal de esta publicación no está en la arquitectura sino en el empaquetado: el autor proporciona un fichero de pines (kraits-pins.txt) que el motor Kraits 0.6.17 utiliza para mapear los expertos recortados, junto con hashes SHA-256 para verificar la integridad del modelo y del fichero de pines. Adicionalmente, el autor promociona Taipan VMM v1.1.0 como alternativa de despliegue en GPUs NVIDIA de 8 GB y Macs de 16 GB, aunque no se aportan datos de rendimiento para esa vía.

## Capacidades

- Generación de código TypeScript: el modelo está ajustado y evaluado específicamente en tareas de TypeScript (rutas Express, tipos y genéricos, manejo de errores asíncronos, suites de tests Jest, conversión de JavaScript a TypeScript estricto y componentes React).
- Generación de texto conversacional: la pipeline declarada es text-generation y el tag conversational está presente.
- Razonamiento y matemáticas: no hay evaluación publicada en esta ficha; el modelo base podría soportarlas, pero no se confirma.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la model card declara únicamente inglés (en).
- Capacidades especiales: no se documenta modo thinking, visión ni audio. El uso está condicionado al motor Kraits 0.6.17 en macOS 15+ con Apple Silicon.

## Casos de uso

- Asistente de código TypeScript en local: el modelo puede generar rutas Express, tipos y genéricos, y manejo de errores asíncronos en un Mac de 16 GB, lo que permite trabajar con código propietario sin enviar datos a la nube.
- Conversión de JavaScript a TypeScript estricto: útil en migraciones de bases de código legacy, ya que el modelo fue evaluado específicamente en esta tarea con 8/8 en la prueba del autor.
- Generación de suites de tests Jest: puede producir tests unitarios a partir de descripciones de comportamiento, lo que encaja en flujos de desarrollo guiados por pruebas.
- Desarrollo de componentes React: genera componentes con tipado, adecuado para prototipado rápido en equipos que trabajan con TypeScript y React.
- Revisión y corrección de código en local: al ejecutarse en hardware de consumo, permite integrarlo en editores o scripts de pre-commit sin depender de APIs externas.
- Formación y experimentación con MoE podados: sirve como caso de estudio reproducible de cómo la poda de expertos (512 a 128) afecta a la calidad en una tarea concreta, con hashes y pines verificables.

## Benchmarks y rendimiento

Los únicos datos disponibles proceden del tester del autor (Mac mini M4 16 GB, 6 de noviembre de 2026, temperatura 0, lanzador tal cual se distribuye). No son resultados de una evaluación independiente.

| Tarea | Ling TS128 + Kraits 0.6.17 | gpt-5-mini |
|---|---:|---:|
| Express route | 7 | 8 |
| Types and generics | 8 | 8 |
| Async error handling | 8 | 8 |
| Jest test suite | 8 | 6 (media de 3 ejecuciones: 8, 8, 2) |
| JS to strict TypeScript | 8 | 8 |
| React component | 8 | 8 |
| **Total** | **47/48** | **46/48** |

Velocidad medida: escritura de 19,6 a 20,7 tokens/s (media 20,4) y lectura de 37 a 45 tokens/s. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 20,4 GB; en un Mac con memoria unificada se requiere un mínimo de 16 GB según el autor, aunque el margen es ajustado.
- GPU recomendadas: el autor cita Mac mini M4 de 16 GB como referencia medida. Para GPUs NVIDIA, promociona Taipan VMM v1.1.0 con soporte de 8 GB en adelante, sin datos de rendimiento publicados.
- GPU de consumo: sí cabe en Apple Silicon de 16 GB; en NVIDIA de 8 GB el autor afirma que funciona mediante Taipan VMM, pero no se aportan métricas.
- Opciones de despliegue: Kraits 0.6.17 (macOS arm64, motor principal documentado) y Taipan VMM v1.1.0 (CUDA 12/13, Vulkan 1.3 y Metal). No se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 19,6 a 20,7 tokens/s de escritura y 37 a 45 tokens/s de lectura en Mac mini M4 16 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento TS (6 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-flash-TS128 (este) | 33,8 B totales (base), 128 expertos/capa | no disponible | 47/48 (tester del autor) | MIT | GGUF en HF, motor Kraits |
| gpt-5-mini | no disponible | no disponible | 46/48 (media de 3 ejecuciones en Jest) | propietaria | API |
| inclusionAI/Ling-3.0-flash (base) | 33,8 B | no disponible | no disponible | MIT | HF |

La comparación con gpt-5-mini procede del propio autor y no está verificada de forma independiente. No se dispone de datos de otros modelos de código local comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son autoevaluados por el tester del autor, con prompts escritos por él mismo y sin replicación independiente; deben tomarse con cautela.
- La poda de expertos de 512 a 128 puede degradar capacidades generales del modelo base no evaluadas en las seis tareas de TypeScript.
- El modelo declara únicamente inglés; el rendimiento en castellano u otros idiomas no está verificado.
- La longitud de contexto no está documentada, lo que impide planificar su uso en tareas de contexto largo.
- El despliegue documentado depende de un motor propietario (Kraits 0.6.17) para macOS 15+; no hay soporte confirmado en llama.cpp, Ollama, vLLM ni TGI.
- Existe una discrepancia en el fichero de pines: el alojado en el repo HF corresponde a Kraits 0.6.16 y el válido para 0.6.17 debe extraerse del tarball de la release; usar el equivocado puede provocar un mapeo incorrecto de expertos.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo generativo de código.
- La licencia MIT permite uso comercial, pero el modelo base y el motor Kraits tienen sus propias condiciones (Kraits es Apache 2.0); conviene revisarlas antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vinnj/Ling-3.0-flash-TypeScript-Edition-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-flash
- Motor Kraits (GitHub): https://github.com/1picassoai/kraits
- Release Kraits 0.6.17: https://github.com/1picassoai/kraits/releases/download/v0.6.17/kraits-v0.6.17-macos-arm64.tar.gz
- Taipan VMM (GitHub): https://github.com/1picassoai/taipan-vmm
- Taipan VMM (última release): https://github.com/1picassoai/taipan-vmm/releases/latest
- Demo Taipan VMM: https://taipan-vmm.juvina.ai/
- HF Space de Taipan VMM: https://huggingface.co/spaces/vinnj/taipan-vmm-qwen4-live
- Otro modelo del autor: https://huggingface.co/vinnj/Qwen4-35B-A3B-Cyber-128E-GGUF
