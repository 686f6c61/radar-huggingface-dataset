# positron-ai/openai_gpt-oss-20b-ingest-best-gptq

## Resumen

`positron-ai/openai_gpt-oss-20b-ingest-best-gptq` es una cuantización GPTQ de 4 bits del modelo `openai/gpt-oss-20b` de OpenAI, publicada por Positron AI. El artefacto está orientado a la ruta de servicio "ingest" del runtime propietario `tron` sobre infraestructura FPGA de Positron, priorizando la fidelidad de ejecución y el despliegue en FPGA frente a la portabilidad general en GPU.

La cuantización emplea GPTQ con pesos de 4 bits, tamaño de grupo 64, cuantización simétrica y 128 muestras de calibración de un conjunto mixto multirronda con longitud de secuencia 1024. El repositorio ocupa 13,0 GB en formato safetensors y se distribuye bajo licencia Apache 2.0, heredada del modelo base.

Su relevancia es acotada pero específica: sirve como referencia de cuantización reproducible (con métricas de divergencia KL frente al original en bf16) para quien despliegue el modelo base sobre el runtime `tron` o quiera evaluar el impacto de una cuantización 4-bit agresiva en un modelo MoE con 16 expertos activos por token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base `openai/gpt-oss-20b`; detalles finos no disponibles en la ficha) |
| Parametros totales | 20B (según el identificador del modelo base; recuento no verificado) |
| Parametros activos | no disponible (la ficha indica 16 expertos por token, sin cifra de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ 4-bit (pesos 4 bits, activaciones sin cuantizar, grupo 64, simétrica, `desc_act` desactivado) |
| Idiomas soportados | no disponible oficialmente; la evaluación cubre inglés técnico y científico, chat multirronda, uso de herramientas, árabe, chino, japonés y español |
| Licencia | Apache 2.0 (se mantienen las restricciones del modelo original) |
| Formato de pesos | safetensors (formato de cuantización GPTQ) |

## Arquitectura y entrenamiento

El artefacto no introduce entrenamiento nuevo: es una cuantización post-entrenamiento del modelo base `openai/gpt-oss-20b`, que según la ficha es un modelo MoE con 16 expertos por token. La cuantización se realizó con GPTQModel 5.8.0 sobre transformers 4.57.6, torch 2.9.1 y CUDA 12.8, partiendo de precisión bf16.

Los hiperparámetros de calibración son: 128 muestras, longitud de secuencia 1024, `damp_percent` 0,05, cuantización simétrica con grupo de 64 y sin `desc_act`. El conjunto de calibración es una mezcla multidominio multirronda, lo que explica la cobertura multilingüe de la evaluación posterior.

## Capacidades

- Generación de texto y conversación multirronda (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y respuesta técnica en inglés científico y de código, según los 13 prompts fijos usados en la evaluación.
- Uso de herramientas (tool use), incluido en el conjunto de evaluación.
- Cobertura multilingüe verificada en la evaluación: árabe, chino, japonés y español, además de inglés.
- Compatibilidad con endpoints (`endpoints_compatible`) y con la librería `transformers`.
- Capacidades adicionales del modelo base (modo de razonamiento con etiquetas think, función de agente, etc.): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura FPGA de Positron: es el caso de uso explícito del artefacto, pensado para la ruta ingest-serving del runtime `tron`, donde la fidelidad de ejecución y la desplegabilidad en FPGA priman sobre la portabilidad en GPU.
- Evaluación de fidelidad de cuantización: el repositorio publica KL media de 0,0384 nats/token y acuerdo top-1 del 93,1 % frente al bf16, lo que permite usarlo como referencia para estudiar el impacto de GPTQ 4-bit en un MoE de 20B.
- Servicio conversacional multirronda en producción: el modelo base está etiquetado como `conversational` y la calibración usó datos multirronda, por lo que es adecuado para chat de asistencia técnica con turnos encadenados.
- Asistencia de código y documentación técnica: la evaluación cubre prompts de código e inglés técnico, y el acuerdo top-1 del 93,1 % sugiere que la cuantización preserva la generación de código en la mayoría de posiciones.
- Atención multilingüe: la evaluación incluye árabe, chino, japonés y español, lo que respalda su uso en flujos de atención al cliente con usuarios no anglófonos, siempre que se valide la calidad por idioma.
- Pipelines con uso de herramientas: al incluirse tool use en la evaluación, el artefacto es apto para integraciones donde el modelo invoca funciones externas dentro de un flujo de agentes.
- Prototipado en entornos con restricciones de memoria: al ser un build de 4 bits, permite cargar el modelo en GPUs con menos VRAM que la versión bf16, aunque la ficha advierte que para inferencia general en GPU conviene comparar con otros formatos cuantizados.

## Benchmarks y rendimiento

La ficha no publica benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). Publica métricas de fidelidad frente al modelo original en bf16, medidas sobre 12.050 posiciones de 13 prompts fijos:

| Metrica | Valor |
|---|---|
| Divergencia KL media (nats/token, menor es mejor) | 0,0384 |
| Divergencia KL percentil 95 | 0,153 |
| Acuerdo top-1 con el original | 93,1 % |

Estas cifras miden acuerdo con el original, no precisión en tareas, y no son comparables con mediciones de KL sobre otros textos (por ejemplo, WikiText en llama.cpp).

## Requisitos de hardware

- VRAM estimada: no disponible en la ficha; el repositorio ocupa 13,0 GB en disco, lo que da una cota inferior orientativa para pesos en memoria, sin contar activaciones ni caché KV.
- GPU recomendadas: no disponibles; la ficha indica que el destino principal es FPGA con runtime `tron`, no GPU.
- Compatibilidad con GPU de consumo: no confirmada; la ficha recomienda comparar con el modelo original y otros formatos cuantizados antes de desplegar en GPU de propósito general.
- Opciones de despliegue: runtime `tron` sobre FPGA (destino declarado) y `transformers` (librería declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `positron-ai/openai_gpt-oss-20b-ingest-best-gptq` | 20B (base, no verificado) | no disponible | GPTQ 4-bit | Apache 2.0 | Hugging Face, 1183 descargas |
| `openai/gpt-oss-20b` (original bf16) | 20B (base, no verificado) | no disponible | bf16 | Apache 2.0 | Hugging Face (modelo base) |
| Otros builds cuantizados de `gpt-oss-20b` | no disponible | no disponible | GGUF/AWQ/etc. (no confirmado) | Apache 2.0 (heredada) | no disponible |

La comparativa se limita al modelo base y a builds alternativos mencionados de forma genérica en la ficha; no hay datos de rendimiento de tarea para comparar.

## Limitaciones y advertencias

- Las métricas publicadas miden acuerdo con el original, no calidad de tarea; no deben interpretarse como rendimiento absoluto.
- La cuantización 4-bit introduce divergencia (KL media 0,0384; percentil 95 de 0,153) y un 6,9 % de desacuerdo top-1 frente al bf16.
- El artefacto está optimizado para el runtime `tron` en FPGA; su portabilidad a GPU de propósito general no está garantizada y la propia ficha recomienda comparar antes de desplegar.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- No se especifican sesgos conocidos, riesgo de alucinación ni límites de contexto o idioma más allá de los cubiertos en la evaluación.
- La licencia Apache 2.0 del modelo base continúa aplicando; deben respetarse las restricciones de uso del original.
- La fecha de actualización del repositorio (2026-12-30) es posterior a la de creación (2026-06-30), lo que sugiere revisiones del artefacto; conviene fijar una revisión concreta en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/positron-ai/openai_gpt-oss-20b-ingest-best-gptq
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
