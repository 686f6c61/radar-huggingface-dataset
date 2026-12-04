# temp-anon/xlmr-langid-sinhala-script-lid-target-only

## Resumen

El modelo `temp-anon/xlmr-langid-sinhala-script-lid-target-only` es un adaptador PEFT (LoRA) sobre el checkpoint `papluca/xlm-roberta-base-language-detection`, un XLM-RoBERTa base entrenado para identificacion de idioma. Lo desarrolla el autor anonimo `temp-anon` en el contexto de un articulo sobre identificacion de idioma en escritura sinhala, y resuelve un problema concreto: el modelo base etiqueta como sinhala cualquier texto escrito en ese alfabeto, sin distinguir entre sinhala, pali y sanscrito, que comparten el mismo sistema de escritura.

La adaptacion es de tipo "target-only": el entrenamiento se limita a datos de los tres idiomas objetivo en escritura sinhala (`sin_Sinh`, `pli_Sinh`, `san_Sinh`), y se anaden las etiquetas nuevas que el modelo base no tenia. Se trata de un clasificador de texto (pipeline `text-classification`) de proposito especifico, no de un modelo generativo: su salida es una etiqueta de idioma y una confianza.

Es relevante para pipelines de procesamiento multilingue en el sur de Asia, digitalizacion de textos budistas en pali y sanscrito con escritura sinhala, y como ejemplo de adaptacion PEFT de bajo coste sobre un modelo base pequeno (XLM-R base, ~278 M de parametros) con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa base con adaptador PEFT (LoRA) sobre `papluca/xlm-roberta-base-language-detection` |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base XLM-R base tiene ~278 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (XLM-R base admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos safetensors del adaptador) |
| Idiomas soportados | si, pi, sa, en, ta, hi, bn, ar, fr, de |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT sobre un encoder transformer XLM-RoBERTa base. La tarea es clasificacion de secuencia multietiqueta: el modelo conserva las etiquetas de salida originales del modelo base y anade las que faltaban (`sin_Sinh`, `pli_Sinh`, `san_Sinh`). El regimen de entrenamiento es "target-only", es decir, solo se usan datos de sinhala, pali y sanscrito en escritura sinhala, sin ejemplos de replay de los otros idiomas.

Los hiperparametros documentados son: semilla 42, learning rate seleccionado de 1e-4 sobre una rejilla de [2e-5, 5e-5, 1e-4], 3 epocas (el maximo), y metrica de seleccion `macro_target3` sobre validacion, con valor 0.9975. El conjunto de entrenamiento tiene 151.979 filas y el de validacion 18.999. La regla de seleccion es maxima metrica de validacion, con desempate por menor learning rate y luego por epoca mas temprana. El registro completo de la rejilla esta en `training/selection_log.csv` del repositorio de codigo.

## Capacidades

- Identificacion de idioma (LID) a nivel de documento o fragmento de texto.
- Distincion especifica entre sinhala (`sin_Sinh`), pali (`pli_Sinh`) y sanscrito (`san_Sinh`) escritos en alfabeto sinhala.
- Etiquetado de los idiomas de replay del modelo base: `san_Deva`, `eng_Latn`, `tam_Taml`, `hin_Deva`, `ben_Beng`, `arb_Arab`, `fra_Latn`, `deu_Latn`.
- Salida con etiqueta y confianza por prediccion.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un clasificador.
- Requiere normalizacion de entrada segun el paper (`lidpipe.text.normalise`: NFC, eliminacion de caracteres invisibles excepto ZWJ/ZWNJ, colapso de espacios).

## Casos de uso

- Enrutamiento de idioma en pipelines de NLP multilingue: clasificar cada documento antes de enviarlo al modelo especifico de sinhala, pali o sanscrito, evitando que un texto pali se procese con un modelo sinhala.
- Digitalizacion de canon budista: los textos pali en escritura sinhala son frecuentes en Sri Lanka; el modelo permite separarlos de comentarios en sinhala y de textos sanscritos en la misma escritura.
- Limpieza y curaduria de corpus: detectar y etiquetar automaticamente la mezcla de idiomas en colecciones digitalizadas antes de entrenar modelos posteriores.
- Filtrado en motores de busqueda o recuperacion documental: aplicar un filtro de idioma previo para que las consultas en sinhala no devuelvan resultados en pali o sanscrito.
- Moderacion y analitica de contenido: clasificar el idioma de textos enviados por usuarios en plataformas que operan en Sri Lanka y el sur de India.
- Investigacion linguistica comparada: separar automaticamente corpus de las tres lenguas para estudios de lexico y morfologia compartidos en escritura sinhala.

## Benchmarks y rendimiento

Resultados publicados en la model card (estimaciones puntuales con intervalos de confianza bootstrap al 95 %):

| Conjunto de evaluacion | n | Accuracy | Macro-F1 (11) | Macro-F1 (objetivo 3) | Macro-F1 (replay 8) |
|---|---|---|---|---|---|
| Test objetivo (sinhala/pali/sanscrito) | 18.982 | 0.9996 [0.9992, 0.9998] | 0.9996 [0.9992, 0.9999] | 0.9996 [0.9992, 0.9999] | n/a |
| FLORES+ hibrido | 27.078 | 0.7595 [0.7543, 0.7645] | 0.4043 [0.4014, 0.4066] | 0.9021 [0.8980, 0.9056] | 0.2176 [0.2141, 0.2205] |
| CommonLID hibrido | 89.874 | 0.3654 [0.3623, 0.3685] | 0.3043 [0.3023, 0.3063] | 0.6465 [0.6408, 0.6524] | 0.1760 [0.1743, 0.1776] |
| WiLI-2018 hibrido | 22.469 | 0.8742 [0.8696, 0.8784] | 0.4419 [0.4374, 0.4466] | 0.9548 [0.9524, 0.9570] | 0.2221 [0.2159, 0.2288] |

Los conjuntos hibridos sustituyen las filas en escritura sinhala de cada benchmark por el split de test objetivo. El rendimiento sobre las etiquetas de replay (los ocho idiomas originales) cae de forma notable, coherente con el regimen target-only.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo base (XLM-R base, ~278 M de parametros), la inferencia en fp32 requiere del orden de 1-2 GB, y en fp16 menos de 1 GB, aunque esta cifra es una estimacion derivada y no un dato publicado.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para el modelo base; para lotes grandes, A100 o H100 no son necesarias.
- Cabe en GPU consumer: si, con margen amplio.
- Opciones de despliegue: `transformers` con PEFT, `vLLM` no aplica (no es generativo), `llama.cpp`/`Ollama` no aplican, `TGI` no aplica; el autor proporciona un cargador propio en `lidpipe.models.load` dentro del repositorio de codigo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (adaptador PEFT) | No disponible (~278 M base) | No disponible (512 base) | 10 (si, pi, sa, en, ta, hi, bn, ar, fr, de) | MIT | Especializado en escritura sinhala; target-only |
| `papluca/xlm-roberta-base-language-detection` (base) | ~278 M | 512 | 20 | MIT | No distingue sinhala, pali y sanscrito en escritura sinhala |
| fastText lid.176 | No disponible | No aplica | 176 | MIT | Clasico y rapido, pero no separa idiomas de la misma escritura con fiabilidad |
| GlotLID | No disponible | No disponible | 1600+ | Apache-2.0 | Cobertura amplia; el rendimiento en escritura sinhala no esta documentado en la informacion disponible |

## Limitaciones y advertencias

- El regimen target-only degrada el rendimiento sobre los idiomas de replay: el Macro-F1 (replay 8) cae a 0.18-0.22 en los conjuntos hibridos, frente a 0.90-0.95 en las tres etiquetas objetivo.
- El rendimiento en CommonLID hibrido es bajo (accuracy 0.3654, Macro-F1 objetivo 0.6465), lo que indica que el modelo no generaliza bien fuera de su distribucion de entrenamiento.
- El modelo es un clasificador: no genera texto ni razona; no debe usarse para tareas generativas.
- Sensibilidad a la normalizacion de entrada: el autor exige NFC, eliminacion de caracteres invisibles (excepto ZWJ/ZWNJ) y colapso de espacios; sin este preprocesado el rendimiento puede degradarse.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay riesgo de clasificacion erronea en textos mixtos o muy cortos.
- Licencia MIT: permite uso comercial, pero el checkpoint hereda la licencia del modelo base (`mit`), que debe verificarse en el repositorio original.
- El autor figura como anonimo y el modelo tiene muy pocas descargas (21) y ningun like, lo que limita la validacion externa.
- La fecha de creacion indicada (2026-11-29) es posterior a la de esta ficha en la informacion disponible; conviene verificar el estado real del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/temp-anon/xlmr-langid-sinhala-script-lid-target-only
- Modelo base: https://huggingface.co/papluca/xlm-roberta-base-language-detection
- Codigo del paper: https://anonymous.4open.science/r/Sinhala-LangID/
- Cita del paper: "A Benchmark for Sinhala-Script Language Identification: Sinhala, Pali, and Sanskrit", 2026 (anonimo)
