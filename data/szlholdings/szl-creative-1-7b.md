# SZLHOLDINGS/SZL-Creative-1.7B

## Resumen

SZL-Creative-1.7B (título de tarjeta "Awaq Creative-1.7B") es un adaptador LoRA entrenado mediante QLoRA sobre el modelo base Qwen/Qwen3-1.7B. Lo desarrolla SZLHOLDINGS dentro de su campaña interna "W28T9 resurrection lane", una iniciativa de recuperación de artefactos del "estate" de la organización. El adaptador se presenta como una especialización en creatividad y generación conversacional, ajustada con el dataset propietario SZLHOLDINGS/creativity-sft-v1.

El modelo no es un modelo completo, sino un adaptador PEFT (rsLoRA con r=8, alpha=16) aplicado sobre las proyecciones q/k/v/o y gate/up/down del transformer Qwen3-1.7B. Al heredar el modelo base, comparte su arquitectura transformer decoder-only, su ventana de contexto y su tokenizador multilingüe. El entrenamiento fue muy corto (120 pasos, 5 filas de dataset, 103 segundos en una RTX A6000), lo que sitúa este artefacto en una fase experimental más que en un producto listo para producción.

Su relevancia es limitada y de nicho: sirve como ejemplo de flujo QLoRA reproducible con recibos de entrenamiento auditables (training_receipt.json), pero el propio autor declara explícitamente "Not deployed; training completion is not deployment approval". Cualquier evaluación práctica debe partir del modelo base Qwen3-1.7B y tratar este adaptador como un experimento de ajuste fino de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer decoder-only Qwen3-1.7B |
| Parámetros totales | no disponible (adaptador r=8 sobre base de 1.7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la tarjeta (heredada del base Qwen3-1.7B) |
| Tipos de cuantización | base cargado en 4-bit durante entrenamiento; cuantizaciones del adaptador no especificadas |
| Idiomas soportados | no disponible (heredados del base Qwen3-1.7B) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer decoder-only del que no se detallan aquí parámetros adicionales. El ajuste emplea QLoRA con cuantización 4-bit del modelo base y rsLoRA (rank-stabilized LoRA) con r=8, alpha=16, aplicado a las proyecciones de atención q/k/v/o y a las capas feed-forward gate/up/down. La semilla declarada es 20260721.

El entrenamiento consistió en 120 pasos con learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536 y una única época sobre un dataset de solo 5 filas (SZLHOLDINGS/creativity-sft-v1, train.jsonl). La pérdida final registrada es 0.9657763910169402 y el tiempo de ejecución 103.038 segundos en una NVIDIA RTX A6000 (49 GB). No se documenta RLHF, DPO ni ninguna innovación técnica adicional; el valor del artefacto reside en la trazabilidad de los recibos de entrenamiento, no en el volumen o calidad del ajuste.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Especialización nominal en creatividad (dataset creativity-sft-v1), aunque con solo 5 filas de entrenamiento el efecto real es marginal.
- Razonamiento y código: capacidades heredadas del base, no evaluadas ni verificadas en este adaptador.
- Tool calling / function calling: no documentado en la tarjeta.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; dependen del base.
- Modo thinking: no documentado para este adaptador.

## Casos de uso

- Prototipado de flujos QLoRA reproducibles: el adaptador sirve como plantilla para validar pipelines de ajuste fino con recibos auditables antes de escalar a datasets mayores.
- Experimentación académica sobre especialización creativa: permite estudiar el efecto de un SFT mínimo (5 filas) sobre un modelo de 1.7B como línea base de comparación.
- Pruebas de integración PEFT: útil para verificar que una cadena de carga base + adaptador funciona en entornos de investigación antes de desplegar adaptadores más grandes.
- Evaluación de robustez ante preguntas sin respuesta: el battery de 6 probes (3 respondibles, 3 no respondibles) documenta un comportamiento de rechazo parcial que puede servir como caso de estudio.
- Docencia sobre trazabilidad de entrenamiento: los ficheros training_receipt.json y estate-battery-6probe.json ejemplifican buenas prácticas de registro de experimentos.
- No recomendado para producción real: el propio autor indica "NOT DEPLOYED"; cualquier uso comercial debería basarse en el modelo base Qwen3-1.7B o en adaptadores con datasets sustancialmente mayores.

## Benchmarks y rendimiento

| Conjunto de pruebas | Puntuación | Pérdida | Filas | Tiempo |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 4/6 | 0.9657763910169402 | 5 | 103.0 s |

Desglose por sonda: a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=PASS. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa pocos MB; el modelo base Qwen3-1.7B en FP16 requiere aproximadamente 3.4 GB y en 4-bit alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM puede ejecutar el base en cuantización; el entrenamiento se realizó en una RTX A6000.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB o superiores, usando cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el base con transformers + peft; para servir en producción se puede fusionar el adaptador y exportar a GGUF para llama.cpp u Ollama, o usar vLLM/TGI tras la fusión.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SZL-Creative-1.7B (adaptador) | base 1.7B + LoRA r=8 | no disponible | apache-2.0 | experimental, no desplegado |
| Qwen/Qwen3-1.7B (base) | 1.7B | según ficha oficial del base | apache-2.0 | modelo completo, listo para uso |
| Adaptadores QLoRA comunitarios sobre Qwen3 | variable | heredado del base | variable | variable |

La comparación relevante es contra el propio modelo base: el adaptador no aporta mejoras documentadas medibles frente a Qwen3-1.7B y añade una capa de dependencia PEFT. Frente a otros adaptadores comunitarios, su diferenciador es la trazabilidad de recibos, no el rendimiento.

## Limitaciones y advertencias

- Entrenado con solo 5 filas y 120 pasos: el ajuste es anecdótico y no garantiza ninguna mejora funcional sobre el base.
- Estado declarado "NOT DEPLOYED": el autor advierte que completar el entrenamiento no equivale a aprobación para despliegue.
- Battery de evaluación muy reducido (6 sondas) y con 2 fallos en preguntas no respondibles, lo que sugiere riesgo de respuestas inventadas ante consultas sin respuesta.
- Riesgo de alucinación heredado del base y no mitigado por el ajuste.
- Idiomas y contexto no documentados en la tarjeta; deben consultarse en la ficha de Qwen3-1.7B.
- Licencia apache-2.0 permite uso comercial del adaptador, pero conviene verificar también la licencia del base y del dataset creativity-sft-v1.
- Nomenclatura confusa: el repo se llama SZL-Creative-1.7B pero la tarjeta usa "Awaq Creative-1.7B"; el identificador estable es el del repo.
- No hay evidencia de tool calling, agentes ni modo thinking verificados en este adaptador.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset: https://huggingface.co/datasets/SZLHOLDINGS/creativity-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/training_receipt.json
- Recibo de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/training_receipt.unsloth.json
- Organización: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub de la organización: https://github.com/szl-holdings
