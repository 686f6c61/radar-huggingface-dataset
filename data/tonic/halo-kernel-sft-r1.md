# Tonic/halo-kernel-sft-r1

## Resumen

halo-kernel-sft-r1 es un adaptador LoRA de ajuste fino supervisado (SFT) desarrollado por el usuario Tonic sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Se trata de un adaptador experimental temprano ("early SFT pilot adapter") entrenado sobre tareas de generacion de kernels generadas de forma procedimental para la White Circle Halo Competition (track `ft-hf`, con fecha limite el 10 de diciembre de 2026). El equipo responsable esta liderado por @Josephrp.

El adaptador resuelve un problema muy acotado: mejorar el rendimiento del modelo base en tareas de generacion de codigo de kernel dentro del entorno de evaluacion de la competicion. Segun la model card, en el split piloto de holdout alcanza un pass@1 de 0.833 frente al 0.500 del modelo base, una mejora de 0.333 puntos absolutos. No es un modelo de proposito general, sino un artefacto de procedencia (provenance) conservado para documentar la rama piloto del experimento.

El repositorio ocupa 0.1 GB, lo que confirma que se distribuye unicamente el adaptador PEFT y no los pesos completos del modelo base, que el usuario debe descargar por separado. El modelo base es un transformer denso de 4.000 millones de parametros de la familia Qwen3, orientado a generacion de texto e instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible para el adaptador; modelo base Qwen3-4B con aproximadamente 4.000 millones |
| Parametros activos | No aplica (arquitectura densa, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en` segun tags y model card) |
| Licencia | Apache-2.0 para el adaptador; los terminos del modelo base aplican a sus pesos |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0.1 GB |
| Libreria | PEFT |
| Pipeline | text-generation |
| Dataset de entrenamiento | Tonic/halo-kernel-mt-data (generado procedimentalmente) |

## Arquitectura y entrenamiento

El adaptador se aplica mediante LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de la familia Qwen3 en su variante Instruct con fecha de corte 2507 (julio de 2025). El entrenamiento se realizo mediante SFT supervisado sobre tareas de kernel generadas de forma procedimental para la competicion; la model card indica explicitamente que no se empleo ningun dataset de terceros.

El proceso de produccion se documenta en el script `competition/modal_sft.py` del repositorio `Josephrp/halo-1` (rama `submission`), con commit de referencia `f4bbd0941675782c46b47e3c366a2e1fcae0ed13`. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, hiperparametros de LoRA (rango, alpha, modulos objetivo) ni si se aplicaron tecnicas de RLHF o DPO. La evaluacion se realiza mediante el comando `python -m competition.eval_kernel_api --adapter halo-kernel-sft-r1`.

## Capacidades

- Generacion de texto en ingles orientada a instrucciones, heredada del modelo base Qwen3-4B-Instruct-2507.
- Generacion de codigo de kernel especializada en el dominio de la competicion Halo, con mejora medida de pass@1 de 0.500 a 0.833 en el split piloto de holdout.
- Razonamiento y resolucion de tareas de programacion acotadas al entorno de evaluacion de la competicion.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.

## Casos de uso

- Evaluacion comparativa en la White Circle Halo Competition: el adaptador sirve como referencia de la rama piloto de SFT para medir la mejora sobre el modelo base en el split de holdout, con pass@1 de 0.833 frente a 0.500.
- Reproduccion de experimentos de ajuste fino: al documentar commit, script de produccion y dataset procedimental, permite reproducir el pipeline de SFT sobre Qwen3-4B-Instruct-2507 en entornos con GPU consumer.
- Generacion de codigo de kernel en entornos de investigacion: util para prototipar kernels en tareas sinteticas similares a las del dataset de entrenamiento, siempre que se valide el resultado fuera del dominio de la competicion.
- Estudio de tecnicas LoRA/PEFT: el repositorio de 0.1 GB es un ejemplo ligero para analizar como un adaptador de bajo rango modifica el comportamiento de un modelo de 4.000 millones de parametros.
- Base para iteraciones posteriores de SFT: la model card lo describe como piloto temprano, por lo que puede servir de punto de partida para ramas de entrenamiento mas avanzadas dentro del mismo proyecto.
- Analisis de procedencia y trazabilidad de modelos: util en contextos de auditoria de experimentos de IA donde se requiere conocer el origen exacto de los pesos y el script de entrenamiento.

## Benchmarks y rendimiento

| Metrica | halo-kernel-sft-r1 | Qwen3-4B-Instruct-2507 (base) |
|---|---|---|
| pass@1 en split piloto de holdout | 0.833 | 0.500 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica cifra reportada proviene de la model card y corresponde al split piloto de holdout de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo base de 4.000 millones de parametros en precision fp16 se requieren aproximadamente 8-10 GB de VRAM, y en cuantizacion de 4 bits alrededor de 3-4 GB, aunque estos valores son estimaciones generales y no aparecen en la informacion proporcionada.
- GPU recomendadas: no especificadas en la model card. El modelo base Qwen3-4B es ejecutable en GPUs consumer como RTX 4090, RTX 3090 o RTX 4080 en fp16, y en GPUs de menor VRAM con cuantizacion.
- Opciones de despliegue: la model card solo documenta la evaluacion mediante `python -m competition.eval_kernel_api --adapter halo-kernel-sft-r1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, aunque el adaptador PEFT es compatible con frameworks que soporten LoRA sobre transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-sft-r1 (adaptador LoRA) | Base ~4.000 M | No disponible | pass@1 0.833 (holdout piloto) | Apache-2.0 (adaptador) | Hugging Face, 0 descargas, 1 like |
| Qwen/Qwen3-4B-Instruct-2507 (base) | ~4.000 M | No disponible | pass@1 0.500 (holdout piloto) | Terminos del modelo base | Hugging Face |
| Otros adaptadores de la competicion Halo | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la busqueda web proporcionada; los resultados de busqueda devueltos corresponden a entidades no relacionadas (Tonic App, agua tonica, Tonic Radio, ToNIC Inserm).

## Limitaciones y advertencias

- Modelo experimental y temprano: la propia model card lo describe como "early SFT pilot adapter" conservado por procedencia, no como un modelo listo para produccion.
- Dominio muy restringido: el ajuste se limita a tareas de kernel generadas procedimentalmente para una competicion; el rendimiento fuera de ese dominio no esta documentado.
- Idioma: solo se declara soporte de ingles (`en`); no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion; al ser un adaptador SFT sobre un modelo de 4.000 millones de parametros, el riesgo persiste en tareas abiertas.
- Restricciones de licencia: el adaptador se distribuye bajo Apache-2.0, pero los terminos del modelo base Qwen3-4B-Instruct-2507 aplican a los pesos base y deben revisarse antes de uso comercial.
- Dependencia del modelo base: el repositorio solo contiene el adaptador (0.1 GB); es imprescindible descargar Qwen/Qwen3-4B-Instruct-2507 para su uso.
- Resultados en evolucion: la model card indica que el entrenamiento y la evaluacion estaban en curso en el momento de la ultima actualizacion (2026-12-12), por lo que las cifras pueden cambiar.
- Sin datos de cuantizacion, contexto maximo ni hiperparametros de entrenamiento publicados, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Tonic/halo-kernel-sft-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Repositorio de produccion (referenciado en la model card): `Josephrp/halo-1`, rama `submission`
- Demo de resultados de la competicion (referenciado en la model card): `Tonic/halo-demo-v1`
