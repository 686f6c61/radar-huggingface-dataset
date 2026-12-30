# tjarvis91/qovaryx-3b-scratch-base-v2

## Resumen

Qovaryx 3B Scratch Base v2 es un modelo de lenguaje decoder-only de 2.877.966.336 parámetros publicado por tjarvis91 en Hugging Face. No es un modelo entrenado: se trata de una inicialización aleatoria reproducible (random-init) pensada como punto de partida para investigación en preentrenamiento desde cero. Su valor no está en generar texto útil, sino en ofrecer una arquitectura documentada, un tokenizador compartido y un script de entrenamiento listo para usar.

La arquitectura sigue el patrón estándar de Llama: 36 capas, anchura 2048, 16 cabezas de atención con 4 cabezas KV (grouped-query attention), FFN SwiGLU de anchura 11.008, RoPE con base 500.000 y ventana de contexto de 8.192 tokens. Los pesos se almacenan en safetensors en bfloat16 (5,8 GB de repositorio) y se cargan con las clases estándar de Transformers (`LlamaForCausalLM`) sin necesidad de `trust_remote_code`.

Es relevante ahora porque la familia Qovaryx v2 elimina el código de carga personalizado y los ficheros pickle de la v1, reduce la superficie de ejecución arbitraria al cargar el modelo y documenta explícitamente la receta de inicialización y entrenamiento. Todo ello bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (pre-norm RMSNorm, RoPE, SwiGLU, GQA, embeddings atados) |
| Parametros totales | 2.877.966.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE base 500.000) |
| Tipos de cuantizacion | no disponible; pesos publicados en bfloat16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

Datos adicionales de configuración: 36 capas, anchura 2048, 16 cabezas / 4 cabezas KV, head size 128, FFN 11.008, embeddings atados de 65.536.000 parámetros (2,3% del total), tokenizador byte-level BPE de 32.000 entradas con marcadores de chat y herramientas y 8 ids de reserva.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only convencional con pre-norm RMSNorm, embeddings posicionales rotatorios (RoPE) en todas las capas, SwiGLU en las feed-forward, grouped-query attention y embeddings atados. Las dimensiones del backbone siguen a SmolLM3 (36 × 2048), pero sin copiar su receta de entrenamiento ni su eliminación selectiva de embeddings rotatorios en algunas capas. Frente a la v1 (32 capas × 2944, contexto 4.096, FFN 7.680), la v2 amplía contexto a 8.192 y FFN a 11.008, y elimina componentes experimentales como cabezas de predicción multi-token, cabezas de decisión para trading, codificador de gráficos y feed-forwards enrutados.

No hay entrenamiento: los pesos son inicialización aleatoria reproducible. La inicialización usa desviación 1/√fan-in, escalado 1/√(2 × capas) en los escritores residuales y 0,5/√anchura en los embeddings. El repositorio incluye un tokenizador de 32.000 entradas byte-level BPE con marcadores de chat y herramientas, además de scripts `verify_base.py` y `train.py` con `train_config.json` y `TRAINING.md` como receta inicial. No se ha realizado RLHF, DPO ni ningún ajuste; no existen datos de entrenamiento ni cifras de calidad asociadas.

## Capacidades

- Generación de texto: no disponible en la práctica con los pesos publicados, que son aleatorios y no producen lenguaje coherente.
- Razonamiento, código, matemáticas y visión: no disponibles.
- Tool calling / function calling: no disponible; el tokenizador incluye marcadores de chat y herramientas, pero el modelo no está entrenado para utilizarlos.
- Agentes y razonamiento multi-paso: no disponible.
- Multilingüe: solo inglés declarado en metadatos.
- Capacidades especiales: no disponibles; el modelo es un esqueleto para preentrenamiento, no un asistente funcional.

## Casos de uso

- Investigación en preentrenamiento desde cero: usar el repositorio como punto de partida reproducible para experimentar con recetas de entrenamiento, comparando curvas de pérdida entre configuraciones sin tener que redefinir la arquitectura.
- Validación de pipelines de entrenamiento: el script `train.py` y `train_config.json` permiten comprobar que un pipeline distribuido, de checkpointing o de mixed precision funciona correctamente antes de invertir cómputo en un modelo mayor.
- Estudio de inicializaciones: la política de inicialización documentada (1/√fan-in, escalado residual, 0,5/√anchura) permite comparar el efecto de distintas inicializaciones en la estabilidad del entrenamiento.
- Evaluación de cuantización posterior: al ser un base limpio con safetensors, sirve para validar herramientas de cuantización y convertidores a GGUF sin depender de un modelo entrenado.
- Benchmarking de infraestructura: medir throughput y consumo de memoria de 2,88B parámetros en fp32 (unos 11,5 GB solo de pesos) en distintas GPU antes de lanzar un entrenamiento real.
- Integración en plataformas de Model-as-a-Service: verificar el flujo de carga con AutoTokenizer y AutoModelForCausalLM sin código remoto antes de desplegar modelos entrenados con la misma configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se hace ninguna afirmación de calidad ni benchmark de modelo entrenado.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: unos 5,8 GB de pesos más activaciones; aproximadamente 6-7 GB en total con contexto corto.
- VRAM en fp32: unos 11,5 GB solo de parámetros, según la propia model card, más activaciones.
- GPU recomendadas: no disponibles; por tamaño, cabría en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB) en bfloat16 o fp32.
- Consumer GPU: sí en bfloat16/quantización, en tarjetas con 8 GB o más; en fp32 requiere 16 GB o más.
- Despliegue: carga con Transformers (`trust_remote_code` innecesario); el autor no documenta pruebas con vLLM, llama.cpp, Ollama ni TGI. El tag `text-generation-inference` figura en los metadatos del Hub, pero no hay configuración de despliegue incluida.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qovaryx 3B scratch base v2 | 2,88B | 8.192 | Sin entrenar (random-init) | Apache-2.0 | Hugging Face, safetensors |
| Qovaryx 3B scratch base v1 | ~2,9B (32L × 2944) | 4.096 | Sin entrenar (random-init) | no disponible | Hugging Face, pickle (`pytorch_model.pt`) |
| Qovaryx 1B scratch base v2 | no disponible | no disponible | Sin entrenar (random-init) | Apache-2.0 | Hugging Face |
| SmolLM3 | no disponible en la información | no disponible | Entrenado | no disponible | Hugging Face (referencia citada) |

La comparación relevante es dentro de la propia familia Qovaryx: la v2 sustituye el fichero pickle de la v1 por safetensors, amplía el contexto de 4.096 a 8.192, cambia las dimensiones del backbone de 32 × 2944 a 36 × 2048 y deja de incluir módulos experimentales. Frente a SmolLM3, del que solo se reutilizan las dimensiones del backbone, no hay comparación de rendimiento posible porque Qovaryx v2 no está entrenado.

## Limitaciones y advertencias

- Los pesos son aleatorios: el modelo no genera texto coherente y no sirve para ninguna tarea de producción sin un preentrenamiento completo.
- Los pesos se guardan en bfloat16, lo que redondea los valores iniciales; es una pérdida no recuperable y su efecto sobre la calidad final entrenada no se ha medido.
- El tokenizador solo cubre inglés de forma declarada; no hay soporte multilingüe.
- No hay datos de sesgo, alucinación ni comportamiento en contexto largo, puesto que no ha habido entrenamiento.
- Aunque la licencia es Apache-2.0, la model card menciona una sección de atribución; conviene revisar los términos de atribución antes de uso comercial.
- En la página del modelo se documentan diferencias de API: `transformers==5.27.1` está fijado en el ejemplo, por lo que la carga con versiones anteriores no está garantizada.
- El script de humo de entrenamiento requiere memoria para el recetario AdamW con maestro en fp32, considerablemente más que la inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base-v2
- Repositorio v1: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Qovaryx 50M v2: https://huggingface.co/tjarvis91/qovaryx-50m-scratch-base-v2
- Qovaryx 350M v2: https://huggingface.co/tjarvis91/qovaryx-350m-scratch-base-v2
- Qovaryx 1B v2: https://huggingface.co/tjarvis91/qovaryx-1b-scratch-base-v2
- Qovaryx 3B v3 Elastic (experimental): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-3b-scratch-base-v3-experimental
- Qovaryx 1B v3 Elastic (experimental): https://huggingface.co/tjarvis91/qovaryx-elastic-intelligence-1b-scratch-base-v3-experimental
- Papers citados en los tags: arxiv:2402.14905, arxiv:2502.02737, arxiv:2305.13245, arxiv:2405.14591, arxiv:2203.03466, arxiv:2405.18392
