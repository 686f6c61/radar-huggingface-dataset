# Sultang116/Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS

## Resumen

Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-70B-Instruct, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 8 bits con activaciones en 16 bits (W8A16), aplicada mediante el metodo RTN (round-to-nearest, sin calibracion) con tamano de grupo 128 y esquema simetrico. El objetivo declarado es servir de material de estudio para medir como la cuantizacion afecta al comportamiento de modelos de lenguaje empleados en simulacion social.

El modelo conserva la arquitectura original de Llama 3.1 70B (transformer decoder-only denso) y el tokenizador de Meta, pero reduce el peso de los parametros al almacenarlos como enteros de 8 bits con formato `pack-quantized` de compressed-tensors. La capa `lm_head` se mantiene en bfloat16. El repositorio ocupa 73,7 GB y contiene 19.750.200.416 parametros segun los safetensors, cifra que corresponde al recuento tras la compresion por grupos y no al numero nominal de parametros del modelo base.

Es relevante porque documenta de forma inusualmente rigurosa el proceso de cuantizacion (receta exacta, versiones de herramientas, huellas SHA-256 por fichero y un `ckpt_sha` global) y porque verifica que el checkpoint carga y genera con vLLM 0.25.0 usando el kernel Marlin. No obstante, es un artefacto de investigacion, no un modelo afinado ni evaluado para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 19.750.200.416 (segun safetensors del repo cuantizado) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base, sin confirmar) |
| Tipos de cuantizacion | W8A16 peso-solo, int8, grupo 128, simetrico, RTN sin calibracion; `lm_head` en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Llama 3.1 70B Instruct original: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y las innovaciones habituales de la familia Llama 3.1 (RoPE, normalizacion RMSNorm, activacion SwiGLU). No se ha reentrenado ni afinado: la unica transformacion es la cuantizacion de pesos.

La cuantizacion se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, aplicando RTN (round-to-nearest) con observador `memoryless_minmax`, sin calibracion y sin datos de ajuste. Los pesos se almacenan como enteros de 8 bits con estrategia de grupo de tamano 128 y simetria activada; las activaciones permanecen en bfloat16. La capa de salida `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16. El autor documenta la receta exacta en `recipe.yaml` y los metadatos de construccion en `agent30_build.json`, ademas de hashes SHA-256 por fichero y un `ckpt_sha` global para verificar la integridad del checkpoint.

## Capacidades

- Generacion de texto en ingles y otros idiomas heredados del modelo base (no verificados en esta ficha).
- Razonamiento de proposito general y respuesta a instrucciones, al ser un checkpoint Instruct.
- Generacion de codigo y matematicas, capacidades propias de Llama 3.1 70B Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no validado tras la cuantizacion).
- Capacidades de agente y razonamiento multi-paso, segun el comportamiento del base.
- Capacidades multilingues del base (idiomas no listados en la informacion disponible).
- No se documentan capacidades especiales adicionales (vision, audio, modo thinking) en la informacion proporcionada.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el proposito declarado del checkpoint es medir como la cuantizacion W8A16 altera tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, comparando con el base en bfloat16. Es el uso principal y el unico evaluado por el autor.
- Despliegue de inferencia con vLLM en produccion interna: el checkpoint carga con vLLM 0.25.0 y kernel Marlin, lo que permite servir el modelo con el stack estandar y aprovechar la reduccion de memoria frente al base en bf16.
- Generacion de texto a gran escala con requisitos moderados de VRAM: al ser peso-solo en 8 bits, reduce el footprint de pesos a la mitad aproximadamente respecto a bf16, lo que facilita ejecutarlo en configuraciones de GPU mas ajustadas.
- Comparativas de calidad entre metodos de cuantizacion: sirve como referencia RTN W8A16 frente a GPTQ y AWQ en 8 y 4 bits, tal como plantea el estudio del autor.
- Reproducibilidad de experimentos: la inclusion de receta, versiones de herramientas y hashes permite reproducir el checkpoint y auditar su integridad en entornos de investigacion.
- Sustituto del base en pipelines existentes de Llama 3.1 70B Instruct: al conservar el tokenizador y la interfaz del modelo original, puede integrarse donde ya se use el base, siempre que se valide la calidad tras la cuantizacion.

## Benchmarks y rendimiento

El autor publica una unica metrica de calidad: perplejidad de tokens sobre el conjunto de test raw de WikiText-2, con ventanas no solapadas de 2048 tokens.

| Modelo | PPL de tokens | Incremento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (RTN W8A16) | 3,762 | -0,41% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 73,7 GB, por lo que se necesitan al menos unos 75-80 GB de VRAM para pesos, mas el overhead de activaciones y cache KV. No se especifica una cifra exacta en la informacion proporcionada.
- GPU recomendadas: dos NVIDIA GB10 con paralelismo de pipeline (PP=2, Ray) es la configuracion documentada por el autor. Tambien encaja en una unica GPU de 80 GB (A100 80GB, H100 80GB) si la longitud de contexto y el batch lo permiten.
- Cabe en GPU de consumo: no de forma holgada; una RTX 4090 (24 GB) no puede alojar los pesos completos. Seria necesario repartir entre varias GPU o aplicar cuantizaciones adicionales no incluidas en este checkpoint.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin es el unico stack verificado. Otros stacks (llama.cpp, TGI, Ollama) no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (RTN W8A16) | 19.750.200.416 (safetensors) | no disponible | W8A16 int8, grupo 128 | Llama 3.1 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.1-70B-Instruct (bf16) | 70B nominales | 128K (segun model card de Meta) | bf16 | Llama 3.1 Community | Hugging Face, oficial |
| Versiones GPTQ/AWQ de Llama 3.1 70B | 70B nominales | 128K | 4 u 8 bits con calibracion | Llama 3.1 Community | Multiples en Hugging Face |

La comparativa con GPTQ y AWQ se apoya en el propio estudio del autor, que evalua esos metodos a 8 y 4 bits; no se dispone de resultados numericos de esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos del estudio de cuantizacion en simulacion social.
- Sin evaluacion estandar: no hay benchmarks de MMLU, HumanEval, GSM8K ni similares, por lo que la calidad en tareas reales no esta verificada.
- Riesgo de alucinacion: heredado del modelo base; la cuantizacion puede alterar marginalmente el comportamiento, aunque la PPL publicada no muestra degradacion.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del Llama 3.1 70B Instruct.
- Limitaciones de contexto e idioma: no se especifican en la informacion disponible; deben asumirse las del modelo base.
- Restricciones de licencia: Llama 3.1 Community License, con obligacion de cumplir la Acceptable Use Policy de Meta. El uso comercial esta sujeto a los terminos de dicha licencia, incluida la clausula de atribucion "Built with Llama".
- Un unico stack verificado: solo vLLM 0.25.0 con Marlin; otros motores de inferencia pueden no cargar el formato `pack-quantized` correctamente.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Acceptable Use Policy de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
