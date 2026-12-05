# Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tensix-BFP4-MLP es una cuantizacion del modelo base Qwen/Qwen2.5-7B realizada por Xylolabs para su ejecucion en las NPU Tensix de Tenstorrent. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son los del Qwen2.5-7B original, transformados a formatos de coma flotante por bloques (block floating point) bfloat4_b y bfloat8_b que el hardware Tensix puede consumir de forma nativa a traves de la libreria tt-metal y la API ttnn.

El modelo resuelve un problema de despliegue: ejecutar un transformer de 7.600 millones de parametros en aceleradores Tensix requiere pesos empaquetados en los formatos que el silicio entiende. Xylolabs publica dos variantes en el mismo repositorio: una agresiva (bfp4, MLP en bfloat4_b y atencion en bfloat8_b) de 6,26 GB empaquetados, y otra conservadora (bfp8, atencion y MLP en bfloat8_b) de 9,11 GB. Ambas mantienen el resto de tensores en bf16.

La relevancia es practica: ofrece una via para servir Qwen2.5-7B en hardware Tenstorrent con licencia Apache 2.0 y con una metrica de degradacion publicada (KL divergence frente a BF16), lo que permite decidir entre la variante de 4 bits y la de 8 bits segun la tolerancia a la perdida de calidad. Al ser el modelo base sin instruction tuning, su uso natural es como motor de continuacion de texto o como punto de partida para fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), pesos cuantizados en block floating point para Tensix |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B) |
| Tipos de cuantizacion | bfloat4_b (bfp4), bfloat8_b (bfp8); resto de tensores en bf16 |
| Idiomas soportados | en (segun metadatos del repo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn), con scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-7B original: un transformer decoder-only denso con 7.615.616.512 parametros, sin mezcla de expertos. Xylolabs no entrena el modelo; aplica un proceso de cuantizacion post-entrenamiento basado en block floating point (BFP), donde los valores se agrupan en bloques que comparten un exponente comun y cada elemento conserva una mantisa reducida. El resultado se empaqueta en los formatos bfloat4_b y bfloat8_b que tt-metal expone a traves de ttnn.

La model card documenta la composicion exacta de cada variante: en bfp4 la MLP va en bfloat4_b y la atencion en bfloat8_b, mientras que en bfp8 atencion y MLP van ambas en bfloat8_b; en los dos casos el resto de tensores permanece en bf16. La calidad se mide con divergencia KL frente al modelo BF16 sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El repositorio incluye scripts de empaquetado y verificacion, y la ejecucion en Tensix requiere tt-metal v0.81.1 con la opcion `--use_hf_rope` en tt-transformers. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento adicionales, ya que se parte del checkpoint preentrenado.

## Capacidades

- Generacion de texto por continuacion (modelo preentrenado, no instruction-tuned): completa prompts en lugar de seguir instrucciones conversacionales.
- Razonamiento y conocimiento general heredados del Qwen2.5-7B base.
- Generacion de codigo y matematicas como capacidad del modelo base, sin ajuste especifico verificado en esta cuantizacion.
- Soporte de tool calling / function calling: no disponible en esta variante (requiere un modelo instruction-tuned).
- Soporte de agentes y razonamiento multi-paso: no disponible en esta variante por la misma razon.
- Capacidades multilingues: los metadatos declaran solo ingles; la evaluacion KL incluye texto coreano, pero no se garantiza soporte funcional en otros idiomas.
- Capacidad especial: ejecucion nativa en NPU Tenstorrent Tensix mediante ttnn, con dos niveles de precision seleccionables (bfp4 y bfp8).
- No dispone de vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Servicio de continuacion de texto en infraestructura Tenstorrent: desplegar el modelo en NPU Tensix usando tt-metal y ttnn para tareas de generacion libre, aprovechando el empaquetado nativo bfp4/bfp8 sin conversion en tiempo de ejecucion.
- Fine-tuning sobre hardware Tensix: usar los pesos cuantizados como inicializacion para adaptar el modelo a dominios concretos, dado que la licencia Apache 2.0 permite modificacion y uso comercial.
- Evaluacion de precision en aceleradores: comparar la variante bfp4 (KL 0.05152) y bfp8 (KL 0.00133) frente a BF16 para decidir que formato cumple el umbral de calidad de una aplicacion concreta.
- Investigacion en cuantizacion BFP: emplear el repositorio y los scripts pack_tensix.py y verify_grid.py como referencia reproducible para estudiar el impacto de block floating point en un transformer de 7B.
- Prototipado de pipelines de texto en entornos con NPU: integrar el modelo en flujos de completado de texto (resumen extractivo, generacion de borradores) donde no se requiere seguir instrucciones.
- Benchmarking de hardware: medir throughput y latencia de un modelo 7B en Tensix frente a alternativas en GPU, usando las dos variantes como puntos de comparacion de coste y calidad.
- Base para destilacion o generacion de datos sinteticos: al ser un modelo preentrenado con licencia permisiva, puede emplearse para producir texto de dominio que alimente etapas posteriores de entrenamiento.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). El unico dato de rendimiento es la divergencia KL frente a BF16:

| Variante | Formatos | Tamano empaquetado (GB) | KL media frente a BF16 |
|---|---|---|---|
| bfp4 | MLP bfloat4_b; atencion bfloat8_b; resto bf16 | 6,262 | 0,05152 |
| bfp8 | Atencion y MLP bfloat8_b; resto bf16 | 9,114 | 0,00133 |
| BF16 (Qwen/Qwen2.5-7B) | - | 15,23 | 0 |
| Q4_K_M (llama.cpp) | - | 4,683 | 0,03655 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido tradicional; el modelo esta pensado para memoria DRAM de NPU Tensix. Como referencia de tamano, bfp4 ocupa 6,262 GB empaquetados y bfp8 9,114 GB, frente a 15,23 GB en BF16.
- GPU recomendadas: no disponible; el destino es hardware Tenstorrent Tensix, no GPU.
- Compatibilidad con GPU de consumo: no es el objetivo del repositorio; los pesos estan empaquetados para ttnn y no se distribuyen en GGUF.
- Opciones de despliegue: tt-metal v0.81.1 con ttnn y tt-transformers (con `--use_hf_rope`); scripts pack_tensix.py y verify_grid.py incluidos. La carga via transformers con `dtype="bfloat16"` se documenta como ejemplo, pero el empaquetado real es para Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / destino | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tensix-BFP4-MLP | 7,62 B | no disponible | safetensors BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (188 descargas) |
| Qwen/Qwen2.5-7B (base) | 7,62 B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B cuantizado Q4_K_M (llama.cpp) | 7,62 B | no disponible | GGUF para CPU/GPU | Apache 2.0 | Ecosistema llama.cpp |

La comparativa directa con otras cuantizaciones para NPU no esta disponible en la informacion proporcionada. Frente a Q4_K_M, la variante bfp4 ocupa mas espacio (6,262 GB frente a 4,683 GB) y presenta mayor KL (0,05152 frente a 0,03655), pero esta optimizada para el silicio Tensix en lugar de para llama.cpp.

## Limitaciones y advertencias

- Es un modelo preentrenado: no sigue instrucciones ni mantiene formato conversacional; el tokenizer conserva la plantilla de chat del modelo base, pero el modelo no esta ajustado para ello.
- La variante bfp4 introduce una degradacion medible (KL 0,05152), notablemente superior a bfp8 (0,00133); para tareas sensibles a la precision conviene usar bfp8 o BF16.
- Los metadatos declaran solo ingles; el soporte multilingue no esta garantizado aunque la evaluacion incluya coreano.
- Riesgo de alucinacion inherente al modelo base, no mitigado por la cuantizacion.
- Dependencia estricta de versiones: tt-metal v0.81.1 y `--use_hf_rope`; otras versiones pueden romper la carga de pesos.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de cambios (NOTICE) y la atribucion a Xylolabs y al equipo Qwen.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput, lo que dificulta estimar el rendimiento en produccion sin pruebas propias.
- El repositorio tiene un volumen de descargas bajo (188) y cero likes, lo que reduce la validacion comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
