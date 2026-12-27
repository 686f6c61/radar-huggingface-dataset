# sqxart/ashwood-spell-14b-rft-gguf

## Resumen

Ashwood Spell 14B RFT GGUF es un ajuste fino del modelo Qwen3-14B orientado a la generación de hechizos y reglas de juego en el proyecto Ashwood Outpost. Lo desarrolla el usuario sqxart y se distribuye en formato GGUF cuantizado Q6_K (11,3 GiB) listo para su uso con Ollama y llama.cpp.

El modelo resuelve un problema muy específico: producir de forma fiable configuraciones de conjuro válidas contra el contrato de juego V5.9 (12 primitivas deterministas, 7 elementos, 27 auto-mejoras y 7 estados de enemigo). El ajuste se realiza mediante rechazo de muestras on-policy en un sandbox QuickJS con doble orientación (norte/este) y un 45 % de reproducción estratificada de anclas.

Su relevancia es acotada pero clara: demuestra que un modelo de 14B cuantizado a Q6_K en un único GPU de 16 GB de VRAM puede superar a un Qwen2.5-Coder-32B-Instruct zero-shot en esta tarea (87,89 % frente a 49,47 % en el conjunto global de 190 prompts). La licencia Apache-2.0, heredada de Qwen3-14B, facilita su uso y redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (no es MoE; Qwen3-14B es denso) |
| Longitud de contexto | 8192 tokens en la configuración por defecto del Modelfile (`num_ctx=8192`) |
| Tipos de cuantizacion | Q6_K (GGUF); conversión declarada sin pérdida desde f16 |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`ashwood-spell-qwen3-14b-rft-Q6_K.gguf`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14.768 millones de parámetros. Sobre esa base se aplica un ajuste fino por rechazo de muestras on-policy (RFT) en un sandbox QuickJS con doble orientación norte/este, es decir, se ejecuta la salida del modelo contra el contrato de juego y se filtran las muestras que no lo cumplen. El proceso usa un 45 % de reproducción estratificada de anclas, lo que prioriza casos representativos del dominio durante el ajuste. Asimismo, la model card etiqueta el método con «rlvr», aunque no se detalla si hay un componente de aprendizaje por refuerzo con recompensa verificable o si se refiere solo a la verificación en el sandbox.

No se publican datos sobre el número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o etapas adicionales. Tampoco hay información sobre innovaciones de decodificación o atención. Los únicos datos disponibles son el tipo de cuantización (`f16 → Q6_K`) y las métricas del procedimiento de RFT.

## Capacidades

- Generación de texto en chino e inglés.
- Generación de hechizos y configuraciones válidas contra el contrato Ashwood Outpost V5.9 (12 primitivas deterministas, 7 elementos, 27 auto-mejoras, 7 estados de enemigo).
- Cumplimiento estricto del esquema de salida: la model card declara 100 % de validez JSON con `rp=1.05` y 0/0 «dual-aim drops» en el conjunto de 190 prompts.
- Capacidad conversacional, según la etiqueta `conversational` del Hub.
- No se declaran capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.
- La ventana de contexto efectiva en la configuración publicada es de 8192 tokens.

## Casos de uso

- Taller de hechizos en Ashwood Outpost: el modelo genera configuraciones de conjuro válidas con alta densidad de primitivas (67 % con tres o más primitivas) y sin descartes de doble orientación, lo que evita rechazos en la interfaz del juego.
- Generación de contenido procedural en local: al ejecutarse vía Ollama con una GPU de 16 GB a unas 106 tok/s, permite servir el taller de hechizos sin backend externo ni coste de API en servidores pequeños.
- Prototipado de mecánicas de juego con restricciones formales: actúa como generador con verificador integrado, útil cuando cada salida debe cumplir un contrato JSON y un conjunto de primitivas deterministas.
- Integración en pipelines de pruebas de reglas: gracias a la validez JSON declarada del 100 % con `rp=1.05`, las salidas pueden pasar directamente a parsear y ejecutar en un sandbox QuickJS de verificación.
- Generación bilingüe (chino e inglés) de descripciones y estadísticas de conjuros para el juego, sin necesidad de un segundo modelo.
- Evaluación comparativa de generadores de dominio: reproduce las métricas del juego (eval_100, eval_v58_30, eval_wild_60) y sirve como línea base frente a modelos generalistas como Qwen2.5-Coder-32B-Instruct.
- Asistente local para diseñadores de niveles: con `temperature=0`, `rp=1.05` y `num_ctx=8192`, permite iterar sobre conjuros deterministas dentro de la ventana de contexto de 8192 tokens.

## Benchmarks y rendimiento

Los datos provienen del conjunto «190 Zero-Leak Prompts» sobre el contrato V5.9. Las celdas con dos valores indican R1→R2.

| Modelo | Tamano | eval_100 (R1→R2 bruto / +Heal) | eval_v58_30 (R1→R2) | eval_wild_60 (R1→R2 bruto / +Heal) | Global 190 (R1 / R2 bruto / +Heal) | Dual-Aim drops |
|---|---:|---|---|---|---|---|
| Ashwood Spell 14B Q6_K (por defecto) | 11,3 GiB | 88→93 % / 93→97 % | 100 % / 100 % | 81,67→93,33 % / 93,33→98,33 % | 87,89 % / 94,21 % bruto · 94,21 % / 97,89 % +Heal | 0 / 0 |
| Ashwood Spell 14B Q6_K (`rp=1.05`) | 11,3 GiB | 89→94 % / 97→99 % | 100 % / 100 % | 78,33→90 % / 98,33→98,33 % | 87,37 % / 93,68 % bruto · 97,89 % / 98,95 % +Heal | 0 / 0 |
| Ashwood Spell 4B RFT Q6_K (`rp=1.05`) | 3,1 GiB | 87→92 % / 98→99 % | 96,67 % / 100 % | 75→85 % / 96,67→98,33 % | 84,74 % / 90,53 % bruto · 97,89 % / 98,95 % +Heal | 1 / 2 |
| Qwen2.5-Coder-32B-Instruct BF16 zero-shot | 65,0 GiB | 46→58 % / 86→88 % | 70→83,33 % / 93,33 % | 45→65 % / 78,33→90 % | 49,47 % / 64,21 % bruto · 83,68 % / 89,47 % +Heal | 0 / 0 |

No se publican resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K ni similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 11,3 GiB solo para el archivo de pesos Q6_K; con overhead de contexto `num_ctx=8192` el consumo recomendado es de 16 GB o más, tal como indica la model card («16 GB+ VRAM»).
- GPU recomendadas: cualquier GPU consumer con 16 GB o más de VRAM (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080, RTX 4090, RTX 5080/5090 si se dispone de ellas). GPUs de datacenter como A100 y H100 con holgura. La model card no proporciona una lista concreta de GPU recomendadas.
- Cabe en GPU consumer: sí, siempre que tenga al menos 16 GB de VRAM (la model card menciona «Flagship local GPU (16 GB+ VRAM, ~106 tok/s)»). No cabe en GPUs de 8 o 12 GB.
- Despliegue: Ollama (`OLLAMA_ORIGINS=* ollama run hf.co/sqxart/ashwood-spell-14b-rft-gguf:Q6_K`), llama.cpp mediante el archivo GGUF, y una configuración modelfile (`Modelfile.Q6_K`) para `ollama create`. vLLM y TGI no se mencionan; vLLM no soporta GGUF de forma nativa, y TGI requiere formatos distintos.
- Parámetros por defecto del Modelfile: `temperature=0`, `repeat_penalty=1.05`, `num_ctx=8192`.
- Throughput declarado: aproximadamente 106 tok/s en «Flagship local GPU (16 GB+ VRAM)». No se detalla la GPU concreta ni la latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento global 190 (R2 bruto) | Dual-Aim drops | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ashwood Spell 14B RFT Q6_K (este modelo) | 14,77 B | 8192 | 94,21 % (por defecto) / 93,68 % (`rp=1.05`) | 0 / 0 | Apache-2.0 | GGUF en Hub, Ollama |
| Ashwood Spell 4B RFT Q6_K | no disponible (tamaño 3,1 GiB en Q6_K) | no disponible | 90,53 % | 1 / 2 | no disponible | GGUF en Hub |
| Qwen/Qwen3-14B (base sin ajuste RFT) | 14,77 B | no disponible en la información | no evaluado en esta tarea | no disponible | Apache-2.0 | Hub (pesos originales) |
| Qwen2.5-Coder-32B-Instruct (zero-shot) | 32,8 B (tamaño 65 GiB en BF16) | no disponible en la información | 64,21 % | 0 / 0 | no disponible | Hub (pesos originales) |

La comparativa se limita al dominio del proyecto Ashwood Outpost. No hay datos de modelos comparables en razonamiento o código general en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos del ajuste, pero el modelo hereda los del base Qwen3-14B.
- Riesgo de alucinación: no hay datos sobre alucinación general; en el dominio del juego el 0/0 de dual-aim drops y el 100 % de validez JSON declarado cubren solo el conjunto de 190 prompts evaluados, no casos fuera de distribución.
- Contexto limitado: la ventana efectiva publicada es de 8192 tokens; no se documenta un modo de contexto extendido.
- Idiomas: solo chino e inglés. No hay soporte declarado para castellano ni otros idiomas.
- Licencia: Apache-2.0 heredada de Qwen3-14B; es permisiva para uso comercial, aunque conviene verificar las obligaciones del modelo base.
- Caveats para producción:
  - El modelo se ha ajustado específicamente para el contrato V5.9 de Ashwood Outpost; su uso fuera de ese dominio no está evaluado y puede degradarse.
  - La validez JSON declarada depende de parámetros concretos (`temperature=0`, `repeat_penalty=1.05`, `num_ctx=8192`); otros ajustes no están verificados.
  - El repo tiene 0 descargas y 0 likes en el Hub, por lo que la reproducibilidad independiente no está contrastada.
  - No se han publicado datos de entrenamiento ni número de tokens, lo que dificulta auditar el dataset.
  - La cuantización Q6_K puede introducir pérdida de precisión frente al checkpoint original en tareas fuera del dominio evaluado.
  - El uso con vLLM o TGI no es directo; las opciones documentadas son Ollama y llama.cpp.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sqxart/ashwood-spell-14b-rft-gguf
- Repositorio del proyecto: https://github.com/sqxart/ashwood-outpost
- Demo en navegador: https://sqxart.github.io/ashwood-outpost/
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Modelo hermano 4B: https://huggingface.co/sqxart/ashwood-spell-4b-rft-gguf
