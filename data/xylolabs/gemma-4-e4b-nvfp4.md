# Xylolabs/gemma-4-E4B-NVFP4

## Resumen
gemma-4-E4B-NVFP4 es una version cuantizada en NVFP4 (4 bits) del modelo multimodal google/gemma-4-E4B, publicada por Xylolabs. El modelo base, desarrollado por Google DeepMind, es un modelo "any-to-any" de la familia Gemma 4 que acepta texto, imagen y audio como entrada y genera texto como salida. Esta variante concreta aplica cuantizacion de pesos NVFP4 (W4A16, pesos en 4 bits y activaciones en 16 bits) mediante modelopt, reduciendo el checkpoint a 11,24 GB.

El objetivo de esta publicacion es ofrecer una version de bajo consumo de memoria del modelo E4B, pensada para despliegue en GPU NVIDIA con soporte de FP4, desde H200 hasta dispositivos como DGX Spark. El autor reporta una divergencia KL media de 0,03221 frente al modelo BF16 de referencia, con un 92,03 % de acuerdo Top-1, lo que la convierte en una opcion practica cuando la huella de memoria es critica.

El modelo base E4B forma parte de la familia Gemma 4, que combina arquitecturas densas y MoE, ventanas de contexto de 128K en los modelos pequenos y 256K en los medianos, soporte de mas de 140 idiomas y capacidades de razonamiento con modos de pensamiento configurables. La licencia Apache 2.0 heredada del checkpoint base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion hibrida (sliding window local + atencion global) y p-RoPE; modelo base de la familia Gemma 4 |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (modelo base E4B); el ejemplo de despliegue usa 32768 |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en 4 bits y activaciones en 16 bits) generada con modelopt |
| Idiomas soportados | mas de 140 idiomas (segun la documentacion del modelo base; no listados en la ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Esta ficha corresponde a un checkpoint cuantizado, no a un entrenamiento nuevo. El modelo base google/gemma-4-E4B emplea atencion hibrida que intercala atencion local de ventana deslizante con atencion global completa, garantizando que la ultima capa sea siempre global. Las capas globales usan claves y valores unificados y Proportional RoPE (p-RoPE) para optimizar la memoria en contextos largos. El modelo E4B pertenece a la gama de tamanos pequenos orientados a ejecucion en portatil y movil, con soporte nativo de audio ademas de texto e imagen.

La cuantizacion se realizo con modelopt y produce pesos NVFP4 en formato W4A16. El autor indica que esta version redondea unicamente los pesos; si se emplean tambien activaciones de 4 bits, la perplejidad en DGX Spark empeora de 11,0/10,7 a 12,5/12,0 en WikiText-2 y texto reservado respectivamente. No se dispone de informacion sobre los datos de entrenamiento del modelo base en la informacion proporcionada (numero de tokens, composicion del dataset, RLHF o DPO).

## Capacidades
- Generacion de texto a partir de entradas multimodales (texto, imagen y audio) con salida exclusivamente de texto.
- Procesamiento de imagen con soporte de relacion de aspecto y resolucion variables.
- Soporte nativo de audio en la variante E4B.
- Razonamiento con modos de pensamiento configurables (etiquetas think).
- Generacion de codigo y matematicas.
- Soporte nativo de function calling y rol de sistema (system prompt) para flujos agente.
- Capacidades multilingues en mas de 140 idiomas.
- Compatible con el pipeline any-to-any de transformers y con endpoints de inferencia.

## Casos de uso
- Analisis de imagenes en aplicaciones de escritorio o movil: el modelo acepta imagen y texto con soporte de relacion de aspecto variable y genera descripciones o respuestas, con un checkpoint de 11,24 GB apto para entornos con VRAM limitada.
- Asistentes de voz locales: al soportar audio de forma nativa, puede procesar grabaciones o entradas de microfono en dispositivos como DGX Spark o portatiles con GPU NVIDIA.
- Automatizacion documental multimodal: combinacion de OCR conceptual, extraccion de informacion de imagenes y generacion de informes en texto con un contexto de 128K tokens en el modelo base.
- Agentes con function calling: el soporte nativo de tool calling y rol de sistema permite construir flujos multi-paso con llamadas a herramientas.
- Generacion de codigo asistida: el modelo puede integrarse en asistentes de IDE o pipelines de CI/CD para sugerencia y revision de codigo.
- Atencion al cliente multilingue: con mas de 140 idiomas y contexto de 128K, puede gestionar conversaciones multi-turno con historial extenso, siempre que el despliegue configure max-model-len en consecuencia.
- Razonamiento con modo de pensamiento: para tareas de analisis que requieren cadenas de razonamiento explicitas en escenarios donde la latencia no es critica.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a la cuantizacion frente al modelo BF16 de referencia, medidos en una NVIDIA H200 sobre 159 fragmentos de 512 tokens de WikiText-2, chat en ingles y prosa reservada.

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 11,24 GB |
| WikiText-2 KL | 0,03645 |
| Chat KL | 0,03120 |
| Prosa reservada KL | 0,02899 |
| KL media | 0,03221 |
| Acuerdo Top-1 | 92,03 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad reservada |
|---|---|---|---|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 11,0 | 10,7 |
| BF16, NVIDIA H200 | - | 10,7 | 10,4 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 11,0 | 10,7 |
| BF16, NVIDIA DGX Spark | - | 10,7 | 10,4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 11,24 GB, por lo que se requiere al menos ~12 GB de VRAM solo para pesos en patron W4A16.
- GPU recomendadas: NVIDIA H200 (configuracion verificada por el autor) y NVIDIA DGX Spark (verificada). Se requiere soporte de FP4 en hardware NVIDIA.
- Cabe en GPU consumer: no disponible; el autor no confirma compatibilidad con RTX 4090 u otras GPU consumer, y la cuantizacion NVFP4 depende de soporte especifico de hardware.
- Opciones de despliegue: vLLM 0.35.0 con el flag `--quantization modelopt_fp4`, p. ej. `vllm serve Xylolabs/gemma-4-E4B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de datos de otros modelos comparables en la informacion proporcionada; solo se compara contra el propio modelo base BF16.

| Modelo | Tamano | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs gemma-4-E4B-NVFP4 (W4A16) | 11,24 GB | 11,0 | Apache 2.0 | Hugging Face |
| google/gemma-4-E4B BF16 | no disponible | 10,7 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Perdida de precision frente a BF16: KL media de 0,03221 y perplejidad WikiText-2 de 11,0 frente a 10,7 del modelo BF16.
- Si se usan activaciones de 4 bits en lugar de 16, la degradacion aumenta notablemente (perplejidad 12,5 y 12,0 en DGX Spark).
- Dependencia de hardware NVIDIA con soporte FP4: no es una cuantizacion portable a GPU consumer generica ni a CPU.
- El autor solo documenta pruebas en H200 y DGX Spark; otros entornos no estan validados.
- Requiere versiones concretas de software (vLLM 0.35.0 y el backend modelopt_fp4) para un funcionamiento correcto.
- La model card no lista los idiomas exactos ni datos de sesgo o alucinacion; se remite a la documentacion del modelo base.
- El recuento de parametros del repo no esta verificado, por lo que no debe inferirse el tamano real del modelo a partir de el.
- Licencia Apache 2.0 heredada del checkpoint base; conviene revisar las condiciones de uso del modelo google/gemma-4-E4B.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Coleccion Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Informe tecnico: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Repositorio de cuantizacion (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4/blob/main/BENCHMARKS.md
- Datos brutos: https://huggingface.co/Xylolabs/gemma-4-E4B-NVFP4/blob/main/accuracy-by-size.csv
