# Xylolabs/Ling-3.0-tiny-Tensix-BFP4

## Resumen

Ling-3.0-tiny-Tensix-BFP4 es una cuantizacion del modelo inclusionAI/Ling-3.0-tiny, publicada por Xylolabs, orientada especificamente a la inferencia sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo, sino de un artefacto de pesos cuantizados en formato block floating point de 4 bits (bfloat4_b) que conserva la arquitectura original bailing_hybrid del modelo base y anade metadatos y scripts de empaquetado para el stack tt-metal/ttnn de Tenstorrent.

El modelo base Ling-3.0-tiny es un transformer hibrido de inclusionAI, y esta version cuantizada reduce el repositorio a aproximadamente 4,794 GB empaquetados, con una divergencia media de KL de 0,0903 frente a la referencia en BF16 sobre 16.276 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). Esa metrica de fidelidad es el dato tecnico central de la publicacion y sirve para evaluar la perdida de calidad respecto al modelo original sin cuantizar.

La relevancia actual es doble: por un lado, permite ejecutar un modelo de la familia Ling en hardware Tenstorrent, una alternativa no NVIDIA en auge para inferencia de bajo consumo; por otro lado, documenta un esquema de empaquetado especifico (reordenacion de filas en q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23) que cualquier implementacion sobre Tensix debe respetar para que la atencion funcione correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (modelo base Ling-3.0-tiny de inclusionAI); pesos cuantizados para Tensix |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point bfloat4_b (BFP4) en KDA, MLA, MLP densa, expertos y LM head; resto en bf16/float32 |
| Idiomas soportados | no disponible en la model card; la evaluacion KL cubre ingles y coreano |
| Licencia | MIT (pesos); el modeling file original conserva cabecera Apache-2.0; scripts en LICENSE-CODE |
| Formato de pesos | safetensors (indexado), empaquetado con scripts pack_tensix.py y verify_grid.py; carpeta bfp4/ |
| Tamano del repositorio | 15,8 GB (4,794 GB empaquetados en bfp4/) |
| Hardware objetivo | Tenstorrent Tensix (Wormhole, Blackhole) |
| Dependencias | Transformers 4.57.1, flash-linear-attention 0.4.2, tt-metal/ttnn, trust_remote_code=True |

## Arquitectura y entrenamiento

La publicacion no describe el entrenamiento del modelo base; se limita a cuantizar los pesos de inclusionAI/Ling-3.0-tiny. La arquitectura declarada en los tags es bailing_hybrid, que combina componentes de atencion con mecanicas lineales (el stack requiere flash-linear-attention), junto con modulos KDA y MLA, MLP densa, expertos y una LM head. La cuantizacion aplica bfloat4_b a esos bloques y mantiene el resto de tensores en bf16 o float32, lo que explica que el peso empaquetado (4,794 GB) sea muy inferior al repositorio completo (15,8 GB), que incluye tambien material auxiliar y posiblemente los pesos sin empaquetar.

El detalle tecnico mas relevante es el esquema de empaquetado para Tensix: en las capas 3, 7, 11, 15, 19 y 23, q_b_proj conserva las primeras 128 filas de cada cabeza y reordena sus ultimas 64 filas intercalando indices pares e impares; kv_a_proj_with_mqa conserva las primeras 512 filas y aplica la misma permutacion a sus ultimas 64. Los indices del sufijo rotatorio empiezan en cero, y cualquier implementacion debe alinear sus pares rotatorios con ese orden. Los scripts pack_tensix.py y verify_grid.py permiten empaquetar y verificar la rejilla de pesos sobre el dispositivo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva en el pipeline text-generation, heredada del modelo base Ling-3.0-tiny.
- Inferencia sobre aceleradores Tenstorrent Tensix mediante ttnn, con conversion directa de tensores a bfloat4_b y layout TILE_LAYOUT.
- Verificacion de integridad numerica: el ejemplo de la model card comprueba que el tensor empaquetado en Tensix coincide con el tensor en torch tras la conversion.
- Ejecucion tambien en GPU/CPU mediante Transformers con trust_remote_code, siempre que se instalen las dependencias CUDA/FLA del codigo original.
- Soporte de plantilla de chat (apply_chat_template) para conversaciones con roles.
- Capacidades multilingues: la evaluacion KL cubre ingles y coreano, aunque no se declara una lista oficial de idiomas.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar los pesos bfp4/ en una tarjeta Wormhole o Blackhole para servir generacion de texto sin depender de GPUs NVIDIA, usando ttnn.as_tensor con dtype bfloat4_b y memoria DRAM.
- Evaluacion de cuantizacion BFP4: comparar la divergencia KL (0,0903) frente a BF16 y frente a la referencia Q4_K_M para decidir si la perdida de calidad es aceptable en una aplicacion concreta.
- Prototipado de pipelines de atencion hibrida: el modelo base bailing_hybrid con KDA y MLA sirve para experimentar con mecanicas de atencion alternativas, y esta version permite hacerlo en el stack tt-metal.
- Validacion de empaquetado en produccion: usar verify_grid.py y pack_tensix.py como base para integrar la comprobacion de pesos en un pipeline de CI antes de desplegar en un cluster Tensix.
- Investigacion sobre fidelidad de cuantizacion: el protocolo de evaluacion KL sobre WikiText-2 y Wikipedia coreana es reutilizable como plantilla para medir otras cuantizaciones del mismo modelo base.
- Chat conversacional ligero: con la plantilla de chat y max_new_tokens configurable, el modelo puede atender consultas simples en un entorno de demostracion o prototipo sobre Tensix.
- Benchmarking de alternativas de hardware: comparar throughput y latencia de Ling-3.0-tiny en Tensix frente a la misma tarea en GPU con llama.cpp o vLLM.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Divergencia KL media frente a BF16 | 0,0903 |
| Cobertura de la evaluacion KL | 16.276 posiciones (WikiText-2 test y Wikipedia coreana), texto plano y plantilla de chat |
| Limite de aceptacion declarado | 1,5 veces la KL de la referencia Q4_K_M |
| Tamano empaquetado | 4,794 GB |
| Formatos cubiertos por BFP4 | KDA, MLA, MLP densa, expertos y LM head |

No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para esta cuantizacion. El unico dato de rendimiento es la divergencia KL frente a BF16 y la comparacion cualitativa con Q4_K_M recogida en BENCHMARKS.md, cuyo contenido no se ha proporcionado.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, familias Wormhole y Blackhole; no esta pensado para GPUs convencionales como destino principal.
- VRAM estimada: no disponible para GPU; el peso empaquetado en bfp4 ocupa 4,794 GB, pero el repositorio completo son 15,8 GB y el recuento de parametros no esta verificado, por lo que no se puede inferir la VRAM necesaria.
- GPU recomendadas: no disponible; la model card solo menciona que la ruta Transformers requiere dependencias CUDA/FLA del codigo original.
- Cabe en GPU de consumo: no determinado; depende del modelo base sin cuantizar y de la carga completa, dato no proporcionado.
- Opciones de despliegue: ttnn/tt-metal sobre Tensix (ruta principal, con pack_tensix.py y verify_grid.py); Transformers 4.57.1 con trust_remote_code y flash-linear-attention 0.4.2 para la ruta de referencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.0-tiny-Tensix-BFP4 | no disponible | no disponible | BFP4 (bfloat4_b) para Tensix | MIT | Hugging Face, 154 descargas |
| inclusionAI/Ling-3.0-tiny (base) | no disponible | no disponible | BF16 original | MIT | Hugging Face |
| Referencia Q4_K_M citada en la model card | no disponible | no disponible | Q4_K_M | no disponible | no disponible |

La model card menciona una referencia Q4_K_M como umbral de calidad (limite de 1,5 veces su KL), pero no identifica el modelo ni el formato exacto de esa referencia en la informacion proporcionada. No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un modelo nuevo: es una cuantizacion del modelo base Ling-3.0-tiny, por lo que hereda sus sesgos y limitaciones, que no se documentan en la informacion disponible.
- La cuantizacion BFP4 introduce una divergencia media de KL de 0,0903 frente a BF16; en tareas sensibles a la precision puede degradar la calidad respecto al modelo original.
- El esquema de empaquetado es especifico: q_b_proj y kv_a_proj_with_mqa en las capas 3, 7, 11, 15, 19 y 23 requieren la reordenacion de filas descrita; una implementacion que no la respete producira resultados incorrectos en la atencion.
- La ruta Transformers exige trust_remote_code=True y versiones concretas (Transformers 4.57.1, flash-linear-attention 0.4.2); otras versiones pueden romper la carga.
- La licencia es MIT para los pesos, pero el modeling file original conserva cabecera Apache-2.0 y los scripts tienen su propia licencia en LICENSE-CODE; conviene revisar ambos antes de un uso comercial.
- No se declara una lista oficial de idiomas soportados; la evaluacion KL solo cubre ingles y coreano, por lo que el comportamiento en castellano no esta verificado.
- No hay datos publicados de benchmarks de tareas, latencia ni throughput, lo que dificulta estimar el rendimiento en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Ling-3.0-tiny-Tensix-BFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (comparativa completa, referenciada en la model card): no disponible como enlace directo en la informacion proporcionada
- Stack Tenstorrent tt-metal/ttnn: no disponible como enlace directo en la informacion proporcionada
