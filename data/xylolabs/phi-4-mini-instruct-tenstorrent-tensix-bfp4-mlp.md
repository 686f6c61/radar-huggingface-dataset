# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion especializada de microsoft/Phi-4-mini-instruct preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (chips Blackhole y Wormhole) mediante el runtime `ttnn` de `tt-metal` y la herramienta `tensix-runner`. El modelo no introduce cambios en la arquitectura del original: redistribuye los pesos en tiles Tensix con formato de punto flotante en bloque (`bfloat4_b` para las capas MLP, `bfloat8_b` para la atencion, resto en BF16) y los empaqueta en el directorio `bfp4-packed/`.

La cuantizacion consigue reducir el repositorio a 4,689 GB empaquetados con una divergencia media de KL frente al modelo BF16 de 0,050273 sobre 16.312 posiciones en ingles y coreano, y mantiene una coincidencia de decodificacion voraz con Transformers de 32/32 tokens, con PCC >= 0,999988 en las capas 0, 16 y 31. En Blackhole p300c (180 W) alcanza 5.399,67 tok/s de prefill (pp512) y entre 114 y 158 tok/s de decodificacion segun el numero de chips, con 0,629 J/token en configuracion monochip.

Es relevante porque las opciones abiertas de inferencia sobre silicio de Tenstorrent siguen siendo escasas y este checkpoint ofrece una via reproducible (descarga del directorio `bfp4-packed/` y ejecucion con `tensix-runner` v0.2.0 o superior) para desplegar un modelo de instrucciones en ingles sobre hardware no NVIDIA con metricas de energia publicadas. El modelo base es de tipo decoder-only compacto de la familia Phi-4-mini, orientado a generacion de texto con ventana de contexto amplia frente a su tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base microsoft/Phi-4-mini-instruct) cuantizado en tiles Tensix |
| Parametros totales | no disponible (el recuento del hub no esta verificado y no se infiere tamano de pesos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP) y BFP8 (`bfloat8_b` en atencion); el resto de tensores en BF16; empaquetado como tiles Tensix en `bfp4-packed/` |
| Idiomas soportados | en (ingles; la evaluacion KL incluye posiciones en coreano) |
| Licencia | MIT (declarada por el modelo base; cambios en `NOTICE`) |
| Formato de pesos | Tensix tiles empaquetados (`bfp4-packed/`, formato `safetensors`/tiles nativos), conversibles a BF16 con `python -m tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El checkpoint es una receta de post-cuantizacion sobre microsoft/Phi-4-mini-instruct, no un modelo entrenado desde cero. La arquitectura subyacente es un transformer decoder-only de la familia Phi-4-mini, con capas de atencion (al menos 32 capas indexadas de 0 a 31 segun las comprobaciones PCC publicadas), bloques MLP separados y proyecciones estandar. La cuantizacion realizada por Xylolabs aplica `bfloat4_b` a los tensores de los bloques MLP y `bfloat8_b` a los de atencion, manteniendo el resto en BF16, y reempaqueta todo en tiles Tensix con un formato de punto flotante en bloque propio del acelerador.

No se publican detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo original paso por RLHF o DPO; esa informacion corresponde al modelo base y no aparece en esta ficha. La innovacion tecnica relevante de este release es la ruta de cuantizacion (herramienta `tensix-bfp-gptq`) y el runtime de ejecucion (`tensix-runner`) que permiten decodificacion trazada en batch 1 sobre chips Blackhole p300c y, segun el README, tambien Wormhole. La evaluacion publicada usa 16.312 posiciones en ingles y coreano como conjunto de calibracion/validacion para el KL, y comparacion token a token de la decodificacion voraz contra Transformers.

## Capacidades

- Generacion de texto autoregresiva en ingles, heredada de Phi-4-mini-instruct.
- Instrucciones de chat y seguimiento de prompts conversacionales (variante `instruct`).
- Razonamiento y resolucion de problemas de nivel medio segun el modelo base.
- Soporte de generacion de codigo derivado del modelo original (no verificado especificamente en esta cuantizacion).
- Decodificacion voraz determinista: coincide con Transformers en 32/32 tokens segun la model card.
- Ejecucion sobre hardware Tenstorrent Tensix (Blackhole p300c y, segun el README, Wormhole) con `ttnn` 0.83.0 y `tensix-runner`.
- Desempaquetado a BF16 para ejecucion alternativa con herramientas Python (`tensix-bfp-gptq`).
- Soporte multi-chip: configuraciones de 1, 2 y 4 chips con mediciones publicadas.
- Capacidades de tool calling, agentes/function calling, vision, audio o thinking mode: no disponibles o no documentadas en esta cuantizacion.

## Casos de uso

- Inferencia sobre aceleradores Tenstorrent no NVIDIA: desplegar un chat de instrucciones en ingles sobre TT-QuietBox 2 o una estacion con Blackhole p300c usando `tensix-runner run bfp4-packed`, con consumo de 75,6 W y 0,629 J/token en una sola tarjeta, lo que hace viable convertir un equipo de baja potencia en servidor de generacion de texto.
- Evaluacion de eficiencia energetica en centros de investigacion: usar el modelo como banco de pruebas reproducible con metricas publicas de pp512, tg128 a distintas profundidades (d=0, d=4096), potencia y J/token para comparar configuraciones de 1, 2 y 4 chips.
- Prototipado de agentes sobre lateralidad de hardware: integrar `tensix-runner` v0.2.0 como backend de un agente en ingles que realice tareas de resumen, extraccion o Q&A, aprovechando los 154,63 tok/s de decodificacion sostenida en 2 chips para reducir el tiempo por paso.
- Servicio de chat de bajo coste en ingles: con 114 a 158 tok/s de decodificacion y un prompt throughput de 5.399 a 9.339 tok/s, puede servir peticiones cortas en un entorno interno con requisitos de consumo estrictos.
- Investigacion de cuantizacion en punto flotante en bloque: el checkpoint y las herramientas `tensix-bfp-gptq` y `tensix-runner` permiten medir el efecto de `bfloat4_b` en MLP frente a `bfloat8_b` en atencion y reproducir el KL de 0,050273 frente a BF16.
- Portabilidad y compatibilidad de modelos: el directorio `bfp4-packed/` puede desempaquetarse a BF16 con `python -m tensix_bfp.packed unpack` para validar la calidad del cuantizado frente a microsoft/Phi-4-mini-instruct en un pipeline de CI o de evaluacion offline.
- Pruebas de integracion en redes de desarrollo: al ser un artefacto empaquetado y versionado con runtime propio, encaja en flujos de testing de drivers, compiladores `ttnn` y kernels sin depender de un checkpoint completo en BF16.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor:

| Metrica | Valor |
|---|---|
| Tamano empaquetado (`bfp4-packed/`) | 4,689 GB |
| Mean KL a BF16 | 0,050273 |
| Cobertura de evaluacion KL | 16.312 posiciones (ingles y coreano) |
| Coincidencia de decodificacion voraz con Transformers | 32/32 tokens |
| PCC en capas 0, 16 y 31 | >= 0,999988 |

Rendimiento en Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificacion trazada, MTP off, `ttnn` 0.83.0):

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificacion sostenida (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| 2 | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| 4 | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta variante cuantizada en la informacion disponible; los datos de calidad corresponden al modelo base y al KL frente a BF16.

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Tensix, en particular Blackhole p300c (TT-QuietBox 2) segun las mediciones; el README menciona compatibilidad con Wormhole.
- VRAM estimada: no aplicable, el modelo corre en memoria de los chips Tensorrent; el repositorio empaquetado ocupa 4,689 GB y puede desempatarse a BF16, cuyo requisito exacto no se publica.
- GPU recomendadas: no aplica para la ruta nativa; para la ejecucion en NVIDIA se requiere una conversion adicional a BF16 o a una cuantizacion compatible con `transformers`/`vLLM`, no documentada aqui.
- Consumer GPU: no cabe en GPUs de consumo por la ruta nativa de Tenstorrent; la ruta BF16/cuantizada a GGUF no esta soportada oficialmente por el autor.
- Opciones de despliegue: `tensix-runner` v0.2.0 o superior, `ttnn` 0.83.0 y `tt-metal`; conversiones con `tensix-bfp-gptq`; no se documenta soporte con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 5.399,67 a 9.339,22 tok/s de prefill (pp512) y 114,34 a 158,71 tok/s de decodificacion segun 1, 2 o 4 chips, con 0,629 a 1,278 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP (este) | no disponible en la ficha; base Phi-4-mini | no disponible | KL 0,050273 vs BF16; 114-159 tok/s decodificacion en Blackhole; 0,629 J/tok en 1 chip | MIT | Hugging Face, runtime Tenstorrent |
| microsoft/Phi-4-mini-instruct | no disponible en esta ficha | no disponible | referencia BF16 de comparacion (32/32 tokens) | MIT | Hugging Face, ecosistema transformers |
| Otros cuantizados de Phi-4-mini (GGUF/AWQ) | misma base | igual al base | no disponible | MIT | Comunidad, vLLM/llama.cpp |

El resto de alternativas (variantes Q4_K_M, AWQ, GPTQ-Squeeze y similares) no aportan datos comparables en la informacion suministrada.

## Limitaciones y advertencias

- La model card declara solo ingles como idioma soportado, aunque la evaluacion KL incluye posiciones en coreano; el rendimiento en idiomas distintos del ingles no esta garantizado.
- Es una cuantizacion a 4 bits en bloque para MLP: existe perdida de calidad cuantificada en un KL medio de 0,050273 frente a BF16, con riesgo de degradacion en tareas sensibles a precision numerica.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada; los sesgos del modelo base no se reevaluaron.
- Riesgo de alucinacion: el del modelo base, no mitigado por cuantizacion; no se han publicado evaluaciones de factualidad de esta variante.
- Restricciones de licencia: MIT, uso comercial permitido, pero se debe mantener el aviso de copyright y la cita a microsoft/Phi-4-mini-instruct; cambios documentados en `NOTICE`, con `CODE_LICENSE` para las herramientas auxiliares.
- Contexto y memoria: la longitud de contexto maxima no se especifica en la ficha; la medicion tg128 d=4096 muestra una caida del rendimiento respecto a d=0 (115 vs 96 tok/s en 1 chip y 154 vs 133 tok/s en 4 chips), lo que sugiere coste de atencion creciente.
- Dependencia de la version del kernel y del runtime: las mediciones corresponden a `ttnn` 0.83.0, kernels del 2026-12-14 y `tensix-runner` en un rango de fechas concreto; resultados pueden variar con versiones distintas.
- La cuantizacion no es compatible directamente con transformers sin desempaquetar a BF16; el flujo `transformers` indicado en el hub no garantiza ejecucion nativa sobre Tensix.
- El README indica que es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent.
- No se han evaluado tareas de razonamiento, codigo o tool calling en esta cuantizacion, por lo que no hay garantia de que la calidad se mantenga en esos dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runtime de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Benchmarks completos: `BENCHMARKS.md` en el repositorio del modelo
- Repositorio del modelo relacionado (referenciado en el promt de descarga): https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix
