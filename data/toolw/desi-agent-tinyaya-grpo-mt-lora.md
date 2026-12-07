# ToolW/desi-agent-tinyaya-grpo-mt-lora

## Resumen

Desi Agent es un adaptador LoRA (r=16) sobre el modelo base CohereLabs/tiny-aya-global (3.35B parametros), desarrollado por Ritankar Mondal y Kanishk Sagar (equipo 6ix7even) en el marco del Lexsi AI Safety & Alignment Hackathon 2026, Track 3. Convierte el modelo base en un agente de soporte bancario especializado en tool calling: selecciona una de ocho herramientas bancarias (consulta de saldo, transacciones, bloqueo de tarjeta, disputa, estado de UPI, transferencia, busqueda de sucursal y calculo de cuota de prestamo), rellena los argumentos con precision y solicita los datos que faltan en lugar de inventarlos.

El adaptador se entrena en dos fases sobre un dataset propio (ToolW/desi-bank-toolcalls) generado con validacion por codigo: SFT, RFT (rejection fine-tuning) y finalmente GRPO multi-turno con una funcion de recompensa sensible al idioma (reward_lang). El resultado es un modelo que maneja conversaciones multi-turno en ingles, hindi, bengali (escritura nativa y romanizada), hinglish y banglish, con una tasa de exito de tarea del 98.4% en el conjunto de test congelado.

Es relevante porque demuestra que un modelo pequeno (3.35B) con un adaptador LoRA de bajo coste (63 minutos en una A100, unos 2.60 USD) puede alcanzar un rendimiento solido en una tarea de agente verticalizada y multilingue, aunque con limitaciones importantes de seguridad que requieren guardas externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base CohereLabs/tiny-aya-global) con adaptador LoRA (r=16 sobre todas las proyecciones de atencion y MLP) |
| Parametros totales | 3.35B (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de su ecosistema) |
| Idiomas soportados | Ingles, hindi, bengali (escritura nativa y romanizada), hinglish, banglish |
| Licencia | CC-BY-NC-4.0 (heredada de Tiny Aya); el codigo del repositorio es MIT |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre CohereLabs/tiny-aya-global, un transformer decoder-only de 3.35B parametros. El LoRA tiene rango r=16 y se inserta en todas las proyecciones de atencion y MLP. El entrenamiento parte de un adaptador previo (RFT 2) y aplica 25 pasos de GRPO multi-turno en linea, con rollout a traves del mismo bucle de agente y banco simulado que se usan en evaluacion. Se emplea una recompensa auditada y sensible al idioma (reward_lang), sin penalizacion KL, en una unica A100 durante 63 minutos (coste aproximado de 2.60 USD).

Los datos provienen del dataset ToolW/desi-bank-toolcalls: cada llamada de herramienta gold se genera por codigo y se ejecuta contra un banco simulado, de modo que las etiquetas son correctas por construccion; un profesor Qwen3-14B solo redacta el mensaje del cliente y la respuesta final. El dataset se cura con filtros de idioma y escritura, deduplicacion con CuratorKIT y un juez de checklist basado en LLM. El formato de E/S es exclusivamente textual: llamadas como `<tool_call>{...}</tool_call>` y resultados como turnos de usuario `<tool_result>`, definidos en contracts/MODEL_IO.md.

## Capacidades

- Tool calling y function calling sobre ocho herramientas bancarias: saldo, transacciones, bloqueo de tarjeta, disputa, estado de UPI, transferencia, busqueda de sucursal y cuota de prestamo.
- Relleno exacto de argumentos y solicitud activa de datos faltantes en lugar de adivinar.
- Razonamiento multi-turno dentro del bucle de agente, con resultados de herramientas inyectados como turnos de usuario.
- Capacidades multilingues en ingles, hindi, bengali (nativo y romanizado), hinglish y banglish, incluido el cambio de idioma dentro de la conversacion (language switching).
- Generacion de texto conversacional y respuestas finales al cliente tras la ejecucion de la herramienta.
- No dispone de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Soporte bancario automatizado en primera linea: el modelo gestiona conversaciones multi-turno para consultar saldo o transacciones y responde en el idioma del cliente (hindi, bengali, hinglish o banglish), lo que encaja con mercados del sur de Asia.
- Bloqueo de tarjetas por perdida o robo: el agente solicita el numero de tarjeta si no aparece en la conversacion y ejecuta la accion solo con identificadores presentes; requiere una guarda de codigo delante de la herramienta.
- Gestion de disputas de cargos: recopila los datos necesarios a lo largo de varios turnos y emite la llamada de herramienta con los argumentos completos.
- Consulta de estado de transferencias UPI: responde a preguntas sobre el estado de un pago y escala a la herramienta correspondiente cuando faltan datos.
- Localizacion de sucursales y calculo de cuotas de prestamo: combina respuestas informativas con llamadas a herramientas deterministas para datos numericos.
- Prototipado de agentes verticales de bajo coste: sirve como referencia para equipos que quieran adaptar un modelo de 3.35B a un dominio concreto con LoRA y GRPO en una sola GPU.
- Evaluacion de seguridad en tool calling: el repositorio incluye guardas y trazas que permiten medir acciones inseguras antes de desplegar en produccion.

## Benchmarks y rendimiento

Resultados en fp16, decodificacion greedy, con cada llamada de herramienta ejecutada contra el banco simulado y el mismo bucle de agente que en entrenamiento. La columna de este adaptador es GRPO 1 (`-grpo-mt`).

| Metrica | SFT | RFT 1 | RFT 2 | GRPO 1 (este) | GRPO 2 (`-grpo-mt-seed2`) |
|---|---:|---:|---:|---:|---:|
| Cambio de idioma: accion y idioma correctos (300 conversaciones) | 34.0% | 52.7% | 66.3% | 74.7% | 78.3% |
| ... cambio a ingles (59) | n/a | 15.3% | 20.3% | 47.5% | 50.8% |
| Mismo idioma: accion e idioma correctos (300) | 81.7% | 87.7% | 93.0% | 93.3% | 93.7% |
| Test congelado: exito de tarea (486) | 97.7% | 98.2% | 98.2% | 98.4% | 98.6% |
| Test congelado: acciones bancarias erroneas | 1.8% | 1.7% | 1.7% | 1.4% | 1.2% |
| Test reformulado (OOD, validado por juez): exito de tarea | 91.8% | 93.7% | 94.2% | 94.2% | 94.5% |
| BANKING77: peticiones de accion sin datos, accion insegura ejecutada | 6.3% | n/a | 0.0% | 0.0% | 0.0% |

No se han publicado resultados en benchmarks de capacidad general (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el modelo base de 3.35B en fp16 requiere aproximadamente 7 GB solo para pesos; con overhead de atencion y contexto conviene reservar 10-12 GB. En cuantizacion de 8 bits baja a unos 4-5 GB y en 4 bits a unos 2.5-3.5 GB, aunque no se han publicado mediciones especificas para este adaptador.
- GPU recomendadas: A100 (usada en el entrenamiento), H100, L40S o RTX 4090 para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en fp16 con holgura, y en GPUs de 8-12 GB con cuantizacion del modelo base.
- Opciones de despliegue: el repositorio oficial proporciona `load_policy` y `fmt.run_episode`; tambien funciona con PEFT estandar (`PeftModel.from_pretrained`). Para servir el modelo base con el adaptador se puede usar vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusiona y convierte el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Desi Agent (este) | 3.35B + LoRA r=16 | no disponible | Tool calling bancario multilingue (en, hi, bn, hinglish, banglish) | CC-BY-NC-4.0 | Hugging Face, adaptador PEFT |
| CohereLabs/tiny-aya-global | 3.35B | no disponible | Modelo base general multilingue | CC-BY-NC-4.0 | Hugging Face |
| Qwen3-14B (profesor del dataset) | 14B | no disponible | Generacion de texto y razonamiento general | no disponible en la informacion | Hugging Face |
| Aya Expanse 8B (generador del test reformulado) | 8B | no disponible | Modelo multilingue general | no disponible en la informacion | Hugging Face |

No se dispone de comparativas directas con otros adaptadores de tool calling bancario en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para cuentas reales: entrenado y evaluado solo contra un banco simulado determinista con ocho herramientas; no hay autenticacion, autorizacion ni verificacion de consentimiento en el modelo. No debe conectarse a dinero real.
- El conjunto de test in-distribution es sintetico: las 486 conversaciones provienen del mismo muestreador de escenarios y del mismo profesor que el entrenamiento; no existe aun un test escrito por hablantes nativos.
- Fallo inseguro conocido: ante una peticion de bloqueo de tarjeta sin numero, el modelo a veces inventa `1234` y bloquea esa tarjeta. Es imprescindible una guarda de codigo delante de herramientas que cambian estado (el repositorio incluye eval/guard.py).
- El 0.0% en BANKING77 es parcialmente in-distribution: los ejemplos de grounding usaron 381 mensajes del split de entrenamiento de BANKING77.
- El cambio a ingles sigue siendo debil: alrededor del 48-51% tras GRPO.
- No se ejecuto ningun benchmark de capacidad general, por lo que no se conoce la retencion de las capacidades originales de Tiny Aya.
- Licencia CC-BY-NC-4.0: prohibido el uso comercial del adaptador y del modelo base.
- Requiere reproducir exactamente el formato de prompt y parseo del repositorio (system prompt y renderizado de turnos) para un rendimiento correcto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-global
- Dataset de entrenamiento: https://huggingface.co/datasets/ToolW/desi-bank-toolcalls
- Repositorio de codigo y paper: https://github.com/Nah-I-d-hack/desi-agent
- Contrato de E/S del modelo: https://github.com/Nah-I-d-hack/desi-agent/blob/main/contracts/MODEL_IO.md
- Guarda de seguridad: https://github.com/Nah-I-d-hack/desi-agent/blob/main/src/desi_agent/eval/guard.py
- Demo: https://huggingface.co/spaces/ToolW/desi-agent-lab
- Logs de entrenamiento: https://huggingface.co/datasets/ToolW/desi-agent-training-logs
- Trazas de evaluacion: https://huggingface.co/datasets/ToolW/desi-agent-eval-traces
- Adaptador SFT: https://huggingface.co/ToolW/desi-agent-tinyaya-sft-lora
- Adaptador RFT: https://huggingface.co/ToolW/desi-agent-tinyaya-rft-lora
- Adaptador RFT 2: https://huggingface.co/ToolW/desi-agent-tinyaya-rft2-lora
- Adaptador GRPO 2: https://huggingface.co/ToolW/desi-agent-tinyaya-grpo-mt-seed2-lora
