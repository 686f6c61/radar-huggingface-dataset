# yqiao0602/CalibBind

## Resumen

CalibBind (`armA_s0`) es un adaptador LoRA de rango 16 publicado por yqiao0602 como parte del proyecto CalibBind, un trabajo de investigacion sobre emparejamiento de parametros entre datos de teledeteccion y operadores de procesado. No es un modelo de lenguaje generalista, sino un delta de ajuste fino supervisado (SFT con etiquetas duras, "Arm A") inicializado sobre el modelo de decision `jaredpalmer/kev-9b`, cuyo backbone es `Qwen/Qwen3.5-9B-Base`. El repositorio contiene unicamente el delta LoRA, la configuracion PEFT y la cabeza de decision (`head.pt`); no se redistribuyen los pesos completos del modelo base.

El modelo aborda un problema muy concreto: dado un dato de teledeteccion (con metadatos de longitud de onda) y un conjunto de operadores de procesado candidatos, decidir que parametros u operador corresponden. La relevancia del artefacto es acotada: se trata de una unica semilla (seed 0) de uno de los tres brazos experimentales del paper, liberada para reproducir el resultado principal de ese brazo. El paper reporta tres brazos, tres semillas cada uno y un control de escala de 4B, pero solo se publica este peso.

El interes practico es, por tanto, de reproducibilidad cientifica y evaluacion de calibracion en dominios de teledeteccion, no de despliegue como asistente conversacional. La model card advierte explicitamente de que los resultados multi-brazo y multi-semilla no son reproducibles a partir de este unico peso, y de que el brazo de etiquetas duras muestra alta confianza con baja precision cuando faltan metadatos de longitud de onda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (`Qwen/Qwen3.5-9B-Base` via `jaredpalmer/kev-9b`) |
| Parametros totales | No disponible (el delta LoRA ocupa 173 MB; el modelo base es de 9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (`max_state` de entrenamiento: 384) |
| Tipos de cuantizacion | No disponible (pesos del adaptador en bf16/safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (LoRA r16), `adapter_config.json`, `head.pt` |

## Arquitectura y entrenamiento

El adaptador es un delta LoRA de rango 16 aplicado sobre el modelo de decision `jaredpalmer/kev-9b` (revision `db029f08b290afd9fee4aa4bbcd9ae48602d1eb0`), cuyo backbone es `Qwen/Qwen3.5-9B-Base`. El repositorio incluye ademas `head.pt`, la cabeza de decision del modelo kev, necesaria para la evaluacion junto con el delta. El tokenizador no se duplica: se toma del modelo base.

El entrenamiento consistio en SFT con etiquetas duras (Arm A), LoRA r16, learning rate 5e-5, 1 epoca, batch 4 con acumulacion de gradiente 2, precision bf16 y `max_state` de 384. Los datos provienen de `CalibBind-bench/distill/train_uniq.jsonl`, con 1.346 filas unicas, alojado en el repositorio GitHub del proyecto. No se mencionan RLHF, DPO ni innovaciones de decodificacion; la contribucion tecnica del trabajo es el propio esquema de destilacion y emparejamiento de parametros en teledeteccion, no una arquitectura nueva.

## Capacidades

- Decision de emparejamiento entre datos de teledeteccion y operadores de procesado, con entrada de metadatos de longitud de onda.
- Clasificacion/etiquetado sobre conjuntos de candidatos definidos por el benchmark CalibBind.
- Evaluacion mediante las suites `CalibBind-bench/` y `CalibBind-geo/` del repositorio GitHub.
- Generacion de texto heredada del backbone (pipeline `text-generation`), sin garantias de calidad generalista.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Reproduccion del resultado del paper: cargar el modelo base en la revision fijada, aplicar el delta y ejecutar las suites de evaluacion para verificar las cifras reportadas (99,1 ± 1,6 en el split 579 con longitud de onda).
- Investigacion sobre calibracion en modelos de decision: el brazo de etiquetas duras muestra alta confianza con baja precision cuando faltan metadatos de longitud de onda, lo que lo convierte en un caso de estudio util para analisis de calibracion y deteccion de atajos.
- Baseline para experimentos de destilacion en teledeteccion: sirve como punto de partida para comparar variantes de adaptadores o de datos de entrenamiento sobre el mismo backbone.
- Auditoria de sensibilidad a semilla: aunque solo se libera la semilla 0, el modelo permite estudiar el rango de variacion reportado (hasta 12,8 pp en el slice held-out de solo etiquetas) y disenar replicas.
- Prototipado de pipelines de seleccion de operadores: en un entorno controlado con candidatos acotados y metadatos fiables, puede integrarse como componente de decision dentro de un flujo mayor de procesado geoespacial.
- Docencia y formacion en PEFT: el repositorio es un ejemplo compacto (173 MB) de adaptador LoRA con cabeza auxiliar, util para practicar el flujo `PeftModel` + `merge_and_unload`.

## Benchmarks y rendimiento

Resultados reportados en la model card para el brazo A (resumen de 3 semillas; este peso es la semilla 0):

| Split | Wavelength | Label-only |
|---|---|---|
| 579 | 99,1 ± 1,6 | 90,7 ± 3,5 |
| 203 held-out | 99,2 ± 0,5 | 92,1 ± 12,8 |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone es de 9B; en bf16 requiere aproximadamente 18-20 GB, en 8 bits unos 10-12 GB y en 4 bits unos 6-7 GB. El delta LoRA anade unos 0,17 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para bf16 sin cuantizar; RTX 4090 (24 GB) suficiente para bf16 ajustado o 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizacion 8 o 4 bits; en GPUs de 16 GB solo con cuantizacion agresiva.
- Opciones de despliegue: transformers + PEFT (flujo documentado), vLLM o TGI tras fusionar el adaptador con `merge_and_unload`; llama.cpp/Ollama requeririan conversion a GGUF del modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CalibBind `armA_s0` | 9B (base) + LoRA r16 | No disponible | Decision teledeteccion (SFT etiquetas duras) | Apache-2.0 | Adaptador publico, base separada |
| `jaredpalmer/kev-9b` | 9B | No disponible | Modelo de decision base | Apache-2.0 | Publico |
| `Qwen/Qwen3.5-9B-Base` | 9B | No disponible | LLM generalista | No disponible en la informacion | Publico |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las preguntas sin metadatos de longitud de onda son poco fiables en el brazo de etiquetas duras: alta confianza con baja precision (hallazgo de calibracion del paper, seccion 5).
- El modo de solo etiquetas recurre a atajos de cadena/posicion; no implica comprension semantica espectral mas alla de los conjuntos de candidatos del benchmark.
- Alta sensibilidad a la semilla en el slice held-out de solo etiquetas (rango de 12,8 pp); una sola semilla no debe sobreinterpretarse.
- Solo se libera el brazo A, semilla 0: los resultados multi-brazo y multi-semilla no son reproducibles con este peso.
- No se redistribuyen los pesos completos del modelo base; es obligatorio descargar `jaredpalmer/kev-9b` en la revision fijada.
- La evaluacion requiere `head.pt` y las suites del repositorio GitHub; no es un modelo autonomo.
- Licencia Apache-2.0 compatible con uso comercial, pero el ambito de aplicacion real esta limitado al dominio de teledeteccion y a los conjuntos de candidatos del benchmark.
- No hay informacion sobre sesgos, idiomas ni riesgos de alucinacion fuera del dominio evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/yqiao0602/CalibBind
- Modelo base: https://huggingface.co/jaredpalmer/kev-9b
- Repositorio GitHub del proyecto: https://github.com/hubu-mdzhang/CalibBind
- Paper (preprint, Remote Sensing, 2026): no disponible como enlace directo en la informacion proporcionada.
