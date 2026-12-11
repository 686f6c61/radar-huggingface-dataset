# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas del benchmark ALFWorld (entornos domesicos de TextWorld). El modelo no es un asistente generalista: es un checkpoint intermedio de un pipeline de entrenamiento supervisado (SFT) que combina filas expertas del dataset early-experience de osunlp con filas de reflexion generadas por un modelo Qwen3.8-27B-FP8 y filtradas con el modelo base.

El checkpoint publicado corresponde al paso 4.500 de un calendario de 5.308 pasos, es decir, aproximadamente 1,70 epocas sobre 42.457 filas, con un tamano de lote efectivo de 16 filas por paso. El autor reporta una tasa de exito del 83,6% en 128 episodios del split "seen" de ALFWorld, evaluados con 50 pasos maximos y temperatura 0,4. El repositorio contiene unicamente los pesos (7,2 GB en safetensors), mientras que el estado del optimizador y la configuracion exacta de entrenamiento residen en la maquina de entrenamiento, referenciados en el directorio resume/.

La relevancia de esta ficha radica en que se trata de un artefacto de investigacion reproducible: el nombre codifica el benchmark, el modelo base, el brazo experimental (ARM SRq38), el lote y el calendario de entrenamiento, y el autor enlaza el repositorio github.com/patrickamadeus/imagined-experience con los documentos de diseno y decisiones (DESIGN.md, DECISIONS.md) que documentan la metodologia. No obstante, su naturaleza de snapshot intermedio y su especializacion en ALFWorld limitan su uso fuera de ese dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; el modelo base soporta mas, pero no se especifica en la informacion disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapa de entrenamiento | SFT, full fine-tune, paso 4.500 de 5.308 |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 28 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 decoder-only de 3.606 millones de parametros del modelo base meta-llama/Llama-3.2-3B-Instruct, sin modificaciones estructurales: se trata de un ajuste fino completo de todos los pesos, no de un adaptador LoRA ni de una variante MoE. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 1. El lote efectivo fue de 16 filas por paso, donde cada paso equivale a una actualizacion del optimizador.

El dataset de la etapa 1 (ILSR) combina 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el modelo base segun las decisiones D-108 y D-122 del proyecto. En total, 42.457 filas mezcladas y barajadas, lo que supone 1,70 epocas al paso 4.500. La innovacion metodologica destacable es el uso de "experiencia imaginada": reflexiones sinteticas sobre trayectorias alternativas del propio agente, filtradas por calidad, que se incorporan al SFT junto con las trayectorias expertas. El checkpoint publicado es un snapshot intermedio (no el final del calendario), lo que debe tenerse en cuenta al evaluar su rendimiento.

## Capacidades

- Razonamiento secuencial y planificacion en entornos de texto tipo ALFWorld (tareas domesticas: localizar objetos, transformarlos y colocarlos).
- Generacion de acciones en formato textual compatible con el bucle de interaccion de ALFWorld (comandos tipo `go to`, `take`, `heat`, `clean`, `put`).
- Generacion de texto general y respuesta a instrucciones, heredada del modelo base Llama-3.2-3B-Instruct.
- Razonamiento multi-paso con hasta 50 pasos por episodio en la evaluacion reportada.
- Capacidad de reflexion sobre alternativas de accion (entrenado explicitamente con filas de reflexion).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se documenta para este fine-tune).
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Vision, audio o modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes basados en LLM para entornos TextWorld: el modelo sirve como politica entrenada para ALFWorld y permite reproducir el resultado del 83,6% de exito en el split seen con la configuracion de evaluacion del autor (128 episodios, 50 pasos, temperatura 0,4).
- Estudio de "experiencia imaginada" y reflexion sintetica: util para comparar el efecto de anadir filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) frente a SFT solo con trayectorias expertas, usando el brazo SRq38 como referencia.
- Linea base para ablaciones de ajuste fino: al ser un snapshot intermedio documentado (paso 4.500 de 5.308), permite analizar la curva de aprendizaje y el efecto del numero de pasos en tareas de planificacion.
- Generacion de trayectorias de demostracion: puede emplearse para producir rollouts en ALFWorld que alimenten pipelines de destilacion o de filtrado de datos, dado que su entrenamiento esta alineado con el formato de ese entorno.
- Evaluacion de robustez de agentes: con temperatura 0,4 y 50 pasos maximos, es adecuado para medir sensibilidad a la estocasticidad en tareas de manipulacion de objetos.
- Reproduccion de experimentos: al incluir el repositorio imagined-experience con DESIGN.md y DECISIONS.md, el modelo se integra en flujos de investigacion reproducible sobre aprendizaje por refuerzo e imitacion en entornos textuales.
- Prototipado de asistentes de instrucciones en texto: fuera del dominio ALFWorld puede usarse como modelo de 3B para generacion de texto, aunque sin garantias de rendimiento especificas.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 83,6 | 128 episodios, 50 pasos, temperatura 0,4, pesos en el update 4.500 de 5.308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se aportan comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, se recomienda al menos 10-12 GB de VRAM para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,2-2,5 GB (estimaciones a partir del numero de parametros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala con lotes grandes; RTX 4090 o RTX 3090 para inferencia individual en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 y tarjetas con 12 GB o mas en bf16; en 8 bits o 4 bits cabria en GPUs de 6-8 GB, aunque no se documenta soporte de cuantizacion para este checkpoint.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2, pero no se ha verificado su funcionamiento con estos pesos concretos; el autor no documenta un pipeline de inferencia especifico.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308 | 3,6B | 4.096 (entrenamiento) | ALFWorld / agentes TextWorld | llama3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Asistente generalista | llama3.2 | Hugging Face (ampliamente disponible) |
| osunlp/early-experience (datos) | no aplica | no aplica | Dataset de trayectorias expertas ALFWorld | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, contexto y licencia; el rendimiento del checkpoint frente al modelo base en ALFWorld no se documenta de forma explicita en la model card (solo se reporta el 83,6% del fine-tune).

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.308), no el modelo final del calendario de entrenamiento; su rendimiento puede diferir del modelo completamente entrenado.
- Especializacion estrecha: el entrenamiento se centra en ALFWorld; el rendimiento fuera de ese dominio no esta evaluado y puede degradarse respecto al modelo base.
- No se documentan sesgos conocidos, pero al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinacion: en tareas de agente, puede generar acciones no validas o planes incoherentes con el estado del entorno, especialmente con temperatura alta.
- La evaluacion reportada usa solo 128 episodios del split seen; no se aportan resultados en el split unseen, lo que limita las conclusiones sobre generalizacion.
- No se especifican idiomas soportados; el uso en castellano no esta garantizado ni evaluado.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion.
- El repositorio contiene solo pesos; la configuracion de entrenamiento y el estado del optimizador no estan publicados, lo que dificulta la reproduccion exacta sin acceso al repositorio de GitHub del autor.
- No se documenta soporte de cuantizacion ni pipelines de inferencia verificados para estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s1_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproduccion: https://github.com/patrickamadeus/imagined-experience/tree/repro/srreal
