# SLM-Records/RuVI-AI__Pragya-EXP2

## Resumen

Pragya-EXP2 es un modelo de lenguaje causal de tipo decoder-only de 28,5 millones de parametros entrenado desde cero por SLM-Records, publicado bajo el identificador `RuVI-AI__Pragya-EXP2`. No es un producto final: se trata de un checkpoint experimental disenado para validar una pila de entrenamiento y arquitectura propietaria (`PragyaX1DecoderOnly`) y para medir cambios controlados entre ejecuciones, con una ventana de contexto de 1024 tokens y un vocabulario de 12.288 tokens BPE a nivel de byte.

El modelo introduce dos innovaciones tecnicas: Exclusive Gated Attention (una puerta sigmoide por cabeza mas una correccion XSA que elimina la componente del contexto alineada con el vector de valor del token) y Engram, una memoria de lookup de n-gramas hasheada en las capas 1 y 8 sobre 9.807 clases. El autor advierte explicitamente de un fallo grave: el token EOS no funciona (probabilidad 0 en la practica), por lo que el modelo tiende a rellenar toda la ventana de contexto en generacion.

Su relevancia es documental mas que practica: sirve como referencia reproducible de entrenamiento a escala pequena (~5.000 millones de tokens, BF16, optimizador Muon con AdamW, 19.000 pasos) y de diseno de arquitecturas alternativas al transformer estandar. Con una perplejidad de validacion de 13,6 y una precision de validacion del 47,1 %, sus puntuaciones en benchmarks apenas superan el nivel de azar en tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PragyaX1DecoderOnly (transformer decoder-only causal) |
| Parametros totales | 28.514.246 (28,5 M); backbone sin embeddings ni tablas Engram: 21,25 M; embeddings (input e LM head atados): 4,72 M; tablas Engram: 2,53 M |
| Parametros activos | No es MoE (Mixture of Experts desactivado) |
| Longitud de contexto | 1024 tokens (comportamiento de ventana deslizante mas alla de 1024) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 0,1 GB) con codigo personalizado (`custom_code`) para transformers |

Detalles adicionales de la arquitectura:

| Componente | Valor |
|---|---|
| Capas | 16 |
| Hidden size | 384 |
| Cabezas de atencion | 12 query, 6 key/value (GQA) |
| Dimension por cabeza | 32 |
| Atencion | Exclusive Gated Attention (puerta sigmoide por cabeza + XSA) |
| FFN | SwiGLU, hidden size 768 (`ffn_mult = 2`) |
| Codificacion posicional | RoPE, base 10.000 |
| Memoria Engram | Capas 1 y 8, lookup de 3-gramas sobre 9.807 clases |
| Multi-token prediction | Desactivado |
| Embeddings | Atados (input embedding = LM head) |
| Vocabulario | 12.288 tokens BPE a nivel de byte (`pragya.tokenizer.json`) |
| Decodificacion | KV cache activada por defecto en `generate()` |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal con 16 capas, dimension oculta 384 y atencion con consultas agrupadas (12 cabezas query y 6 key/value). La innovacion principal es la Exclusive Gated Attention: cada bloque aplica dos operaciones por cabeza antes de la proyeccion de salida. La primera es una puerta `gate = 2 · sigmoid(W_gate · x[:16])` calculada a partir de las primeras 16 dimensiones ocultas de la entrada del bloque; con `W_gate = 0` la puerta vale exactamente 1 y el modelo arranca como una atencion causal estandar. La segunda es XSA (exclusive self-attention), que resta del contexto la componente paralela al vector de valor unitario del propio token (`context = context - gate · (context · v_unit) · v_unit`), anulando la correccion en la posicion 0.

La memoria Engram anade un lookup hasheado de n-gramas en las capas 1 y 8: las secuencias se normalizan (NFKC, minusculas, eliminacion de acentos) y se mapean a 9.807 clases que indexan una tabla de embeddings aprendida. La tabla se almacena en el checkpoint y el tokenizador se valida contra ella al cargar, por lo que el modelo debe usarse obligatoriamente con el tokenizador con el que fue entrenado. El KV cache reutiliza claves y valores de tokens anteriores (incluida la historia de n-gramas de Engram y la mascara posicional de XSA): el autor reporta coincidencia de logits por paso de aproximadamente 1e-6 frente a decodificacion sin cache y salida identica en `generate()` greedy con y sin cache dentro de la ventana de 1024 tokens.

El entrenamiento consume aproximadamente 5.000 millones de tokens en BF16, con optimizador Muon combinado con AdamW, planificador WSD, 19.000 pasos y tamano de batch 320. La composicion del dataset, el uso de datos sinteticos y cualquier etapa de RLHF o DPO no estan disponibles en la informacion publicada. Tampoco se documentan datos sobre datos de entrenamiento multilingues: el modelo esta etiquetado unicamente como ingles.

## Capacidades

- Generacion de texto autoregresiva con ventana de 1024 tokens y KV cache activada por defecto.
- Codificacion posicional RoPE y vocabulario BPE a nivel de byte (12.288 tokens), lo que permite representar texto en el espectro de bytes aunque el entrenamiento sea en ingles.
- Razonamiento basico y completado de lenguaje a nivel de prueba experimental (puertas logica y Theory of Mind en rangos apenas superiores al azar).
- Memoria de n-gramas mediante Engram en las capas 1 y 8, pensada para el seguimiento de secuencias locales.
- No dispone de tool calling ni function calling documentados.
- No dispone de soporte de agentes ni de razonamiento multi-paso documentado.
- No dispone de modo de pensamiento (thinking), vision, audio ni capacidades multimodales.
- La funcionalidad EOS esta rota: la probabilidad de EOS es 0 en la practica, asi que el modelo no corta la generacion y llena la ventana de contexto.

## Casos de uso

- Validacion de arquitecturas en fase de investigacion: el checkpoint sirve para medir el efecto de Exclusive Gated Attention y Engram de forma aislada en comparacion con ejecuciones previas (el autor lo contrasta con exp3).
- Pruebas de infraestructura de inferencia: con 28,5 M de parametros y KV cache con soporte de XSA y Engram, es util para verificar implementaciones propias de cache, mascaras de atencion y extraccion de logits en entornos de desarrollo.
- Referencia de pipeline de entrenamiento: reproduce un flujo from-scratch con Muon+AdamW, planificador WSD y BF16 paso a paso, aplicable como plantilla para experimentos de modelos pequenos.
- Investigacion de memorias de n-gramas: permite comparar mecanismos de lookup de 3-gramas frente a atencion pura en tareas de completado de texto, como se observa en el 92,0 % de precision en la categoria Language completion de BananaMind Base Bench 1.1.
- Estudio de fallos de entrenamiento: el problema documentado de EOS con probabilidad 0 es un caso de analisis util para depurar perdidas en el endpoint de vocabulario.
- Educacion y divulgacion: por su tamano (0,1 GB) se puede cargar en cualquier portatil para demostrar generacion autoregresiva, RoPE o GQA sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica evaluaciones 0-shot. El nivel de azar es 25 % en tareas de cuatro opciones y 50 % en PIQA.

lm-evaluation-harness (`acc_norm`):

| Benchmark | Puntuacion | Azar |
|---|---:|---:|
| HellaSwag | 29,76 % | 25 % |
| ARC-Easy | 31,57 % | 25 % |
| ARC-Challenge | 23,98 % | 25 % |
| PIQA | 61,86 % | 50 % |
| ArithMark-3 | 38,30 % | 25 % |

AxiomicLabs reasoning benchmarks (lm-evaluation-harness):

| Benchmark | acc | acc_norm | Elementos | Azar |
|---|---:|---:|---:|---:|
| LogicMark | 42,74 % ± 0,70 | 42,80 % ± 0,70 | 5.000 | 25 % |
| Tiny Theory of Mind | 35,60 % ± 1,07 | 31,85 % ± 1,04 | 2.000 | 25 % |

BananaMind Base Bench 1.1 (runner oficial): Elo global 995; precision bruta 177/350 (50,57 %); precision ponderada 47,27 %. La categoria de Language completion alcanza 46/50 (92,0 %) con Elo 13. El intervalo de confianza del 95 % es de aproximadamente ±5 puntos.

Metricas de validacion interna:

| Metrica | exp2 |
|---|---:|
| Perplejidad de validacion | 13,6 |
| Precision de validacion | 47,1 % |
| Intelligence Index | 12,41 |

Nota del autor: la precision de validacion es inferior al 49,7 % de exp3 porque los datos de evaluacion de esta ejecucion son mas dificiles, por lo que ambos checkpoints no son directamente comparables.

No se han publicado resultados de benchmarks en la informacion disponible frente a modelos externos de referencia: las cifras anteriores solo se comparan con el nivel de azar.

## Requisitos de hardware

- VRAM estimada para inferencia: 28,5 M de parametros implican en torno a 57 MB en FP32 (4 bytes por parametro) o 28,5 MB en BF16/FP16; con KV cache para 1024 tokens y 16 capas, el consumo adicional es marginal (del orden de decenas de MB). No se han publicado cifras de consumo de VRAM medidas.
- GPU recomendadas: cualquier GPU con BF16 o FP32, incluida una GTX 1650 o una laptop sin GPU dedicada; no requiere A100, H100 ni similares.
- Cabe en GPU de consumo: si, en cualquier RTX o equivalente; incluso es viable inferencia en CPU con llama.cpp u Ollama si se convierte a GGUF con soporte total para las capas Engram y XSA. El formato serio de ejecucion es transformers con `trust_remote_code`.
- Opciones de despliegue: transformers con codigo personalizado (`custom_code`), vLLM, TGI, llama.cpp y Ollama. vLLM, TGI y llama.cpp solo funcionaran si implementan las capas de Exclusive Gated Attention y Engram; lo documentado es el uso via transformers con KV cache propia.
- Latencia y throughput estimados: no disponibles. El autor documenta que el decodificado con cache coincide con el no cacheado en aproximadamente 1e-6, pero no publica medidas de velocidad.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible modelos comparables dentro del mismo rango de tamano ni referencias directas a otros modelos from-scratch de SLM-Records, salvo la comparacion interna con exp3 (precision de validacion 49,7 % en datos mas faciles frente a 47,1 % de exp2).

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Datos en la fuente |
|---|---:|---:|---|---|---|
| Pragya-EXP2 | 28,5 M | 1024 | Apache-2.0 | Hugging Face (privado/experimental) | Si |
| exp3 (mismo autor) | no disponible | no disponible | no disponible | no disponible | Solo precision de validacion 49,7 % |
| Otros modelos de tamano similar | no disponible | no disponible | no disponible | no disponible | No incluidos en la busqueda web |

## Limitaciones y advertencias

- No es un producto y no esta alineado: no dispone de RLHF, DPO ni filtrado de seguridad documentados. El autor indica explicitamente que no es fiable a nivel factual ni seguro.
- Fallo grave de generacion: el token EOS no funciona, su probabilidad es 0, y el modelo rellena toda la ventana de 1024 tokens en cada respuesta. Esto impide su uso en chats y produce respuestas que se prolongan hasta el limite de contexto.
- Rendimiento cercano al azar en benchmarks de sentido comun y razonamiento (HellaSwag 29,76 %, ARC-Challenge 23,98 %), por debajo del azar en este ultimo caso. Riesgo alto de alucinacion y de texto incoherente.
- Tiny Theory of Mind presenta una precision bruta superior a la normalizada (35,60 % frente a 31,85 %), lo que indica sesgo hacia finales mas cortos en las puntuaciones brutas.
- Idioma unico documentado: ingles. No hay soporte multilingue y el tokenizador BPE a nivel de byte puede degradar el castellano.
- Dependencia fuerte del tokenizador: el tokenizador debe coincidir con el checkpoint porque la tabla de clases Engram se valida al cargar. Un tokenizador distinto rompe la carga.
- Requiere `trust_remote_code` en transformers y ejecuta codigo personalizado del repositorio; conviene auditar el codigo antes de desplegarlo.
- Comportamiento fuera de la ventana: mas alla de 1024 tokens el modelo re-encodifica los ultimos 1024 tokens en cada paso (ventana deslizante), sin memoria persistente.
- Licencia Apache-2.0: permite uso comercial con atribucion, pero las caracteristicas de calidad experimental hacen insostenible el despliegue en produccion.
- Repositorio practicamente sin uso: 0 descargas y 0 likes en el momento de la consulta, sin proceso de comunidad ni mantenimiento garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/RuVI-AI__Pragya-EXP2
- No se han encontrado otros enlaces (paper, blog, demo o repositorio adicional) en la informacion disponible.
