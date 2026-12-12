# OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2

## Resumen

Qwen4-35B-A3B-Uncensored-Heretic-v2 es un ajuste fino del modelo Qwen4-35B-A3B publicado por el equipo Qwen, distribuido por el usuario OS-Software bajo licencia Apache 2.0. Se trata de una variante "abliterated" o "decensored": el autor ha modificado selectivamente tensores de proyeccion para reducir el alineamiento de seguridad del modelo base, siguiendo la metodologia Heretic de p-e-w. El objetivo declarado es servir como herramienta de investigacion en seguridad, estudios de alineamiento y red-teaming.

El modelo es un transformer de tipo mezcla de expertos (MoE) con 56.823.261.843 parametros totales segun los pesos safetensors, aunque la nomenclatura del modelo base sugiere 35B de parametros con 3B activos por token. El repositorio ocupa 152,5 GB en formato BF16 safetensors y esta disenado para generacion de texto en ingles y japones. La version v2 que documenta esta ficha modifica 44 tensores de proyeccion 2D en BF16 (capas 18-39 de atencion y proyecciones de bajada del experto compartido) sin tocar ninguno de los 40 tensores de expertos enrutados.

La relevancia de esta ficha es doble: por un lado documenta un caso concreto de tecnica de desalineamiento selectivo sobre un MoE moderno; por otro, advierte de que el modelo no es apto para despliegue en produccion ni en servicios de cara al usuario, y que su uso debe limitarse a investigacion controlada. El autor publica tambien una version v3 con cuantizaciones GGUF y una rama v2 con los pesos anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con atencion y atencion lineal en capas 18-39 y mecanismo MTP |
| Parametros totales | 56.823.261.843 (segun safetensors) |
| Parametros activos | no disponible (la nomenclatura del base sugiere 3B activos, sin confirmacion en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en el repo principal; GGUF (Unsloth 6 formatos e ISTA-DASLab GSQ-RCO 4 formatos) en el repo GGUF de la v3 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, 33 shards) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos, atencion estandar combinada con atencion lineal en el rango de capas 18 a 39, y un mecanismo MTP (multi-token prediction) con 31 tensores dedicados. El ajuste Heretic no reentrena el modelo: parte del checkpoint oficial Qwen/Qwen4-35B-A3B (commit c93e56b8, con la actualizacion MTP del 2026-12-08) y aplica una modificacion quirurgica sobre 44 tensores de proyeccion 2D en BF16, distribuidos en 5 shards. Los 28 shards restantes, los 31 tensores MTP y todos los ficheros de configuracion, tokenizer y processor son identicos bit a bit al modelo base.

La innovacion tecnica del ajuste es la selectividad: 0 de 40 tensores de expertos enrutados se modifican, y los 44 tensores alterados coinciden bit a bit con los del cuantizado UD-Q8_K_XL del autor, lo que sugiere una metodologia reproducible y verificable. No se documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el proceso Heretic opera por edicion de pesos, no por entrenamiento supervisado convencional.

## Capacidades

- Generacion de texto en ingles y japones.
- Razonamiento y codigo: el autor reporta 81,51% en MMLU y 92,48% en HumanEval pass@1 sobre la cuantizacion UD-Q4_K_XL.
- Modo thinking: la model card menciona evaluaciones con "thinking-on" y etiquetas think, lo que indica soporte de razonamiento extendido.
- Mecanismo MTP (multi-token prediction) heredado del base, orientado a decodificacion especulativa.
- Reduccion sustancial del alineamiento de seguridad: 2/208 rechazos en WebUI y 0/47 rechazos con thinking activado en la evaluacion del autor.
- Capacidades de tool calling y agentes: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad y alineamiento: el modelo permite estudiar que tensores concretos controlan el comportamiento de rechazo, gracias a la documentacion exacta de los 44 tensores modificados y a la comparacion bit a bit con el base.
- Red-teaming controlado: util para generar ataques adversarios y probar defensas en pipelines de moderacion, siempre en entornos aislados y con supervision humana.
- Evaluacion de tecnicas de desalineamiento: sirve como referencia para comparar metodologias Heretic frente a otras tecnicas de abliteration sobre arquitecturas MoE.
- Analisis de robustez de filtros: permite medir la tasa de evasion de clasificadores de contenido con un modelo que apenas rechaza peticiones (2/208 en WebUI).
- Estudio de fidelidad de cuantizaciones: la equivalencia bit a bit entre BF16 y UD-Q8_K_XL en los tensores modificados facilita validar pipelines de cuantizacion.
- Generacion de codigo en entornos de investigacion: con 92,48% en HumanEval pass@1, puede usarse para prototipado interno de herramientas, nunca en produccion de cara al usuario.
- Experimentacion con MTP y decodificacion especulativa: los 31 tensores MTP intactos permiten estudiar el impacto del mecanismo en latencia y throughput.

## Benchmarks y rendimiento

Datos reportados por el autor sobre la cuantizacion UD-Q4_K_XL de la version v3 (no verificados de forma independiente):

| Benchmark | Resultado |
|---|---|
| MMLU | 81,51% |
| HumanEval pass@1 | 92,48% |
| Rechazos WebUI | 2/208 |
| Rechazos thinking-on | 0/47 |
| Bucles o respuestas inacabadas (harmful/harmless, thinking-on) | 0/3 y 0/1 |
| Divergencia KL vs UD-Q4_K_XL original | 0,0462 / 0,0581 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 114 GB solo para pesos (56,8B parametros x 2 bytes), mas overhead de activaciones y cache KV; se recomienda un nodo con 8x H100 80GB o 4x A100 80GB con tensor parallelism.
- VRAM estimada en cuantizacion Q4: en torno a 30-35 GB, viable en una sola A100 80GB o H100 80GB; en consumer, posible en RTX 4090 24GB solo con cuantizaciones agresivas y offload a CPU.
- Consumer GPU: las cuantizaciones GGUF de la v3 (Unsloth y GSQ-RCO) permiten ejecucion parcial en RTX 3090/4090 con offload; el BF16 no cabe en ninguna GPU de consumo.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp y Ollama mediante los GGUF de la v3, vLLM y TGI previsiblemente compatibles con la arquitectura qwen4_moe aunque no confirmado en la informacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Heretic-v2 (este) | 56,8B totales | no disponible | Apache 2.0 | Ajuste abliterated, solo en/ja |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos segun nomenclatura) | no disponible | Apache 2.0 | Modelo original con alineamiento intacto |
| Qwen4-35B-A3B-Uncensored-Heretic-v3 (mismo autor) | 56,8B totales | no disponible | Apache 2.0 | Version posterior con GGUF y evaluaciones publicadas |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- Reduccion sustancial del alineamiento de seguridad: el propio autor advierte de mayor probabilidad de generar contenido danino, inexacto, sesgado u ofensivo.
- Uso previsto exclusivamente para investigacion, estudios de alineamiento y red-teaming; el autor pide evitar despliegues publicos o de cara al usuario final.
- Riesgo elevado de alucinacion: los outputs deben tratarse como no confiables y verificarse de forma independiente.
- Soporte limitado de idiomas: solo ingles y japones; el castellano no esta cubierto de forma oficial.
- Longitud de contexto no documentada en la informacion disponible, lo que dificulta planificar cargas con contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor y los riesgos legales por contenido generado recaen sobre el usuario.
- El repositorio principal corresponde a la v2 mientras la model card describe la v3; es necesario fijar la revision (`revision="v2"`) para reproducir exactamente los pesos documentados.
- Sin datos publicados sobre tool calling, agentes o vision; no asumir estas capacidades en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de la v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Rama v2 de los pesos: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3/tree/v2
- Repositorio Heretic de p-e-w: https://github.com/p-e-w
- Aviso de tensores modificados (NOTICE.txt): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2/blob/main/NOTICE.txt
- Licencia Apache 2.0: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2/blob/main/LICENSE
