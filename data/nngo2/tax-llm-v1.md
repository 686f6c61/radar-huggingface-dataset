# nngo2/tax-llm-v1

## Resumen

tax-llm-v1 es un ajuste fino de Qwen3-14B desarrollado por el usuario nngo2 para escribir respuestas y ejecutar los pasos auxiliares de un asistente de recuperación aumentada (RAG) centrado en el impuesto federal sobre la renta de personas físicas de Estados Unidos (ejercicio 2025, con datos de 2026 obtenidos mediante recuperación). El modelo no es un chat generalista: está diseñado para responder a partir de evidencia recuperada que el pipeline introduce en el prompt.

El ajuste se realizó con LoRA (rango 16, alpha 320, dropout 0.05) sobre una base Qwen3-14B cuantizada a 4 bits (QLoRA), y después se fusionó en pesos BF16 independientes para servir en GPU con vLLM o transformers. El repositorio ocupa 29,5 GB en 12 shards safetensors y se publica con licencia Apache-2.0, la misma que el modelo base.

Su relevancia es acotada pero concreta: cubre con un único juego de pesos todos los roles del pipeline (respuesta final, clasificación, planificación de recuperación y herramientas, comprobación de cobertura y revisión del borrador), lo que reduce la huella operativa frente a mantener modelos separados por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B: 40 capas, hidden 5.120, 40 cabezas de atención y 8 cabezas KV) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado con secuencias de hasta 8.192 tokens; en servicio los prompts rondan los 3.900 tokens de mediana y 5.200 de máximo |
| Tipos de cuantizacion | No disponible en el repositorio (pesos publicados en BF16); la base de entrenamiento se cuantizó a 4 bits con cuantización afín por grupos de tamaño 64 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16, 12 shards, 29,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 40 capas con dimensión oculta 5.120 y 40 cabezas de atención con 8 cabezas KV. El entrenamiento se hizo con LoRA de rango 16 y alpha 320 (factor de escala alpha/rango de 20) sobre las siete proyecciones (q, k, v, o, gate, up y down) en las 40 capas, con dropout 0.05. La base de entrenamiento estaba cuantizada a 4 bits (cuantización afín por grupos de 64) y el adaptador se entrenó sobre esos pesos en esquema QLoRA.

La fusión es un punto técnico crítico: el adaptador se entrenó contra los pesos de 4 bits, por lo que se fusiona sobre esos pesos desquantizados y no sobre el BF16 original de Qwen. La fusión se calcula en FP32 y se redondea una sola vez a BF16. Según la model card, una comprobación de las 280 matrices LoRA conserva entre el 99,98 y el 100,21 % del cambio entrenado, con un error de redondeo del 0,60 al 2,57 %; volver a fusionar sobre pesos de 4 bits solo retendría entre el 45 y el 99 % del cambio.

El entrenamiento consistió en una época sobre el split de entrenamiento (batch 1, acumulación de gradientes 16), tasa de aprendizaje 1e-4 con decaimiento coseno, longitud máxima de 8.192 tokens y pérdida calculada únicamente sobre los tokens de respuesta. Los datos son filas con el prompt completo tal como lo construye el pipeline (pasajes recuperados y cifras verificadas) más la respuesta objetivo: aproximadamente un 62 % de respuestas, un 29 % de pasos auxiliares (clasificación, planificación, cobertura y revisión) y un 8 % de habilidades preservadas (chat general y repetición de razonamiento). Las filas de respuesta razonan brevemente, unos 300 tokens de mediana. Se eliminaron antes del entrenamiento aproximadamente el 2 % de las filas que solapaban con los conjuntos de evaluación.

## Capacidades

- Escritura de respuestas de impuesto federal federal individual de EE. UU. fundamentadas en pasajes recuperados y resultados de herramientas.
- Modo de razonamiento activable (etiquetas think) para el rol de respuesta; los pasos auxiliares se ejecutan con el modo desactivado.
- Clasificación de preguntas y planificación de recuperación y herramientas.
- Comprobación de cobertura de la evidencia y revisión crítica del borrador generado.
- Cálculo de hojas de trabajo (worksheets) y comparaciones entre ejercicios fiscales.
- Manejo de casos parciales, con hechos incompletos y preguntas no respondibles (unanswerable).
- Respuestas con nivel de confianza explícito (alta, media o baja).
- Capacidad conversacional básica preservada mediante filas de chat general y de repetición de razonamiento.
- Soporte de llamadas a herramientas (lectura de resultados de herramientas) dentro del pipeline.
- Modelo monolingüe en inglés; sin soporte declarado de visión ni audio.

## Casos de uso

- Asistente de RAG fiscal en producción: el modelo está entrenado específicamente para escribir respuestas a partir de pasajes recuperados y cifras verificadas que el pipeline inyecta en el prompt, cubriendo preguntas de múltiples partes y comparaciones entre ejercicios.
- Clasificación y enrutado de consultas fiscales: como paso auxiliar (modo sin razonamiento, hasta 1.200 tokens) permite clasificar preguntas entrantes y decidir qué fuentes recuperar antes de invocar al rol de respuesta.
- Planificación de recuperación y herramientas: el modelo decide qué documentos y herramientas consultar en cada turno, lo que simplifica pipelines que antes requerían un modelo separado más pequeño.
- Revisión automática de borradores: la comprobación de cobertura y la revisión del borrador permiten detectar afirmaciones no sustentadas por la evidencia o partes de la pregunta sin responder antes de mostrar la respuesta final.
- Cálculo y explicación de hojas de trabajo tributarias: el modelo maneja filas de entrenamiento de tipo worksheet y puede guiar al usuario por las cifras y sus condiciones, siempre que el pipeline aporte las tablas y límites del ejercicio.
- Gestión de preguntas no respondibles y de bajo contexto: cuando la evidencia recuperada no basta, el modelo está entrenado para no dar una respuesta definitiva y señalar las condiciones, lo que reduce respuestas engañosas en atención al contribuyente.
- Filtrado previo a escalado humano: con niveles de confianza alta, media y baja, las respuestas de confianza baja pueden enrutarse a revisión humana en lugar de mostrarse directamente.

## Benchmarks y rendimiento

Evaluación del asistente completo (recuperación, herramientas, pasos auxiliares y respuesta, con los mismos pesos en cada rol) sobre dos conjuntos dorados de preguntas fiscales, calificados por un juez modelo contra respuestas de referencia revisadas, con 14 calificaciones resueltas por revisión manual:

| Medida | Golden slice 1 (217 preguntas) | Golden slice 2 (199 preguntas) |
|---|---|---|
| Sin error material | 70,0 % | 65,8 % |
| Respuestas de confianza alta y media sin error material | 70,7 % | 69,7 % |
| Respuestas con error material entregadas como finales (sin derivar a revisión) | 42 | 41 |

La medida "sin error material" es la métrica de precisión declarada por la model card: cuenta como error cualquier conclusión o cifra errónea, cualquier parte de la pregunta omitida, cualquier afirmación no sustentada por la evidencia, dar una respuesta definitiva donde los hechos dejan el resultado abierto, y también el exceso de cautela u ocultamiento cuando la evidencia sí resuelve la cuestión. Es más estricta que comprobar solo la respuesta final.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: los pesos pesan aproximadamente 29,5 GB, por lo que se necesita una GPU con al menos 32 GB de VRAM para margen de contexto y sobrecarga de KV cache; recomendadas A100 40 GB, A100 80 GB, H100 o L40S. Una RTX 4090 (24 GB) no cabe en BF16 sin cuantización adicional.
- En cuantización de 8 bits los pesos bajarían a unos 15 GB y en 4 bits a unos 7-8 GB, pero el repositorio solo publica BF16 y el autor advierte que fusionar de nuevo sobre pesos de 4 bits no reproduce el modelo entrenado. Cualquier cuantización posterior a la fusión habría que validarla con la misma evaluación del pipeline.
- Despliegue recomendado: vLLM con `--dtype bfloat16 --max-model-len 16384 --generation-config vllm`, con descarga previa y verificación mediante `manifest.sha256`. También utilizables transformers y text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub).
- Ajustes de muestreo documentados: temperatura 0, top_p 0,95 con razonamiento activado y 0,8 con razonamiento desactivado, top_k 20; plantilla de chat incluida en el repositorio con `enable_thinking` en `true` para respuestas y `false` para pasos auxiliares.
- Tokens máximos por rol: 1.600 para respuesta y 1.200 para pasos auxiliares. El bloque de razonamiento llega antes de la respuesta y debe separarse antes de mostrarla.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nngo2/tax-llm-v1 | 14,77 B (denso) | 8.192 tokens de entrenamiento (prompts de servicio ~3.900 de mediana, ~5.200 máx.) | RAG fiscal federal de EE. UU., ejercicios 2025-2026 | Apache-2.0 | Hugging Face, 0 descargas y 0 likes a fecha de la ficha |
| Qwen/Qwen3-14B | 14,77 B (denso) | No disponible en esta ficha (base sin ajuste) | Propósito general, multilingüe | Apache-2.0 | Público en Hugging Face |
| Otros ajustes fiscales de Qwen3-14B | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

La comparación directa relevante es con Qwen/Qwen3-14B: tax-llm-v1 hereda arquitectura, tamaño y licencia, pero restringe su uso al dominio fiscal en inglés y añade roles de pipeline (clasificación, planificación, cobertura, revisión) que el base no ha sido ajustado para cumplir de forma específica.

## Limitaciones y advertencias

- No es un modelo de chat general: está entrenado para responder solo a partir de evidencia recuperada. Fuera de ese contexto, fuera del dominio fiscal federal individual de EE. UU., o para impuestos estatales, de empresa, sucesiones o no estadounidenses, queda explícitamente fuera de alcance.
- Sus respuestas no constituyen asesoramiento fiscal ni legal para una persona.
- Riesgo de alucinación: la evaluación reporta 42 y 41 respuestas con error material entregadas como finales sin derivar a revisión en los dos conjuntos dorados, además de una tasa global sin error material del 70,0 % y 65,8 %.
- Sesgo de dominio y de idioma: solo inglés y solo el conjunto de datos de ejercicios y figuras que cubre el pipeline; no se evaluó en otros dominios ni en otros idiomas.
- La fusión sobre pesos desquantizados implica que el modelo no puede reproducirse fusionando el adaptador sobre el BF16 original de Qwen ni volviendo a cuantizar a 4 bits según el autor.
- Los prompts de servicio llegan de mediana a unos 3.900 tokens y el máximo observado es de 5.200; aunque el servidor configurado admite `max-model-len 16384`, no hay evidencia de calidad por encima de la ventana de entrenamiento de 8.192 tokens.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Qwen3-14B y el aviso del autor de que no es asesoramiento fiscal.
- Repositorio recién creado (27 de diciembre de 2026), con 0 descargas y 0 likes: no hay historial de uso en producción ni validación comunitaria.
- La model card insta a verificar la descarga con `manifest.sha256` y a fijar un commit SHA concreto; el repositorio todavía no cuenta con un historial de revisiones contrastado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/nngo2/tax-llm-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- No se han encontrado otros enlaces (papers, blogs, repositorios de código o demos) en la información disponible.
