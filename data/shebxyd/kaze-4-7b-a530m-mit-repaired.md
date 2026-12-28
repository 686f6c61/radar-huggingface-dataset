# shebxyd/Kaze-4.7B-A530M-MIT-Repaired

## Resumen
Kaze-4.7B-A530M-MIT-Repaired es un modelo de lenguaje de tipo mezcla de expertos (MoE) disperso desarrollado por el usuario shebxyd, publicado en Hugging Face bajo licencia MIT. Se trata de una version reparada y reentrenada del checkpoint `shebxyd/Kaze-4.7B-A530M-MIT`, orientada a un uso en entornos de recursos limitados ("edge") y con soporte para espanol e ingles. El modelo parte de la arquitectura `qwen2_moe` y cuenta con 4.725.196.288 parametros totales en los pesos, de los cuales 530 millones corresponden a parametros activos segun la nomenclatura del propio identificador.

La relevancia de esta version radica en que corrige defectos estructurales del modelo base: reactiva 92 tensores que estaban a cero (incluidos los 69 sesgos QKV y las 23 compuertas `shared_expert_gate`), anade un `generation_config.json` y repara la plantilla de chat para conversaciones multi-turno. Tras una epoca de SFT completo en BF16 sobre 61.255 conversaciones (28,86 millones de tokens), la perdida de validacion baja de 4,4367 a 2,5761 y la perplejidad de 84,5 a 13,15.

Por su naturaleza experimental, el modelo resulta interesante como caso de estudio de reparacion de checkpoints MoE colapsados, pero no esta pensado para aplicaciones de produccion que requieran conocimiento factual solido.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | `qwen2_moe` (transformer con mezcla de expertos dispersa) |
| Parametros totales | 4.725.196.288 (4,7B) |
| Parametros activos | 530 millones (segun el identificador del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (20 cuantizaciones con `imatrix`, disponibles en `shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF`) |
| Idiomas soportados | Espanol (es), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 9,5 GB); GGUF en version cuantizada |

## Arquitectura y entrenamiento
El modelo emplea la arquitectura `qwen2_moe`, un transformer con mezcla de expertos dispersa. La version reparada se obtiene del checkpoint base `shebxyd/Kaze-4.7B-A530M-MIT`, preentrenado desde cero por el autor, y se somete a una epoca de SFT de parametros completos en precision BF16 con `router_aux_loss_coef=0,01` para estabilizar el enrutado. La reparacion reactiva los 92 tensores que estaban a cero en el modelo base, lo que devuelve la actividad a los 69 sesgos QKV y a las 23 compuertas `shared_expert_gate`, y anade un `generation_config.json` con `bos_token_id=1`, `eos_token_id=0`, `pad_token_id=2`, `temperature=0,6`, `top_p=0,9` y `repetition_penalty=1,08`. Tambien se corrige la plantilla de chat para insertar los tokens de sistema y el salto de linea entre `<|endoftext|>` y el siguiente `<|user|>` en conversaciones multi-turno.

Los datos de reentrenamiento ascienden a 61.255 conversaciones destiladas y filtradas (28,86 millones de tokens), con contenido en espanol, ingles, codigo, matematicas y conversaciones multi-turno. La perdida se calcula unicamente sobre las respuestas del asistente y el token `<|endoftext|>`. No se ha realizado RLHF ni DPO; la adaptacion se limita a una epoca de SFT sobre el checkpoint base.

## Capacidades
- Generacion de texto general en espanol e ingles.
- Razonamiento basico y conversacion multi-turno gracias a la plantilla de chat corregida.
- Generacion de codigo y resolucion de problemas matematicos simples, aunque con fiabilidad limitada.
- Capacidad de seguir instrucciones y mantener el formato de rol, con cero fugas de etiquetas de rol en decodificacion greedy segun la model card.
- Soporte de enrutado MoE con compuertas de experto compartido activadas.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso
- Experimentacion academica con modelos MoE de bajo coste: el modelo permite estudiar el efecto de reactivar tensores colapsados y del enrutado auxiliar en un MoE de 4,7B con 530M activos, util como reproducion de laboratorio.
- Prototipado de asistentes conversacionales en espanol: la plantilla multi-turno reparada y la ventana de contexto (no documentada) permiten mantener conversaciones de varios turnos en fases de prueba, siempre que no se requieran respuestas factuales precisas.
- Generacion de codigo en entornos de desarrollo con GPU de gama media: al tener solo 530M de parametros activos, la variante GGUF cuantizada permite inferencia local con `llama.cpp` y un coste de memoria reducido, adecuada para autocompletado y borradores.
- Aplicaciones edu­cativas de bajo presupuesto: un modelo de 4,7B con licencia MIT y pesos en safetensors y GGUF puede desplegarse en portatiles o servidores modestos para ejercicios de fine-tuning o de cuantizacion.
- Evaluacion de tecnicas de cuantizacion: las 20 variantes GGUF con `imatrix` publicadas por el autor facilitan comparar perdidas de perplejidad entre cuantizaciones sobre un mismo checkpoint.
- Pruebas de investigacion sobre estabilidad de EOS y decodificacion: la baja tasa de parada `EOS` (30 % en greedy) documentada convierte al modelo en un caso interesante para estudiar estrategias de `stop` y penalizaciones de repeticion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta metricas internas de validacion antes y despues de la reparacion:

| Metrica | Base | Reparado |
|---|---:|---:|
| Validation Loss (600 ejemplos) | 4,4367 | 2,5761 |
| Validation PPL | 84,5 | 13,15 |
| PPL referencia ES | 23,08 | 25,0 |
| PPL referencia CODE | 32,53 | 19,63 |
| PPL referencia MATH | 221,83 | 98,96 |
| Tensores en cero | 92 | 0 |
| Sesgos QKV activos | 0 / 69 | 69 / 69 |
| Capas MoE colapsadas | 0 | 0 |
| Fugas de etiquetas de rol (greedy) | 0 | 0 |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: alrededor de 9,5 GB de pesos mas memoria de contexto y de activaciones (dependiente de la longitud de contexto, no documentada).
- Para las variantes GGUF cuantizadas (Q4_K_M, Q5_K_M, Q8_0, etc.) el consumo se reduce aproximadamente entre 3 y 6 GB de VRAM, segun cuantizacion.
- GPU recomendadas: una RTX 3090 o RTX 4090 (24 GB) es suficiente para BF16; una RTX 3060 (12 GB) o incluso GPU integradas pueden ejecutar las cuantizaciones GGUF mas bajas.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en cuantizacion 4-5 bits, y en 24 GB o mas sin cuantizar.
- Opciones de despliegue: `llama.cpp` (soportado con `output.weight` explicito en las GGUF), Ollama a partir de las GGUF, y `transformers` para inferencia en BF16. LiteRT-LM no soporta aun `qwen2_moe` con `litert-torch` (`export_hf` carece de `ModelExtension` nativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Estado |
|---|---:|---:|---|---|---|
| Kaze-4.7B-A530M-MIT-Repaired | 4,7B | 530M | no disponible | MIT | publicado |
| Qwen1.5-MoE-A2.7B | 14,3B | 2,7B | 32K | Apache 2.0 | publicado |
| Qwen2-7B | 7,6B | 7,6B (denso) | 128K | Apache 2.0 | publicado |
| Kaze-4.7B-A530M-MIT (base) | 4,7B | 530M | no disponible | MIT | publicado (con 92 tensores a cero) |

La comparativa directa con Qwen1.5-MoE-A2.7B o Qwen2-7B no es del todo equivalente en calidad porque Kaze solo ha recibido 28,86 millones de tokens de SFT sobre un preentrenamiento propio no documentado en detalle, mientras que los modelos Qwen han pasado por preentrenamiento con billones de tokens y alineamiento posterior. No hay datos de benchmarks comparativos en la informacion disponible.

## Limitaciones y advertencias
- Solo se ha aplicado una epoca de SFT (28,86 millones de tokens); el propio autor recomienda una fase de continual pretraining con cientos de millones o miles de millones de tokens para obtener conocimiento solido.
- Persisten errores factuales y aritmeticos en las respuestas.
- Baja tasa de parada `EOS` en decodificacion greedy (30 %), lo que puede provocar generaciones demasiado largas o repetitivas si no se aplican estrategias de `stop` adicionales.
- El modelo solo cubre espanol e ingles; no se documenta multilingue adicional.
- La ventana de contexto no esta publicada, lo que dificulta dimensionar despliegues con conversaciones largas.
- La licencia MIT permite uso comercial, pero la calidad actual del modelo desaconseja su uso en produccion sin validacion exhaustiva por tarea.
- Al ser un checkpoint experimental con apenas difusion (0 descargas, 0 likes en el momento de la consulta), no existen reportes independientes de robustez ni de seguridad frente a sesgos.

## Enlaces
- Repositorio del modelo: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired
- Modelo base: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT
- Versiones GGUF: https://huggingface.co/shebxyd/Kaze-4.7B-A530M-MIT-Repaired-GGUF
