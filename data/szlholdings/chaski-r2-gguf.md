# SZLHOLDINGS/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la version cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/chaski-r2, publicada por SZLHOLDINGS. Se trata de un artefacto de texto generativo con 752.393.024 parametros en los pesos completos segun los metadatos del Hub, orientado a ejecucion local mediante llama.cpp y cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).

El modelo se distribuye bajo licencia Apache 2.0 y su proposito practico es ofrecer una version ligera del adaptador original (repo de 0,5 GB) que pueda desplegarse en entornos con recursos limitados. La cuantizacion Q4_K_M reduce el tamano aproximadamente 4 veces respecto a fp16 a cambio de una pequena perdida de precision, segun indica la propia model card.

Es relevante ahora porque amplia el acceso al modelo original a equipos de consumo y flujos de inferencia local, aunque el autor advierte explicitamente de que no se ha publicado ninguna evaluacion por cuantizacion, por lo que cualquier afirmacion de calidad en produccion debe validarse contra el adaptador fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 752.393.024 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-server usa -c 8192) |
| Tipos de cuantizacion | Q4_K_M (4 bits, K-quant medium) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la documentacion disponible. Los metadatos indican que es un modelo de generacion de texto con 752.393.024 parametros, pero no se especifica si se trata de un transformer denso, un modelo MoE u otra variante.

Tampoco se detallan los datos de entrenamiento: no hay informacion sobre el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Lo unico documentado es el proceso de cuantizacion: el artefacto GGUF Q4_K_M se genero a partir del adaptador fuente SZLHOLDINGS/chaski-r2 en la "estate acceleration campaign 1", ejecutada sobre un cluster Massed A6000 el 2026-12-02.

## Capacidades

- Generacion de texto conversacional (el tag `conversational` aparece en los metadatos del Hub).
- Compatibilidad con endpoints OpenAI (tag `endpoints_compatible`), lo que permite servirlo mediante llama-server y consumirlo con clientes OpenAI-compatibles.
- Ejecucion en llama.cpp y runtimes GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm).
- No se documentan capacidades de razonamiento avanzado, codigo, matematicas, vision, tool calling, agentes ni modo thinking.
- No se documenta soporte multilingue especifico.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo puede servirse con llama-server en un puerto local (`llama-server -m ./chaski-r2-GGUF-Q4_K_M.gguf -c 8192`) y consumirse desde cualquier cliente OpenAI-compatible, lo que facilita iterar sobre prompts sin depender de APIs externas.
- Integracion en aplicaciones de escritorio con LM Studio u Ollama: al ser un GGUF de 0,5 GB, encaja en flujos de usuario final que requieren inferencia offline sin GPU dedicada.
- Evaluacion comparativa de cuantizaciones: el artefacto sirve como punto de partida para medir la degradacion de Q4_K_M frente al adaptador fuente en tareas propias, tal como recomienda la propia model card.
- Despliegue en entornos con VRAM limitada: con 752 millones de parametros en 4 bits, el modelo cabe en GPUs de consumo y en CPU, lo que permite montar demos o servicios internos de baja carga.
- Base para fine-tuning o destilacion experimental: al estar bajo Apache 2.0, puede usarse como punto de partida en pipelines de investigacion sin restricciones comerciales.
- Generacion de texto en pipelines de CI/CD o pruebas automatizadas: su tamano reducido permite ejecutarlo en runners sin acelerador para validar prompts y respuestas en tests de integracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que no existe una evaluacion por cuantizacion para este artefacto y recomienda medir el rendimiento frente al adaptador fuente antes de hacer afirmaciones de calidad en despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB para el archivo Q4_K_M, mas overhead de contexto; el repo completo ocupa 0,5 GB. Con contexto de 8192 tokens la huella total se mantiene por debajo de 1-2 GB en la mayoria de runtimes.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo se genero en un cluster de A6000 pero no requiere ese hardware para inferencia.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, integradas con suficiente memoria compartida) e incluso en CPU.
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier runtime GGUF. El ejemplo oficial usa `llama-server -m ./chaski-r2-GGUF-Q4_K_M.gguf -c 8192 --host 127.0.0.1 --port 8080`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este modelo con alternativas concretas, ya que no se han publicado benchmarks ni especificaciones de arquitectura del adaptador fuente. Como referencia estructural, un modelo denso de 752 millones de parametros en Q4_K_M ocupa del orden de 0,5 GB, un perfil similar al de modelos pequenos de la familia Qwen2.5-0.5B o Llama-3.2-1B en cuantizacion de 4 bits, pero no hay datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- No hay evaluacion publicada por cuantizacion: la propia model card indica que no existe un "per-quant eval receipt" y que cualquier afirmacion de calidad debe validarse contra el adaptador fuente.
- Q4_K_M introduce una perdida de precision frente a fp16; para casos criticos en exactitud se recomienda usar el adaptador original SZLHOLDINGS/chaski-r2.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos, pero al no haber informacion sobre datos de entrenamiento ni evaluaciones, el riesgo de alucinacion no puede acotarse.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento multilingue adecuado.
- Longitud de contexto no documentada: el ejemplo de llama-server usa 8192, pero no se confirma cual es el contexto nativo del modelo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar el repositorio fuente y el ledger de recibos del autor para confirmar el alcance.
- La documentacion del modelo es escasa y proviene de un ecosistema interno ("SZLHOLDINGS estate") con afirmaciones de procedencia pero sin evaluaciones tecnicas publicas; conviene tratar las capacidades declaradas con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/chaski-r2-GGUF
- Adaptador fuente: https://huggingface.co/SZLHOLDINGS/chaski-r2
- Repositorio fuente: https://github.com/szl-holdings/szl-forge
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
