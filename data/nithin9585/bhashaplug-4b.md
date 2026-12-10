# Nithin9585/BhashaPlug-4B

## Resumen

BhashaPlug-4B es un adaptador LoRA sobre Qwen3.5-4B especializado en traduccion de texto web del ingles a ocho idiomas indicos (hindi, marathi, bengali, gujarati, tamil, telugu, kannada y malayalam). Lo desarrolla el usuario Nithin9585 y su objetivo es preservar intacto el codigo embebido en las cadenas de texto: etiquetas HTML, placeholders (`{var}`, `%s`, `%1$s`), URLs, entidades y nombres de marca. El sistema combina el adaptador con un verificador programatico y una seleccion best-of-N en inferencia (seis candidatos: greedy base, cuatro muestras base y greedy del adaptador) que elige la salida sin referencia humana.

La relevancia practica esta en la localizacion de sitios web autohospedada: el sistema de 4B rompe codigo en el 0,2% de las cadenas, frente al 1,9% del modelo base y al 0,8% de un modelo 100 veces mayor (Qwen3.5-397B). La calidad de traduccion (chrF++ 50,4) supera ligeramente al base (49,5) pero queda muy por debajo del modelo grande (64,2). El autor es explicito: la propuesta de valor es seguridad y autohospedaje, no calidad puntera.

El adaptador se entreno con SFT seguido de DPO sobre recompensas verificables (sin juez LLM ni etiquetas humanas) usando Adaption AutoScientist, con LoRA r16/alpha32 sobre todas las capas lineales. El repositorio incluye el adaptador, el codigo del verificador y del selector (`bhasha/`) y todas las salidas de benchmark (`results/`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (r16, alpha32, todas las capas lineales) sobre transformer Qwen3.5-4B |
| Parametros totales | 4B (modelo base); adaptador LoRA de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (segun el ejemplo de despliegue con vLLM, `max_model_len=4096`) |
| Tipos de cuantizacion | no disponible (el ejemplo usa `dtype="float16"`) |
| Idiomas soportados | en, hi, mr, bn, gu, ta, te, kn, ml |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA (r16, alpha32) aplicado sobre Qwen3.5-4B, un transformer denso de 4.000 millones de parametros. El adaptador se entrena sobre todas las capas lineales con learning rate 5e-6, 2 epocas, `dpo_beta` 0.3 y `rpo_alpha` 1.0 (termino NLL sobre el ejemplo elegido). El pipeline completo en inferencia es best-of-6: una salida greedy del base, cuatro muestras del base (temperatura 0,8, top_p 0,95) y una salida greedy del adaptador; el verificador elige una sin referencia.

Los datos de entrenamiento son 96.208 traducciones humanas EN→indic de sitios web (WordPress core/admin y WooCommerce, licencia GPL), de las que se eliminaron unas 1.300 parejas cuya traduccion humana rompia codigo. Se generaron rollouts del base sobre 16.000 cadenas (4 muestras cada una, vLLM sobre T4) y se construyeron 12.901 parejas balanceadas: rechazadas = la peor muestra del propio modelo (3.631 rompen alguna comprobacion dura); elegidas = la mejor muestra del modelo si pasa todas las comprobaciones con chrF ≥ 50 (4.373), la referencia humana en caso contrario (6.816) o una reescritura del Adaption Adaptive Data que pasa el verificador (1.712). La recompensa combina copia exacta de tokens de codigo (puerta dura), glosario de marcas, ratio de script objetivo, ausencia de preambulo y chrF++ frente a la referencia.

El autor documenta tres intentos fallidos: un sondeo SFT de 2k filas sin mejora sobre el base; una primera ronda DPO con negativos mitad sinteticos que colapso en bucles de repeticion (28,5% de codigo roto); y una tercera ronda mas suave (lr 2e-6, beta 0,5, normalizada por longitud) que sobreaprendio la recompensa de script y translitero URLs letra a letra (20,8% de codigo roto). La conclusion del autor es que el DPO ensena las reglas que mide la recompensa, pero el adaptador solo pierde fluidez en malayalam y tamil, de ahi la necesidad del verificador en inferencia.

## Capacidades

- Traduccion de texto web EN→indic (hi, mr, bn, gu, ta, te, kn, ml) preservando codigo embebido.
- Preservacion exacta de etiquetas HTML, placeholders (`{var}`, `%s`, `%1$s`), URLs, entidades HTML y nombres de marca (glosario tipo WordPress, UPI).
- Verificacion programatica sin referencia: comprobacion de codigo exacto, glosario de marcas, ratio de script objetivo, ausencia de preambulo y consenso MBR entre candidatos.
- Seleccion best-of-N en inferencia con seis candidatos y desempate por similitud mutua.
- Generacion con modo thinking desactivado (`enable_thinking: False`) para traduccion directa.
- Capacidades heredadas del base Qwen3.5-4B (generacion de texto general, razonamiento, codigo) no evaluadas ni documentadas por el autor para esta tarea.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no documentadas en la informacion disponible.
- Vision y audio: no disponibles (el ejemplo limita imagenes y video a 0).

## Casos de uso

- Localizacion de sitios WordPress y WooCommerce: el modelo se entreno sobre cadenas de WordPress core/admin y WooCommerce, por lo que traduce textos de interfaz y comercio electronico preservando shortcodes, etiquetas y placeholders tipicos de esos ecosistemas.
- Servidor de traduccion autohospedado con cache: el autor propone colocar un servidor de traduccion y un plug-in JS de una linea delante del modelo; el servidor cachea cada frase para traducirla una sola vez y el plug-in nunca muestra una traduccion que haya cambiado codigo.
- Traduccion de plantillas HTML con interpolacion: cadenas como `You have <b>%d items</b> in your <a href="/cart">cart</a>.` se traducen manteniendo exactos `%d`, la etiqueta `<b>` y el `href`, lo que permite integrar la salida directamente en plantillas sin post-procesado manual.
- Internacionalizacion de documentacion tecnica y articulos con enlaces: al preservar URLs y entidades, sirve para traducir contenido con hipervinculos y caracteres escapados sin romper el marcado.
- Traduccion de correos transaccionales y notificaciones con variables: los placeholders `%s` y `%1$s` tipicos de sistemas de plantillas se conservan, evitando errores en envios automatizados.
- Despliegue en infraestructura propia con GPU modesta: al ser un adaptador de 0,1 GB sobre un base de 4B, permite ofrecer traduccion a ocho idiomas indicos sin depender de APIs externas ni enviar contenido a terceros.
- Filtrado y control de calidad en pipelines de localizacion: el verificador (`bhasha/verify.py`) puede reutilizarse como comprobador independiente para auditar traducciones de otros sistemas antes de publicarlas.

## Benchmarks y rendimiento

Resultados en WebLoc-Bench (1.600 cadenas reservadas, 200 por idioma, 1.200 con codigo):

| Sistema | Codigo roto (menor mejor) | chrF++ (mayor mejor) | Script incorrecto (menor mejor) | Marca rota (menor mejor) |
|---|---|---|---|---|
| Qwen3.5-4B (base) | 1,9% | 49,5 | 8,4% | 2,0% |
| Qwen3.5-397B (100x mayor) | 0,8% | 64,2 | 4,9% | 0,9% |
| BhashaPlug adaptador solo (greedy) | 4,3% | 39,2 | 2,4% | 0,3% |
| BhashaPlug-4B sistema (best-of-6) | 0,2% | 50,4 | 1,3% | 0,2% |

Desglose por idioma del sistema best-of-6:

| Idioma | bn | gu | hi | kn | ml | mr | ta | te |
|---|---|---|---|---|---|---|---|---|
| Codigo roto | 0,0% | 0,7% | 0,0% | 0,0% | 0,7% | 0,0% | 0,0% | 0,0% |
| chrF++ | 54,8 | 50,7 | 56,1 | 52,1 | 46,3 | 48,0 | 49,7 | 45,5 |

El sistema rompe codigo 4 veces menos que el modelo de 397B y unas 10 veces menos que el base, con calidad ligeramente superior al base. La calidad sigue muy por debajo del modelo de 397B. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el base es de 4B parametros y el ejemplo usa `float16`, lo que situa el peso del modelo en torno a 8 GB, mas overhead de KV cache y del adaptador (0,1 GB).
- GPU recomendadas: el autor cita vLLM sobre T4 para generar los rollouts de entrenamiento; el ejemplo de despliegue usa vLLM con `enable_lora=True` y `max_lora_rank=16`.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 12-16 GB o mas en float16, aunque el autor no lo confirma; no disponible la lista exacta de GPUs verificadas.
- Opciones de despliegue: vLLM con soporte LoRA (`LoRARequest`), tal como muestra el quick start; otras opciones como llama.cpp, Ollama o TGI no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles. El coste computacional es de seis generaciones por cadena (una greedy base, cuatro muestreadas y una greedy del adaptador) mas la verificacion y seleccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo roto | chrF++ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| BhashaPlug-4B (sistema) | 4B + LoRA | 4096 | 0,2% | 50,4 | apache-2.0 | Hugging Face (adaptador) |
| Qwen3.5-4B (base) | 4B | no disponible | 1,9% | 49,5 | no disponible | Hugging Face |
| Qwen3.5-397B | 397B | no disponible | 0,8% | 64,2 | no disponible | no disponible |

La comparativa se limita a los sistemas evaluados por el autor en WebLoc-Bench; no se dispone de datos de otros modelos de traduccion EN→indic en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad de traduccion limitada: chrF++ 50,4 frente a 64,2 del modelo de 397B; el autor reconoce que la calidad esta muy por debajo del modelo grande.
- El adaptador por si solo degrada la fluidez: pierde fluidez en malayalam y tamil y rompe codigo en el 4,3% de las cadenas (peor que el base); el sistema depende del verificador y del best-of-6 para funcionar bien.
- Deriva del adaptador: el autor documenta que el DPO hace que el modelo sobreaprenda las reglas medidas por la recompensa (por ejemplo, transliterar URLs letra a letra en la ronda 3).
- Riesgo de alucinacion en la traduccion: no se han publicado evaluaciones de fidelidad semantica mas alla de chrF++; el consenso MBR puede favorecer salidas consistentes pero incorrectas.
- Cobertura limitada a ocho idiomas indicos y a la direccion EN→indic; no se documenta traduccion inversa ni otros pares.
- Dominio restringido: entrenado sobre cadenas de WordPress y WooCommerce; el rendimiento en otros dominios (legal, medico, literario) no esta evaluado.
- Ventana de contexto de 4096 tokens: las cadenas muy largas pueden truncarse.
- Sesgos: no documentados por el autor; al derivar de traducciones humanas de WordPress podria heredar sesgos de ese corpus.
- Licencia apache-2.0 en el adaptador, pero el modelo base Qwen3.5-4B tiene su propia licencia que debe verificarse antes de uso comercial; los datos de entrenamiento son GPL (WordPress), lo que conviene revisar para redistribucion.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nithin9585/BhashaPlug-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del proyecto (servidor de traduccion y plug-in JS): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
- Adaption AutoScientist: no disponible enlace directo en la informacion proporcionada
