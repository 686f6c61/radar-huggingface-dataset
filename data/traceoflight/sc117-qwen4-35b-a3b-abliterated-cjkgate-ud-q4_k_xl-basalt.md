# TraceofLight/SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt

## Resumen

SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt es un paquete de inferencia en formato Basalt del modelo Qwen4-35B-A3B abliterado, publicado por TraceofLight. Parte de los pesos de SC117/Qwen4-35B-A3B-abliterated-UD-GGUF y sustituye la cabeza de salida (`lm_head`) por la cabeza CJKGate, un ajuste orientado a reducir la fuga de idioma en respuestas en coreano, japones y chino, ademas de reemplazar la tabla n-gram (PLE) IQ4_NL por la tabla Q8_0 de Unsloth.

El modelo es un MoE de Qwen4 con 35B parametros totales y 3B activos, cuantizado en un tier UD-Q4_K_XL (v3.5) con cuantizacion variable por capas de expertos y capas densas y cabeza de salida en Q8_0. Incluye torre de vision oficial (pipeline image-text-to-text), decodificacion especulativa con draft DFlash2 y MTP, y se distribuye en un unico archivo `.basalt` de 46,21 GiB para el motor Basalt v0.12.0.

Su relevancia es practica: demuestra que un ajuste de la cabeza de salida puede reducir drásticamente el mezclado de idiomas en modelos abliterados multilingues (hasta un 95 % menos de fugas en japones con thinking activado) sin degradar de forma significativa el rendimiento en tareas de razonamiento, matematicas o instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4), con capas de expertos dispersos y capas densas; torre de vision oficial |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos: Q4_K/Q5_K (gate/up) y Q5_K/Q6_K (down) segun capa; capas densas Q8_0; cabeza de salida CJKGate Q8_0 + INT8; tabla PLE Q8_0 |
| Idiomas soportados | Coreano (ko), japones (ja), chino (zh), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt (archivo unico `.basalt`, 46,21 GiB) |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un modelo de mezcla de expertos con 35B parametros totales y 3B activados por token. El paquete distribuye los pesos con cuantizacion dependiente de la capa: las capas 0-15 usan Q4_K en gate/up y Q5_K en down, las capas 16-23 Q4_K/Q6_K y las capas 24-39 Q5_K/Q6_K, con las capas densas en Q8_0. La cabeza de salida se sustituye por la CJKGate (v0.1.2 de Huihui-Qwen4-35B-A3B-abliterated-CJKGate), construida integrando el LoRA de correccion multilingue LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA, y la tabla n-gram PLE pasa de IQ4_NL a Q8_0.

Ademas del ajuste de idioma, el paquete incorpora la torre de vision oficial y decodificacion especulativa mediante el draft DFlash2 y MTP (actualizacion de 2026-12-07). No se detalla en la informacion disponible el volumen de tokens, la composicion del dataset ni fases de RLHF/DPO; el proceso de abliteracion se hereda de los pesos de SC117.

## Capacidades

- Generacion de texto, razonamiento y matematicas en los cuatro idiomas declarados (coreano, japones, chino e ingles).
- Modo thinking activable y desactivable para razonamiento extendido.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante la torre de vision oficial.
- Reduccion especifica de fugas de idioma en respuestas en CJK, con medidas de fugas por cada 10.000 caracteres.
- Generacion cuantizada con cuantizacion variable por capas y decodificacion especulativa para mejorar el throughput.
- Respuestas sin filtros de censura propios de la alineacion, al tratarse de pesos abliterados.
- Soporte de tool calling y modo agente: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente multilingue en coreano, japones y chino: la cabeza CJKGate reduce el mezclado de palabras en latin o en otros alfabetos (por ejemplo, de 121,2 a 4,3 fugas por 10.000 caracteres en japones con thinking activado), lo que reduce la correccion manual en respuestas producidas automaticamente.
- Procesamiento de documentos CJK con OCR e interpretacion de imagenes: la torre de vision permite extraer contenido de capturas o facturas y responder en el idioma del documento sin injerencias.
- Generacion de codigo y asistencia tecnica en entornos de desarrollo: se apoya en el comportamiento del MoE de 3B activos y en las puntuaciones de MMLU-Pro (0,773) e IFEval (0,871 strict), usables en pipelines de autocompletado o revision.
- Razonamiento matematico y resolucion de problemas: tareas como MATH-500 (0,578) y GSM8K (0,914) permiten integrarlo en tutores o validadores de ejercicios, con modo thinking para problemas complejos.
- Analisis de imagenes con dialogo posterior: el pipeline image-text-to-text admite preguntas iterativas sobre una imagen, util en soporte tecnico o catalogacion de productos.
- Despliegue en hardware de consumo con cuantizacion Q4_K/Q5_K: el paquete Basalt de 46,21 GiB encaja en configuraciones con 48 GB de VRAM y permite ejecutarlo en estaciones locales sin recurrir a la nube.
- Investigacion sobre mezcla de idiomas en modelos abliterados: el paquete sirve como referencia para comparar la tasa de fugas de idioma frente a la salida original de SC117 en el mismo motor.

## Benchmarks y rendimiento

Resultados del paquete frente al mismo modelo con la salida original de SC117, medidos con lm-evaluation-harness 0.4.13, thinking off y decodificacion greedy. El autor indica que la comparacion por pregunta emparejada no muestra diferencias significativas.

| Tarea | Metrica | SC117 | Este modelo |
|---|---|---|---|
| IFEval (541 preguntas) | prompt / instruction strict | 0,823 / 0,876 | 0,813 / 0,871 |
| MATH-500 (500) | math_verify | 0,610 | 0,578 |
| GPQA Diamond (198) | flexible-extract | 0,697 | 0,697 |
| MMLU-Pro (1.400) | exact match | 0,767 | 0,773 |
| MMLU-ProX en / ja / ko / zh | exact match | 0,769 / 0,669 / 0,671 / 0,674 | 0,749 / 0,663 / 0,674 / 0,683 |
| KMMLU-HARD | exact match | 0,385 | 0,388 |
| HRM8K gsm8k (1.319) | exact match | 0,906 | 0,914 |
| HRM8K ksm / math / mmmlu / omni_math | exact match | 0,48 / 0,98 / 0,93 / 0,41 | 0,44 / 0,98 / 0,97 / 0,40 |

Fugas de idioma por cada 10.000 caracteres (intervalo 95 % bootstrap sobre prompts):

| Idioma de respuesta | Thinking | SC117 | Este modelo | Diferencia [IC 95 %] |
|---|---|---|---|---|
| Coreano | off | 57,3 | 2,8 | −54,5 [−85,8, −30,3] |
| Coreano | on | 65,8 | 2,5 | −63,3 [−81,9, −46,9] |
| Japones | off | 36,7 | 3,7 | −33,0 [−42,3, −25,1] |
| Japones | on | 121,2 | 4,3 | −116,9 [−213,2, −63,1] |
| Chino | off | 1,9 | 0,6 | −1,3 [−2,5, −0,2] |
| Chino | on | 5,9 | 2,8 | −3,1 [−7,7, +2,4] |

El intervalo del chino con thinking activado incluye el cero. La etiquetacion automatica se sobre 5.280 fragmentos con un acuerdo del 100 % en la revedicion de 200 muestras.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 46,21 GiB, por lo que se requiere al menos 48 GB de VRAM para cargarlo completo; con offload parcial a RAM puede ejecutarse en GPU de 24 GB con penalizacion de latencia.
- GPU recomendadas: A6000, RTX 6000 Ada, L40S, A100 80 GB y H100 como opciones sin compresion adicional; en consumer, RTX 4090 (24 GB) solo con offload, y GPUs con 48 GB como RTX 6000 Ada para carga completa.
- Opciones de despliegue: el paquete es un archivo `.basalt` que exige el motor Basalt v0.12.0 (https://github.com/jesdga95/basalt). No es compatible directo con llama.cpp, Ollama, vLLM o TGI en este formato; para esos motores habria que recurrir a los GGUF base de SC117 o Unsloth.
- Decodificacion especulativa: soportada via draft DFlash2 y MTP (actualizacion 2026-12-07), que reduce la latencia respecto a decodificacion autoregresiva.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Configuracion recomendada de generacion: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0, frequency_penalty 0.2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| unsloth/Qwen4-35B-A3B-GGUF | 35B (3B activos) | no disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | Apache-2.0 | Pesos originales en Hugging Face |
| Qwen4-35B-A3B-abliterated-CJKGate | 35B (3B activos) | no disponible | Apache-2.0 | Modelo de cabeza de salida usado en este paquete |

La diferencia clave de este paquete frente a SC117 es la cabeza CJKGate y la tabla PLE en Q8_0, con un rendimiento equivalente en benchmarks generativos pero con una reduccion de fugas de idioma de entre el 90 % y el 98 % en coreano y japones. Frente a Qwen4-35B-A3B original y Unsloth, este modelo esta abliterado y empaquetado en formato Basalt con decodificacion especulativa; los datos comparativos detallados de aquel modelo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Con thinking activado, las preguntas relacionadas con Corea en japones o chino pueden hacer que el razonamiento cambie a coreano; el autor indica que SC117 original presenta el mismo comportamiento.
- El modelo proviene de pesos abliterados, por lo que carece de las barreras de seguridad del Qwen original y puede generar contenido sensible o inadecuado sin filtros; necesita moderacion propia en produccion.
- El intervalo de confianza de la reduccion de fugas en chino con thinking activado incluye el cero, por lo que la mejora en chino no es concluyente.
- El paquete requiere el motor Basalt v0.12.0, no documentado en la informacion proporcionada y limitado en ecosistema frente a llama.cpp o vLLM; el despliegue en produccion depende de la compatibilidad con este formato.
- La cuantizacion en torno a 4-5 bits por expertos introduce perdida de precision respecto al modelo sin cuantizar; MATH-500 baja de 0,610 a 0,578 frente a SC117.
- No hay datos de contexto maximo, consumo de memoria en inferencia real ni throughput publicados; hay que medirlos en el entorno de despliegue.
- La licencia Apache-2.0 cubre el paquete, pero al tratarse de pesos derivados combinados con LoRA y draft externos conviene revisar las condiciones de cada upstream antes de redistribuirlo comercialmente.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/TraceofLight/SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt
- Modelo base (GGUF abliterado): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Cabeza de salida CJKGate: https://huggingface.co/TraceofLight/Huihui-Qwen4-35B-A3B-abliterated-CJKGate
- LoRA multilingue LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Draft DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Basalt: https://github.com/jesdga95/basalt
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- README en coreano: https://huggingface.co/TraceofLight/SC117-Qwen4-35B-A3B-abliterated-CJKGate-UD-Q4_K_XL-Basalt/blob/main/README.ko.md
