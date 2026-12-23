# oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF

## Resumen

Qwen3.6-35B-A3B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa en llama.cpp, publicado por oneiron-dev y construido a partir del drafter DFlash2 de incoai. No es un modelo generativo autonomo: se ejecuta junto a Qwen3.6-35B-A3B, propone hasta 7 tokens siguientes y el modelo objetivo los verifica en un solo paso, conservando el prefijo coincidente. El resultado medido por el autor es un incremento de velocidad de 1,54x en decodificacion (193,00 tokens/s en solitario frente a 296,42 tokens/s con el drafter) sobre una RTX 4090, con un usuario y 80 prompts de IFEval en decodificacion greedy.

El repositorio contiene pesos en formato GGUF cuantizados (variantes Q4_0 y Q4_0_D2), con un total de 660.534.784 parametros y un tamano de repositorio de 4,4 GB. La licencia es Apache 2.0 y el modelo base declarado es Qwen/Qwen3.6-35B-A3B con relacion `drafter`. Es relevante ahora porque la decodificacion especulativa es una de las pocas tecnicas que reduce la latencia de inferencia sin cambiar el modelo objetivo, y este drafter ofrece una mejora medida y reproducible en un stack muy extendido (llama.cpp).

Conviene subrayar que el modelo solo funciona con Qwen3.6-35B-A3B, requiere una build de llama.cpp con soporte para `--spec-type draft-dflash2` (el autor uso b13171) y necesita aproximadamente 1,5 GB adicionales de memoria de GPU sobre lo que ya ocupa el modelo objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (draft model) basado en DFlash2; arquitectura interna no disponible |
| Parametros totales | 660.534.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el nombre de fichero incluye `d2t114k`, sin confirmacion en la ficha) |
| Tipos de cuantizacion | Q4_0 y Q4_0_D2 (GGUF) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria: gguf) |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa derivado de incoai/Qwen3.6-35B-A3B-DFlash2, adaptado y cuantizado a GGUF para su uso en llama.cpp. Su funcion es predecir hasta 7 tokens candidatos que el modelo objetivo Qwen3.6-35B-A3B verifica en paralelo; si el prefijo coincide, se acepta y se avanza varios tokens por paso de decodificacion. El autor indica que probo varios drafters en llama.cpp y que este fue el mas rapido de la comparativa incluida en la model card.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna del drafter (transformer, atencion lineal, etc.). Como innovacion practica destacable, el fichero principal usa un vocabulario recortado (trimmed vocabulary): los tokens raros fuera de esa lista los escribe el propio Qwen, de modo que la aceleracion es menor en texto con muchos tokens poco frecuentes. El repositorio incluye tambien una variante de vocabulario completo (`qwen3.6-35b-a3b-dflash2-opqspec-Q4_0_D2.gguf`) que consume menos memoria de GPU y midio 1,51x.

## Capacidades

- Generacion de borradores de tokens para decodificacion especulativa junto a Qwen3.6-35B-A3B.
- Propuesta de hasta 7 tokens por paso (`--spec-draft-n-max 7`), verificados en un solo paso por el modelo objetivo.
- Compatibilidad con decodificacion greedy y con sampling en el modelo objetivo; el autor recomienda mantener borradores greedy en ambos casos.
- Integracion con llama.cpp mediante `--spec-type draft-dflash2` y el parametro `-md` para cargar el drafter.
- Soporte de `--spec-draft-p-min 0` para controlar el umbral minimo de aceptacion de borradores.
- No es un modelo conversacional ni de razonamiento por si mismo: no genera respuestas finales, solo candidatos que el modelo objetivo acepta o descarta.
- Capacidades multilingues: no disponibles; la ficha declara unicamente ingles (`en`).

## Casos de uso

- Aceleracion de inferencia en un unico usuario: en despliegues interactivos (chat local, asistentes de escritorio) donde la latencia por token es el cuello de botella, el drafter eleva el throughput de 193,00 a 296,42 tokens/s en RTX 4090, una mejora de 1,54x.
- Servidores llama.cpp de baja concurrencia: en entornos con pocas peticiones simultaneas, la decodificacion especulativa reduce el tiempo de respuesta sin cambiar el modelo objetivo ni la calidad del resultado.
- Evaluacion comparativa de drafters: el repositorio incluye una comparativa de drafters en llama.cpp y sirve como referencia para medir el impacto de distintos borradores sobre Qwen3.6-35B-A3B.
- Pipelines de generacion offline con presupuesto de latencia ajustado: por ejemplo, generacion de resumenes o extraccion de campos en lotes pequenos donde el coste por token importa y la concurrencia es baja.
- Pruebas de reproducibilidad de decodificacion especulativa: el autor documenta comandos exactos, version de llama.cpp (b13171) y ajustes del benchmark, lo que permite reproducir la medicion de 1,54x en un entorno controlado.
- Integracion en herramientas de desarrollo local sobre GPU de consumo: con aproximadamente 1,5 GB extra de VRAM sobre el modelo objetivo, es viable en tarjetas de gama alta de consumo (el autor lo valida en RTX 4090) para asistentes de codigo o generacion de texto local.
- Ajuste fino de parametros de especulacion: permite experimentar con `--spec-draft-n-max` y `--spec-draft-p-min` para encontrar el equilibrio entre velocidad y tasa de aceptacion en un flujo concreto.

## Benchmarks y rendimiento

| Metrica | Qwen3.6 35B A3B solo | Con DFlash2 | Mejora |
|---|---|---|---|
| Throughput de decodificacion (tokens/s) | 193,00 | 296,42 | 1,54x |
| Throughput con sampling probabilistico (`--spec-draft-sampling probabilistic`) | no disponible | no disponible | 1,18x (segun el autor, peor que greedy) |
| Variante de vocabulario completo (`opqspec`) | no disponible | no disponible | 1,51x |

Condiciones del benchmark: RTX 4090, un usuario, 80 prompts de IFEval, decodificacion greedy, llama.cpp b13171, tasas ponderadas con los ajustes del benchmark (no los valores por defecto del servidor). El autor indica que midio 1,54x tanto con decodificacion greedy como con sampling activado en 16 prompts. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible, lo cual es coherente con la naturaleza de drafter del modelo.

## Requisitos de hardware

- VRAM adicional estimada: aproximadamente 1,5 GB sobre la memoria que ocupa Qwen3.6-35B-A3B (segun el autor).
- GPU recomendada: RTX 4090 (entorno donde se midio el benchmark). No se especifican otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en tarjetas con margen suficiente para el modelo objetivo mas 1,5 GB adicionales; el autor lo valida en RTX 4090.
- Opciones de despliegue: llama.cpp (llama-server) con soporte para `--spec-type draft-dflash2`; el autor uso la build b13171. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 296,42 tokens/s con el drafter frente a 193,00 tokens/s sin el, en las condiciones del benchmark (RTX 4090, un usuario, 80 prompts de IFEval, greedy).
- Nota de escalado: el autor advierte de que el drafting suele acelerar con un unico usuario; con multiples usuarios puede ser mas rapido usar decodificacion por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF | 660.534.784 | no disponible | 1,54x sobre Qwen3.6-35B-A3B (RTX 4090, greedy, IFEval) | apache-2.0 | Hugging Face, GGUF |
| incoai/Qwen3.6-35B-A3B-DFlash2 | no disponible | no disponible | drafter de origen; el autor indica que el suyo es mas rapido que el publico | no disponible | Hugging Face |
| Variante de vocabulario completo del mismo repo (`opqspec`) | no disponible | no disponible | 1,51x, menos VRAM que la variante principal | apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.6-35B-A3B (modelo objetivo, sin drafter) | no disponible | no disponible | 193,00 tokens/s en solitario | no disponible | Hugging Face |

No se dispone de datos suficientes para comparar con otros drafters de terceros (por ejemplo, borradores de tipo EAGLE o Medusa) fuera de la comparativa interna que menciona el autor.

## Limitaciones y advertencias

- Solo funciona con Qwen3.6-35B-A3B; no es compatible con otros modelos.
- Requiere una build de llama.cpp con soporte para `--spec-type draft-dflash2` (el autor uso b13171); versiones anteriores no lo soportaran.
- Consume aproximadamente 1,5 GB adicionales de VRAM sobre el modelo objetivo.
- El fichero principal usa un vocabulario recortado: la aceleracion disminuye en texto con muchos tokens raros, que debe escribir el propio Qwen.
- La verificacion de varios tokens a la vez puede alterar empates cercanos entre tokens, de modo que el texto generado puede cambiar respecto a Qwen sin drafter incluso en decodificacion greedy. Si se necesita exactamente la salida de Qwen, hay que prescindir del drafting.
- No usar `--spec-draft-sampling probabilistic` con este fichero: segun el autor, reduce la mejora a 1,18x.
- La mejora de 1,54x corresponde a un unico usuario; con multiples usuarios la decodificacion por lotes puede ser mas rapida.
- La cifra de 1,82x que aparecia en versiones anteriores de la ficha correspondia a un fichero antiguo medido con otros prompts; no debe interpretarse la cifra actual como una regresion.
- El modelo declara unicamente ingles (`en`); no hay datos sobre otros idiomas.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un drafter, la calidad final depende del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar tambien la licencia del modelo objetivo Qwen3.6-35B-A3B antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF
- Modelo base (objetivo): https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Drafter de origen (incoai): https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- GGUF del modelo objetivo usado en el benchmark: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF/resolve/main/oneiron-release.json
