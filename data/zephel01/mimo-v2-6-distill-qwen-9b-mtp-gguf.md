# zephel01/MiMo-V2.6-Distill-Qwen-9B-MTP-GGUF

## Resumen

Este repositorio no contiene un modelo de lenguaje completo, sino un bloque borrador (draft block) para decodificacion especulativa. En concreto, aloja la capa NextN (MTP, Multi-Token Prediction) del modelo Qwen/Qwen3.5-9B, extraida y cuantizada a Q4_K_M en formato GGUF, para emplearla como modelo borrador al ejecutar MiMo-V2.6-Distill-Qwen-9B en el motor de inferencia Abyss. El autor es zephel01, desarrollador del motor Abyss, y la licencia es Apache 2.0, heredada de Qwen3.5-9B (Alibaba Cloud).

El problema que resuelve es concreto: MiMo-V2.6-Distill-Qwen-9B es un fine-tune de Qwen3.5-9B cuyo checkpoint publicado no incluye la capa MTP (NextN) que el modelo base si tiene. Sin esa capa, el motor no puede hacer decodificacion especulativa y pierde rendimiento. Este repositorio aporta unicamente los 15 tensores de la capa `blk.32.*` del modelo base, cuantizados, de modo que Abyss pueda usarlos como borrador mientras el modelo principal verifica cada token propuesto. El resultado es un incremento de velocidad sin cambios en la salida generada.

El artefacto es pequeno (161.924.512 bytes, unos 0,15 GB) y el repo completo ocupa 0,2 GB. No es un modelo entrenado de forma independiente ni un modelo destilado en sentido estricto: es un componente auxiliar de inferencia. Su relevancia es practica para quienes despliegan MiMo-V2.6-Distill-Qwen-9B en local con Abyss y quieren aprovechar la aceleracion por especulacion sin reentrenar ni modificar el modelo principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Capa NextN (MTP) de un transformer Qwen3.5-9B, extraida como bloque borrador para decodificacion especulativa |
| Parametros totales | 243.290.624 (dato del repo, safetensors); el archivo GGUF pesa 161.924.512 bytes |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor propio; el modelo principal se midio a 4K y 32K de contexto |
| Tipos de cuantizacion | Q4_K_M (unico incluido) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (Copyright 2026 Alibaba Cloud, heredada de Qwen3.5-9B) |
| Formato de pesos | GGUF (`mtp-Qwen3.5-9B-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

El archivo contiene exclusivamente la capa NextN (MTP) del modelo Qwen/Qwen3.5-9B, identificada como `blk.32.*` y compuesta por 15 tensores, junto con los metadatos del modelo. No se ha entrenado ningun modelo nuevo: el proceso descrito es una cuantizacion de los pesos originales de Qwen3.5-9B a Q4_K_M realizada por zephel01, seguida de la eliminacion de todos los tensores excepto los de la capa `blk.32.*`. El hash sha256 del archivo es `7b6c8c0815aa946a773f3cb91229112d9aed106eef15eb938484ef8e264eade7`.

La innovacion tecnica es el uso de esta capa como modelo borrador en decodificacion especulativa: el modelo principal (MiMo-V2.6-Distill-Qwen-9B) propone y verifica cada token generado por el borrador, de modo que la salida final no cambia respecto a la inferencia sin especulacion. El borrador se apoya en la arquitectura MTP del modelo base, que predice varios tokens por paso. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF o DPO, ya que este repositorio no los documenta.

## Capacidades

- Aceleracion de inferencia mediante decodificacion especulativa: actua como borrador para MiMo-V2.6-Distill-Qwen-9B en el motor Abyss.
- Generacion de tokens candidatos verificados por el modelo principal, sin alterar la salida final.
- Integracion automatica: Abyss (v1.3.168 o posterior) descarga el archivo en la carpeta `MTP/` junto al modelo y lo detecta sin configuracion adicional.
- Funcionamiento degradado: si el archivo no esta disponible, el modelo principal sigue funcionando sin el bloque borrador.
- No aporta por si mismo capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni multilingues; esas capacidades residen en el modelo principal.
- No incluye modo thinking ni capacidades multimodales propias.

## Casos de uso

- Despliegue local acelerado de MiMo-V2.6-Distill-Qwen-9B: con `./setup-deepseek.sh --model mimo-9b` en Abyss v1.3.168 o posterior se descargan el modelo principal y este bloque, y el motor aplica especulacion de forma automatica. Apropiado para entornos de una sola GPU donde cada token/s cuenta.
- Inferencia interactiva de baja latencia en consumer GPU: en una RTX 5090 el bloque eleva el rendimiento de 217,2 a 274,2 tok/s a 4K de contexto, lo que mejora la fluidez en asistentes conversacionales locales.
- Procesamiento de contextos largos en local: a 32K de contexto el rendimiento pasa de 185,9 a 227,1 tok/s, util para resumir documentos extensos o mantener conversaciones multi-turno largas.
- Servicio de generacion de codigo en estacion de trabajo: el modelo principal puede integrarse en editores o pipelines locales; el bloque borrador reduce el tiempo por respuesta sin cambiar el codigo generado.
- Evaluacion comparativa de tecnicas de especulacion: sirve como referencia reproducible para medir tasas de aceptacion de borradores (78,2% a 4K, 76,5% a 32K) en un motor concreto.
- Prototipado de agentes y razonamiento multi-paso: al acelerar la generacion, reduce el coste temporal de cadenas de llamadas encadenadas en local, siempre que el modelo principal soporte dichas capacidades.
- Recuperacion de la capa MTP perdida en fine-tunes: cualquier fine-tune de Qwen3.5-9B que no incluya la capa NextN puede reutilizar este bloque como borrador, segun el planteamiento del autor.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 5090, con Abyss, MiMo-V2.6-Distill-Qwen-9B Q4_K_M de bartowski, decodificacion greedy y 256 tokens:

| Contexto | Sin bloque borrador | Con bloque borrador | Borradores aceptados |
|---|---|---|---|
| 4K | 217,2 tok/s | 274,2 tok/s | 78,2% |
| 32K | 185,9 tok/s | 227,1 tok/s | 76,5% |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el bloque borrador ocupa unos 0,15 GB en disco (161.924.512 bytes); en memoria, al ser Q4_K_M, su huella es del orden de 0,2 GB adicionales sobre el modelo principal.
- El modelo principal MiMo-V2.6-Distill-Qwen-9B en Q4_K_M pesa 5,84 GB; en Q8_0, 9,55 GB. La VRAM total debe cubrir el modelo principal mas el borrador y la cache KV.
- GPU recomendada segun las mediciones: RTX 5090. No se documentan pruebas en A100, H100 u otras GPU.
- Cabe en GPU de consumo con suficiente VRAM para el modelo principal en Q4_K_M; no se especifican modelos concretos mas alla de la RTX 5090.
- Opciones de despliegue: motor Abyss (v1.3.168 o posterior), mediante `./setup-deepseek.sh --model mimo-9b` en Linux o `setup-deepseek.bat --model mimo-9b` en Windows. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 274,2 tok/s a 4K y 227,1 tok/s a 32K en RTX 5090 con el bloque; sin el, 217,2 y 185,9 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (bloque MTP de Qwen3.5-9B) | Borrador especulativo | 243.290.624 | no disponible | +26% tok/s a 4K en RTX 5090 | Apache 2.0 | Hugging Face (zephel01) |
| MiMo-V2.6-Distill-Qwen-9B (modelo principal) | LLM fine-tune de Qwen3.5-9B | no disponible en esta informacion | no disponible | sin bloque: 217,2 tok/s a 4K | MIT (Xiaomi MiMo) | Hugging Face (XiaomiMiMo) |
| Qwen/Qwen3.5-9B (modelo base) | LLM | no disponible en esta informacion | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de calidad ni de otros bloques borrador comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo principal MiMo-V2.6-Distill-Qwen-9B y el motor Abyss no genera nada util.
- Compatibilidad limitada: el autor solo documenta su uso con Abyss v1.3.168 o posterior; no se garantiza funcionamiento en otros motores.
- Solo existe cuantizacion Q4_K_M; no hay variantes Q8_0, Q5_K_M ni otras.
- El rendimiento medido corresponde a una unica configuracion (RTX 5090, greedy, 256 tokens); la tasa de aceptacion del borrador puede variar con otros prompts, temperaturas o tareas.
- Licencia Apache 2.0 heredada de Qwen3.5-9B; el modelo principal es MIT, por lo que conviene revisar ambas licencias antes de un uso comercial combinado.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma del bloque, ya que la calidad de la salida depende integramente del modelo principal.
- El repositorio tiene un numero muy bajo de descargas (176) y cero likes en el momento de la consulta, lo que limita la validacion independiente de los resultados.
- El bloque se extrae de un modelo base distinto (Qwen3.5-9B) del fine-tune sobre el que se aplica; el autor afirma que la verificacion del modelo principal preserva la salida, pero no se aportan pruebas externas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zephel01/MiMo-V2.6-Distill-Qwen-9B-MTP-GGUF
- Modelo principal (Xiaomi MiMo): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- GGUF del modelo principal (bartowski): https://huggingface.co/bartowski/MiMo-V2.6-Distill-Qwen-9B-GGUF
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Motor Abyss: https://github.com/zephel01/Abyss
