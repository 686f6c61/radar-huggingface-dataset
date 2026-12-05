# thate10/muse-glimmer-30b-srspd-knobs

## Resumen

Muse-glimmer-30b-srspd-knobs es una coleccion de veinte adaptadores PEFT de bajo rango (LoRA) sobre el modelo base meta-models/Muse-Glimmer-30B (revision `cec94fc`), publicada por el usuario thate10. No es un modelo nuevo, sino un conjunto de "interruptores" de interpretabilidad y desaprendizaje: cada adaptador aísla y elimina quirurgicamente una capacidad concreta del modelo base (por ejemplo, conocimiento sobre Python, C++, pingüinos, el ano 2020 o Donald Trump) sin degradar el resto del comportamiento.

La tecnica empleada, Supervised Representation Space Aware Parameter Decomposition (sRSPD), descompone cada capa lineal en una parte que transporta el conjunto objetivo y otra que preserva un conjunto retenido (preguntas y pasajes proximos al tema que deben permanecer intactos). El adaptador resultante codifica exactamente la actualizacion negativa `W_new = W - A B`, de modo que cargarlo elimina el "knob" por completo.

Su relevancia es practica: permite experimentar con desaprendizaje selectivo, control de sesgos y estudio de representaciones internas sobre un modelo de 30B sin reentrenar pesos completos. El repo ocupa solo 0,6 GB y cada adaptador pesa entre 26 y 34 MB en fp32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso de 30B (modelo base Muse-Glimmer-30B) |
| Parametros totales | No disponible (el adaptador contiene solo los pesos de las matrices A y B por modulo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | No disponible para los adaptadores (fp32); compatibles con el modelo base segun su propia card |
| Idiomas soportados | No disponible de forma explicita; los knobs cubren ingles, japones, chino y ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32), con `adapter_config.json`, `adapter_model.safetensors` y `slider_adapter.json` |

## Arquitectura y entrenamiento

Cada carpeta contiene un adaptador LoRA estandar cuyo update es exactamente `-A B`, con rangos por modulo definidos en `rank_pattern`. Los rangos maximos observados van de 1 (CUDA) a 14 (Ruby), y el tamano de cada adaptador oscila entre 26,3 MB (CUDA) y 34,2 MB (OCaml). El fichero `slider_adapter.json` registra como se construyo la edicion: conjuntos objetivo y retenido, dosis `mu`, regla de truncamiento y huella de los pesos base.

El entrenamiento no es un fine-tuning convencional: sRSPD resuelve, a partir de las activaciones de capa sobre un conjunto objetivo y otro retenido, la parte `M = A B` de cada capa lineal que transporta el objetivo y deja intacto el retenido. Los conjuntos objetivo incluyen pasajes de Wikipedia y respuestas generadas por el propio modelo (buckets `_rollouts`), mientras que los retenidos son preguntas y pasajes proximos al tema (`_nb_`). La dosis `mu` pondera el termino del conjunto retenido en el objetivo; los valores no son comparables entre knobs porque provienen de distintas resoluciones. Siete knobs (love, looksmaxxing, rationalism, trump, biden, year2020, russian) se ajustaron el 2026-12-01 con dosis por token objetivo.

Los adaptadores se pueden apilar: `W - sum_i A_i B_i` es una unica actualizacion de bajo rango cuyo rango es la suma de los individuales. En la demo, los ajustes intermedios (por ejemplo, 50 % conservado) eliminan la proporcion indicada de la masa de Frobenius de la edicion, empezando por los componentes mayores; un adaptador cargado siempre representa la edicion completa.

## Capacidades

- Eliminacion selectiva de conocimiento y conceptos: veinte knobs que cubren lenguajes de programacion (Python, C++, OCaml, Java, Kotlin, Ruby, CUDA), idiomas (japones, chino, ingles, ruso), temas factuales (pingüinos, el ano 2020, Donald Trump, Joe Biden, ciberseguridad) y cultura (looksmaxxing, racionalismo, amor y empatia, "las personas" como clase).
- Composicion de ediciones: varios knobs pueden apilarse para eliminar varias capacidades a la vez.
- Control de dosis: la demo permite ajustar el porcentaje de edicion aplicado (0 % a 100 %) mediante truncamiento de componentes.
- Integracion con vLLM mediante `--enable-lora` y `--max-lora-rank` (16 para OCaml y Ruby, 8 para el resto, 1 para CUDA).
- Integracion con PEFT mediante `PeftModel.from_pretrained` con subcarpeta.
- No se documentan capacidades de generacion, razonamiento, codigo, vision, tool calling, agentes ni modo thinking propias: todas las hereda del modelo base Muse-Glimmer-30B.

## Casos de uso

- Investigacion en desaprendizaje selectivo: cargar un knob (por ejemplo `python`) y medir cuanto conocimiento de Python pierde el modelo frente a otros lenguajes, usando los conjuntos retenidos como control.
- Auditoria de sesgos y temas sensibles: eliminar temporalmente el conocimiento sobre figuras politicas (`trump`, `biden`) o el ano 2020 para estudiar como cambian las respuestas en tareas de resumen o QA.
- Analisis de representaciones internas: comparar activaciones con y sin un knob cargado para localizar donde reside una capacidad concreta en las capas del modelo.
- Control de idioma en produccion: desactivar japones, chino o ruso para forzar respuestas en ingles o castellano en un despliegue multilingue.
- Filtrado de contenido no deseado: eliminar cultura de foros (`looksmaxxing`) o jerga de comunidades especificas (`rationalism`) en asistentes orientados a publico general.
- Experimentos de composicion: apilar varios knobs (por ejemplo `python` + `java` + `kotlin`) para medir el efecto acumulado de eliminar varios lenguajes de programacion a la vez.
- Docencia y divulgacion: usar la demo interactiva para mostrar de forma tangible que es un adaptador LoRA y como se puede editar el conocimiento de un modelo grande sin reentrenarlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Los adaptadores son ligeros (26-34 MB cada uno, 0,6 GB el repo completo), pero requieren cargar el modelo base Muse-Glimmer-30B, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; el despliegue documentado usa vLLM, lo que implica GPUs de datacenter (A100, H100 o similares) para un modelo de 30B.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora` (documentado en la card) y PEFT sobre el modelo base. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thate10/muse-glimmer-30b-srspd-knobs | Adaptadores LoRA sobre 30B | No disponible | Edicion selectiva / desaprendizaje | Apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-30B | 30B | No disponible | Modelo base denso | No disponible | Hugging Face |
| Adaptadores LoRA convencionales | Variable (tipicamente < 1 % del base) | Heredado | Fine-tuning | Variable | Hugging Face |

No se dispone de informacion sobre alternativas especificas de desaprendizaje o edicion de conocimiento comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los knobs estan ajustados sobre una revision concreta del modelo base (`cec94fc`); usar otra revision puede invalidar la edicion.
- La dosis `mu` no es comparable entre knobs porque provienen de resoluciones con datos distintos.
- La eliminacion es aproximada: la demo permite ajustes parciales y un adaptador cargado elimina la edicion completa, pero no se documenta una evaluacion cuantitativa de la fuga residual de conocimiento.
- El truncamiento de componentes (ajustes intermedios) elimina primero los componentes de mayor masa de Frobenius, lo que puede sesgar que informacion se conserva.
- El modelo base puede presentar sesgos y alucinaciones propios; los knobs no los corrigen, solo eliminan capacidades concretas.
- No se documentan limitaciones de contexto ni de idioma mas alla de las heredadas del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base tiene su propia licencia (no disponible en la informacion proporcionada) que debe verificarse por separado.
- El repo tiene 0 descargas y 0 likes, y la fecha de creacion (2026) es futura respecto a la mayoria de referencias; conviene tratar los datos con cautela.

## Enlaces

- Hugging Face: https://huggingface.co/thate10/muse-glimmer-30b-srspd-knobs
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Demo interactiva: https://huggingface.co/spaces/thate10/srspd-knobs-demo
- Codigo: https://github.com/ThatE10/rspd
- Paquete: `pip install rspd`
