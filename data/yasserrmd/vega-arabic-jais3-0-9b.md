# yasserrmd/vega-arabic-jais3-0.9b

## Resumen

vega-arabic-jais3-0.9b es un modelo de decisión tipado (typed decisions) para árabe, desarrollado por el usuario yasserrmd sobre el lector congelado Jais-3-0.9B de inception42. No es un modelo generativo: responde tres preguntas cerradas sobre un tuit árabe en una sola lectura (sentimiento con tres opciones, sarcasmo como probabilidad booleana y dialecto entre msa, egyptian, gulf y levantine), devolviendo siempre una probabilidad calibrada.

El sistema combina el backbone Jais-3-0.9B (arquitectura K2Horizon, que requiere código remoto) con la librería vegaml y su motor físico vega-U. El adaptador LoRA fine-tuneado está fusionado dentro de `engine.safetensors`, la calibración vive en `vega_config.json` y el lector completo (pesos, config y tokenizador) se empaqueta en `backbone/`, de modo que el repositorio funciona de forma autónoma y sin conexión.

Es relevante porque demuestra un patrón distinto al del prompting: en lugar de pedir a un LLM que genere una respuesta, se acopla un motor de decisión calibrado a un lector congelado. Frente al motor base cero-shot, la exactitud en sentimiento pasa de 0,284 a 0,691 y el error de calibración esperado cae de 24,52 % a 3,44 % sobre el split oficial de ArSarcasm-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lector Jais-3-0.9B (K2Horizon, decoder transformer) + motor de decisión vega-U con LoRA fusionado |
| Parametros totales | 0,9 mil millones (lector Jais-3-0.9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`engine.safetensors` + `backbone/` con pesos, config y tokenizador) |

## Arquitectura y entrenamiento

El modelo es un sistema híbrido de dos piezas. Por un lado, el lector congelado Jais-3-0.9B, un transformer decoder de 0,9 mil millones de parámetros con arquitectura K2Horizon, que no está integrada en Transformers y exige `trust_remote_code` para cargarse. Por otro, el motor de decisión vega-U, que recibe la representación del lector y resuelve preguntas tipadas (choice y boolean) con probabilidades calibradas. El adaptador LoRA del fine-tune se ha fusionado en `engine.safetensors` y la calibración se guarda en `vega_config.json`; el motor base no se modifica durante el proceso.

El ajuste se realizó con `vegaml.attach` sobre 6.000 líneas árabes sin etiquetar: 5.000 tuits de entrenamiento y 1.000 enunciados MASSIVE ar-SA. El conjunto de evaluación y referencia es el split oficial de test de ArSarcasm-v2 (2.988 tuits). No se especifican en la información disponible el número de tokens de entrenamiento del lector base, la composición completa del corpus de preentrenamiento ni si hubo RLHF o DPO; el proceso descrito es un fine-tune supervisado con adaptador LoRA y calibración posterior, no un ajuste por preferencias.

## Capacidades

- Clasificación de sentimiento en tres clases (positive, negative, neutral) sobre texto árabe.
- Detección de sarcasmo como probabilidad booleana calibrada.
- Identificación de dialecto entre msa, egyptian, gulf y levantine.
- Salida con probabilidad calibrada por respuesta (ECE bajo, entre 1,86 % y 5,75 % en el split completo).
- Respuesta a múltiples preguntas tipadas en una sola lectura del texto.
- Funcionamiento totalmente offline y en entornos air-gapped gracias al empaquetado del backbone.
- No genera texto libre: es un modelo de decisión, no un chat model.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de un agente generativo.
- Capacidad multilingüe limitada al árabe; no se documentan otros idiomas.

## Casos de uso

- Moderación de comentarios en redes sociales: clasificar en una sola pasada el sentimiento y el dialecto de tuits o comentarios árabes, con probabilidad calibrada para fijar umbrales de revisión humana.
- Monitorización de reputación de marca en el Golfo: el modelo distingue dialecto gulf y detecta sarcasmo, lo que permite separar quejas reales de comentarios irónicos en cuentas saudíes o emiratíes.
- Análisis de encuestas y feedback abierto: procesar respuestas en árabe dialectal y estándar, agregando sentimiento por segmento de dialecto sin necesidad de anotadores humanos.
- Detección de sarcasmo en atención al cliente: marcar automáticamente mensajes irónicos antes de que un agente humano los interprete literalmente, reduciendo respuestas erróneas.
- Enrutamiento por dialecto en centros de soporte: dirigir cada consulta al equipo o al modelo de respuesta adecuado según el dialecto detectado (egipcio, del Golfo, levantino o MSA).
- Investigación en PLN árabe: servir como baseline reproducible y calibrado para experimentos de clasificación con ArSarcasm-v2, QADI, iSarcasmEval, AJGT y HARD.
- Despliegue en entornos sin red o con requisitos de privacidad: al incluir el backbone en el repositorio, puede ejecutarse en infraestructura aislada sin descargas externas.

## Benchmarks y rendimiento

Resultados sobre el split oficial de test de ArSarcasm-v2 (2.988 tuits), comparando el motor base cero-shot con el modelo fusionado:

| Pregunta | n | Base acc | Base macro-F1 | Base ECE % | Fusionado acc | Fusionado macro-F1 | Fusionado ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 2988 | 0,284 | 0,210 | 24,52 | 0,691 | 0,634 | 3,44 |
| sarcasm | 2988 | 0,718 | 0,465 | 9,39 | 0,753 | 0,714 | 1,86 |
| dialect | 2986 | 0,091 | 0,078 | 21,49 | 0,586 | 0,397 | 5,75 |

Slice de dialecto del Golfo (319 tuits):

| Pregunta | n | Base acc | Base macro-F1 | Base ECE % | Fusionado acc | Fusionado macro-F1 | Fusionado ECE % |
|---|---|---|---|---|---|---|---|
| sentiment | 319 | 0,285 | 0,210 | 23,96 | 0,636 | 0,599 | 4,16 |
| sarcasm | 319 | 0,812 | 0,479 | 17,67 | 0,774 | 0,677 | 5,18 |
| dialect | 319 | 0,000 | 0,000 | 30,27 | 0,455 | 0,156 | 13,36 |

Comparativa entre siete sistemas sobre cinco conjuntos de test con las mismas tres preguntas:

| Sistema | ArSarcasm sentiment acc | ArSarcasm sarcasm F1 | ArSarcasm dialect F1 | QADI dialect F1 | QADI UAE Gulf | iSarcasmEval F1 | iSarcasmEval F1-sarcastic | AJGT acc | HARD acc |
|---|---|---|---|---|---|---|---|---|---|
| vega-arabic Jais-3-0.9B (este) | 0,690 | 0,712 | 0,397 | 0,371 | 0,542 | 0,688 | 0,472 | 0,922 | 0,850 |
| vega-arabic Qwen3.5-4B | 0,685 | 0,709 | 0,399 | 0,310 | 0,349 | 0,679 | 0,448 | 0,902 | 0,840 |
| vega-arabic Qwen3.5-0.8B | 0,648 | 0,679 | 0,335 | 0,264 | 0,328 | 0,645 | 0,392 | 0,825 | 0,816 |
| laya-ara | 0,460 | 0,632 | 0,172 | 0,281 | 0,578 | 0,578 | 0,252 | 0,810 | 0,797 |
| laya-multilingual | 0,505 | 0,524 | 0,216 | 0,239 | 0,406 | 0,496 | 0,076 | 0,790 | 0,773 |
| Qwen3.5-4B, prompted | 0,487 | 0,428 | 0,299 | 0,251 | 0,234 | 0,323 | 0,281 | 0,771 | 0,879 |
| Jais-3-0.9B, prompted | 0,675 | 0,515 | 0,175 | 0,091 | 0,000 | 0,501 | 0,274 | 0,900 | 0,710 |

## Requisitos de hardware

- El repositorio ocupa 2,2 GB en safetensors, lo que corresponde a un modelo de 0,9 mil millones de parámetros en precisión de 16 bits.
- VRAM estimada para inferencia en fp16: en torno a 2 GB de pesos más la sobrecarga del motor y del tokenizador; en fp32 sería aproximadamente el doble.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; el modelo cabe holgadamente en GPU de consumo.
- Opciones de despliegue: la librería vegaml con `vegaml.load(path)` o `vegaml.load("yasserrmd/vega-arabic-jais3-0.9b")`; requiere Transformers con `trust_remote_code` habilitado para cargar el backbone Jais-3.
- No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni latencia o throughput medidos en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ArSarcasm sentiment acc | ArSarcasm dialect F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| vega-arabic-jais3-0.9b | 0,9 B | no disponible | 0,690 | 0,397 | Apache 2.0 | Hugging Face (repo autónomo) |
| vega-arabic Qwen3.5-4B | 4 B | no disponible | 0,685 | 0,399 | no disponible | Hugging Face (familia vega-arabic) |
| vega-arabic Qwen3.5-0.8B | 0,8 B | no disponible | 0,648 | 0,335 | no disponible | Hugging Face (familia vega-arabic) |
| Jais-3-0.9B con prompting | 0,9 B | no disponible | 0,675 | 0,175 | no disponible | Hugging Face (inception42) |

El modelo iguala o supera a variantes de mayor tamaño en varias métricas (QADI dialect F1, iSarcasmEval, AJGT) con un coste de cómputo mucho menor, aunque pierde en el slice UAE del Golfo frente a laya-ara (0,542 frente a 0,578).

## Limitaciones y advertencias

- Solo admite árabe; no se ha validado en otros idiomas.
- La exactitud de dialecto puede caer por debajo del motor base en el conjunto completo: el base etiqueta casi todo como MSA (77 % del test), lo que infla la exactitud y hunde el macro-F1; el macro-F1 es la métrica justa para dialecto.
- El rendimiento en el slice del Golfo es notablemente peor que en el conjunto completo (sentiment 0,636, dialect macro-F1 0,156, ECE 13,36 %), lo que indica fragilidad en subdominios.
- El modelo no genera texto: no debe usarse como chat model ni para tareas generativas.
- Requiere `trust_remote_code` para cargar el backbone Jais-3; solo debe hacerse con repositorios cuyo código se haya revisado.
- La formulación de las preguntas debe mantenerse tal cual en `arabic_questions.json`, ya que es la que se usó en el entrenamiento; el fine-tune fusionado afecta a cualquier pregunta que se haga, por lo que para tareas no relacionadas conviene usar el motor vega-U estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Jais-3-0.9B puede tener condiciones propias que conviene verificar.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de calibración defectuosa en dominios alejados del corpus de entrenamiento (tuits y MASSIVE ar-SA).
- No hay datos publicados sobre latencia, throughput ni comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasserrmd/vega-arabic-jais3-0.9b
- Modelo base Jais-3-0.9B: https://huggingface.co/inception42/Jais-3-0.9B
- Librería vegaml: https://github.com/NandhaKishorM/vegaml
- Motor vega-U estándar: https://huggingface.co/nandakishorm/vega-U
- Dataset ArSarcasm-v2: https://huggingface.co/datasets/iabufarha/ArSarcasm-v2
- QADI (QCRI Arabic Dialect Identification): https://github.com/qcri/QADI
