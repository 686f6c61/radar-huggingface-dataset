# Tonic/halo-kernel-w-sft-band-late

## Resumen

`Tonic/halo-kernel-w-sft-band-late` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el equipo de Tonic (con @Josephrp como lead) para la competición White Circle Halo Competition, en la pista `ft-hf` con fecha de corte el 10 de diciembre de 2026. El objetivo declarado es especializar al modelo base como "kernel-writer", es decir, en la generacion de kernels, dentro del marco de la competicion Halo.

El adaptador se entrena sobre 1.955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`, con rango LoRA r=64, tasa de aprendizaje 1e-4 y 1,0 epoca sobre el modelo base en bf16. El repositorio es muy ligero (0,1 GB), coherente con un adaptador PEFT y no con pesos completos. Es relevante ahora porque forma parte de una competicion abierta de fine-tuning orientada a generacion de kernels, un nicho tecnico donde los modelos pequenos especializados pueden resultar competitivos frente a modelos generalistas mucho mayores.

No se dispone de informacion sobre idiomas soportados, benchmarks publicados ni resultados de evaluacion; la propia model card indica que el entrenamiento y la evaluacion estaban en curso en el momento de la ultima actualizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-4B-Instruct-2507 (transformer denso) |
| Parametros totales | 4B en el modelo base; adaptador LoRA con rango r=64 (parametros del adaptador no disponibles) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 acoplado a `Qwen/Qwen3-4B-Instruct-2507`, un transformer denso de 4.000 millones de parametros en su version instruct. El entrenamiento se realizo con el script `scripts/training/sft.py` del proyecto Halo, con tasa de aprendizaje 1e-4, 1,0 epoca y el modelo base en bf16. El conjunto de datos son 1.955 filas verificadas procedentes de `Tonic/halo-kernel-traj-v2/sft.jsonl`, orientadas a tareas de escritura de kernels.

No se especifica el numero total de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO; el procedimiento descrito es SFT supervisado. El entrenamiento se llevo a cabo en una RTX 4090 en Daytona. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-4B-Instruct-2507.
- Especializacion declarada en escritura de kernels ("kernel-writer"), segun el titulo y el dataset de entrenamiento.
- Razonamiento y matematicas: capacidades del modelo base, no verificadas especificamente tras el SFT.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento con etiquetas think: no disponible de forma explicita (depende del modelo base Qwen3).

## Casos de uso

- Generacion de kernels para la competicion Halo: el adaptador esta entrenado especificamente sobre trayectorias verificadas de escritura de kernels, por lo que su uso previsto es producir kernels candidatos dentro del entorno de evaluacion de la competicion White Circle Halo.
- Fine-tuning incremental sobre un modelo pequeno: al ser un adaptador PEFT de 0,1 GB, permite iterar rapidamente sobre el modelo base sin reentrenar los 4B de parametros, util en experimentos de investigacion con presupuesto limitado.
- Prototipado de asistentes de codigo especializados: puede integrarse sobre Qwen3-4B-Instruct-2507 para tareas de generacion de codigo de bajo nivel en entornos de desarrollo, aunque el alcance exacto no esta verificado.
- Experimentacion academica en SFT de dominio especifico: sirve como referencia reproducible de un pipeline SFT con LoRA r=64 sobre un dataset de 1.955 filas.
- Evaluacion comparativa de adaptadores: al publicarse bajo licencia Apache 2.0 y con el modelo base identificado, puede emplearse como punto de partida en estudios de comparaison de tecnicas de fine-tuning.
- Despliegue en GPU de consumo: al combinar un modelo base de 4B con un adaptador ligero, es viable en GPUs de gama consumer como la RTX 4090 empleada en su entrenamiento, aunque no se han publicado metricas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estaban en curso ("training/eval in progress") en la ultima actualizacion (2026-12-12 14:41 UTC).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el modelo base Qwen3-4B en bf16 requiere del orden de 8-10 GB de VRAM; en cuantizacion de 4 bits podria reducirse a 3-4 GB, aunque no se han publicado cifras para este adaptador.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una RTX 4090, lo que sugiere que el modelo cabe en GPU de consumo.
- Cabe en consumer GPU: previsiblemente si (RTX 4090 usada en entrenamiento), sin datos oficiales de inferencia.
- Opciones de despliegue: no disponibles de forma explicita. Al ser un adaptador PEFT sobre Qwen3, seria compatible con frameworks que soporten LoRA (por ejemplo, vLLM o TGI con adaptadores), pero no se documenta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA especializados en escritura de kernels para la competicion Halo).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al heredar del modelo base Qwen3-4B-Instruct-2507, arrastra los sesgos de este, no documentados en la ficha.
- Riesgo de alucinacion: no evaluado; el adaptador se entrena sobre 1.955 filas, un volumen reducido que puede limitar la generalizacion.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siempre que se respete la atribucion y las condiciones del modelo base.
- Caveats para produccion: el modelo es un adaptador PEFT que requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507; no es un modelo autonomo. El entrenamiento y la evaluacion estaban en curso en la ultima actualizacion, por lo que los resultados no estan consolidados. El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-band-late
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset referenciado en la model card: `Tonic/halo-kernel-traj-v2/sft.jsonl` (no se proporciona URL directa)
- Demo referenciada en la model card: `Tonic/halo-demo-v1` (no se proporciona URL directa)
- Resultados de busqueda web: no relevantes (los enlaces encontrados corresponden a entidades no relacionadas con el modelo: tonicapp.fr, eau tonique en Wikipedia, ToNIC Inserm, Tonic Web y Etonic Europe).
