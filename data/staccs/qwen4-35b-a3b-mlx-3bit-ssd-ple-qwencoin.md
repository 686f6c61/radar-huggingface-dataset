# staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin` es una conversión a formato MLX en 3 bits del modelo base `Qwen/Qwen4-35B-A3B`, un transformer de mezcla de expertos (MoE) de 35.037.607.040 parámetros totales. La publica el usuario staccs y está pensada para ejecutarse con `mlx-lm` sobre Apple Silicon, con un peso de 17,39 GiB en safetensors repartido en cuatro ficheros. La licencia declarada es Apache 2.0, heredada del modelo base.

El repositorio se presenta explícitamente como un "open bake", es decir, un intento de construcción que el propio autor reconoce como no validado: la model card indica que la compuerta de verificación (`Gate`) tiene filas en estado `pending` y una en `fail` (`forward-reads-circuit`), y que no se ha generado ningún token a partir de estos pesos. El autor retira además afirmaciones de versiones anteriores del repositorio sobre circuitos SHA-256, QWork/1 o Leanify/1 embebidos en los pesos.

Por tanto, esta ficha describe un artefacto de cuantización experimental con estado de validación incompleto. Es relevante para quien quiera evaluar la viabilidad de ejecutar un MoE de 35B en 3 bits sobre hardware Apple, pero no debe tratarse como un modelo listo para producción: la propia model card desaconseja asumir que los pesos funcionan hasta que la compuerta pase.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit affine (mixed-precision segun tags); repo de 17,39 GiB en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos upstream preservados) |
| Formato de pesos | safetensors (MLX), 4 ficheros, 17,39 GiB de pesos / 17,54 GiB totales |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutador aprendido, identificado en la model card como familia `Qwen4MoeForConditionalGeneration`. Esta conversión no reentrena ni modifica los pesos del modelo base: el autor declara que la revisión es "card revision (no weights changed)" y que se preservan nombres, dtypes, formas y contenido en bytes de todos los tensores upstream. La única intervención es la cuantización a 3 bits en formato MLX affine, con precisión mixta según los tags del repositorio.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO en el modelo base. La model card indica que no existe plantilla de chat upstream ni ranura nativa de herramientas detectada, lo que condiciona el uso conversacional. Tampoco se documenta ninguna innovación técnica propia de esta conversión más allá de la cuantización; las secciones sobre circuitos SHA-256, QWork/1 y Leanify/1 que aparecían en versiones anteriores han sido retiradas para este commit.

## Capacidades

- Generación de texto y conversación, según el pipeline declarado (`text-generation`, `conversational`).
- Razonamiento y código: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se documentan evaluaciones en esta conversión.
- Tool calling: la model card indica que no se ha detectado ranura nativa de herramientas upstream, por lo que no hay soporte verificado.
- Agentes y razonamiento multi-paso: no verificado; la compuerta de validación del repositorio está incompleta.
- Multilingüe: no disponible; el repositorio no declara idiomas.
- Modo thinking, visión o audio: no disponible.
- Ejecución en Apple Silicon mediante `mlx-lm`: es la única ruta de ejecución confirmada por el autor.

## Casos de uso

- Evaluación de cuantización MLX en Apple Silicon: cargar los 17,39 GiB de safetensors en 3 bits con `mlx-lm` para medir consumo de memoria unificada y latencia en un Mac con 24 GB o 36 GB de RAM, antes de comprometerse con una conversión propia.
- Pruebas de viabilidad de MoE de 35B en hardware de consumo: el autor confirma que el checkpoint cabe en 24 GB, 36 GB y 128 GB (Strix Halo), lo que permite experimentar con un MoE grande sin GPU dedicada.
- Investigación sobre artefactos de cuantización: el repositorio documenta un proceso de "bake" con compuerta de validación explícita, útil como caso de estudio sobre cómo verificar (o no) una conversión antes de publicarla.
- Desarrollo de pipelines de inferencia local: integrar el modelo en prototipos de generación de texto que se ejecuten en estación de trabajo Mac, siempre que se acepte el estado no validado de los pesos.
- Comparación de esquemas de cuantización: usar este checkpoint como referencia de 3 bits frente a otras conversiones del mismo modelo base para medir degradación de calidad.
- Docencia y experimentación: reproducir el flujo de carga con `mlx-lm` y estudiar por qué la fila `forward-reads-circuit` falla, como ejercicio de auditoría de artefactos de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni similares, y el autor declara que no se ha generado ningún token a partir de estos pesos.

## Requisitos de hardware

- VRAM/RAM unificada: 17,39 GiB de pesos en 3 bits; 17,54 GiB totales según la tabla del autor.
- Cabe en equipos de 24 GB y 36 GB de memoria unificada, y en 128 GB (Strix Halo), según la model card.
- GPU recomendadas: Apple Silicon con memoria unificada; no se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- Soporte ROCm, MLX alternativo y MPS mediante TensorFold: anunciado como "coming", con PR abiertos y sin tokens generados todavía.
- Despliegue: `mlx-lm` es la única vía confirmada. No se documenta vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin | 35,04B | no disponible | MLX 3-bit | Apache 2.0 | Experimental, compuerta incompleta |
| Qwen/Qwen4-35B-A3B (base) | 35,04B | no disponible | Original (BF16/FP16 presumiblemente) | Apache 2.0 | Modelo de referencia upstream |
| Otras conversiones MLX del mismo base | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Estado de validación incompleto: la compuerta del repositorio tiene filas `pending` y una en `fail` (`forward-reads-circuit`); el autor reconoce que no se ha generado ningún token con estos pesos.
- Afirmaciones retiradas: las versiones anteriores del repositorio defendían circuitos SHA-256, QWork/1 y Leanify/1 embebidos; el autor las retira para este commit.
- Sin plantilla de chat upstream ni ranura nativa de herramientas: el uso conversacional y el tool calling no están soportados de forma verificada.
- Riesgo de alucinación: inherente al modelo base, agravado por la falta de evaluación de esta conversión.
- Sesgos: no documentados en esta conversión; dependen del modelo base.
- Idiomas: no declarados; no se puede asumir cobertura multilingüe.
- Licencia: Apache 2.0 permite uso comercial, pero los términos upstream deben preservarse y el estado experimental del artefacto desaconseja producción.
- Fichero huérfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, lo que añade incertidumbre sobre el contenido real del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
