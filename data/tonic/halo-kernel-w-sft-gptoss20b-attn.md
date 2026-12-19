# Tonic/halo-kernel-w-sft-gptoss20b-attn

## Resumen

`Tonic/halo-kernel-w-sft-gptoss20b-attn` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `openai/gpt-oss-20b`, desarrollado por el usuario Tonic para la competicion White Circle Halo Competition (pista `ft-hf`, fecha limite 10 de diciembre de 2026). El adaptador se ha entrenado con el framework Halo (`scripts/training/sft.py`) sobre 1955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`, con rango LoRA 64, tasa de aprendizaje 1e-4, 1 epoca y cuantizacion 4-bit NF4 del modelo base.

El modelo esta orientado a la generacion de kernels (kernel-writer), segun indica el propio nombre del repositorio. No es un modelo autonomo: requiere cargar el modelo base `openai/gpt-oss-20b` y aplicar el adaptador PEFT. El repositorio ocupa 0.1 GB, coherente con un adaptador LoRA y no con pesos completos.

Su relevancia es limitada fuera del contexto de la competicion: se trata de un artefacto de participacion con 0 descargas y 0 likes en el momento de la consulta, sin resultados de evaluacion publicados todavia ("training/eval in progress" segun la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 20B segun su nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4; cuantizaciones de inferencia no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 entrenado mediante SFT con el framework Halo sobre el modelo base `openai/gpt-oss-20b`. El entrenamiento se realizo con el modelo base cuantizado en 4-bit NF4, durante 1 epoca, con tasa de aprendizaje 1e-4, sobre 1955 filas verificadas del dataset `Tonic/halo-kernel-traj-v2/sft.jsonl`. El entrenamiento se llevo a cabo en una RTX 4090 en la plataforma Daytona.

No se dispone de informacion sobre la arquitectura interna del modelo base (tipo de atencion, numero de capas, mecanismo de mezcla de expertos si lo hubiera) ni sobre el proceso de datos mas alla del numero de filas y su origen. El sufijo `attn` en el nombre del repositorio sugiere que el adaptador incide sobre las capas de atencion, pero no se detalla en la informacion disponible. No se menciona RLHF, DPO ni otras tecnicas de alineacion.

## Capacidades

- Generacion de kernels: el modelo esta especializado, por nombre y dataset de entrenamiento, en la escritura de kernels (kernel-writer).
- Ajuste fino sobre el modelo base: hereda las capacidades de `openai/gpt-oss-20b`, aunque no se documentan explicitamente en la model card.
- Generacion de texto y razonamiento: no disponible de forma especifica para este adaptador.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Generacion de kernels para competiciones de programacion: el adaptador se ha entrenado especificamente sobre trayectorias verificadas de escritura de kernels, por lo que su uso principal es producir codigo de kernel en el contexto de la White Circle Halo Competition.
- Experimentacion academica con LoRA sobre modelos de 20B: sirve como ejemplo reproducible de un pipeline SFT con cuantizacion 4-bit NF4 y rango 64 sobre `openai/gpt-oss-20b`.
- Evaluacion de tecnicas de ajuste eficiente en GPU consumer: el entrenamiento se realizo en una RTX 4090, lo que lo convierte en una referencia practica para quienes dispongan de hardware similar.
- Base para iteraciones posteriores: al ser un adaptador PEFT pequeno (0.1 GB), puede combinarse o compararse con otros adaptadores sobre el mismo modelo base en experimentos de investigacion.
- Reproduccion de resultados de la competicion: permite a otros equipos reproducir o auditar el proceso de entrenamiento descrito en la model card.
- Estudio de datasets de trayectorias de kernel: el dataset `Tonic/halo-kernel-traj-v2/sft.jsonl` y este adaptador forman un par util para analizar como se comporta el SFT sobre trayectorias verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento y la evaluacion estan en curso ("training/eval in progress") y que los resultados se publicaran automaticamente en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base `openai/gpt-oss-20b` y de la cuantizacion empleada (el entrenamiento uso 4-bit NF4).
- GPU recomendadas: no disponible. El entrenamiento se realizo en una RTX 4090.
- Cabe en GPU consumer: si, el entrenamiento se completo en una RTX 4090, aunque la inferencia del modelo base en precision completa requeriria mas memoria.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar `openai/gpt-oss-20b` con la libreria `peft`; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de kernel-writer sobre `openai/gpt-oss-20b`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un adaptador SFT sobre un modelo base de 20B, hereda los riesgos del modelo base, que no se detallan.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, aunque el modelo base `openai/gpt-oss-20b` tiene su propia licencia que debe verificarse por separado.
- Caveats para produccion: el adaptador tiene 0 descargas y 0 likes, no hay evaluacion publicada y la model card indica que el entrenamiento y la evaluacion siguen en curso; no debe considerarse listo para produccion.
- Dependencia del modelo base: el adaptador no es autonomo y requiere `openai/gpt-oss-20b` para funcionar.
- Naturaleza experimental: es un artefacto de competicion con documentacion minima.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gptoss20b-attn
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento: https://huggingface.co/datasets/Tonic/halo-kernel-traj-v2
- Repositorio de demo/evaluacion: https://huggingface.co/Tonic/halo-demo-v1
