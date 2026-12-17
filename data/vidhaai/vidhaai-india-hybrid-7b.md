# VIDHAAI/VIDHAAI-INDIA-Hybrid-7B

## Resumen

VIDHAAI-INDIA-Hybrid-7B es un esqueleto de modelo de lenguaje publicado por el autor independiente VIDHAAI (Vivek Dubey, India) bajo licencia Apache 2.0. Se trata de una arquitectura hibrida que combina bloques Transformer, capas inspiradas en Mamba y mezcla de expertos (MoE) con 4 expertos por bloque, disenada especificamente para hindi y con un total de 6.574B parametros. El modelo sigue la estela de VIDHAAI-Hybrid-1B, un modelo anterior del mismo autor con la misma tecnologia.

El aspecto mas relevante es que, segun la propia model card, el modelo **no ha sido entrenado**: los pesos corresponden a una inicializacion aleatoria de la arquitectura ("dhacha" o estructura), sin datos de entrenamiento. Por tanto, no es funcional para inferencia real y su interes es exclusivamente como plantilla de investigacion para quien quiera entrenarlo desde cero o experimentar con arquitecturas hibridas MoE/Mamba en hindi.

Con 24 bloques organizados en 8 ciclos, dimension oculta de 4096, vocabulario de 32.000 tokens y una longitud de contexto de 512 tokens, el modelo ocupa 13,1 GB en el repositorio (compatible con pesos en precision de 16 bits para ~6,57B parametros). Su publicacion es reciente (diciembre de 2026) y no cuenta con descargas ni likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Transformer + Mamba-like + MoE (4 expertos por bloque), 24 bloques en 8 ciclos |
| Parametros totales | 6.574B (~6,57 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en pytorch/safetensors a 16 bits) |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (safetensors/bin, repositorio de 13,1 GB) |

Otros datos de configuracion declarados: dimension oculta 4096, vocabulario de 32.000 tokens, 24 bloques distribuidos en 8 ciclos, cada ciclo con un bloque Transformer, uno tipo Mamba y uno MoE con 4 expertos.

## Arquitectura y entrenamiento

La arquitectura es una hibrida por ciclos: cada uno de los 8 ciclos repite la secuencia Transformer + Mamba-like + MoE con 4 expertos. Este diseno busca combinar la capacidad de atencion global del Transformer, la eficiencia en secuencias largas de los modelos de espacio de estados (SSM) tipo Mamba y la eficiencia computacional de la mezcla de expertos. La dimension oculta es 4096 y el vocabulario de 32.000 tokens, coherente con un modelo orientado a hindi.

No hay datos de entrenamiento: la model card indica explicitamente que el modelo no ha sido entrenado y que los pesos son una inicializacion de la estructura. No se reportan tokens de entrenamiento, composicion del dataset, ni fases de ajuste (SFT, RLHF, DPO). Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal mas alla de la propia arquitectura hibrida.

## Capacidades

- Generacion de texto: no operativa, el modelo no ha sido entrenado.
- Razonamiento, codigo y matematicas: no disponible (sin entrenamiento).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: declarado solo hindi (hi); sin entrenamiento no hay capacidad efectiva.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Uso como plantilla: sirve como base arquitectonica para entrenamiento desde cero o experimentacion con hibridos MoE/Mamba.

## Casos de uso

- Investigacion de arquitecturas hibridas: usar el esqueleto para estudiar el comportamiento de la combinacion Transformer + Mamba + MoE en un modelo de 6,57B parametros, comparando curvas de entrenamiento con arquitecturas densas equivalentes.
- Entrenamiento desde cero en hindi: partir de esta inicializacion para preentrenar un modelo en hindi con un corpus propio, aprovechando el vocabulario de 32.000 tokens ya definido.
- Experimentos academicos de MoE: analizar el enrutamiento de los 4 expertos por bloque antes y despues del entrenamiento, midiendo desequilibrio de carga y especializacion.
- Pruebas de infraestructura: validar pipelines de entrenamiento distribuido (DeepSpeed, FSDP, Megatron) con un modelo de 6,57B y 13,1 GB de pesos en 16 bits.
- Benchmark de eficiencia SSM vs atencion: medir latencia y consumo de memoria de los bloques Mamba-like frente a los bloques Transformer en el mismo modelo.
- Base para modelos derivados: reutilizar la configuracion como punto de partida para variantes ajustadas a otros idiomas o dominios, modificando el tokenizador o el numero de ciclos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo no ha sido entrenado, por lo que no existe rendimiento medible en tareas estandar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto porque el modelo no es funcional; para cargar los pesos en 16 bits se necesitan aproximadamente 13,1 GB de VRAM, y en 8 bits unos 6,6 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para cargar los pesos completos en 16 bits; para entrenamiento desde cero se requeririan multiples GPU de alta gama (A100/H100) con paralelismo de datos y tensor.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB si se cuantiza a 8 bits; en 4 bits cabria en GPUs de 8-10 GB, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: al ser pesos PyTorch sin entrenar, no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI; la arquitectura hibrida MoE/Mamba requeriria implementaciones personalizadas.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Estado |
|---|---|---|---|---|---|
| VIDHAAI-INDIA-Hybrid-7B | 6,574B | 512 | Hibrida Transformer + Mamba + MoE | Apache 2.0 | Sin entrenar |
| VIDHAAI-Hybrid-1B | no disponible | no disponible | Hibrida (misma tecnologia) | no disponible | no disponible |
| Jamba (AI21) | ~52B (MoE) | 256K | Hibrida Transformer + Mamba + MoE | Apache 2.0 | Entrenado |
| Falcon Mamba 7B | 7B | muy largo (SSM) | Mamba puro | TII Falcon License | Entrenado |

La comparativa con Jamba y Falcon Mamba 7B es meramente arquitectonica: ambos son modelos entrenados y con benchmarks publicados, mientras que VIDHAAI-INDIA-Hybrid-7B es una plantilla sin entrenar. No se dispone de datos del VIDHAAI-Hybrid-1B en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no ha sido entrenado: los pesos son aleatorios y la generacion de texto produce salida sin sentido.
- No hay benchmarks, evaluaciones ni datos de entrenamiento publicados.
- La longitud de contexto de 512 tokens es muy limitada para casos de uso reales.
- Solo declara hindi como idioma; no hay evidencia de capacidades multilingues.
- Sesgos conocidos: no disponible (sin entrenamiento no hay sesgos medibles, pero tampoco control).
- Riesgo de alucinacion: no aplica en el estado actual; sera relevante tras entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat para produccion: no debe desplegarse en produccion bajo ninguna circunstancia en su estado actual; requiere entrenamiento completo y evaluacion previa.
- La arquitectura hibrida MoE/Mamba puede requerir kernels y librerias especificas no estandarizadas, lo que anade complejidad de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/VIDHAAI/VIDHAAI-INDIA-Hybrid-7B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
