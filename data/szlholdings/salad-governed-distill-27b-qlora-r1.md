# SZLHOLDINGS/salad-governed-distill-27b-qlora-r1

## Resumen

Qhapaq governed-distill-27b-qlora-r1 es un adaptador LoRA (entrenado con QLoRA y SFT mediante la librería TRL) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.8-27B. El repositorio se presenta como un "training report only", es decir, un artefacto de adaptación cuyo propósito declarado es servir como registro de un proceso de destilación gobernada, no como un modelo listo para producción. El tamaño del repositorio es de 4,2 GB, coherente con pesos de adaptador en safetensors y no con un modelo completo de 27B.

La relevancia de esta ficha es principalmente metodológica y de auditoría: la model card incluye un sistema de "receipts" (recibos criptográficos con hashes sha256) que documentan el entrenamiento y la evaluación, e incluso declara explícitamente un fallo (FAIL) en una evaluación del estudiante. Esto lo convierte en un caso interesante de trazabilidad, pero también en un artefacto con advertencias importantes sobre su estado real. La propia tarjeta marca como UNKNOWN la elegibilidad de publicación y contiene una comprobación de afirmaciones que detecta inconsistencias ("merged weights / load directly" figura como FAILED).

No hay información sobre arquitectura interna, número de parámetros del adaptador, composición del dataset de entrenamiento ni idiomas soportados más allá de lo que se puede inferir del modelo base. Todo lo que sigue distingue entre datos verificados en la información disponible y campos no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA + SFT) sobre transformer Qwen/Qwen3.8-27B; arquitectura interna del base no disponible |
| Parámetros totales | No disponible (el nombre del repo indica 27B para el modelo base; el adaptador LoRA no declara su número de parámetros) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | QLoRA implica cuantización del base durante el entrenamiento (típicamente 4-bit NF4), pero no se especifica en la tarjeta; pesos publicados en safetensors sin cuantizaciones alternativas declaradas |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se publican GGUF ni pesos fusionados verificados |

## Arquitectura y entrenamiento

El artefacto es un adaptador PEFT de tipo LoRA entrenado con QLoRA y SFT sobre Qwen/Qwen3.8-27B, usando las librerías transformers y trl. La tarjeta menciona un "ring-curriculum-v1" como currículo de entrenamiento y un "governed-distill" como marco metodológico, con un informe de entrenamiento enlazado (training_report.json). No se detallan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; la información disponible solo confirma SFT.

Un elemento técnico destacable es el sistema de recibos: la tarjeta enlaza un manifiesto holo-manifest-v1-1.json con firma (.sig) y hashes sha256, y una evaluación del estudiante (governed-distill-w30-student-eval-20261107.json) que registra un resultado FAIL sobre un modelo distinto, SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1, con 46 ejemplos aceptados por compuerta y decodificación restringida a copia. Es decir, los recibos publicados no acreditan el rendimiento de este adaptador de 27B, sino de un estudiante de 0,8B en una fase anterior del programa. La comprobación de afirmaciones de la propia tarjeta marca como FAILED la afirmación de que los pesos están fusionados y se pueden cargar directamente, y como UNKNOWN el estado MEASURED.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational), heredada del modelo base Qwen3.8-27B.
- Ajuste fino supervisado (SFT) orientado a destilación gobernada, según la declaración del autor.
- No se documentan capacidades específicas de tool calling, function calling, agentes o razonamiento multi-paso para este adaptador.
- No se documentan capacidades multimodales (visión, audio) ni modo de pensamiento explícito; la información disponible no menciona etiquetas think.
- Capacidades multilingües: no disponibles; dependen del modelo base y no se declaran en la tarjeta.
- El adaptador no incluye pesos fusionados verificados, por lo que su uso requiere cargar el base Qwen/Qwen3.8-27B y aplicar el adaptador PEFT.

## Casos de uso

- Auditoría de pipelines de destilación: el repositorio sirve como ejemplo de trazabilidad con recibos firmados y hashes, útil para equipos que diseñan procesos de entrenamiento reproducibles y quieren estudiar un formato de documentación verificable.
- Investigación sobre QLoRA y SFT: permite reproducir la receta de adaptación de bajo rango sobre un base de 27B y comparar el efecto del currículo ring-curriculum-v1 frente a un SFT convencional.
- Estudio de gobernanza de modelos: la comprobación de afirmaciones incorporada (claim check) es un caso práctico de cómo detectar inconsistencias entre lo que declara una model card y lo que contienen realmente los artefactos del repositorio.
- Base para experimentos de adaptación posteriores: al ser un adaptador LoRA de 4,2 GB, se puede cargar junto al base en entornos con suficiente VRAM y servir como punto de partida para ajustes adicionales en dominios concretos.
- Docencia y formación técnica: ilustra las diferencias entre un adaptador PEFT, un modelo fusionado y un modelo cuantizado, y por qué un repositorio etiquetado como "merged" puede no contener pesos fusionados.
- Evaluación de riesgos en producción: útil para equipos que necesitan un ejemplo documentado de por qué no se debe desplegar un artefacto con estado UNKNOWN y con un FAIL registrado en sus recibos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del adaptador en la información disponible. El único recibo de evaluación enlazado registra un resultado FAIL, pero corresponde a SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1, no a este modelo de 27B, por lo que no es extrapolable.

| Recibo | Resultado | Modelo evaluado | Notas |
|---|---|---|---|
| governed-distill-w30-student-eval-20261107.json | FAIL | SZL-GovernedDistill-0.8B-v1 | 46 ejemplos aceptados por compuerta, decodificación restringida a copia |
| training_report.json | No disponible | No disponible | Enlazado sin valores de score en la información disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador de forma aislada; depende del base Qwen/Qwen3.8-27B y de la cuantización elegida. Un base de 27B en FP16 requiere del orden de 54 GB solo para pesos, más caché KV; en 4-bit, aproximadamente 14-16 GB de pesos.
- GPU recomendadas: no declaradas por el autor. Para el base de 27B en precisión completa se necesitan A100 80 GB o H100; en cuantización 4-bit podría caber en RTX 4090 (24 GB) con contexto limitado, aunque esto es una estimación general y no un dato del repositorio.
- ¿Cabe en GPU de consumo? Posiblemente en RTX 4090 o 3090 solo con el base cuantizado a 4-bit y contexto reducido; no confirmado por el autor.
- Opciones de despliegue: PEFT + transformers (declarado); vLLM, llama.cpp, Ollama o TGI no están documentados para este artefacto, y llama.cpp/Ollama requerirían una conversión a GGUF que no se publica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado del artefacto | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/salad-governed-distill-27b-qlora-r1 | Base 27B + adaptador LoRA (tamaño del adaptador no disponible) | No disponible | apache-2.0 | Adaptador PEFT; pesos fusionados no verificados | Hugging Face, 41 descargas |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible en la información proporcionada | No disponible en la información proporcionada | Modelo completo | Hugging Face |
| SZLHOLDINGS/SZL-GovernedDistill-0.8B-v1 | 0,8B | No disponible | No disponible | Estudiante evaluado con FAIL | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada, por lo que la comparativa se limita a parámetros, licencia y estado del artefacto.

## Limitaciones y advertencias

- El repositorio se declara "training report only": no es un modelo listo para producción y su uso previsto es documental.
- La comprobación de afirmaciones de la propia tarjeta marca como FAILED la afirmación de que los pesos están fusionados y se pueden cargar directamente; no hay merge_receipt.json ni par completo de model.safetensors en el listado del repositorio.
- El estado MEASURED figura como UNKNOWN en la auditoría: ningún recibo del repositorio lo acredita.
- El único recibo de evaluación registra FAIL, y corresponde a un modelo distinto (0,8B), no a este adaptador.
- No hay información sobre sesgos, riesgo de alucinación específico, idiomas ni limitaciones de contexto; deben asumirse los del modelo base, que tampoco se documentan aquí.
- La licencia apache-2.0 se declara en el YAML, pero conviene verificar la licencia del modelo base Qwen/Qwen3.8-27B antes de cualquier uso comercial, ya que el adaptador hereda restricciones del base.
- El repositorio contiene elementos promocionales (banners SVG, leaderboards, badges) que no aportan evidencia técnica y pueden dificultar la evaluación; la información útil está en los recibos y en el training_report.json.
- El nombre del repo (salad-governed-distill-27b-qlora-r1) y el título de la tarjeta (Qhapaq governed-distill-27b-qlora-r1) no coinciden, lo que añade confusión sobre la identidad del artefacto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Informe de entrenamiento: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/main/training_report.json
- Recibo de evaluación del estudiante: https://huggingface.co/datasets/SZLHOLDINGS/model-eval-receipts/blob/main/governed-distill-w30-student-eval-20261107.json
- Manifiesto holo: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json
- Firma del manifiesto: https://huggingface.co/SZLHOLDINGS/salad-governed-distill-27b-qlora-r1/blob/1e56d23cf57eafba6ed4ae719ac5fde07182f3c4/holo/holo-manifest-v1-1.json.sig
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
