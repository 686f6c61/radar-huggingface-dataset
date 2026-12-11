# puihl481723/minicpm5-2b-token-efficient

## Resumen

MiniCPM5-2B Token Efficient es un ajuste fino mediante LoRA sobre MiniCPM5-2B, un modelo de lenguaje de 2.516.756.480 parametros (aproximadamente 2,5 mil millones) desarrollado originalmente por OpenBMB. Este adaptador, publicado por el usuario puihl481723, no es una release oficial de OpenBMB, sino un fine-tune comunitario orientado a un objetivo muy concreto: reducir la verbosidad de las respuestas manteniendo (o mejorando) la correccion en tareas de codigo, uso de herramientas agenticas y trabajo 3D procedimental con Blender Python y Three.js.

El modelo parte de la build abliterated de 0xSojalSec, que elimina la direccion de rechazo del modelo base, por lo que este adaptador carece de alineamiento de seguridad. Sobre esa base se entrena un LoRA de rango 32 (50.233.344 parametros entrenables, un 1,96% del total) con un dataset propio de 1.246 filas. El resultado declarado por el autor es una reduccion del 64% en palabras por respuesta (82,3 frente a 228,6) y un aumento de checks superados de 8/20 a 14/20 en una evaluacion interna de 20 prompts retenidos.

Su relevancia actual reside en la eficiencia de tokens: en pipelines agenticos y de generacion de codigo, donde cada token de salida cuesta dinero y latencia, un modelo de 2B que responde de forma concisa y correcta puede ser mas rentable que modelos mayores y mas locuaces. Se distribuye tanto como adaptador PEFT (safetensors) como en GGUF cuantizado (F16, Q8_0 y Q4_K_M), lo que facilita su despliegue en portatiles y dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (MiniCPM5-2B), ajuste fino con LoRA (PEFT) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (GGUF); adaptador LoRA en safetensors |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (F16, Q8_0, Q4_K_M) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de MiniCPM5-2B, un transformer decoder-only de aproximadamente 2,5 mil millones de parametros. Sobre el se aplica un LoRA de rango 32 y alpha 64, con modulos objetivo q, k, v, o, gate, up y down projections, lo que supone 50.233.344 parametros entrenables (1,96% del total). El entrenamiento es SFT (supervised fine-tuning) en precision fp16, con learning rate 1e-4, scheduler coseno, 5% de warmup, batch de 1 por dispositivo y acumulacion de gradientes de 8. Se ejecutaron 5 epocas (740 pasos) en una unica GPU Kaggle T4, y se conservo el checkpoint del paso 300 (unas 2 epocas) por tener el mejor eval_loss (1,3696). La perdida final de entrenamiento fue 0,2122.

El dataset consta de 1.246 filas escritas a mano: tareas de codigo (Python, shell, SQL, depuracion), trabajo agentico con esquemas de herramientas estilo MCP y trabajo 3D (Blender 4.x Python y Three.js). Se reservaron 63 filas (5%) para evaluacion. Una decision tecnica destacable es que las filas de herramientas se aplanaron en un unico turno de asistente, porque la plantilla de chat del modelo base rechazaba el payload nativo `tools`; en consecuencia, el adaptador escribe las llamadas como texto (`Tool call: name(args)`) en lugar de JSON nativo `tool_calls`. Los datos 3D cubren los cambios de Blender 4.1 y 4.2 (EEVEE Next, auto smooth, exportacion GLB) y Three.js.

## Capacidades

- Generacion de texto y respuestas concisas orientadas a hechos clave, con eficiencia de tokens como objetivo de entrenamiento explicito.
- Generacion de codigo en Python, shell y SQL, incluyendo tareas de depuracion.
- Uso de herramientas agenticas estilo MCP, aunque las llamadas se emiten como texto plano (`Tool call: name(args)`), no como JSON nativo `tool_calls`.
- Trabajo 3D procedimental: scripts de Blender 4.x Python (EEVEE Next, auto smooth, exportacion GLB) y codigo Three.js.
- Razonamiento multi-paso limitado: el autor advierte que el modelo comete errores en tareas largas.
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo thinking.

## Casos de uso

- Generacion de scripts de Blender en produccion: el modelo esta entrenado especificamente con los cambios de Blender 4.1 y 4.2 (EEVEE Next, auto smooth, exportacion GLB), por lo que puede generar codigo Python para configurar render, materiales y exportacion con menos iteraciones que un modelo generico de su tamano.
- Asistentes de codigo para pipelines CI/CD: al responder de forma breve y correcta en Python, shell y SQL, encaja en herramientas que muestran sugerencias en lineas limitadas o que pagan por token de salida.
- Agentes con tool calling en formato texto: util en entornos donde el runtime no soporta JSON nativo de herramientas; el modelo emite `Tool call: name(args)` que un parser propio puede interpretar.
- Prototipado rapido en portatiles: la variante Q4_K_M (1,6 GB) permite ejecutar el modelo en un portatil sin GPU dedicada mediante llama.cpp u Ollama, con contexto de 8192 tokens.
- Generacion de escenas Three.js: el modelo puede producir codigo de escena y animacion para web, cubierto por el dataset de entrenamiento.
- Automatizacion de tareas de depuracion: dado un error y un fragmento de codigo, el modelo devuelve una correccion concisa, adecuada para integrarse en un bot de soporte tecnico interno.
- Evaluacion de eficiencia en investigacion: sirve como referencia de hasta donde llega un fine-tune LoRA de 2B con un dataset pequeno (1.246 filas) para reducir longitud de salida sin perder correccion.

## Benchmarks y rendimiento

Los unicos datos disponibles son la evaluacion interna del autor sobre 20 prompts retenidos (no es un benchmark publico):

| Metrica (20 prompts retenidos) | Base | Token Efficient | Cambio |
|---|---|---|---|
| Checks de palabras clave superados | 8/20 | 14/20 | +6 |
| Palabras por respuesta (proxy de tokens) | 228,6 | 82,3 | -64% |
| Segundos por respuesta (T4) | 21,4 | 17,8 | -17% |

Perdida final de entrenamiento: 0,2122. Mejor eval_loss en el split retenido: 1,3696. Pasos de entrenamiento: 740. Mejor checkpoint: paso 300 (unas 2 epocas).

El autor indica que las ejecuciones de benchmarks publicos estan en curso (HumanEval con 164 problemas, un subconjunto de ejecucion de 20 tareas de 3DCodeBench sobre Blender 5.0 y un subconjunto no oficial de 2 tareas de Terminal-Bench 4.1), pero los resultados no estan publicados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5 GB en F16, 2,7 GB en Q8_0 y 1,6 GB en Q4_K_M (tamanos de archivo GGUF declarados por el autor).
- GPU recomendadas: el autor entreno en una T4 de 16 GB; para inferencia son suficientes GPUs consumer como RTX 3060 (12 GB), RTX 4060 (8 GB) o superiores. En A100/H100 el modelo queda sobredimensionado en memoria pero ofrece mayor throughput.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas usando Q4_K_M, y en CPU mediante llama.cpp.
- Opciones de despliegue: transformers + PEFT (probado con transformers 5.x y peft 0.22), llama.cpp (build b12847 o posterior), Ollama y LM Studio (importan el mismo GGUF). No se mencionan vLLM ni TGI.
- Latencia y throughput: 17,8 segundos por respuesta en una T4 con el modelo ajustado (frente a 21,4 s del base), segun la evaluacion interna. No hay datos de throughput en otras GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B Token Efficient | ~2,5B | no disponible | Concisión + codigo + 3D, LoRA | Apache-2.0 | Adaptador PEFT y GGUF |
| MiniCPM5-2B (base OpenBMB) | ~2,5B | no disponible | Modelo generalista | Apache-2.0 (segun el autor) | Pesos completos |
| MiniCPM5-2B Abliterated Uncensored | ~2,5B | no disponible | Base sin alineamiento de seguridad | no disponible | Safetensors |

No se dispone de datos de benchmarks publicos del modelo ni de las alternativas en la informacion proporcionada, por lo que no es posible comparar rendimiento numerico con modelos de otros desarrolladores.

## Limitaciones y advertencias

- El modelo base es abliterated (sin direccion de rechazo) y este adaptador no tiene alineamiento de seguridad: puede generar texto inseguro. No debe desplegarse sin filtros propios.
- Riesgo de alucinacion: con 2B parametros comete errores en tareas largas y en APIs que no vio durante el entrenamiento.
- Las llamadas a herramientas se emiten como texto (`Tool call: name(args)`), no como JSON nativo `tool_calls`; requiere un parser propio.
- Solo soporta ingles; no se declaran otros idiomas.
- La eficiencia de tokens es un objetivo de entrenamiento: las respuestas son breves por defecto y hace falta instruir explicitamente para obtener explicaciones largas.
- La cuantizacion GGUF puede introducir una pequena perdida de calidad, especialmente en 4 bits.
- La evaluacion es interna (20 prompts retenidos de un conjunto de 63 filas) y no constituye un benchmark publico; los resultados de HumanEval, 3DCodeBench y Terminal-Bench estan pendientes.
- La licencia Apache-2.0 se hereda del modelo base; hay que conservar la model card y la licencia en cualquier copia.
- El autor no es OpenBMB: es un fine-tune comunitario sin soporte oficial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/puihl481723/minicpm5-2b-token-efficient
- Modelo base (abliterated): https://huggingface.co/0xSojalSec/MiniCPM5-2B-Abliterated-Uncensored-Safetensors
- MiniCPM5-2B original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B
