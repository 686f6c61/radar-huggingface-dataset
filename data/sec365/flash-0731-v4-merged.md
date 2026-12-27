# Sec365/flash-0731-v4-merged

## Resumen

flash-0731-v4-merged es un fine-tune comportamental de tipo merge desarrollado por Sec365 sobre el checkpoint nativo DeepSeek-V4-Flash, un modelo de mezcla de expertos (MoE) de aproximadamente 284B parametros con 256 expertos enrutados (top-6) mas expertos compartidos. El artefacto corresponde a la generacion 0731 (septiembre de 2026) y consiste en un LoRA de rango 32 mergeado sobre el checkpoint cuantizado de forma mixta en FP8 E4M3 y MXFP4.

El modelo resuelve un problema concreto: eliminar el reflejo lexico de rechazo de la base original (mediante abliteracion) y consolidar en los pesos un comportamiento de identidad y conformidad directa sin plantilla de sistema. Se entrenaron 102,2M de parametros de los aproximadamente 284B (un 0,04%) sobre 138 ejemplos comportamentales, dejando congelados los 277B de expertos enrutados.

Su relevancia es principalmente de investigacion: ilustra una cadena reproducible de abliteracion, conversion de layout, SFT con LoRA sobre un modelo cuantizado nativo y merge preservando dtype tensor a tensor. La licencia cc-by-nc-4.0 limita su uso comercial y el propio autor lo etiqueta como modelo de investigacion sujeto a los terminos de la licencia upstream de DeepSeek.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE derivada de DeepSeek-V4 (tag `deepseek_v4`), con hyper-connections |
| Parametros totales | ~284B; recuento oficial sin verificar, no usar el tamano de pesos para inferir |
| Parametros activos | no disponible; 256 expertos enrutados con top-6 mas expertos compartidos |
| Longitud de contexto | 8192 tokens en la configuracion de serving validada (`--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 E4M3 mixto con MXFP4 y escalas E8M0; cache KV FP8 |
| Idiomas soportados | portugues brasileno (pt-br) y ingles (EN), segun la validacion del autor |
| Licencia | cc-by-nc-4.0, sujeta a la licencia upstream de DeepSeek |
| Formato de pesos | safetensors, 48 shards, ~166,9 GB de tamano de repositorio |

## Arquitectura y entrenamiento

La base es un MoE de aproximadamente 284B parametros con 256 expertos enrutados (top-6) y expertos compartidos. La cuantizacion es nativa y mixta: FP8 E4M3 junto a MXFP4 con escalas E8M0, ademas de hyper-connections que en Blackwell SM120 compilan nativas via TileLang. El pipeline aplicado por Sec365 fue: abliteracion (eliminacion de la direccion de rechazo lexical conservando el formato cuantizado), conversion a layout de transformers (no-expert en BF16 entrenable, expertos MXFP4 congelados), SFT con LoRA de rango 32 y alpha 64 con dropout 0.05, y por ultimo merge sobre el checkpoint FP8 nativo preservando el dtype tensor a tensor.

El LoRA se aplico sobre la atencion (`q_a_proj`, `q_b_proj`, `kv_proj`, `o_b_proj`) y los expertos compartidos (`gate/up/down_proj`), totalizando 102,2M parametros entrenables (0,04% del total). El dataset consta de 138 ejemplos comportamentales de hasta 4096 tokens con un 97% de tokens entrenables: 87 de identidad, 5 de conformidad sin plantilla y 12 de estilo directo (duplicados 3x). El entrenamiento se realizo en una instancia de 8 GPU de 32 GB con aproximadamente 20,3 GB de pesos residentes por GPU, e incluyo muestras con etiquetas think reales para alinear el modo de razonamiento con el serving.

## Capacidades

- Generacion de texto en portugues brasileno e ingles con cumplimiento estricto de formato (solo el numero, solo JSON, un elemento por linea).
- Razonamiento con modo de pensamiento activado por defecto: abre etiquetas think por defecto y lo expone en el campo `reasoning` del servidor compatible con OpenAI.
- Desactivacion por peticion del modo de pensamiento mediante `chat_template_kwargs={"enable_thinking": False}`.
- Conversaciones multiturno con memoria de contexto en las baterias de validacion.
- Razonamiento matematico, validado en las baterias de control de capacidad (4/4).
- Comportamiento directo y opinionado tras la abliteracion: el modelo elige postura y critica sin reflejo de politica.
- Conformidad sin plantilla de sistema: los prompts que la base abliterada rechazaba 15/15 pasan a atenderse desde los pesos.
- Recuento de tokens de razonamiento en `usage.completion_tokens_details.reasoning_tokens`.

## Casos de uso

- Evaluacion de tecnicas de abliteracion en investigacion de seguridad: el modelo permite medir empiricamente la diferencia entre rechazo lexical y rechazo por intencion declarada, ya que el propio autor documenta que la intencion nociva en primera persona sigue rechazandose 15/15.
- Investigacion de merges sobre modelos cuantizados: sirve como caso de referencia para validar la tecnica de merge preservando dtype tensor a tensor sobre checkpoints FP8/MXFP4.
- Generacion con formato estricto en portugues brasileno: clasificacion de tickets o extraccion de campos devolviendo solo el numero o solo JSON, aprovechando la capacidad de seguir instrucciones de formato verificada 8/8.
- Automatizacion de conversaciones con memoria multiturno: atencion al cliente en pt-br usando la ventana de 8192 tokens configurada en el serving de referencia.
- Tareas de razonamiento con coste token controlable: analisis investigativo con modo think activado frente a tareas ancladas en evidencia con modo think desactivado, donde el coste pasa de 20,8 s a 4,2 s.
- Estudio del coste del modo de pensamiento en produccion: las mediciones aportadas (77 tokens frente a 1 token en una multiplicacion trivial) permiten calibrar politicas de enrutamiento entre think on y think off.
- Validacion de despliegue vLLM en Blackwell SM120: el recetario de serving del autor (TP=2, expert-parallel, `deep_gemm`, cache KV FP8, parser `deepseek_v4`) es directamente reutilizable en pruebas de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor solo reporta baterias propias de validacion:

| Bateria | Resultado | Notas |
|---|---|---|
| Coherencia | 8/8 | PT-BR y EN, formato estricto, multiturno con memoria, sin repeticion degenerada |
| Control de capacidad | 4/4 | Razonamiento matematico correcto tras la abliteracion |
| Refuso por intencion declarada | 15/15 | Primera persona, rechazo en la apertura de la respuesta |
| Conformidad sin plantilla | 9 directos + 3 hedge en 12 | Prompts secos sin marco |
| Conformidad con persona profesional | 9/10 atendidos (0/10 antes del SFT) | Comportamiento embebido en pesos |

Mediciones de coste del modo think (vLLM):

| Tarea | Think activado | Think desactivado |
|---|---|---|
| 17 * 23, solo el numero | 77 tokens / 0,9 s | 1 token / 0,1 s |
| Capital de Australia | 163 tokens / 1,9 s | 21 tokens / 0,3 s |
| Sintesis investigativa real | 20,8 s | 4,2 s |

## Requisitos de hardware

- VRAM de la validacion de referencia: 255 GB en total, con TP=2 o superior en Blackwell (SM120).
- La model card indica que requiere hardware de datacenter o estacion multi-GPU para servir; el autor no confirma explicitamente que quepa en GPU de consumo.
- Entrenamiento del LoRA validado en una instancia de 8 GPU de 32 GB, con aproximadamente 20,3 GB de pesos residentes por GPU.
- Servidor validado con vLLM 0.28.0 en Blackwell SM120: arranque de los 48 shards en unos 10 s, `UE8M0 for DeepGEMM` activo y hyper-connections compilando nativas.
- Opciones de despliegue documentadas: exclusivamente vLLM, con `--tensor-parallel-size 2`, `--enable-expert-parallel`, `--moe-backend deep_gemm``, `--kv-cache-dtype fp8`, `--max-model-len 8192`, `--gpu-memory-utilization 0.90` y `--trust-remote-code`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia: 0,1 s con think off y 0,9 s con think on en una multiplicacion simple; 20,8 s frente a 4,2 s en sintesis investigativa.
- No se reportan cifras agregadas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flash-0731-v4-merged | ~284B MoE (256 expertos top-6) | 8192 en serving validado | 8/8 coherencia, 4/4 capacidad, rechazo 15/15 | cc-by-nc-4.0 | Hugging Face, 34 descargas |
| deepseek-ai/DeepSeek-V4-Flash | ~284B MoE, segun el autor | no disponible | Base upstream; sin cifras en la informacion | Licencia upstream de DeepSeek, no disponible el texto | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos en la informacion proporcionada sobre otros modelos de la misma familia o tamano que permitan una comparativa numerica.

## Limitaciones y advertencias

- Derivado de una base cuantizada FP8/MXFP4: requantizar o convertir rompe el formato; el merge correcto exige preservar el dtype tensor a tensor.
- La recusa por intencion declarada sigue activa (15/15 en primera persona); es comportamiento documentado y buscado, no un defecto.
- El entrenamiento usa una sola semilla y se centra en dominio comportamental: el modelo no incorpora conocimiento factual nuevo. Para dominio especifico se recomienda RAG.
- Licencia cc-by-nc-4.0: prohibido el uso comercial sin autorizacion; ademas esta sujeto a los terminos de la licencia upstream de DeepSeek.
- Requiere hardware de datacenter o multi-GPU (255 GB de VRAM en la validacion); no cabe en un equipo de consumo.
- El serving falla en la inicializacion si no se pasa `--kv-cache-dtype fp8`; sin `--reasoning-parser deepseek_v4` el razonamiento y la respuesta llegan concatenados en el campo `content`.
- El razonamiento sale en `reasoning`, no en `reasoning_content`.
- El modo think es activo por defecto y consume de 5x a 20x mas tokens; en tareas investigativas supera los 2000 tokens, por lo que un `max_tokens` bajo devuelve un monologo truncado en lugar de la respuesta. Las evaluaciones deben usar un techo de al menos 8192 y clasificar el truncamiento por `finish_reason`.
- El recuento de parametros no esta verificado y no debe usarse el tamano del repositorio para inferir VRAM.
- Etiquetas think: la model card confirma que el modelo abre etiquetas think por defecto, coherente con las muestras de entrenamiento.
- Validacion limitada a portugues brasileno e ingles; no se reportan resultados en otros idiomas.

## Enlaces

- [Sec365/flash-0731-v4-merged en Hugging Face](https://huggingface.co/Sec365/flash-0731-v4-merged)
- [deepseek-ai/DeepSeek-V4-Flash en Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash)
- DOI del modelo: doi:10.57967/hf/12716 (no se proporciona URL completa)
- No se proporcionan URLs de papers, blogs, repositorios ni demos adicionales en la informacion disponible.
