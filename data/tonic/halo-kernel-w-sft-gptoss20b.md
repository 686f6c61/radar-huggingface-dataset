# Tonic/halo-kernel-w-sft-gptoss20b

## Resumen

`Tonic/halo-kernel-w-sft-gptoss20b` es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base `openai/gpt-oss-20b`, publicado por el usuario Tonic dentro de la White Circle Halo Competition (pista `ft-hf`, con fecha de corte el 10 de diciembre de 2026). El adaptador se ha entrenado específicamente para la tarea de escritura de kernels (kernel writing), segun se deduce del identificador "kernel-writer" y de la etiqueta `kernel-sft`.

El repositorio ocupa 0,2 GB y contiene pesos en formato PEFT/safetensors, lo que indica que no se distribuye el modelo completo sino unicamente los pesos del adaptador LoRA. El entrenamiento se realizo con rango r=64, tasa de aprendizaje 1e-4, durante 1,0 epoca, sobre una base cuantizada en 4-bit NF4, usando 1955 filas verificadas del conjunto `Tonic/halo-kernel-traj-v2/sft.jsonl`. El entrenamiento se llevo a cabo en una RTX 4090 en Daytona.

La relevancia de esta ficha es limitada por la escasez de informacion publicada: no hay datos de benchmarks, ni de idiomas soportados, ni pipeline declarado, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Se trata, por tanto, de un artefacto de competicion mas que de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `openai/gpt-oss-20b` |
| Parametros totales | No disponible (el adaptador LoRA tiene rango r=64; el modelo base es de 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base entrenada en 4-bit NF4; no se detallan cuantizaciones del adaptador |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Modelo base | openai/gpt-oss-20b |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (Low-Rank Adaptation) de rango 64 aplicado sobre el transformer `openai/gpt-oss-20b`. El entrenamiento se realizo mediante SFT con el script `scripts/training/sft.py` del proyecto Halo, con una tasa de aprendizaje de 1e-4, una epoca completa y la base cargada en cuantizacion 4-bit NF4. El conjunto de datos empleado consta de 1955 filas verificadas extraidas de `Tonic/halo-kernel-traj-v2/sft.jsonl`.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El proposito declarado del adaptador es la escritura de kernels, dentro de la pista `ft-hf` de la White Circle Halo Competition.

## Capacidades

- Generacion de codigo orientada a la escritura de kernels (kernel writing), segun el identificador y la etiqueta `kernel-sft`.
- Ajuste fino sobre el modelo base `openai/gpt-oss-20b`, por lo que hereda las capacidades del modelo base en la medida en que el adaptador no las degrade; no se documentan capacidades especificas adicionales.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Generacion asistida de kernels: el adaptador puede utilizarse para producir codigo de kernels a partir de especificaciones, aprovechando el ajuste SFT sobre trayectorias verificadas de escritura de kernels.
- Evaluacion comparativa en competiciones de fine-tuning: sirve como referencia reproducible dentro de la White Circle Halo Competition para comparar estrategias de SFT (rango LoRA, epocas, cuantizacion base).
- Prototipado de pipelines de codigo en entornos de investigacion: al ser un adaptador LoRA de 0,2 GB, se puede cargar sobre el modelo base en una unica GPU consumer para experimentar con generacion de codigo de bajo nivel.
- Estudio de tecnicas de cuantizacion: el hecho de entrenar sobre base 4-bit NF4 permite analizar el impacto de la cuantizacion en la calidad del ajuste fino.
- Reproduccion de experimentos: el repositorio documenta hiperparametros (r=64, lr 1e-4, 1 epoca) y el dataset de origen, lo que facilita replicar el entrenamiento en una RTX 4090.
- Base para ajustes posteriores: al ser un adaptador PEFT, puede combinarse o continuarse con otros adaptadores sobre el mismo modelo base en flujos de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El adaptador ocupa 0,2 GB; el modelo base `openai/gpt-oss-20b` requiere, en cuantizacion 4-bit, del orden de 12-16 GB de VRAM (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponible. El autor indica que el entrenamiento se realizo en una RTX 4090.
- Cabe en GPU consumer: si, segun el dato de entrenamiento en RTX 4090; no se confirma para otras GPU consumer.
- Opciones de despliegue: no disponible (la libreria declarada es `peft`; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA de escritura de kernels sobre `openai/gpt-oss-20b`).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible; al ser un adaptador de codigo, existe riesgo de generar kernels sintacticamente validos pero incorrectos, aunque no se documenta.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: licencia apache-2.0 declarada; no se detallan restricciones adicionales para uso comercial.
- Caveats para produccion: el repositorio registra 0 descargas y 0 likes, no declara pipeline, no documenta idiomas ni benchmarks, y esta vinculado a una competicion con fecha de corte. No hay evidencia publicada de calidad en produccion.
- El adaptador depende del modelo base `openai/gpt-oss-20b`; su comportamiento no puede evaluarse de forma aislada.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-gptoss20b
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Dataset de entrenamiento (referenciado en la model card): `Tonic/halo-kernel-traj-v2/sft.jsonl` (no se proporciona URL directa)
- White Circle Halo Competition: no se proporciona URL en la informacion disponible.
