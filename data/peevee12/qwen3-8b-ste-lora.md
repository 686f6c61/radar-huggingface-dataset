# PeeVee12/qwen3-8b-ste-lora

## Resumen

`PeeVee12/qwen3-8b-ste-lora` es un adaptador LoRA para el modelo cuantizado a 4 bits `mlx-community/Qwen3-8B-4bit`, desarrollado por el usuario PeeVee12 como proyecto de aprendizaje. Su proposito es forzar al modelo base a redactar respuestas tecnicas siguiendo el estandar ASD-STE100 Simplified Technical English: frases cortas, voz activa, instrucciones numeradas con una sola accion por paso, ausencia de verbos modales y advertencias que comienzan con un imperativo.

El adaptador se entrena en dos fases: un ajuste supervisado (QLoRA sobre las 16 capas superiores del transformer, con rango 8) seguido de una pasada corta de DPO (Direct Preference Optimization) que reduce los bucles de pasos repetidos aproximadamente 5 veces respecto a la version solo-SFT. El modelo base Qwen3-8B aporta la capacidad de generacion y razonamiento; el adaptador solo modifica el estilo de salida, no la correccion tecnica.

Es relevante como ejemplo reproducible de un pipeline completo de alineacion de estilo sobre un modelo abierto pequeno (8B parametros, cuantizado a 4 bits para Apple Silicon), con evaluacion cuantitativa del efecto del DPO sobre la estructura de las respuestas. No es un modelo para produccion en dominios peligrosos: el propio autor advierte que no mejora la exactitud factual del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen3-8B (transformer decoder-only), cuantizado a 4 bits en formato MLX |
| Parametros totales | 9,7 M entrenables en el adaptador (0,12 % del modelo base); el modelo base Qwen3-8B tiene ~8,2 B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens durante el entrenamiento; el modelo base Qwen3-8B soporta hasta 32 768 tokens (no verificado en esta ficha) |
| Tipos de cuantizacion | 4 bits (MLX) en el modelo base; el adaptador se distribuye en precision de entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Adaptador MLX (libreria `mlx-lm`), compatible con el modelo base `mlx-community/Qwen3-8B-4bit` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las 16 capas superiores de los 36 bloques del transformer Qwen3-8B, en las proyecciones q, k, v, o, gate, up y down. Se entrena con QLoRA mediante `mlx_lm.lora` (mlx-lm 0.32.2) en un Apple M2 Max, con rango 8, escala 20,0, dropout 0,0, batch 4 y longitud maxima de 512 tokens. La tasa de aprendizaje es 1e-5 con 50 pasos de warmup lineal y decaimiento coseno; la perdida se calcula solo sobre los tokens de respuesta. El checkpoint publicado corresponde a la iteracion 500 de 950 (aproximadamente una epoca), con perdida de validacion que baja de 2,542 a 1,229.

Los datos de la fase SFT son 2 090 ejemplos de un solo turno (1 882 de entrenamiento, 104 de validacion, 104 de test) repartidos en 15 dominios tecnicos y cuatro tipos de peticion: procedimientos, descripciones, avisos de seguridad y resolucion de problemas. Las preguntas y las respuestas de referencia en STE las generaron modelos Claude, y cada respuesta tuvo que superar un verificador STE basado en reglas.

La fase DPO parte del adaptador SFT y usa 76 pares de entrenamiento y 7 de validacion, con beta 0,1, tasa 1e-6, warmup de 10 pasos, decaimiento coseno, 2 pares por paso y 20 pasos (checkpoint elegido entre 10, 20, 30 y 38). Los pares se construyeron generando 4 respuestas por prompt con el modelo SFT sobre 941 prompts de procedimiento y troubleshooting; la respuesta rechazada es la que contiene un bucle real (paso duplicado adyacente, paso repetido 3 o mas veces o bloque repetido), un corte o un error del verificador STE; la elegida es una respuesta limpia al mismo prompt, de longitud similar para evitar que DPO aprenda simplemente "mas corto gana". Un juez LLM a ciegas descarto los pares donde la elegida era menos correcta o menos segura, dejando 83 de 141.

## Capacidades

- Generacion de texto en ingles con estilo ASD-STE100: instrucciones numeradas, una accion por paso, frases cortas, voz activa y sin verbos modales.
- Redaccion de procedimientos paso a paso, descripciones tecnicas, avisos de seguridad y guias de resolucion de problemas en 15 dominios tecnicos.
- Avisos de seguridad que comienzan con un imperativo, conforme al estandar STE.
- Funciona sin prompt de sistema: el estilo esta aprendido en los pesos del adaptador.
- Entrenado con el modo de razonamiento desactivado (`enable_thinking=False`); no se ha validado su comportamiento con etiquetas think activas.
- Capacidad de razonamiento, codigo y matematicas heredada del modelo base Qwen3-8B, aunque no evaluada en esta ficha.
- Soporte de tool calling y function calling: no disponible (no documentado para el adaptador; depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: limitadas al ingles; el adaptador se entreno solo con datos en ingles.

## Casos de uso

- Redaccion de manuales de usuario y guias de mantenimiento: el adaptador produce procedimientos numerados con una accion por paso y voz activa, lo que reduce el tiempo de edicion para cumplir el estandar STE en documentacion tecnica en ingles.
- Generacion de avisos de seguridad en fichas de producto: las respuestas de advertencia empiezan con un imperativo y son un 15 % mas cortas tras el DPO, adecuadas para etiquetas y manuales donde el espacio es limitado.
- Creacion de contenido de formacion para operarios: el estilo STE (frases cortas, sin modales) mejora la comprension de instrucciones por parte de lectores no nativos de ingles.
- Prototipado de asistentes de soporte tecnico interno: el adaptador responde en formato de pasos numerados sin necesidad de prompt de sistema, lo que simplifica la integracion en un chat interno.
- Generacion de borradores de procedimientos de troubleshooting para revision humana: el modelo produce una estructura consistente (pasos, comprobaciones) que un tecnico puede validar y corregir; el bucle de pasos repetidos se reduce a ~0,8 % de las respuestas.
- Investigacion sobre alineacion de estilo con DPO: el repositorio documenta el pipeline completo (SFT + construccion de pares + juez LLM + evaluacion A/B) y sirve como referencia reproducible para experimentos similares en modelos pequenos.
- Evaluacion de modelos cuantizados en Apple Silicon: al ejecutarse con `mlx-lm` sobre un M2 Max, es un caso practico para medir el coste de adaptar un modelo 8B a 4 bits en hardware de consumo.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de test reservado: 104 prompts × 5 muestras = 520 respuestas por modelo, con temperatura 0,7, top_p 0,8 y sin prompt de sistema.

| Metrica | SFT solo (`runA-iter500`) | SFT + DPO (main) |
|---|---|---|
| Bucles reales en respuestas de procedimiento/troubleshooting | 10 / 255 (3,9 %) | 2 / 255 (0,8 %) |
| Tasa de aprobacion del verificador STE | 94,6 % | 95,2 % |
| Aprobacion (sin contar frases de estado como "is closed") | 97,9 % | 98,3 % |
| Palabras por respuesta | 134 | 122 |
| Respuestas cortadas por longitud maxima | 2 | 0 |

Comparacion por prompt: el DPO tuvo menos bucles en 7 prompts y mas en 1 (p ≈ 0,06). Las respuestas son un 9 % mas cortas, y un 15 % mas cortas en avisos de seguridad.

Comprobacion ciega de correccion y seguridad: 52 prompts de test, ambos ordenes A/B, juzgados por Claude Sonnet.

| Criterio | Gana SFT solo | Gana SFT + DPO | Empate |
|---|---|---|---|
| Mas correcto tecnicamente | 23 | 19 | 10 |
| Mas seguro | 19 | 19 | 14 |

Sin diferencia significativa (p ≈ 0,6 y 1,0).

Referencia sobre 40 prompts de evaluacion separados:

| Configuracion | Tasa de aprobacion |
|---|---|
| Modelo base sin instrucciones | 10 % |
| Modelo base con reglas STE en el prompt de sistema | 65 % |
| Adaptador SFT sin prompt de sistema | 92,5 % |

## Requisitos de hardware

- El modelo base esta cuantizado a 4 bits en formato MLX, por lo que ocupa aproximadamente 4-5 GB de memoria unificada en Apple Silicon (estimacion basada en 8B parametros a 4 bits; no publicada en la model card).
- Entrenado en un Apple M2 Max; el adaptador (0,1 GB de repo) se carga junto al modelo base con `mlx-lm`.
- Cabe en Mac con Apple Silicon de 16 GB o mas de memoria unificada; no se documenta soporte para GPU NVIDIA en este repositorio (el formato MLX es especifico de Apple Silicon).
- Opciones de despliegue: `mlx-lm` (libreria oficial del adaptador). No hay conversion documentada a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PeeVee12/qwen3-8b-ste-lora | 9,7 M entrenables sobre Qwen3-8B 4-bit | 512 tokens en entrenamiento | Adaptador STE para Qwen3-8B | Apache 2.0 | Hugging Face (MLX) |
| Qwen3-8B (base) | ~8,2 B | 32 768 tokens (segun documentacion de Qwen3) | LLM generalista | Apache 2.0 | Hugging Face, amplio ecosistema |
| mlx-community/Qwen3-8B-4bit | ~8,2 B (4 bits) | 32 768 tokens | Version cuantizada del base | Apache 2.0 | Hugging Face (MLX) |
| PeeVee12/qwen3-8b-ste-lora (runA-iter500) | 9,7 M entrenables | 512 tokens | Version solo-SFT del adaptador | Apache 2.0 | Hugging Face (tag `runA-iter500`) |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no mejora la correccion tecnica del modelo base: la evaluacion ciega encontro errores graves de seguridad y factuales en ambas versiones (por ejemplo, retirar superficies de control de aeronaves para engrasar una bisagra, colocar un interruptor de emergencia en un armario cerrado, tratar un encendedor de superficie caliente como luz piloto o no vaciar un calentador de agua antes de cambiar una resistencia).
- No seguir sus procedimientos en trabajos electricos, presurizados, con combustible u otras tareas peligrosas; usar el manual del fabricante y personal cualificado.
- Las respuestas son mas cortas tras el DPO (un 9 % en general, un 15 % en avisos de seguridad) y las de troubleshooting terminan con menos frecuencia con un paso de prueba final.
- Los bucles no desaparecen: aproximadamente 1 de cada 125 respuestas de procedimiento o troubleshooting sigue conteniendo un bucle.
- El verificador STE es heuristico, no un validador formal del estandar.
- El adaptador solo se entreno en ingles y con datos generados por modelos Claude; puede heredar sesgos de esos datos.
- No se ha evaluado el comportamiento con el modo de razonamiento activado ni con prompts de sistema.
- Uso comercial permitido por la licencia Apache 2.0, pero el autor desaconseja explicitamente su uso en aplicaciones reales sin revision humana.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PeeVee12/qwen3-8b-ste-lora
- Version solo-SFT (tag): https://huggingface.co/PeeVee12/qwen3-8b-ste-lora/tree/runA-iter500
- Modelo base: https://huggingface.co/mlx-community/Qwen3-8B-4bit
- Libreria MLX LM: https://github.com/ml-explore/mlx-lm
