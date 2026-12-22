# SZLHOLDINGS/chaski-GGUF

## Resumen

chaski-GGUF es la version cuantizada en formato GGUF (concretamente Q4_K_M, cuantizacion K de 4 bits en su punto medio de equilibrio calidad/tamano) del adaptador SZLHOLDINGS/chaski, publicada por SZLHOLDINGS. El artefacto se genero el 2 de diciembre de 2026 en el cluster "Massed A6000" dentro de la "estate acceleration campaign 1" y esta pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), exponiendo una API compatible con OpenAI a traves de `llama-server`.

El modelo de origen tiene 772.845.888 parametros (aproximadamente 773 millones), lo que lo situa en la categoria de modelos pequenos de generacion de texto, aptos para inferencia en GPU de consumo. La model card es deliberadamente sobria: el autor declara "facts only; no capability claims" y no publica evaluaciones por cuantizacion, por lo que no hay datos verificados de rendimiento en benchmarks. Su relevancia actual radica en que ofrece un artefacto GGUF ligero, con licencia Apache 2.0 y trazabilidad de procedencia documentada, listo para despliegue local sin necesidad de infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (solo se indica que es un adaptador de generacion de texto cuantizado a GGUF) |
| Parametros totales | 772.845.888 (~773 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`, pero no se especifica el contexto nativo del modelo) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamano del repo: 0,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo de origen (no se especifica si es un transformer denso, MoE, SSM o hibrido), ni los datos de entrenamiento, numero de tokens, composicion del dataset o si se aplicaron tecnicas de alineacion como RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: el adaptador SZLHOLDINGS/chaski se convirtio a GGUF con el esquema Q4_K_M en el cluster Massed A6000, con fecha 2026-12-02.

Como innovacion tecnica destacable, la model card subraya la trazabilidad de procedencia ("measured truth doctrine", con enlaces a un ledger de recibos en el dataset SZLHOLDINGS/wave-logs y a una auditoria de cobertura de recibos del 2026-12-06). El autor advierte explicitamente que no existe un "eval receipt" por cuantizacion publicado para este artefacto, y que Q4_K_M sacrifica un margen pequeno de precision a cambio de una reduccion de tamano de aproximadamente 4x frente a fp16.

## Capacidades

- Generacion de texto conversacional (el pipeline declarado es text-generation y el tag incluye "conversational").
- Compatibilidad con la API de chat de OpenAI a traves de `llama-server` (`/v1`).
- Ejecucion en cualquier runtime compatible con GGUF: llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Asistente conversacional local: el modelo puede desplegarse con `llama-server -m ./chaski-GGUF-Q4_K_M.gguf -c 8192` y servir respuestas de chat a traves de una API compatible con OpenAI, lo que permite integrarlo en aplicaciones de escritorio o entornos sin conexion con un consumo de disco de 0,5 GB.
- Prototipado rapido en estaciones de trabajo: al ser un GGUF Q4_K_M de ~773 M de parametros, cabe en GPU de consumo y permite iterar sobre prompts y flujos conversacionales sin aprovisionar hardware de datacenter.
- Despliegue en entornos con recursos restringidos: la reduccion de ~4x frente a fp16 lo hace adecuado para portatiles, mini-PC o contenedores con poca memoria, siempre que el caso de uso no sea critico en precision.
- Integracion en LM Studio u Ollama para pruebas de producto: el formato GGUF es directamente importable en estos runtimes, lo que facilita evaluaciones de UX conversacional por parte de equipos no especializados en infraestructura.
- Pipelines de generacion de texto por lotes: mediante llama.cpp en modo servidor se pueden procesar peticiones concurrentes de texto corto o medio con un modelo pequeno y de baja huella de memoria.
- Base para fine-tuning o evaluacion comparativa en investigacion: al estar disponible el adaptador de origen (SZLHOLDINGS/chaski) y la version cuantizada, se puede comparar el impacto de Q4_K_M frente a fp16 en tareas propias, tal como recomienda la propia model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un "eval receipt" por cuantizacion para este artefacto y recomienda evaluar la version cuantizada contra el adaptador de origen antes de emitir cualquier afirmacion de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB en Q4_K_M, por lo que la huella de pesos en memoria ronda ese orden; a ello hay que sumar el contexto KV (dependiente de la longitud configurada, por ejemplo 8192 tokens en el quickstart) y el overhead del runtime.
- GPU recomendadas: no se especifican en la informacion; por tamano, cualquier GPU con al menos 2-4 GB de VRAM libre deberia poder cargar el artefacto en Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer moderna (gama RTX xx60 o superior), aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui y mlc-llm.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo de origen que permitan una comparativa rigurosa con alternativas de la misma categoria. La informacion proporcionada no incluye modelos comparables ni metricas de rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| chaski-GGUF (Q4_K_M) | ~773 M | no disponible | apache-2.0 | GGUF | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de evaluaciones: no hay benchmarks ni "eval receipt" publicados para esta cuantizacion; cualquier afirmacion de calidad debe validarse con gates propios.
- Perdida de precision por cuantizacion: Q4_K_M introduce un margen pequeno de degradacion frente a fp16; para casos criticos en exactitud, la model card recomienda usar el adaptador de origen SZLHOLDINGS/chaski.
- Idiomas no declarados: no se especifica que idiomas soporta el modelo, lo que impide garantizar un rendimiento multilingue.
- Arquitectura y datos de entrenamiento no documentados: se desconoce el origen de los datos, posibles sesgos y comportamiento fuera de dominio.
- Riesgo de alucinacion: no evaluado ni documentado por el autor.
- Contexto nativo no especificado: el ejemplo usa `-c 8192`, pero no se confirma que el modelo haya sido entrenado para esa ventana.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y el aviso de cambios.
- Gobernanza y procedencia: el artefacto se describe como "SZLHOLDINGS estate asset, provenance-governed"; la documentacion de recibos y auditorias esta enlazada, pero no sustituye a una evaluacion tecnica independiente.

## Enlaces

- Hugging Face (artefacto GGUF): https://huggingface.co/SZLHOLDINGS/chaski-GGUF
- Adaptador de origen: https://huggingface.co/SZLHOLDINGS/chaski
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Ledger de recibos (dataset): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate (hub): https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
