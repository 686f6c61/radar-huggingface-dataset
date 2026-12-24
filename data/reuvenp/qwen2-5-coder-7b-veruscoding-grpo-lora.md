# ReuvenP/Qwen2.5-Coder-7B-VerusCoding-GRPO-LoRA

## Resumen

Qwen2.5-Coder-7B-VerusCoding-GRPO-LoRA es un adaptador LoRA (PEFT) desarrollado por Reuven Peleg y Guy Katz que especializa Qwen2.5-Coder-7B-Instruct en la generacion de implementaciones y anotaciones de prueba para Verus, un verificador formal para Rust. El modelo recibe una especificacion formal escrita en Verus (precondiciones, postcondiciones y bucles con invariantes) y devuelve, en un unico turno, codigo Rust verificable junto con las anotaciones de prueba necesarias para que el verificador acepte la implementacion.

La relevancia tecnica del trabajo reside en el metodo de entrenamiento: un ciclo de GRPO (reinforcement learning con optimizacion de politica proximal) guiado por el propio verificador formal durante 6 horas, partiendo de un adaptador SFT previo. El verificador actua como recompensa binaria (acepta o rechaza), lo que convierte una senal de compilacion formal en una funcion de recompensa densa y verificable. Sobre el benchmark Vericoding (2.166 tareas Verus), el adaptador mejora la precision@1 del 2,2% del modelo base al 24,1%, casi triplicando el resultado del mejor SFT comparable (17,4%).

El adaptador se publica bajo licencia Apache 2.0, con 0,7 GB de pesos en formato safetensors y pensado para cargarse sobre el checkpoint ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1. Es un modelo de un solo idioma (ingles) y de un dominio muy estrecho: generacion de codigo Rust verificado formalmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-7B) con adaptador LoRA de rango 64 aplicado via PEFT |
| Parametros totales | No disponible de forma explicita; el adaptador LoRA ocupa 0,7 GB en disco. El modelo base Qwen2.5-Coder-7B-Instruct tiene 7.600 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el adaptador se distribuye en safetensors (fp32/bf16 segun artefacto). No hay GGUF publicado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Modelo base | ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1 (a su vez derivado de Qwen2.5-Coder-7B-Instruct) |
| Libreria | PEFT (peft) |
| Pipeline | text-generation, conversacional (chat template) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only con 7.600 millones de parametros. La especializacion se hace en dos fases: primero un SFT de 6 horas sobre un adaptador (SFT1) y despues un ciclo de GRPO guiado por el verificador formal durante 6 horas, con rango LoRA 64, 16 completaciones por prompt, temperatura 0,7, coeficiente beta de KL de 0,01, clipping de 0,2 y learning rate de 5e-6. En total, 11.133 pasos de optimizador ejecutados sobre 8 GPU NVIDIA L40S con TRL 0.28.0 y Accelerate 1.12.0.

La funcion de recompensa es explotada del verificador Verus: 1 si Verus acepta la implementacion, 0 si la rechaza y -0,2 si la salida no es parseable, con una penalizacion adicional de hasta 0,1 por uso de recursos del solver SMT en las salidas aceptadas. Los datos de entrenamiento provienen de la parte 1 del conjunto VeruSyn, convertido en pares (especificacion, implementacion), deduplicado y filtrado para eliminar especificaciones debiles, hasta un total de 1.144.161 muestras. El modelo esta evaluado sobre Verus 0.2025.12.23.ab8296c.

## Capacidades

- Generacion de implementaciones Rust que compilan y verifican formalmente con Verus (precondiciones, postcondiciones, invariantes de bucle).
- Generacion de anotaciones de prueba formales (lemas, aserciones, anotaciones de verificacion) dentro del mismo bloque `verus` que el codigo.
- Generacion de codigo en un unico turno (single-turn) a partir de una especificacion formal proporcionada en el prompt.
- Conversacional, compatible con el chat template de Qwen2.5; se recomienda un mensaje de sistema que pida actuar como experto en Verus.
- Sin soporte documentado de tool calling, agentes, vision, audio o multi-turno.
- Sin modo de razonamiento explicable ("thinking"); el modelo responde directamente con codigo.
- Dominio restringido a funciones individuales de Verus/Rust; no se ha evaluado en proyectos completos ni en composicion de funciones.

## Casos de uso

- Verificacion de funciones criptograficas o de protocolos: dado un contrato Verus formal de una funcion (por ejemplo, una rutina de suma modular o de control de acceso), el modelo produce una implementacion Rust con las anotaciones de prueba listas para pasar por Verus. Es adecuado porque el entrenamiento esta guiado por la aceptacion del verificador.
- Generacion asistida de codigo para sistemas embebidos seguros: en un pipeline de desarrollo donde la especificacion formal existe y Verus se ejecuta en CI, el modelo reduce el tiempo de escribir anotaciones de prueba e invariantes.
- Aumento de cobertura de pruebas formales: los pasos de evaluacion Accuracy@5 (29,6%) permiten generar cinco candidatos por especificacion y verificar cada uno con Verus para seleccionar el primero que pase, con un coste computacional bajo.
- Filtrado de candidatos en un pipeline de synthesis: las salidas de un modelo mayor pueden ser revisadas o reescritas por este adaptador antes de pasarlas al verificador, aprovechando que el entrenamiento penaliza salidas no parseables.
- Generacion de contraejemplos y refinado de especificaciones: al comprobar con Verus `--no-cheating` y muestrear aleatoriamente, el modelo ayuda a detectar especificaciones demasiado debiles (postcondiciones triviales) antes de aceptarlas como contrato.
- Investigacion sobre RL con recompensa verificable: el adaptador es un punto de partida reproducible (codigo en GitHub) para experimentar con GRPO guiado por verificadores formales en otros lenguajes o dominios.

## Benchmarks y rendimiento

Evaluacion sobre el benchmark Vericoding, parte Verus (2.166 tareas). Accuracy@1 con temperatura 0; Accuracy@5 con temperatura 1,0 y top-p 0,9. Cada configuracion se entreno una unica vez.

| Variante | Accuracy@1 | Accuracy@5 |
|---|---|---|
| Base (Qwen2.5-Coder-7B-Instruct) | 2,2% | 4,9% |
| SFT1 (6 h SFT) | 16,9% | 24,0% |
| SFT2 (SFT1 + 6 h SFT) | 17,4% | 25,1% |
| **GRPO (SFT1 + 6 h RL guiado por verificador), este modelo** | 24,1% | 29,6% |
| Continuous SFT (12 h SFT) | 18,2% | 25,9% |

## Requisitos de hardware

- El adaptador (0,7 GB) no es autonomo: requiere cargar el modelo base Qwen2.5-Coder-7B-SFT1 (7.600 millones de parametros, ~15 GB en bf16) y aplicar la LoRA via `peft.PeftModel.from_pretrained`.
- VRAM estimada en inferencia: ~16 GB en bf16 para el modelo base mas el adaptador; ~6 GB en cuantizacion de 4 bits (no se publica GGUF, habria que fusionar el adaptador y cuantizar a mano con `llama.cpp` o `bitsandbytes`).
- GPUs recomendadas: NVIDIA L40S (la usada en entrenamiento, 48 GB), A100 40/80 GB o H100 para inferencia en lote; una RTX 4090 de 24 GB puede cargar el modelo en bf16 con `device_map="auto"` y margen, o en 4 bits con margen amplio.
- Despliegue: entrenado con TRL 0.28.0 y Accelerate 1.12.0; el snippet de la model card usa `transformers` + `peft`. Para servirlo como API se puede fusionar la LoRA en el base (`merge_and_unload`) y cargar el resultado en vLLM o TGI; Ollama/llama.cpp requieren fusionar y convertir a GGUF manualmente.
- Latencia y throughput: no hay datos publicados. La evaluacion usa generacion greedy con `max_new_tokens=1024` y decodificacion de 5 muestras a temperatura 1,0 y top-p 0,9, por lo que se recomienda paralelizar el muestreo para Accuracy@5.
- La ejecucion de Verus como verificador es parte del pipeline de validacion y consume CPU adicional, no GPU.

## Comparativa con modelos similares

No hay datos de benchmarks publicados para adaptadores equivalentes en el dominio Verus. Se compara con las variantes de la misma familia para la que existen resultados:

| Modelo | Parametros | Contexto | Verus Accuracy@1 | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-VerusCoding-GRPO-LoRA (este) | LoRA r64 sobre 7,6B | No disponible | 24,1% / 29,6% @5 | Apache 2.0 | Publicado, 0 descargas |
| Qwen2.5-Coder-7B-VerusCoding-SFT1 (base de este adaptador) | 7,6B | No disponible | 16,9% / 24,0% @5 | Apache 2.0 | Publicado |
| SFT2 (SFT1 + 6 h SFT) | 7,6B | No disponible | 17,4% / 25,1% @5 | Apache 2.0 | Variante del trabajo, no publicada como modulo independiente |
| Continuous SFT (12 h SFT) | 7,6B | No disponible | 18,2% / 25,9% @5 | Apache 2.0 | Variante del trabajo |
| Base Qwen2.5-Coder-7B-Instruct | 7,6B | 32.768 tokens segun la ficha publica de Qwen | 2,2% / 4,9% @5 | Apache 2.0 | Publicado por Alibaba |

## Limitaciones y advertencias

- La aceptacion por parte de Verus demuestra que el codigo cumple la especificacion *entregada*, no que la especificacion refleje la intencion del usuario: una postcondicion debil se puede satisfacer trivialmente devolviendo una constante. En una muestra aleatoria de 25 salidas aceptadas, 7 (28%) explotaron una especificacion debil.
- Antes de fiarse de la salida, revisar la especificacion, comprobar con Verus `--no-cheating` y extraer e insertar la implementacion en el fichero original; no verificar la respuesta tal cual, porque el modelo puede haber modificado la especificacion.
- Evaluado exclusivamente en funciones individuales; no hay evidencia de que funcione en proyectos con multiples funciones, traits, lifetimes complejos o concurrencia.
- Unico idioma: ingles. El prompt y las especificaciones deben escribirse en ingles.
- Licencia Apache 2.0 del modelo base. El trabajo fue financiado parcialmente por la Union Europea (RobustifAI, ID 101212818); las opiniones son de los autores.
- Muestras pequenas (una unica ejecucion por configuracion) y dependencia de una version concreta de Verus (0.2025.12.23.ab8296c): puede cambiar el comportamiento con otras versiones.
- No es un modelo autonomo: sin el modelo base SFT1 no se puede cargar; no existe GGUF ni cuantizacion publicada, lo que complica su uso fuera de `transformers`/`peft`.
- Sin soporte documentado de tool calling, agentes ni multi-turno; el uso recomendado es un unico turno por especificacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-GRPO-LoRA
- Modelo base SFT1: https://huggingface.co/ReuvenP/Qwen2.5-Coder-7B-VerusCoding-SFT1
- Repositorio de codigo: https://github.com/R-Peleg/verus_coding
- Verus (verificador formal para Rust): https://github.com/verus-lang/verus
- Paper citado (BibTeX en la model card): Peleg, Reuven y Katz, Guy (2026), *Formal Verifier-Guided Reinforcement Learning for Assurance in LLM-Generated Verus Code*. Sin URL adicional en la informacion proporcionada.
