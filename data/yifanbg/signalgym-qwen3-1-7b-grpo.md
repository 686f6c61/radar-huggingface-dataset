# yifanbg/signalgym-qwen3-1.7b-grpo

## Resumen

SignalGym GRPO es un adaptador LoRA sobre el modelo Qwen3-1.7B de Alibaba Qwen, entrenado por el usuario independiente yifanbg con aprendizaje por refuerzo (GRPO) para mejorar el razonamiento en problemas de procesamiento de senales. El adaptador se entrena sobre un conjunto de problemas generados proceduralmente en el proyecto SignalGym: aliasing, estabilidad de filtros, convolucion, estimacion AR, analisis espectral y deteccion de anomalias, todos con recompensas verificables de forma automatica (RLVR). No es un modelo completo, sino un delta de pesos que se carga sobre el Qwen3-1.7B base mediante PEFT.

La relevancia del adaptador reside en que demuestra que el RL con recompensas verificables aplicado a un modelo pequeno (1.700 millones de parametros) puede elevar de forma sustancial el rendimiento en un dominio tecnico concreto: pasa de 0,35 a 0,84 de Pass@1 en los niveles entrenados de SignalGym y de 0,04 a 0,80 en un nivel de aliasing no visto con composicion distinta. Ademas, no degrada el rendimiento generalista, sino que lo mejora ligeramente en GSM8K (0,832 a 0,849) y MATH-500 (0,720 a 0,752).

El adaptador se publica con licencia MIT y un unico checkpoint (seed 1, paso 400) entrenado en una RTX 3090. El repositorio pesa unos 0,1 GB, coherente con un LoRA de rango 32 sobre todas las capas lineales del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r = 32, todas las capas lineales) sobre Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador LoRA; el modelo base Qwen3-1.7B tiene 1.700 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa un presupuesto de 2048 tokens (4096 en una evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only de la familia Qwen3. El LoRA tiene rango 32 y se inserta en todas las capas lineales del modelo base. El entrenamiento se realizo con el `GRPOTrainer` de TRL usando GRPO (Group Relative Policy Optimization) con una recompensa binaria verificada automaticamente por un verificador del proyecto SignalGym, sin termino KL. Cada paso usa 16 prompts con 8 completions por prompt, durante 400 pasos, en una sola RTX 3090. El checkpoint publicado corresponde a la semilla 1, en modo no-thinking y con un presupuesto de 2048 tokens.

Los datos de entrenamiento son problemas de procesamiento de senales generados proceduralmente por SignalGym, con respuesta exacta comprobable: aliasing, estabilidad de filtros, convolucion, estimacion AR, analisis espectral y deteccion de anomalias. La innovacion principal es el uso de RLVR en un dominio de ingenieria con verificacion exacta, lo que permite senal de recompensa fiable sin anotacion humana. No se documenta en la model card el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de las categorias citadas.

## Capacidades

- Razonamiento tecnico en procesamiento de senales: aliasing, estabilidad de filtros, convolucion, estimacion AR, analisis espectral y deteccion de anomalias.
- Generacion de respuestas con formato estructurado mediante etiquetas answer, tal como se usa en el ejemplo de la model card.
- Razonamiento matematico general, con mejora medida en GSM8K y MATH-500 respecto al base.
- Modo no-thinking (el checkpoint se entrena y evalua en modo no-thinking).
- Capacidades generales heredadas de Qwen3-1.7B (generacion de texto, codigo, matematicas), aunque la model card no las detalla.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Resolucion de problemas de aliasing en diseno de sistemas muestreados: el adaptador eleva el Pass@1 de 0,04 a 0,80 en un nivel de aliasing no visto con composicion distinta y 4096 tokens, por lo que es adecuado para asistir en calculos de frecuencia aparente y solapamiento espectral.
- Verificacion de estabilidad de filtros digitales: dado que el entrenamiento incluye problemas de estabilidad con recompensa verificable, el modelo puede usarse como asistente para comprobar si un filtro cumple criterios de estabilidad antes de implementarlo.
- Analisis espectral y estimacion AR en pipelines de analisis de senal: el adaptador esta entrenado en estas categorias y puede integrarse como paso de razonamiento previo a la implementacion numerica.
- Deteccion de anomalias en series temporales: el modelo puede razonar sobre planteamientos de deteccion y justificar decisiones, aunque la ejecucion numerica debe delegarse a codigo.
- Tutorizacion tecnica en procesamiento de senales: con Pass@1 de 0,84 en los niveles entrenados, es util para generar explicaciones paso a paso y respuestas finales en formato estructurado.
- Evaluacion comparativa de metodos de RLVR: el adaptador sirve como referencia reproducible para estudiar el efecto de GRPO con recompensas verificables en modelos pequenos, dado que se publican semilla, paso y protocolo de evaluacion.
- Asistencia en matematicas de ingenieria: la mejora en GSM8K (0,849) y MATH-500 (0,752) permite usarlo en tareas cuantitativas generales sin degradar el rendimiento del base.

## Benchmarks y rendimiento

Resultados publicados en la model card (Pass@1 sobre problemas no vistos, salvo indicacion):

| Benchmark | Base Qwen3-1.7B | Este adaptador |
|---|---:|---:|
| SignalGym, niveles entrenados | 0,35 | 0,84 |
| SignalGym, niveles mas dificiles no entrenados | 0,16 | 0,23 |
| `aliasing` nivel 4 (composicion no vista), 4096 tokens | 0,04 | 0,80 |
| GSM8K (greedy) | 0,832 | 0,849 |
| MATH-500 (greedy) | 0,720 | 0,752 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base Qwen3-1.7B en precision completa requiere del orden de 3,5-4 GB solo para pesos, mas memoria para el adaptador y el contexto.
- GPU recomendadas: el adaptador se entreno en una RTX 3090; para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en la mayoria de cuantizaciones del base.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 3090 o RTX 4090, segun cuantizacion del modelo base.
- Opciones de despliegue: transformers + peft (ejemplo incluido en la model card) y vLLM con `--enable-lora` y `--lora-modules signalgym=...`. Otras opciones (llama.cpp, Ollama, TGI) no se documentan para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SignalGym GRPO (este adaptador) | LoRA sobre 1,7B | No disponible (entrenamiento a 2048) | SignalGym entrenado 0,84; GSM8K 0,849; MATH-500 0,752 | MIT | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | SignalGym entrenado 0,35; GSM8K 0,832; MATH-500 0,720 | No disponible en esta ficha | Hugging Face |
| Adaptadores LoRA de razonamiento comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere cargar Qwen3-1.7B como base con PEFT o vLLM.
- El entrenamiento se limita a 400 pasos con una sola semilla; no se documenta variabilidad entre semillas.
- La mejora en niveles no entrenados de SignalGym es modesta (0,16 a 0,23), lo que sugiere generalizacion limitada fuera de las composiciones vistas.
- El checkpoint se entrena y evalua en modo no-thinking; su comportamiento en modo thinking no esta documentado.
- Riesgo de alucinacion inherente a modelos de 1,7B, especialmente en problemas tecnicos fuera del dominio de entrenamiento.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia MIT permite uso comercial, pero el modelo base Qwen3-1.7B tiene su propia licencia que debe verificarse por separado.
- El formato de respuesta esperado usa etiquetas answer; respuestas fuera de ese formato pueden no ser evaluadas correctamente por el verificador.
- No se documentan requisitos de contexto mas alla de los 2048 tokens de entrenamiento; el uso con contextos mayores no esta validado.

## Enlaces

- Hugging Face: https://huggingface.co/yifanbg/signalgym-qwen3-1.7b-grpo
- Repositorio SignalGym: https://github.com/NafiyTP/signalgym
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
