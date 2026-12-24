# ReuvenP/Llama-3.1-8B-VerusCoding-SFT1

## Resumen

Llama-3.1-8B-VerusCoding-SFT1 es un ajuste fino de `meta-llama/Llama-3.1-8B-Instruct` orientado a la generacion de implementaciones y anotaciones de prueba en Verus, un lenguaje de verificacion formal para Rust. Lo publica el autor ReuvenP (Reuven Peleg y Guy Katz) como parte del trabajo *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*, y corresponde a la variante SFT1, resultado de 6 horas de supervised fine-tuning sobre pares (especificacion, implementacion) extraidos de VeruSyn.

El modelo recibe una especificacion formal escrita en un fichero `.rs` de Verus y devuelve, en un unico turno, un bloque de codigo `verus` con la implementacion y las anotaciones de prueba necesarias para que el verificador las acepte. Resuelve un problema muy concreto: los modelos generalistas de 8B apenas generan codigo Verus que pase verificacion (3,0 % de Accuracy@1 en el base), mientras que este ajuste eleva esa cifra al 15,4 %, y sirve ademas como punto de partida para las variantes SFT2 y GRPO del mismo trabajo.

Es relevante ahora porque muestra como el ajuste supervisado con datos filtrados de dominios muy especializados, seguido de RL guiado por verificador, mejora de forma medible una tarea de verificacion formal que los LLM generalistas resuelven de manera casi nula. Al ser un merge completo de LoRA sobre el modelo base de 8.030 millones de parametros, se puede desplegar con el stack habitual de Llama 3.1 y contexto de hasta 8.192 tokens heredado del base, aunque el entrenamiento se hizo con longitud maxima de 1.024 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos completos resultantes del merge de un adaptador LoRA |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens en el modelo base; entrenado con longitud maxima de 1.024 tokens |
| Tipos de cuantizacion | no disponible en la informacion del autor; al ser safetensors de Llama 3.1 es cuantizable a 8 y 4 bits con herramientas estandar (GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Llama 3.1 Community License (etiqueta `llama3.1`) |
| Formato de pesos | safetensors (libreria `transformers`, repo de 16,1 GB) |

## Arquitectura y entrenamiento

El modelo es un Llama 3.1 de 8.030 millones de parametros en configuracion Instruct, con atencion por grupos (GQA) y RoPE, heredado de `meta-llama/Llama-3.1-8B-Instruct`. Sobre ese base se aplico un LoRA de rango 128 y dropout 0,05, con tasa de aprendizaje 1e-5 constante tras el warmup, tamano de lote efectivo 32 y longitud maxima de secuencia 1.024 tokens. El entrenamiento duro 6 horas, con 7.691 pasos de optimizador, sobre 8 GPU NVIDIA L40S usando TRL 0.28.0 y Accelerate 1.12.0. El adaptador se fusiono posteriormente en el modelo base, de modo que el repositorio contiene pesos completos y no requiere cargar un LoRA aparte.

Los datos proceden de la Parte 1 de VeruSyn, convertida a pares (especificacion, implementacion), deduplicada y filtrada para descartar especificaciones debiles, quedando 1.144.161 muestras. La innovacion metodologica del trabajo no esta en esta variante concreta, sino en comparar el SFT puro con una etapa posterior de RL guiado por el verificador Verus (GRPO): el SFT1 que aqui se publica actua como base tanto del SFT2 como del adaptador GRPO, y es la referencia contra la que se mide la mejora del RL.

## Capacidades

- Generacion de implementaciones en Verus (Rust con anotaciones de verificacion formal) a partir de una especificacion dada.
- Generacion de anotaciones de prueba (`requires`, `ensures`, invariantes, `decreases`) en un unico turno por especificacion.
- Formato de salida estructurado: responde con un bloque de codigo etiquetado como `verus`.
- Conversacion de un turno: el caso de uso previsto es el de especificacion a implementacion, con plantilla de chat de Llama 3.1.
- Capacidades residuales del base Llama 3.1-8B-Instruct (generacion de texto y codigo general en ingles), aunque no han sido evaluadas tras el ajuste.
- No dispone de capacidades declaradas de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Sintesis de funciones verificadas para bibliotecas Rust criticas: el modelo recibe la especificacion formal de una funcion (precondiciones y postcondiciones) y devuelve una implementacion candidata que despues se valida con Verus `--no-cheating` en el propio pipeline.
- Asistente dentro de un flujo de CI para verificacion formal: al integrar el modelo en un job que extrae la especificacion del fichero fuente, pide la implementacion, reinserta solo el cuerpo generado en el fichero original y ejecuta el verificador, se obtiene una comprobacion automatica de cada propuesta sin depositar confianza en el texto de salida.
- Generacion de datos sinteticos de entrenamiento: el modelo puede producir pares (especificacion, implementacion) adicionales que se filtran con Verus para ampliar conjuntos orientados a verificacion, aprovechando su Accuracy@5 del 22,7 %.
- Prototipado de especificaciones: para investigadores que redactan especificaciones en Verus, el modelo sirve como primer borrador de implementacion y revela si la especificacion es demasiado debil (por ejemplo, aceptando una solucion trivial con un valor constante).
- Docencia en metodos formales: un estudiante puede comparar su implementacion con la del modelo y pasar ambas por el verificador, usando el modelo como generador de ejemplos comentados.
- Evaluacion comparativa de metodos de ajuste: al ser la variante SFT1 del paper, sirve como linea base reproducible para medir tecnicas de RL guiado por verificador sobre el mismo conjunto de tareas Vericoding (2.166 tareas).
- Automatizacion de tareas de traduccion especificacion-implementacion en equipos de verificacion: con `temperature=0` y decodificacion greedy el comportamiento es determinista, lo que facilita reproducir fallos de verificacion.

## Benchmarks y rendimiento

Evaluacion en el benchmark Vericoding, parte Verus (2.166 tareas), con Verus 0.2025.12.23.ab8296c. Accuracy@1 con temperatura 0 y Accuracy@5 con temperatura 1,0 y top-p 0,9. Cada configuracion se entreno una sola vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Llama-3.1-8B-Instruct) | 3,0 % | 3,7 % |
| **SFT1 (6 h SFT): este modelo** | 15,4 % | 22,7 % |
| SFT2 (SFT1 + 6 h SFT) | 16,2 % | 23,0 % |
| GRPO (SFT1 + 6 h RL guiado por verificador) | 20,2 % | 26,6 % |
| Continuous SFT (12 h SFT) | 15,9 % | 22,8 % |

## Requisitos de hardware

- VRAM estimada: en BF16/FP16 los 8.030 millones de parametros requieren aproximadamente 16 GB solo para pesos, mas KV cache y activaciones; el repo ocupa 16,1 GB en safetensors.
- Cuantizacion a 8 bits: unos 8-9 GB de pesos; a 4 bits (GGUF Q4_K_M, AWQ o GPTQ), en torno a 5-6 GB, dejando margen para cache y activaciones.
- GPU recomendadas: para entrenamiento se usaron 8 x NVIDIA L40S; para inferencia en BF16 son adecuadas A100 40 GB, H100 80 GB, L40S o A6000 48 GB.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en tarjetas de 8-12 GB (RTX 3060 Ti, 4060 Ti 16 GB, 4070, 3080/4080) y en BF16 o 8 bits en tarjetas de 16-24 GB (RTX 4090, 3090, 4080).
- Opciones de despliegue: `transformers` (el ejemplo de la model card usa `AutoModelForCausalLM` con `device_map="auto"`), Text Generation Inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y cuantizaciones GGUF para llama.cpp u Ollama si se generan a partir de los safetensors.
- Latencia y throughput: no disponible; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vericoding Verus Acc@1 / Acc@5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Instruct (base) | 8,03 B | 8.192 | 3,0 % / 3,7 % | Llama 3.1 Community | Abierto |
| **Llama-3.1-8B-VerusCoding-SFT1** | 8,03 B | 8.192 (entrenado a 1.024) | 15,4 % / 22,7 % | Llama 3.1 Community | Abierto en HF |
| Llama-3.1-8B-VerusCoding-SFT2 | 8,03 B | 8.192 (entrenado a 1.024) | 16,2 % / 23,0 % | Llama 3.1 Community | No disponible como repo independiente en la informacion dada |
| Llama-3.1-8B-VerusCoding-GRPO | 8,03 B | 8.192 (entrenado a 1.024) | 20,2 % / 26,6 % | Llama 3.1 Community | No disponible como repo independiente en la informacion dada |
| Continuous SFT (12 h SFT) | 8,03 B | 8.192 (entrenado a 1.024) | 15,9 % / 22,8 % | Llama 3.1 Community | No disponible como repo independiente en la informacion dada |

No se dispone de datos de otros modelos publicos especializados en generacion de Verus con los que comparar directamente.

## Limitaciones y advertencias

- La aceptacion del verificador solo demuestra que el codigo cumple la especificacion suministrada, no que la especificacion refleje la intencion real; una postcondicion debil puede satisfacerse trivialmente, por ejemplo devolviendo una constante.
- Riesgo de que el modelo modifique la propia especificacion dentro de la respuesta: la model card advierte de que no hay que verificar la respuesta tal cual; hay que extraer solo la implementacion y reinsertarla en el fichero original antes de ejecutar Verus con `--no-cheating`.
- Evaluado unicamente sobre funciones individuales; no hay evidencia de comportamiento en modulos, traits, concurrencia o proyectos Verus completos.
- Modelo entrenado y evaluado solo en ingles; no hay datos sobre otros idiomas.
- Ventana de entrenamiento limitada a 1.024 tokens, muy inferior al contexto de 8.192 del base, por lo que especificaciones largas pueden quedar fuera de distribucion.
- Licencia Llama 3.1 Community: el uso comercial esta permitido pero sujeto a la Acceptable Use Policy de Meta y a las condiciones de la licencia, no es una licencia permisiva tipo Apache 2.0.
- Cada configuracion se entreno una unica vez y el autor no publica intervalos de confianza, por lo que diferencias pequenas entre variantes (por ejemplo 15,4 % frente a 15,9 %) deben interpretarse con cautela.
- El repositorio no tiene descargas ni valoraciones registradas en el momento de la consulta, lo que reduce la evidencia externa sobre su reproducibilidad.
- Alucinacion: como cualquier LLM de 8B, puede emitir anotaciones de prueba sintacticamente plausibles pero semanticamente incorrectas; el filtro debe ser siempre el verificador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReuvenP/Llama-3.1-8B-VerusCoding-SFT1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Codigo del trabajo: https://github.com/R-Peleg/verus_coding
- Verus (verificador): https://github.com/verus-lang/verus
- Cita del trabajo: Peleg, Reuven y Katz, Guy (2026), *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code* (sin enlace directo disponible)
- Financiacion parcial: proyecto RobustifAI de la Union Europea, ID 101212818
