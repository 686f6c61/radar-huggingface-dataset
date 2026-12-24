# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF

## Resumen

Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF es una cuantización en formato GGUF (Q4_K_M) del modelo NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 de NVIDIA, preparada para su uso con llama.cpp en equipos con GPU de consumo o estaciones de trabajo con 24-32 GB de VRAM. El modelo original es un híbrido Mamba-2 + MoE + atención que combina 30.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, lo que permite una decodificación ágil pese a su tamaño.

El problema que resuelve es llevar un modelo de nivel empresarial, pensado inicialmente para despliegues en H100/A100 con ventanas de hasta 1M de tokens, a un formato ejecutable localmente con cuantización de 4 bits y un fichero de 25,3 GB. Incluye el tokenizador y plantilla de chat originales, así como un sidecar de imatriz de 55 MB para la cuantización.

Su relevancia ahora radica en que los modelos híbridos SSM-MoE están emergiendo como alternativa a los transformadores puros para ventanas de contexto muy largas con coste computacional sublineal, y esta cuantización permite evaluar esa arquitectura sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba-2 + MoE + atención (híbrida) |
| Parametros totales | 30B (~32.913.266.240 según metadatos del Hub) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (256K con un solo H100 80GB); 32K recomendado en la versión cuantizada |
| Tipos de cuantizacion | Q4_K_M (fichero GGUF de 25,266 GB) |
| Idiomas soportados | Inglés, coreano (según tags del Hub); modelo base: inglés, español, francés, alemán, italiano, japonés |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | GGUF (original en BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina capas Mamba-2 (space state model) con capas de mezcla de expertos (MoE) y capas de atención, sobre un total de 30B parámetros con 3B activos por token. Esta combinación busca mantener la eficiencia en secuencias largas propia de los SSM mientras conserva la capacidad de recuperación selectiva de la atención. La versión distribuida aquí es una cuantización Q4_K_M con imatriz (sidecar `imatrix.gguf` de 55,3 MB) generada a partir de los pesos BF16 de referencia.

NVIDIA fecha el preentrenamiento con corte en septiembre de 2025 y el postentrenamiento con corte en mayo de 2026. La model card upstream no documenta el número de tokens de entrenamiento ni la composición exacta del dataset en la información disponible, ni detalla si se aplicó RLHF o DPO. Describe el modelo como destinado a personalización (SFT, RL, destilación) y adaptación de dominio.

## Capacidades

- Generación de texto conversacional con plantilla de chat compatible con llama.cpp (`--jinja`).
- Modo de razonamiento configurable mediante la plantilla de chat (`enable_thinking=True/False`).
- Capacidad de contexto extendida (hasta 1M tokens en el modelo base; 32K en la cuantización para 24-32 GB de VRAM).
- Multilingüismo: inglés y coreano según los metadatos; el modelo base lista además español, francés, alemán, italiano y japonés.
- Soporte de lenguajes de programación como parte de los idiomas de entrenamiento declarados.
- Decodificación especulativa con DSpark en despliegues de centro de datos con baja concurrencia (en el modelo base, no aplicable directamente en llama.cpp).
- Atención a tareas de postentrenamiento: el autor la recomienda como base para SFT, RL, destilación y evaluación a precisión completa.

## Casos de uso

- Generación de texto local con contexto ampliado: con 32K tokens de ventana en un fichero de 25,3 GB, puede servir para asistentes personales o herramientas internas que necesitan analizar documentos largos sin enviar datos a la nube.
- Procesamiento de código en entornos de desarrollo: el modelo base incluye lenguajes de programación entre los idiomas declarados y la cuantización Q4_K_M con 96,6 % de acuerdo top-1 respecto al BF16 es suficiente para autocompletado, revisión de parches y generación de tests en pipelines locales.
- Evaluación de arquitecturas híbridas Mamba-2/MoE: investigadores que quieran medir el comportamiento de esta familia frente a transformadores densos en tareas de longitud de contexto larga disponen del formato GGUF para experimentos reproducibles con llama.cpp.
- Base para cuantizaciones alternativas: el sidecar de imatriz y la receta Q4_K_M documentada permiten generar variantes Q3/Q5/Q6 con el mismo pipeline, útil para desarrolladores que necesiten embarcar el modelo en distintos presupuestos de VRAM.
- Postentrenamiento y adaptación de dominio (usando el BF16, no esta versión): SFT, RL y destilación sobre 30B con 3B activos es más asequible que sobre modelos densos equivalentes; esta cuantización sirve para prototipar el comportamiento antes de pasar a precisión completa.
- Atención al cliente multilingüe (inglés y coreano): la ventana larga y el soporte de conversación multi-turno permiten gestionar hilos extensos con clientes en esos dos idiomas.
- Despliegue en estaciones de trabajo con 24-32 GB de VRAM: incluida la opción de offload parcial en GPU de 24 GB para aplicaciones de inferencia local.

## Benchmarks y rendimiento

La model card de Xylolabs incluye una única fila de evaluación de la cuantización frente a los pesos BF16:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Held-out KL | Top-1 | Answer check |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Xylolabs Q4_K_M | 25,266 GB | 0,006790 | 96,598 % | 0,011575 | 95,618 % | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 24 GB con offload parcial (contexto 32K); 32 GB para carga completa del fichero Q4_K_M de 25,3 GB (contexto 32K).
- GPU recomendadas para el modelo base en BF16: NVIDIA H100 80GB, H100/H200 en configuraciones multi-GPU (TP8 + EP para 1M de contexto), B200/GB200 y A100 80GB.
- GPU de consumo: sí, el fichero cuantizado cabe en tarjetas de 24 GB (p. ej. RTX 4090) con offload y en tarjetas de 32 GB para carga completa.
- Opciones de despliegue para esta versión: llama.cpp (commit cd959ba o posterior), típicamente con `llama-cli -m <fichero>.gguf --jinja -c 8192 -ngl 99`. Para despliegues optimizados en centro de datos del modelo base se recomienda la variante NVFP4 con vLLM o SGLang.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia |
|---|---:|---:|---:|---|---|
| Xylolabs Nemotron-3.5-Lightning-30B-A3B GGUF | 30B | 3B | 32K (cuantizado); hasta 1M en el base | Q4_K_M | OpenMDW-1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B | 3B | Hasta 1M (256K en 1× H100) | BF16 | OpenMDW-1.1 |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4 | 30B | 3B | no disponible | NVFP4 | OpenMDW-1.1 |

No se dispone de comparativas frente a otros modelos de familias distintas en la información proporcionada.

## Limitaciones y advertencias

- La cuantización Q4_K_M introduce divergencia frente a BF16: KL media de 0,006790 en WikiText-2 y 95,618 % de acuerdo top-1 en datos held-out, lo que implica pérdida de precisión en el rango del 4 % respecto al modelo original.
- La longitud de contexto en la versión cuantizada está limitada en la práctica a 32K según la matriz de hardware de la model card; no se debe asumir el 1M del modelo base.
- Los idiomas listados en los metadatos del Hub para esta variante son inglés y coreano; el multilingüismo más amplio del modelo base (español, francés, alemán, italiano, japonés) no está verificado para esta cuantización.
- La licencia OpenMDW-1.1 exige consultar LICENSE y NOTICE para atribución; no se dispone de resumen de restricciones comerciales en la información proporcionada.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible.
- El modelo se distribuye como base para personalización y evaluación; su uso en producción de tareas críticas exigiría evaluación propia, ya que no hay benchmarks de tareas publicados.
- El comportamiento del modo de razonamiento (etiquetas think en la plantilla de chat) depende de la versión de llama.cpp; se requiere el commit cd959ba o posterior y la opción `--jinja`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Variante NVFP4: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-NVFP4
- Ficha del modelo base (commit citado en la model card): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16/blob/a9904d24bcc1d289a1950fa9d2b978c47cf903b9/README.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Demostración en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3.5-lightning-30b-a3b
- Página de desarrollador de Nemotron: https://developer.nvidia.com/nemotron
- Licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
