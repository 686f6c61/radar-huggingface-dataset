# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF es un modelo de generacion de texto especializado en rellenar huecos (fill-in-the-middle, FIM) en documentos Markdown en ingles. Lo desarrolla OpenInline como adaptacion experimental (v0.1.0-rc1) del modelo base Qwen2.5-Coder-1.5B Base, mediante un adaptador LoRA fusionado en FP32 y posteriormente cuantizado a GGUF. Su proposito es asistir a editores de texto tipo FIM: dado un contexto a izquierda y derecha del cursor, sugiere la insercion que falta.

El modelo tiene 1.543.714.304 parametros (aproximadamente 1,5 mil millones) y se distribuye en dos variantes GGUF para llama.cpp: Q8_0 (1,65 GB) y Q4_K_M (986 MB), cada una con tokenizador incluido. La arquitectura subyacente es la de Qwen2.5-Coder-1.5B, un transformer denso, aunque la model card no detalla la longitud de contexto ni la composicion exacta del dataset de preentrenamiento.

Su relevancia radica en que aborda una tarea muy concreta (autocompletado de documentacion tecnica) con un modelo pequeno que cabe en GPU de consumo, y publica una evaluacion honesta que expone sus limitaciones: el modelo casi siempre intenta completar aunque falte evidencia, por lo que no es fiable para insercion automatica sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-Coder-1.5B Base), con adaptador LoRA fusionado |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (tambien existen BF16, MLX-8bit y MLX-4bit en otros repos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el repo BF16; MLX en los repos MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base y aplica un adaptador LoRA de rango 16 y alpha 32 sobre siete proyecciones de atencion y feed-forward en cada una de las 28 capas, con 18.464.768 parametros entrenables. El adaptador se fusiono en FP32 sobre el modelo base y el resultado se redondeo a BF16; despues se convirtio a GGUF BF16 y se cuantizo por separado a Q8_0 y Q4_K_M.

El entrenamiento (receta R5, semilla 702) uso entropia cruzada sobre tokens de completado. Hasta la actualizacion 52 de 104, el optimizador vio 4.120 ejemplos con 29.040 tokens supervisados, compuestos por 2.444 inserciones naturales, 1.451 respuestas autorales y 225 paradas inmediatas. Se eligio el paso 52 por rendimiento en un panel de desarrollo de 120 prompts, ya que el paso 104 tenia menor perdida de validacion pero menos sugerencias utiles. Los datos provienen de los datasets OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions, con 942 ejemplos autorales revisados en el calendario completo. No se menciona RLHF ni DPO.

## Capacidades

- Relleno de huecos (fill-in-the-middle) en documentos Markdown en ingles usando los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`).
- Generacion de texto en modo completado, sin formato de chat (la model card indica explicitamente omitir el formato conversacional).
- Inserciones cortas: la evaluacion usa decodificacion codiciosa (temperatura 0) con limite de 24 tokens.
- Capacidad de devolver una respuesta vacia (parada inmediata) cuando no hay evidencia, aunque en la practica rara vez lo hace.
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Autocompletado en editores Markdown tipo OpenInline: el modelo recibe el texto antes y despues del cursor y sugiere la insercion; es adecuado porque se entreno especificamente con marcadores FIM sobre documentos tecnicos en ingles.
- Redaccion asistida de README y notas tecnicas: permite completar frases o fragmentos en documentacion existente con revision humana obligatoria, dado que el modelo tiende a inventar cuando falta evidencia.
- Borradores de comandos y rutas en documentacion: en el ejemplo de la model card completa rutas como `var/snapshots/` a partir del contexto; util para plantillas repetitivas siempre que se validen los valores.
- Integracion en pipelines de documentacion con revision: puede generar sugerencias que un revisor humano acepta o descarta, gracias a su tamano reducido (986 MB en Q4_K_M) que permite ejecutarlo en local.
- Prototipado de asistentes de escritura offline: al ser GGUF y funcionar con llama.cpp sin conexion, sirve para entornos sin acceso a red o con requisitos de privacidad.
- Evaluacion comparativa de tecnicas FIM: el modelo publica metricas detalladas (45/108 base frente a 54/108 Q8_0) que lo convierten en referencia para investigar adaptadores LoRA aplicados a completado de Markdown.

## Benchmarks y rendimiento

La model card publica una evaluacion de escritura sobre 72 documentos en ingles ausentes de las recetas de entrenamiento y validacion R5, mas 36 prompts nuevos (108 en total), con revision por un evaluador de IA:

| Modelo | Huecos naturales /72 | Huecos autorales /36 | Utiles total /108 | Errores factuales /108 |
|---|---:|---:|---:|---:|
| Base (MLX Q8) | 28 | 17 | 45 | 25 |
| Q8_0 | 35 | 19 | 54 | 25 |
| Q4_K_M | 33 | 20 | 53 | 26 |

En una comprobacion separada con 18 briefs ficticios con evidencia ausente o contradictoria (donde lo correcto era callar):

| Modelo | Casos sin resolver con texto ofrecido | Respuestas soportadas acertadas |
|---|---:|---:|
| Q8_0 | 72/72 | 101/216 |
| Q4_K_M | 71/72 | 87/216 |

El adaptador de 1.5B gano 15 y perdio 8 sugerencias utiles frente al base sin adaptar (p exacto pareado = 0,21). El adaptador de 7B obtuvo 69/108 en el mismo panel.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,65 GB para Q8_0 y 986 MB para Q4_K_M en pesos, mas overhead de contexto y runtime de llama.cpp.
- Cabe en GPU de consumo: si, en cualquier GPU con 2-4 GB de VRAM libre (por ejemplo GTX 1650, RTX 3050, RTX 4060, Apple Silicon via MLX).
- GPU de datacenter: no requiere A100 ni H100; es innecesario para este tamano.
- Opciones de despliegue: llama.cpp (llama-completion), Ollama, y variantes MLX en Apple Silicon; el repo incluye tokenizador en cada archivo GGUF.
- Latencia y throughput: no disponibles de forma numerica; la evaluacion se hizo con decodificacion codiciosa y limite de 24 tokens, lo que sugiere respuestas muy cortas y baja latencia esperada.
- Nota: aplicar el LoRA solo al modelo base original de 1.5B; aplicarlo a un modelo fusionado duplica la actualizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline 1.5B Markdown FIM (GGUF) | 1,54B | No disponible | 54/108 (Q8_0) | Apache 2.0 | GGUF, BF16, MLX, LoRA |
| Qwen2.5-Coder-1.5B Base | 1,54B | No disponible en esta ficha | 45/108 (MLX Q8) | Apache 2.0 | Hugging Face |
| OpenInline 7B Markdown FIM (LoRA) | 7B (base) | No disponible | 69/108 | Apache 2.0 | LoRA en Hugging Face |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de otros modelos FIM de terceros.

## Limitaciones y advertencias

- Riesgo alto de alucinacion: en 72/72 casos sin resolver el Q8_0 ofrecio texto igualmente; no es fiable para extraccion factual ni resolucion de conflictos.
- No apto para insercion automatica: la model card recomienda mantener desactivada la insercion automatica y revisar cada sugerencia.
- Sesgos y errores: se documenta un caso en desarrollo donde el adaptador sugirio borrar una carpeta compartida cuando solo se queria eliminar un acceso directo.
- Idiomas: solo ingles; no hay soporte declarado para castellano ni otros idiomas.
- Formato: requiere marcadores FIM nativos de Qwen y decodificacion codiciosa; no usar formato de chat.
- Repeticiones: incluso respuestas de 24 tokens pueden entrar en bucles de digitos; se recomienda rechazar secuencias largas del mismo digito y salidas que dupliquen el sufijo.
- Estado experimental: version v0.1.0-rc1, sin descargas ni likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-Coder tiene su propia licencia que conviene verificar.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Modelo base BF16: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- MLX 8-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- MLX 4-bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- LoRA 7B: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.1.0-rc1
- Modelo base Qwen2.5-Coder-1.5B: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline
- Repositorio de entrenamiento: https://github.com/OpenInline/training
