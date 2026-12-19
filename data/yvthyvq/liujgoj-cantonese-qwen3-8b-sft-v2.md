# Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-SFT-V2

## Resumen

Liujgoj-Cantonese-Qwen3-8B-SFT-V2 es un modelo de lenguaje de 8.000 millones de parametros derivado de Qwen3-8B, desarrollado por el usuario Yvthyvq, especializado en la ortografia romanizada del cantonés conocida como Liujgoj. Se trata de un ajuste supervisado (SFT) mediante LoRA sobre el modelo base `Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2`, y su objetivo es cubrir tres tareas concretas: traduccion bidireccional entre romanizacion Liujgoj y caracteres chinos, traduccion bidireccional entre Liujgoj e ingles, y correccion de errores en frases romanizadas.

El modelo resulta relevante porque la romanizacion del cantonés (Liujgoj) es un recurso escaso en los corpus de entrenamiento de los LLM generalistas, y disponer de un modelo afinado especificamente para esta tarea facilita tareas de transcripcion, normalizacion y traduccion en contextos donde el cantonés se escribe en alfabeto latino. La ficha se publica bajo licencia Apache 2.0, con soporte declarado para cantonés (yue), chino (zh) e ingles (en).

El repositorio ocupa 16,4 GB y se distribuye en formato safetensors para la libreria transformers, con 84 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-8B; detalles internos no disponibles) |
| Parametros totales | 8B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (cutoff de entrenamiento: 2048 tokens) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan GGUF ni otras) |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2`, un Qwen3-8B adaptado al cantonés mediante continued pre-training (CPT). Sobre esa base se aplica un ajuste supervisado con LoRA (rank 8, alpha 16, modulos objetivo all-linear), realizado con LLaMA-Factory 0.9.6.dev0 en una NVIDIA A800 de 80 GB, en precision bfloat16, con learning rate 1e-4 (cosine, warmup 0.1), batch efectivo de 16 (4 x 4 de acumulacion), 1 epoca y longitud de corte de 2048 tokens.

El conjunto de entrenamiento suma 188.274 pares, divididos en 95% train (178.861) y 5% validacion (9.413), con tres subconjuntos: `dataset_rom_han.jsonl` (136.842 pares, 72,7%, romanizacion ↔ caracteres chinos), `dataset_rom_en.jsonl` (40.894 pares, 21,7%, romanizacion ↔ ingles) y `correction_dataset.jsonl` (10.538 pares, 5,6%, correccion de romanizacion). Los datos siguen el formato `messages` de ChatML de Qwen3 y cada par genera muestras bidireccionales. El entrenamiento duro 5 h 01 min, con train loss de 1,3457 y eval loss de 1,2539; la eval loss descendio de 1,423 (step 2500) a 1,311 (step 5500) y 1,254 al final, sin signos de sobreajuste.

## Capacidades

- Traduccion romanizacion Liujgoj → caracteres chinos: rendimiento valorado como bueno en pruebas manuales, con desviaciones puntuales de ortografia.
- Traduccion caracteres chinos → romanizacion Liujgoj: rendimiento valorado como bueno, con acierto completo en las pruebas manuales.
- Traduccion romanizacion Liujgoj → ingles: rendimiento valorado como bueno, con semantica generalmente correcta.
- Traduccion ingles → romanizacion Liujgoj: rendimiento valorado como regular; en frases largas la semantica se desvia, atribuido al menor volumen de datos (21,7%).
- Correccion de errores en frases romanizadas: rendimiento valorado como malo; el modelo tiende a repetir la frase original en lugar de corregirla.
- Generacion de texto conversacional en formato ChatML de Qwen3.
- Soporte multilingue limitado a cantonés, chino e ingles.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Transcripcion y normalizacion de texto cantonés romanizado: convertir entradas en Liujgoj a caracteres chinos para su publicacion o archivado, aprovechando el buen rendimiento reportado en la direccion romanizacion → hanzi.
- Generacion de romanizacion Liujgoj a partir de texto chino: producir subtitulos o transcripciones romanizadas de guiones y dialogos, tarea en la que el modelo obtiene resultados valorados como buenos.
- Traduccion de contenido romanizado al ingles: versionar material cantones en Liujgoj para audiencias angloparlantes, con la advertencia de revisar frases largas por el rendimiento regular en ese sentido.
- Procesamiento de corpus de dialogos de cine y television: el modelo se entreno con corpus de dialogos cantoneses de peliculas, por lo que encaja en tareas de limpieza y transliteracion de guiones.
- Evaluacion y anotacion linguistica: usar el modelo como asistente para generar candidatos de romanizacion que un linguista revisa, dados los errores ortograficos puntuales documentados.
- Prototipado de aplicaciones de aprendizaje de cantonés: ejercicios de conversion entre hanzi y Liujgoj para estudiantes que usan la ortografia romanizada.
- Analisis de textos largos en chino con conversion posterior: el modelo se probo con 1.000 frases de "El ciervo volante" (Lu Ding Ji) obteniendo un WER del 23,55% y una precision del 76,45%, lo que lo hace util como primer paso de un pipeline con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor reporta unicamente evaluaciones manuales y una prueba a gran escala:

| Evaluacion | Resultado | Notas |
|---|---|---|
| Prueba manual: romanizacion → hanzi | Bueno | Errores ortograficos puntuales |
| Prueba manual: hanzi → romanizacion | Bueno | Acierto completo |
| Prueba manual: romanizacion → ingles | Bueno | Semantica basicamente correcta |
| Prueba manual: ingles → romanizacion | Regular | Desviacion semantica en frases largas |
| Prueba manual: correccion de romanizacion | Malo | Repite la frase original |
| Prueba a gran escala (1.000 frases de Lu Ding Ji, hanzi → romanizacion) | WER 23,55% / Precision 76,45% | N=16.842 palabras; S=2.262, D=435, I=1.269 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con pesos en bfloat16 y 8B de parametros, la carga completa ronda los 16 GB, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA A800 de 80 GB; para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: no confirmado por el autor; por tamano de pesos en bfloat16 seria necesario un modelo con al menos 16-24 GB de VRAM, pero no hay datos publicados.
- Opciones de despliegue: transformers (unica libreria documentada), con compatibilidad declarada con text-generation-inference y endpoints compatibles; no se documentan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el autor advierte de que la plantilla de chat del modelo base es de estilo Mistral y debe sustituirse por el formato ChatML de Qwen3 (`<|im_start|>user\n...<|im_end|>`) antes de la inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen3-8B (8B parametros, licencia Apache 2.0), pero no se han publicado comparativas de rendimiento frente a ese u otros modelos.

## Limitaciones y advertencias

- Senal de parada inestable: tras generar la respuesta correcta el modelo puede continuar con contenido irrelevante; el autor recomienda usar una lista de `eos_token_id` y truncado posterior.
- Traduccion ingles → romanizacion en frases largas: la calidad cae por el menor volumen de datos (40.894 pares, 21,7% del total).
- Tarea de correccion: el conjunto de correccion contiene diferencias demasiado sutiles entre frase original y revisada (espacios, mayusculas, letras sueltas), por lo que el modelo no aprende a corregir; se requiere reconstruir los datos.
- Plantilla de chat incompatible por defecto: hay que sobrescribir la plantilla Mistral del modelo base con ChatML de Qwen3.
- Precaucion sobre el recuento de parametros: el tamano de 8B proviene del nombre del modelo y no esta verificado; no debe inferirse VRAM a partir de el sin comprobacion.
- Riesgo de alucinacion: no se documenta de forma especifica, pero la evaluacion a gran escala muestra un WER del 23,55%, con 2.262 sustituciones y 1.269 inserciones sobre 16.842 palabras, lo que implica errores frecuentes en textos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo deriva de Qwen3-8B y de conjuntos de datos con sus propias condiciones (los datasets de agradecimiento incluyen `HuggingFaceFW/fineweb-edu` y corpus propios del autor); conviene revisar las licencias de los datos de origen antes de un despliegue comercial.
- Idiomas: solo se declaran yue, zh y en; no hay garantia de comportamiento en otros idiomas.
- Ausencia de benchmarks estandar: no hay resultados publicados de MMLU, HumanEval ni GSM8K, lo que dificulta comparar su calidad general frente a otros modelos de 8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-SFT-V2
- Modelo base: https://huggingface.co/Yvthyvq/Liujgoj-Cantonese-Qwen3-8B-Base-CPT-V2
- Dataset de referencia para la prueba a gran escala: https://huggingface.co/datasets/CanCLID/zoengjyutgaai
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Datasets de agradecimiento citados en la model card: `Yvthyvq/ZoengjYvthgaaij-MouxZaakhdungj-Liujgoj`, `Yvthyvq/ZoengjYvthgaaij-Seoirwurzvnr-Liujgoj`, `Yvthyvq/ZoengjYvthgaaij-SaamjgwokYinryih-Liujgoj`, `Yvthyvq/ZoengjYvthgaaij-Lukhdingrgei-Liujgoj`, `Yvthyvq/HKCanCor-Liujgoj`
