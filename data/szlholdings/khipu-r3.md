# SZLHOLDINGS/khipu-r3

## Resumen

khipu-r3 es un adaptador LoRA (librería PEFT) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-0.8B, orientado a generación de texto conversacional. El repositorio incluye tanto el adaptador como una fusión completa en precisión total (`model.safetensors` + `config.json`) generada mediante una fusión en CPU registrada en `merge_receipt.json`. El modelo se presenta bajo la familia "Amawta · línea C" y con el nombre quechua de visualización "Amawta r3", que según la propia model card es solo una propuesta de nomenclatura del registro Chakana y no implica promoción del modelo.

El modelo es relevante ahora como ejemplo de publicación de un adaptador de bajo rango sobre una base pequeña (0,8B) con trazabilidad documental explícita: recibos de entrenamiento, de evaluación y de fusión, junto con una "evidence lattice" que declara qué evidencias están presentes y cuáles faltan. La model card indica explícitamente que el modelo permanece "gated and unpromoted" mientras no se resuelva su condición de abstención restringida, y que los benchmarks estándar no se han ejecutado.

La información técnica disponible es escasa: no se detallan hiperparámetros del LoRA, composición del dataset de entrenamiento, número de tokens vistos ni idiomas soportados. La única métrica declarada es una tasa de acierto de 0,2 (1 de 5) en una puerta de evaluación propia denominada "canonical held-out gate", marcada como no verificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen/Qwen3.5-0.8B; el repositorio incluye además un checkpoint fusionado en precisión total cargable con `transformers`. La arquitectura interna del base no se detalla en la información disponible |
| Parametros totales | No disponible (la model card marca la escala como UNKNOWN y advierte de que el recuento de parámetros del Hub no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precisión total y el adaptador PEFT) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT + checkpoint fusionado `model.safetensors`); no se ofrece GGUF |

## Arquitectura y entrenamiento

khipu-r3 es un adaptador LoRA de bajo rango entrenado sobre Qwen/Qwen3.5-0.8B, un modelo de texto de 0,8B parámetros de la familia Qwen3.5. El repositorio contiene dos artefactos: el adaptador PEFT, que la model card designa como "artefacto de registro" para todas las cifras publicadas, y una fusión completa en precisión total obtenida mediante una fusión en CPU documentada en `merge_receipt.json`. La model card aclara que los bytes fusionados no tienen recibo de held-out propio y no añaden ninguna afirmación adicional.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el rango y alpha del LoRA, la tasa de aprendizaje ni si se aplicaron técnicas de alineación como RLHF o DPO. La evidencia documental disponible se limita a tres recibos sin firma: `merge_receipt.json`, `receipts/eval/khipu-r3-exact-bytes-eval-20261107.json` y `training_receipt.laptop-blackwell.json`, lo que sugiere que el entrenamiento se realizó en un equipo portátil con GPU Blackwell, aunque no se detallan las condiciones. La "evidence lattice" de la model card declara LICENSE, BASE, TRAIN y EVAL como presentes, SIGNED y GITHUB como huecos, HELD-OUT como FAIL y STD BENCH como NOT_RUN.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada del modelo base Qwen/Qwen3.5-0.8B.
- No se documentan capacidades específicas añadidas por el adaptador más allá de la generación de texto.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- La model card menciona una "condición de abstención restringida" no resuelta que mantiene al modelo en estado gated y unpromoted, pero no describe su comportamiento concreto.

## Casos de uso

- Evaluación de adaptadores LoRA de bajo rango sobre bases pequeñas: el repositorio sirve como caso de estudio reproducible de un flujo completo (adaptador, fusión en CPU, recibos con hash SHA-256) para investigadores que quieran auditar cómo se documenta un fine-tuning.
- Prototipado conversacional en local: al estar construido sobre una base de 0,8B y distribuirse en safetensors, puede cargarse con `transformers` en equipos modestos para experimentos de generación de texto conversacional, siempre que se acepte la ausencia de benchmarks estándar.
- Investigación sobre trazabilidad y reproducibilidad en modelos open source: la "evidence lattice" y los recibos sin firma permiten estudiar mecanismos de auditoría de artefactos publicados en el Hub.
- Integración en pipelines de evaluación interna: el modelo puede usarse como candidato en puertas de evaluación propias similares a la "canonical held-out gate" del autor, comparando su tasa de acierto con otras iteraciones de la familia Amawta.
- Base para experimentos de fusión de adaptadores: el par adaptador + checkpoint fusionado permite comparar el comportamiento del adaptador sin fusionar frente al modelo fusionado en el mismo entorno de inferencia.
- Docencia y formación en PEFT: por su tamaño reducido y su licencia Apache 2.0, es adecuado como ejemplo práctico de carga de adaptadores con la librería `peft` y de conversión a checkpoint completo.

## Benchmarks y rendimiento

Los únicos resultados disponibles son los declarados por el autor en el `model-index` de la model card. No hay resultados de benchmarks estándar (MMLU-Pro, GPQA-Diamond, GSM8K y otros aparecen como NOT RUN en la model card).

| Benchmark | Resultado | Notas |
|---|---|---|
| SZL canonical held-out gate (n=5) | pass_rate = 0,2 (1/5) | Métrica declarada por el autor, marcada como `verified: false`; fuente: recibo SZL en la revisión `b584c62c6844` |
| MMLU-Pro | NOT RUN | Sin recibo |
| GPQA-Diamond | NOT RUN | Sin recibo |
| GSM8K | NOT RUN | Sin recibo |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. La model card advierte explícitamente de que el recuento de parámetros del Hub no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM. El tamaño del repositorio es de 6,1 GB, lo que incluye adaptador, checkpoint fusionado y activos de la model card.
- GPU recomendadas: no disponibles. El recibo de entrenamiento (`training_receipt.laptop-blackwell.json`) sugiere que el fine-tuning se hizo en una GPU Blackwell de portátil, pero no se especifica el modelo exacto.
- Compatibilidad con GPU de consumo: no confirmada; dado que el modelo base declarado es de 0,8B, es plausible que la inferencia quepa en GPU de consumo, pero no hay datos verificados en la información proporcionada.
- Opciones de despliegue: carga del adaptador con la librería `peft` y del checkpoint fusionado con `transformers`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y no se distribuyen pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento verificados de khipu-r3 que permitan una comparativa cuantitativa. La comparación se limita a metadatos estructurales.

| Modelo | Parámetros | Contexto | Licencia | Formato | Benchmarks estándar |
|---|---|---|---|---|---|
| khipu-r3 (SZLHOLDINGS) | No disponible (base declarada: Qwen/Qwen3.5-0.8B) | No disponible | Apache 2.0 | safetensors (adaptador PEFT + fusión) | NOT RUN; solo puerta propia con pass_rate 0,2 (n=5, no verificada) |
| Qwen/Qwen3.5-0.8B | 0,8B (según el nombre del modelo base) | No disponible en la información proporcionada | Apache 2.0 (según la model card de khipu-r3) | safetensors | No disponible en la información proporcionada |
| Otras iteraciones de la familia Amawta (línea C) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Estado de publicación: la model card declara el modelo como "gated and unpromoted" mientras no se resuelva una condición de abstención restringida no detallada. No debe tratarse como un modelo promocionado ni listo para producción.
- Benchmarks estándar no ejecutados: MMLU-Pro, GPQA-Diamond y GSM8K figuran como NOT RUN. La única métrica disponible es una tasa de acierto de 0,2 sobre 5 casos, marcada como no verificada, lo que no permite estimar capacidad general.
- Evidencia incompleta: la evidence lattice declara SIGNED como hueco, HELD-OUT como FAIL y GITHUB como hueco (repositorio nombrado sin commit). Los recibos existentes no están firmados.
- Recuento de parámetros no verificado: el Hub advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM. La escala del modelo aparece como UNKNOWN en la propia model card.
- Idiomas no declarados: el campo de idiomas del Hub está vacío; no hay garantía de cobertura multilingüe.
- Contexto desconocido: no se documenta la longitud de contexto, lo que impide planificar casos de uso con ventanas largas.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un adaptador sobre una base de 0,8B sin benchmarks estándar, no hay evidencia de robustez factual.
- Sesgos conocidos: no documentados.
- Licencia: Apache 2.0, permisiva para uso comercial, pero la model card no incluye NOTICE ni obligaciones adicionales encontradas; el estado gated del modelo debe considerarse una restricción operativa independiente de la licencia.
- Artefacto fusionado sin recibo propio: el checkpoint fusionado en la raíz del repositorio no tiene recibo de held-out separado y no añade afirmaciones; el artefacto de registro es el adaptador.
- Nomenclatura: "Amawta r3" es un nombre de visualización propuesto en el registro Chakana, no una promoción del modelo; el identificador real es el repo id `SZLHOLDINGS/khipu-r3`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/khipu-r3
- Revisión citada en la model card: https://huggingface.co/SZLHOLDINGS/khipu-r3/tree/b584c62c6844d1dcd9097e780221939115d755b6
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/merge_receipt.json
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/receipts/eval/khipu-r3-exact-bytes-eval-20261107.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/khipu-r3/blob/b584c62c6844d1dcd9097e780221939115d755b6/training_receipt.laptop-blackwell.json
- Modelo base declarado: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de código citado (sin commit fijado): `szl-holdings/szl-forge` (REPO_NAMED_NO_COMMIT; no se proporciona URL en la información disponible)
