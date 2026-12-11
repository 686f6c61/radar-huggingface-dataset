# ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s123

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-chem-s123` es un ajuste fino (fine-tuning) del conocido Qwen2.5-1.5B-Instruct, desarrollado por el usuario ronke21. Se trata de una variante experimental orientada a la mitigacion del olvido catastrofico (catastrophic forgetting) mediante una tecnica denominada RLCL, aplicada sobre el modelo base conversacional de Qwen. El sufijo "chem" sugiere un ajuste orientado a dominio quimico, aunque no se detalla la composicion del dataset en la informacion disponible.

El modelo conserva la arquitectura transformer decoder-only del Qwen2.5-1.5B-Instruct original, con 1.543.714.304 parametros reales confirmados en los pesos safetensors. El ajuste se ha realizado mediante LoRA y posteriormente se han fusionado los pesos (lora-merged), por lo que se distribuye como un modelo denso completo listo para inferencia estandar con transformers.

Su relevancia es principalmente de investigacion: explora como preservar capacidades generales del modelo base mientras se especializa en un dominio concreto. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face. Las descargas son muy reducidas (4) y no cuenta con likes, lo que indica que es un artefacto de investigacion mas que un modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-1.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, cuantizable a GGUF/AWQ por herramientas externas) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con 1.5B parametros y atencion por grupos (GQA) propia de la familia Qwen2.5. Sobre esta base se ha aplicado un ajuste fino supervisado orientado a un dominio quimico ("chem"), implementado mediante LoRA y posteriormente fusionado en los pesos finales (tag `lora-merged`). El tag `rlcl` y `forgetting` indica que la metodologia busca reducir el olvido catastrofico de las capacidades originales durante el ajuste.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO adicionales. Tampoco se detalla la innovacion tecnica concreta de RLCL mas alla de su proposito declarado de mitigar el olvido.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat.
- Especializacion probable en dominio quimico (por el sufijo "chem"), aunque no se documenta el alcance exacto.
- Soporte de tool calling y function calling: no confirmado en esta variante.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles (el base Qwen2.5 soporta multiples idiomas, pero no se confirma su preservacion tras el ajuste).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion sobre olvido catastrofico: utilizar el modelo como caso de estudio para comparar la retencion de capacidades generales frente al Qwen2.5-1.5B-Instruct original en tareas estandar.
- Experimentos de ajuste de dominio en quimica: emplear el modelo como punto de partida para evaluar respuestas en consultas quimicas simples, siempre validando contra fuentes expertas.
- Prototipado de asistentes conversacionales ligeros: desplegar en entornos de bajo recursos (1.5B parametros) para pruebas de concepto de chatbots con contexto quimico.
- Evaluacion de pipelines de fusion LoRA: servir como referencia para validar tecnicas de merge de adaptadores y su impacto en la calidad final.
- Generacion de texto asistida en laboratorio (con supervision): apoyo a la redaccion de descripciones tecnicas o resumenes de procedimientos, con revision humana obligatoria.
- Benchmarking de tecnicas de mitigacion de forgetting: comparar curvas de rendimiento en tareas generales antes y despues del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo de pesos, mas overhead de activaciones y cache KV (estimacion practica de 4-6 GB).
- VRAM estimada en cuantizacion 8 bits: en torno a 1,6-2 GB de pesos.
- VRAM estimada en cuantizacion 4 bits (GGUF Q4): en torno a 1-1,5 GB de pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) puede ejecutarlo con holgura; A100/H100 no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers, vLLM, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), TGI (tag text-generation-inference presente).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-chem-s123 | 1,54B | no disponible | no disponible | Gated en HF |
| Qwen/Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens (segun model card oficial) | Apache 2.0 | Publico en HF |
| Qwen/Qwen2.5-1.5B | 1,54B | 32.768 tokens (segun model card oficial) | Apache 2.0 | Publico en HF |
| Llama-3.2-1B-Instruct | 1,24B | 128.000 tokens (segun model card oficial) | Llama 3.2 Community License | Publico en HF |

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; hay que contactar con el autor o revisar las condiciones del acceso gated.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita su uso en pipelines automatizados sin gestion de credenciales.
- Modelo de investigacion con muy baja adopcion (4 descargas, 0 likes): no hay evidencia de validacion externa.
- Riesgo de alucinacion elevado, especialmente en dominio quimico, donde errores factuales pueden ser graves.
- No se documenta la preservacion de capacidades multilingues ni de tool calling tras el ajuste.
- Contexto maximo no confirmado: asumir el del base (32k) sin garantia de que el ajuste lo respete.
- El objetivo declarado de mitigar el olvido no esta respaldado por benchmarks publicados.
- Uso en produccion desaconsejado sin evaluacion previa contra el modelo base en las tareas objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
