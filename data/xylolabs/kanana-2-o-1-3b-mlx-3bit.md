# Xylolabs/kanana-2-o-1.3b-MLX-3bit

## Resumen

`Xylolabs/kanana-2-o-1.3b-MLX-3bit` es una cuantizacion de 3 bits en formato MLX del modelo `kakaocorp/kanana-2-o-1.3b` de Kakao, un modelo omnimodal compacto de aproximadamente 1,53B parametros totales que entiende texto, imagen y audio y responde en texto. Esta version concreta es una conversion solo de texto pensada para Apple Silicon, con un peso de repositorio de 0,84 GB y menos de 4,5 bits por peso (bpw).

El modelo base combina el LLM `kanana-2-1.3b-instruct` (1,29B) con dos encoders diminutos: `kanana-2-vision-encoder-tiny` (98,7M) y `kanana-2-audio-encoder-tiny` (122M), mas sus proyectores. La cuantizacion de Xylolabs conserva unicamente la parte de texto, lo que reduce drasticamente el peso a cambio de perder las capacidades de vision y audio del original.

Su relevancia practica es clara: permite ejecutar un modelo conversacional coreano-ingles en Macs de 8 GB o mas de memoria unificada con contextos de 32K o superiores, a costa de una perdida de calidad medible (79,49% de acuerdo top-1 en WikiText-2 frente a BF16) que lo situa en un rango util para prototipado y entornos con memoria muy limitada, no para produccion de alta fidelidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LLM `kanana-2-1.3b-instruct` en el base; la cuantizacion MLX conserva solo el decodificador de texto) |
| Parametros totales | No disponible para esta cuantizacion. El modelo base declara ~1,53B totales (1,29B LLM + 98,7M vision + 6,8M proyector vision + 122M audio + 11M proyector audio). El recuento del repo no esta verificado y no debe inferirse de el |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita. La model card indica que cabe en Macs Apple Silicon de 8 GB+ con contexto de 32K+ |
| Tipos de cuantizacion | 3-bit MLX (`g64` en proyecciones del decodificador de texto; 8-bit `g64` en `embed_tokens` y `lm_head`; normas en BF16). Menos de 4,5 bpw |
| Idiomas soportados | Coreano (`ko`) e ingles (`en`). Las etiquetas del repo incluyen tambien arabe (`ar`), aunque la model card solo declara `ko` y `en` |
| Licencia | `kanana-open-license` (Kanana Open License Agreement) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`, `mlx-lm >= 0.31.3`) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre el decodificador de texto del modelo `kanana-2-1.3b-instruct`, un transformer denso. El paquete usa cuantizacion ponderada de 3 bits con agrupacion `g64` (grupos de 64 pesos) en las proyecciones del decodificador, mientras que la matriz de embeddings y la cabeza de salida (`lm_head`) se mantienen en 8 bits con la misma agrupacion y las capas de normalizacion permanecen en BF16. Esta mezcla de precisiones es la que permite bajar de 4,5 bpw sin degradar por completo la calidad.

No hay informacion detallada en la model card de esta cuantizacion sobre datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO). La model card original de Kakao describe el componente de audio y que el modelo realiza transcripcion con multiples hablantes de hasta 7 personas y hasta 20 minutos, pero no especifica el proceso de entrenamiento. Tampoco se documenta en la informacion disponible ninguna innovacion tecnica mas alla de la propia cuantizacion. El modelo base cuenta con una variante `w4a16` y con un draft model (`kanana-2-o-1.3b-dflash2`, ~259M) para decodificacion especulativa, aunque la cuantizacion MLX no indica si es compatible con ese draft.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento general y respuesta a preguntas de tipo chat.
- Capacidad de tool calling (function calling) mediante la interfaz estandar `tools` de OpenAI, segun la model card del modelo base.
- La cuantizacion MLX hereda el decodificador de texto, pero la model card describe el modelo cuantizado como "text-only", por lo que las capacidades de vision, audio y transcripcion del base no estan disponibles en esta version.
- Capacidad de agentes y razonamiento multi-paso: no documentada explicitamente; depende de lo que soporte el LLM `kanana-2-1.3b-instruct`.
- Capacidades multilingues limitadas a coreano e ingles (con `ar` en las etiquetas pero no confirmado en la card).
- Capacidad especial: la cuantizacion permite ejecucion local en Mac Apple Silicon con `mlx-lm`, ideal para prototipado rapido y memoria reducida.

## Casos de uso

- Prototipado en Mac con poca memoria: ejecucion de un chat coreano-ingles en un Mac de 8 GB con `mlx_lm.generate`, util para probar prompts y flujos conversacionales sin GPU.
- Asistente conversacional offline en escritorio: integracion en aplicaciones nativas de macOS que necesitan generacion de texto local sin conexion, usando 0,84 GB de peso.
- Generacion de codigo o texto en pipelines de desarrollo local: el modelo acoplado a `mlx-lm` puede responder preguntas tecnicas en coreano o ingles durante sesiones de programacion, aunque la calidad reducida lo limita a borradores.
- Pruebas de tool calling en entornos locales: mediante la interfaz `tools` de OpenAI, se pueden validar flujos de function calling con el modelo cuantizado antes de moverlos a una version mayor o al base completo.
- Educacion y demos: por su tamano reducido, es adecuado para talleres o demostraciones de cuantizacion y despliegue local en Apple Silicon.
- Traduccion basica coreano-ingles de texto: uso puntual en aplicaciones de escritorio con requisitos de privacidad y memoria estrictos.
- Experimentos de evaluacion de cuantizacion: comparar la degradacion de 3 bits frente a las versiones 4, 6 y 8 bits publicadas por el mismo autor usando los datos de la tabla de accuracy.

## Benchmarks y rendimiento

La model card publica metricas de accuracy medidos en `mlx-lm 0.31.3` frente a BF16 (que obtiene 6/7 respuestas correctas). Se reproducen a continuacion solo los datos disponibles:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repo pesa 0,84 GB, por lo que la inferencia en Apple Silicon requiere alrededor de 1 GB adicional de memoria unificada. La model card afirma que cabe en cualquier Mac de 8 GB o mas con contexto de 32K+.
- GPU recomendadas: no aplica a GPUs discretas; la libreria `mlx` esta pensada para Apple Silicon (M1 en adelante). No hay datos de despliegue en CUDA.
- Cabe en GPU consumer: si, en equipos Apple Silicon con 8 GB o mas de memoria unificada.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (libreria declarada). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion disponible solo permite comparar con las otras cuantizaciones del mismo autor sobre el mismo modelo base:

| Modelo | Tamano | Calidad (WikiText-2 top-1) | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Xylolabs MLX 8-bit | 1,58 GB | 97,51% | kanana-open-license | Hugging Face |
| Xylolabs MLX 6-bit | 1,27 GB | 96,49% | kanana-open-license | Hugging Face |
| Xylolabs MLX 4-bit | 0,98 GB | 90,06% | kanana-open-license | Hugging Face |
| Xylolabs MLX 3-bit (este) | 0,84 GB | 79,49% | kanana-open-license | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la cuantizacion elimina las capacidades de vision y audio del modelo base, que son su rasgo diferenciador.
- Degradacion de calidad notable: el acuerdo top-1 frente a BF16 cae al 79,49% en WikiText-2 y al 80,83% en chat; la divergencia KL es 0,152931 frente a 0,001099 del 8-bit. No es apto para produccion sensible a la fidelidad.
- Riesgo de alucinacion: no se documenta en la model card; en modelos de 1,3B y con esta cuantizacion el riesgo es relevante y debe validarse con pruebas propias.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitacion de contexto: no se especifica el contexto maximo; la referencia a 32K+ proviene de una afirmacion de la card que no esta cuantificada.
- Idiomas: la card declara `ko` y `en`; las etiquetas del repo incluyen `ar` sin datos que lo respalden.
- Licencia: `kanana-open-license` con terminos propios; debe revisarse el archivo `LICENSE` y `NOTICE` antes de uso comercial. No se dispone de resumen de restricciones.
- Entorno: requiere `mlx-lm >= 0.31.3` y Apple Silicon; no hay soporte documentado para CUDA ni para otros runtimes.
- El recuento de parametros del repo esta marcado como no verificado; no deben inferirse tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Vision encoder: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Audio encoder: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Variante w4a16: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/w4a16
- Revisions del base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- Blog de Kakao: https://tech.kakao.com/posts/853
- Cuantizaciones del autor: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit , https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados en tags: arxiv:2605.27984, arxiv:2604.19782
