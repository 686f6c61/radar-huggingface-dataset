# rakutuki/engram-kernel-52k-ov

## Resumen

engram-kernel-52k-ov es un conjunto de modelos derivados de Qwen/Qwen3-1.7B, publicados por el usuario rakutuki, orientados a la inferencia en hardware Intel mediante OpenVINO. El repositorio incluye dos perfiles: `balanced` (28 capas, ~806 MB) y `ultra-slim` (24 capas, ~649 MB), ambos con un vocabulario reducido de 151 936 a 52 224 tokens, cuantizacion INT4 y una cabeza adicional denominada "In-Graph Triage v2".

El objetivo del proyecto es ofrecer modelos compactos y acelerados para ejecucion en la NPU Intel AI Boost (NPU40XX), iGPU y CPU dentro del ecosistema `engram-kernel-ai`. La reduccion de vocabulario y la cuantizacion INT4 permiten reducir el tamano del repositorio a 1,5 GB y facilitar el despliegue en equipos con recursos limitados.

La relevancia actual de esta ficha es limitada: el modelo tiene 0 descargas y 0 likes, no dispone de pipeline declarado ni de datos publicados de rendimiento o benchmarks, y la informacion disponible se limita a la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-1.7B (no se detalla si es denso o MoE; Qwen3-1.7B es denso) |
| Parametros totales | 1,7B (modelo base); ~1,16B en el perfil `ultra-slim` |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 (OpenVINO IR) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (modelos `core` para `engram-kernel-ai`) |

## Arquitectura y entrenamiento

Los modelos derivan de Qwen/Qwen3-1.7B, un transformer denso de 1,7B parametros. Sobre esa base, el autor aplica tres transformaciones: una cirugia de vocabulario que reduce el tamano de 151 936 a 52 224 tokens, la insercion de una cabeza "In-Graph Triage v2" y cuantizacion INT4 en formato OpenVINO IR. El perfil `balanced` conserva 28 capas (~806 MB) y el perfil `ultra-slim` reduce a 24 capas (~649 MB).

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF, DPO o fine-tuning adicional. Tampoco se detallan innovaciones tecnicas mas alla de la reduccion de vocabulario, la cuantizacion INT4 y la mencionada cabeza de triage. No hay informacion sobre decodificacion especulativa, atencion lineal u otras optimizaciones.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-1.7B (no se detallan capacidades especificas en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (la model card incluye secciones en ingles y japones, pero no declara idiomas soportados por el modelo).
- Capacidad especial: cabeza "In-Graph Triage v2" integrada en el grafo, cuyo proposito concreto no se describe.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Inferencia en NPU Intel AI Boost (NPU40XX): el modelo esta empaquetado como OpenVINO IR INT4 para ejecutarse en la NPU de portatiles y equipos Intel recientes, reduciendo el consumo energetico frente a la ejecucion en CPU.
- Asistente local en portatiles con iGPU: el perfil `ultra-slim` (~649 MB) permite cargar el modelo en memoria de iGPU o CPU y ejecutar tareas de generacion de texto sin depender de la nube.
- Clasificacion y triage rapido: la cabeza "In-Graph Triage v2" sugiere su uso para tareas de enrutamiento o clasificacion dentro de pipelines de `engram-kernel-ai`, aunque el autor no detalla el esquema de salida.
- Prototipado de aplicaciones edge con OpenVINO: al estar en formato IR, puede integrarse en aplicaciones C++/Python con la runtime de OpenVINO para despliegues en dispositivos Intel.
- Reduccion de huella de memoria en entornos con RAM limitada: el vocabulario de 52 224 tokens y la cuantizacion INT4 disminuyen el tamano de la matriz de embeddings y de los pesos, util en equipos con 8-16 GB de RAM.
- Experimentacion con modelos "slim" para investigacion: permite estudiar el impacto de reducir el vocabulario y las capas en el rendimiento de tareas concretas, aunque no hay benchmarks publicados que lo respalden.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~806 MB para el perfil `balanced` y ~649 MB para `ultra-slim` en INT4 (tamano de pesos; el uso real de memoria incluye KV cache y overhead de runtime).
- GPU recomendadas: no se especifican GPU; el objetivo declarado es NPU Intel AI Boost (NPU40XX), iGPU y CPU.
- Compatibilidad con GPU consumer: no disponible; el formato OpenVINO IR esta orientado a hardware Intel (NPU/iGPU/CPU), no a GPU NVIDIA.
- Opciones de despliegue: OpenVINO Runtime; el autor menciona un script `bootstrap_models.py --download --profile balanced` dentro de `engram-kernel-ai`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| engram-kernel-52k-ov (`balanced`) | 1,7B (28L, vocab 52K) | no disponible | OpenVINO IR INT4 | Apache-2.0 | ~806 MB, orientado a NPU Intel |
| engram-kernel-52k-ov (`ultra-slim`) | ~1,16B (24L, vocab 52K) | no disponible | OpenVINO IR INT4 | Apache-2.0 | ~649 MB, orientado a NPU Intel |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en esta ficha | safetensors | Apache-2.0 | Modelo original sin cirugia de vocabulario ni cuantizacion INT4 |
| Qwen3-1.7B en GGUF INT4 (terceros) | 1,7B | no disponible en esta ficha | GGUF | Apache-2.0 | Alternativa para llama.cpp/Ollama en CPU/GPU, no optimizada para NPU Intel |

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de que la reduccion de vocabulario y capas preserve el rendimiento del modelo base.
- Vocabulario reducido a 52 224 tokens: puede degradar la cobertura de idiomas y dominios no representados en el vocabulario recortado.
- Cabeza "In-Graph Triage v2" sin documentacion: se desconoce su esquema de entrada/salida y su efecto en la generacion.
- Riesgo de alucinacion: inherente a modelos de 1,7B; no hay evaluaciones publicadas.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de atribucion a Alibaba Cloud (Qwen3-1.7B) segun LICENSE y NOTICE.
- Dependencia de OpenVINO e Intel: el formato IR limita el despliegue a hardware y runtime Intel; no es directamente usable en GPU NVIDIA ni en llama.cpp sin conversion.
- Sin datos de contexto maximo ni de idiomas soportados: no se puede garantizar su uso en conversaciones largas ni multilingues.
- Repositorio con 0 descargas y 0 likes: no hay validacion comunitaria ni soporte activo conocido.

## Enlaces

- Hugging Face: https://huggingface.co/rakutuki/engram-kernel-52k-ov
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
