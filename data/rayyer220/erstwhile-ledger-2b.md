# Rayyer220/erstwhile-ledger-2b

## Resumen

erstwhile-ledger-2b es un modelo de lenguaje de 2.000 millones de parametros, desarrollado por Rayyer220, especializado en transcripcion estructurada de tablas de documentos financieros y academicos (extractos bancarios, nominas, boletines de notas, titulos y facturas GST). Se trata de un fine-tuning LoRA de Qwen/Qwen3.5-2B orientado a un unico cometido: leer la capa de texto de un PDF y devolver un JSON con una fila por transaccion o partida, los totales impresos, el periodo del extracto y el indice del token de la capa de texto donde aparece cada cifra.

El modelo forma parte del proyecto Erstwhile, una herramienta de forense documental que no pregunta al modelo si un documento esta falsificado, sino que le pide una transcripcion fiel y despues hace la aritmetica por su cuenta. Esta diseno permite ejecutar la extraccion en local (un portatil con GPU de consumo), de modo que el texto del documento no sale del equipo del examinador.

Su relevancia actual radica en que demuestra que un modelo de 2B con un fine-tuning muy acotado (1.236 documentos sinteticos, 17 minutos de entrenamiento) puede superar a modelos mucho mayores en una tarea de extraccion estructurada con grounding por indice de token, con un 100% de JSON valido y un 98,6% de exactitud en el numero de filas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | 2B (heredados del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (el ejemplo de llama.cpp usa `-c 20480`) |
| Tipos de cuantizacion | GGUF Q4_K_M (fichero publicado de 1,3 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`, `adapter_config.json`), GGUF (`erstwhile-ledger-2b-Q4_K_M.gguf`), `Modelfile` y `chat-template.jinja` para Ollama y llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de 2B parametros, y se ajusta mediante LoRA con rango 16 y alpha 32 sobre las proyecciones de atencion y MLP, durante 2 epocas con tasa de aprendizaje 1e-4. El entrenamiento se realizo con Adaption Labs AutoScientist en modo supervisado y duro aproximadamente 17 minutos. El adaptador se fusiona despues con el modelo base y se cuantiza a Q4_K_M para su distribucion como GGUF.

Los datos de entrenamiento consisten en 1.236 documentos generados por el generador de corpus de Erstwhile (`corpus/gold.py`): extractos bancarios indios, nominas, boletines de notas, titulos y facturas GST sinteticos, producidos por tres pipelines de emision (ReportLab, Chromium headless y object streams de qpdf), con emisores, personas y cifras inventados. Aproximadamente el 40% son genuinos y el resto estan alterados in situ, re-renderizados con una cifra modificada o reescritos sin cambio de contenido; la mayoria de las alteraciones dejan los totales inconsistentes y el ledger gold registra esas cifras inconsistentes, de modo que el modelo aprende a informar de lo impreso y nunca de lo que deberia ser. Como el generador conoce cada cifra y su posicion, cada completion es exacta hasta el indice de token de cada numero. El prompt de entrenamiento es el prompt de extraccion de produccion de Erstwhile, con los datos personales enmascarados antes de que el texto salga del parser del PDF (numeros de cuenta, nombres y UPI IDs se sustituyen por marcadores como `[ACCT_1]`).

## Capacidades

- Generacion de texto y transcripcion estructurada de tablas de documentos financieros y academicos.
- Salida en JSON conforme al esquema de ledger de Erstwhile (una fila por transaccion o partida, totales impresos y periodo del extracto).
- Grounding por indice de token: para cada cifra devuelve el indice del token de la capa de texto que la imprime, lo que permite al motor descartar cualquier numero no impreso en la posicion citada.
- Extraccion de documentos con totales inconsistentes sin corregirlos ni juzgarlos: informa de lo que esta impreso.
- Soporte de `response_format: json_schema` en servidores compatibles (Ollama, llama.cpp), que restringe la decodificacion al esquema.
- Capacidad multilingue limitada al ingles.
- No dispone de tool calling, modo thinking, vision ni audio segun la informacion disponible.

## Casos de uso

- Forense documental en modo local: el modelo transcribe la tabla de un extracto bancario, nomina o factura desde la capa de texto del PDF y devuelve el JSON con indices de token; el motor de Erstwhile verifica que cada cifra aparece impresa en el token citado y hace la aritmetica por su cuenta. Es adecuado porque el texto del documento no abandona el equipo del examinador.
- Deteccion de alteraciones por inconsistencia aritmetica: al transcribir fielmente cifras y totales impresos, el motor puede recalcular sumas y comparar con los totales del documento; el modelo esta entrenado con documentos alterados que dejan totales inconsistentes y aprende a reportarlos tal cual.
- Procesamiento por lotes de nominas y boletines de notas: con 100% de JSON valido y 98,6% de exactitud en el numero de filas en el conjunto de evaluacion, el modelo puede alimentar pipelines de extraccion masiva de documentos academicos y laborales en ingles.
- Extraccion de facturas GST y partidas de facturacion: devuelve una fila por partida con debitos, creditos, saldos y totales, con F1 de campo de 0,990 antes de grounding y 0,998 despues.
- Integracion en flujos de revision documental con servidor local: mediante Ollama (`ollama create erstwhile-lab -f Modelfile`) o llama.cpp (`llama-server` con `--jinja` y la plantilla de chat), el modelo se expone como endpoint compatible con OpenAI y se invoca desde la CLI de Erstwhile con `ERSTWHILE_LAB_URL`.
- Despliegue en portatil con GPU de consumo: el GGUF Q4_K_M de 1,3 GB se sirve en una RTX 4060 con una latencia media de 3,9 s por documento, lo que permite revisar documentos uno a uno en equipos sin infraestructura de servidor.
- Prototipado de esquemas de extraccion estructurada: el par adaptador LoRA + plantilla de chat sirve como referencia para ajustar modelos pequenos a tareas de extraccion con grounding por indice de token.

## Benchmarks y rendimiento

Evaluacion sobre 214 documentos held-out generados por el mismo generador pero nunca vistos en entrenamiento (104 alterados, 79 con totales inconsistentes), cada uno enviado a traves de la llamada de extraccion de produccion de Erstwhile sin fallback.

| Modelo | Ejecucion | JSON valido | Numero de filas exacto | F1 de campo | F1 tras grounding | Veredicto aritmetico = gold | Latencia media |
|---|---|---|---|---|---|---|---|
| erstwhile-ledger-2b | local, Q4_K_M | 100% | 98,6% | 0,990 | 0,998 | 97,7% | 3,9 s |
| gemma-4-26b-a4b-it | API alojada | 100% | 72,9% | 0,975 | 0,978 | 98,1% | 4,7 s |
| Qwen3.5-2B sin ajustar (44 de los documentos) | local, Q4_K_M | 65,9% | 2,3% | 0,497 | 0,451 | 38,6% | 45,6 s |

El F1 de campo cuenta cada debito, credito, saldo y total impreso, con tolerancia de ±0,01. "Tras grounding" conserva solo las cifras impresas en los tokens que el modelo cita. El veredicto aritmetico comprueba si las sumas del motor sobre ese ledger llegan a la misma conclusion que sobre el ledger gold. La latencia local se midio con llama.cpp (Vulkan) en una RTX 4060, una peticion a la vez. Los resultados completos estan en `eval-results.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para el GGUF Q4_K_M, mas el overhead de contexto; el ejemplo de llama.cpp usa una ventana de 20.480 tokens, que incrementa el consumo de memoria KV.
- GPU recomendadas: el autor reporta latencia de 3,9 s por documento en una RTX 4060 con llama.cpp (Vulkan). No se han publicado mediciones en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, el fichero Q4_K_M de 1,3 GB cabe en cualquier GPU con 4 GB o mas de VRAM; el modelo esta pensado para ejecutarse en un portatil.
- Opciones de despliegue: Ollama (`Modelfile` incluido) y llama.cpp (`llama-server -m erstwhile-ledger-2b-Q4_K_M.gguf --jinja --chat-template-file chat-template.jinja -c 20480 -ngl 99 --port 8080`). El adaptador LoRA puede cargarse con `peft` sobre `Qwen/Qwen3.5-2B`. No se mencionan vLLM ni TGI.
- Latencia y throughput: latencia media de 3,9 s por documento en RTX 4060 con llama.cpp (Vulkan), una peticion a la vez. No se ha publicado throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JSON valido | Filas exactas | F1 de campo | F1 tras grounding | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| erstwhile-ledger-2b | 2B | no disponible | 100% | 98,6% | 0,990 | 0,998 | Apache 2.0 | local (GGUF Q4_K_M) y adaptador LoRA |
| gemma-4-26b-a4b-it | 26B (MoE, A4B) | no disponible | 100% | 72,9% | 0,975 | 0,978 | no disponible en la informacion | API alojada |
| Qwen3.5-2B sin ajustar | 2B | no disponible | 65,9% | 2,3% | 0,497 | 0,451 | no disponible en la informacion | local (GGUF Q4_K_M) |

La comparativa se limita a los tres sistemas evaluados por el autor en `eval-results.json`. erstwhile-ledger-2b supera al modelo base sin ajustar en todas las metricas y mejora a gemma-4-26b-a4b-it en exactitud del numero de filas (98,6% frente a 72,9%) y en F1 tras grounding (0,998 frente a 0,978), con menor latencia media (3,9 s frente a 4,7 s), aunque el veredicto aritmetico de gemma es ligeramente superior (98,1% frente a 97,7%).

## Limitaciones y advertencias

- Entrenado y evaluado solo con documentos sinteticos: los documentos held-out son nuevos, pero sus emisores, disenos y fuentes provienen del mismo generador. Documentos reales de otros emisores se leeran peor; el grounding de Erstwhile descarta cualquier cifra que no este impresa donde el modelo dice.
- Solo capa de texto: un PDF escaneado o compuesto unicamente por imagenes no tiene nada que transcribir.
- Los porcentajes impresos con signo `%` no llevan indice de token en el prompt de Erstwhile, por lo que el modelo los omite.
- Atado al formato de prompt de Erstwhile (numeros indexados como `1,28,600.00⟨91⟩`, datos personales enmascarados). Otros prompts no han sido probados.
- Transcribe, no juzga: si un documento fue alterado lo deciden los detectores de Erstwhile y sus cocientes de verosimilitud calibrados, nunca este modelo.
- Idioma limitado al ingles; no se ha evaluado en castellano ni en otros idiomas.
- Licencia Apache 2.0 en el modelo y en el adaptador; el uso comercial esta permitido por la licencia, pero el rendimiento en dominios fuera del sintetico no esta garantizado.
- Riesgo de alucinacion mitigado por el grounding por indice de token, pero no eliminado: el modelo puede citar indices incorrectos, en cuyo caso el motor descarta la cifra y el ledger queda incompleto.
- El recuento de parametros de 2B procede del modelo base y no ha sido verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rayyer220/erstwhile-ledger-2b
- Repositorio Erstwhile: https://github.com/RaYYeR220/erstwhile
- Adaption Labs AutoScientist: https://adaptionlabs.ai
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
