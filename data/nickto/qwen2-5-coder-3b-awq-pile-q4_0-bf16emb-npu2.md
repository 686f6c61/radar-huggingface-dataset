# nickto/Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-BF16Emb-NPU2

## Resumen

Esta ficha describe una cuantización específica de Qwen2.5-Coder-3B publicada por el usuario nickto, no un modelo nuevo. Se trata de un build de 3.000 millones de parámetros derivado del modelo base de Alibaba Cloud, optimizado para completado de código con relleno en medio (fill-in-the-middle, FIM) sobre la NPU AMD XDNA 2 integrada en los procesadores Ryzen AI 300 y posteriores, ejecutado mediante el runtime FastFlowLM (FLM).

El autor aplica escalado AWQ calibrado sobre el dataset Pile antes de cuantizar a Q4_0, convierte los pesos al formato propietario q4nx de FLM, repackea el orden de bytes y restaura el embedding de tokens original en BF16 en lugar del de 4 bits. Además añade los tokens FIM (151659-151664) a los identificadores de fin de secuencia y emplea una plantilla de chat de paso directo para que los prompts FIM lleguen al modelo sin envolver.

Su relevancia es acotada pero concreta: demuestra que es posible obtener un pass@1 útil (54,5 % en el split control de SAFIM) en hardware de consumo con NPU integrada, frente al 5,3 % que se obtiene con una cuantización Q4_0 sin AWQ en el mismo runtime. El propio autor indica que el embedding en BF16 no aporta ganancia medible y recomienda la variante sin él.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parámetros totales | 3.000 millones (heredados del modelo base) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | Q4_0 con escalado AWQ calibrado en Pile; embedding de tokens en BF16; formato q4nx para FLM |
| Idiomas soportados | no disponible (el modelo base Qwen2.5-Coder es multilingüe en código, pero la model card no lo detalla) |
| Licencia | Qwen Research License Agreement (qwen-research), solo uso no comercial |
| Formato de pesos | q4nx (formato de FastFlowLM); no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-3B original: un transformer decoder-only denso con atención causal estándar y RoPE. Esta publicación no entrena el modelo, sino que modifica sus pesos mediante un pipeline de cuantización. El proceso consiste en aplicar escalado AWQ con calibración sobre el Pile, cuantizar a Q4_0 con `llama-quantize --pure`, convertir al formato q4nx de FLM y repackear el orden de bytes para que coincida con los kernels del runtime.

Las modificaciones funcionales respecto al original son tres: la reinserción del embedding de tokens en BF16 (que el autor verifica que no aporta mejora medible en SAFIM, con diferencias dentro de un punto), la inclusión de los tokens FIM en la lista de identificadores de fin de secuencia para que la generación termine al cerrar el bloque medio, y una plantilla de chat de paso directo que evita el envoltorio conversacional. No hay información sobre el volumen de tokens de entrenamiento ni sobre fases de RLHF o DPO en la información proporcionada, más allá de lo que corresponde al modelo base.

## Capacidades

- Completado de código con relleno en medio (FIM) mediante los tokens `fim_prefix`, `fim_suffix` y `fim_middle`.
- Generación de texto y código en modo completion a través de la API compatible con OpenAI de FLM.
- Razonamiento y generación de código heredados del modelo base Qwen2.5-Coder-3B.
- Soporte de tool calling y function calling: no confirmado en esta build; la plantilla de paso directo y el enfoque en FIM sugieren que no es el caso de uso previsto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión o audio: no disponibles.
- Ejecución exclusiva sobre NPU AMD XDNA 2; no se distribuyen kernels propios, reutiliza los del `Qwen2.5-3B-Instruct-NPU2`.

## Casos de uso

- Autocompletado de código en el editor: el modelo está diseñado para peticiones FIM con temperatura 0, de modo que devuelve el fragmento que falta entre prefijo y sufijo; es el escenario principal y el que el autor valida con SAFIM.
- Sugerencias en línea de baja latencia: al ejecutarse en la NPU integrada del portátil, evita depender de la nube y mantiene el contexto del código en local, adecuado para entornos con requisitos de privacidad.
- Relleno de huecos en refactorizaciones guiadas: dado un bloque de función con un hueco delimitado, el modelo propone la implementación coherente con el resto del archivo.
- Prototipado de asistentes de código sobre Ryzen AI: sirve como banco de pruebas para pipelines FIM en FLM antes de escalar a modelos mayores.
- Evaluación comparativa de cuantizaciones: el repo documenta resultados de AWQ frente a Q4_0 puro, útil para quien investigue el impacto de la calibración en NPU.
- Docencia e investigación sobre inferencia en NPU: el pipeline `fim-in-flm` y el informe FINDINGS.md sirven como referencia reproducible de un flujo de cuantización para XDNA 2.
- Generación de tests unitarios a partir de firmas de función: con un prompt FIM que incluya la firma y el cuerpo vacío, el modelo puede proponer aserciones, aunque la precisión en ese escenario no está medida.

## Benchmarks y rendimiento

Resultados de pass@1 en SAFIM (porcentaje, formato control / block / api):

| Build | Runtime | pass@1 |
|---|---|---|
| Este modelo (BF16 embedding) | FLM | 54,5 / 39,6 / 65,5 |
| Misma build con embedding de 4 bits | FLM | 54,7 / 39,5 / 65,5 |
| Misma build, embedding de 4 bits (GGUF) | llama.cpp | 56,4 / 42,0 / 64,5 |
| F16 sin cuantizar | llama.cpp | 60,7 / 47,8 / 67,4 |
| Q4_0 sin AWQ | FLM | 5,3 / 3,9 / 18,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- NPU AMD Ryzen AI con XDNA 2 (serie Ryzen AI 300 o posterior); es un requisito obligatorio, no una recomendación.
- Runtime FastFlowLM instalado de forma nativa; probado únicamente con FLM 1.0.11.
- VRAM: no aplica, la inferencia ocurre en la NPU; el repo ocupa 2,6 GB.
- GPU dedicada: no necesaria ni soportada por este build.
- Cabe en hardware de consumo por definición, al ejecutarse en la NPU integrada de portátiles Ryzen AI 300.
- Despliegue mediante `flm serve` con la API en el puerto 52625; instalación vía `flm-add` o registro manual copiando la carpeta a `~/.config/flm/models/` y enlazando los xclbins.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | pass@1 SAFIM (control) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Qwen2.5-Coder-3B AWQ Q4_0 BF16Emb) | 3B | no disponible | 54,5 | Qwen Research (no comercial) | Hugging Face, solo NPU AMD |
| Qwen2.5-Coder-3B AWQ Q4_0 NPU2 (misma familia, sin BF16 emb) | 3B | no disponible | 54,7 | Qwen Research (no comercial) | Hugging Face, solo NPU AMD |
| Qwen2.5-Coder-3B F16 sin cuantizar | 3B | no disponible | 60,7 | Qwen Research (no comercial) | Hugging Face, GPU/CPU |
| Qwen2.5-Coder-3B Q4_0 sin AWQ en FLM | 3B | no disponible | 5,3 | Qwen Research (no comercial) | Hugging Face, solo NPU AMD |

## Limitaciones y advertencias

- Licencia Qwen Research: uso exclusivamente no comercial; cualquier despliegue en producción con fines comerciales requiere una licencia aparte del titular.
- Dependencia de hardware muy específica: solo funciona en NPU AMD XDNA 2 con FLM 1.0.11; no es portable a GPU ni a CPU sin reconvertir los pesos.
- El embedding en BF16 no aporta mejora medible; el propio autor recomienda la variante sin él.
- Sin AWQ, la cuantización Q4_0 en FLM degrada el pass@1 a valores cercanos al 5 %, lo que hace inviable el modelo en ese formato.
- El modelo está orientado a FIM; su uso como chat conversacional no está validado y la plantilla de paso directo no envuelve los prompts.
- Riesgo de alucinación en código: no hay datos específicos de este build, pero es un riesgo inherente a modelos de 3B cuantizados a 4 bits.
- Sesgos: no disponibles en la información proporcionada.
- Idiomas y contexto: no documentados en esta publicación; conviene consultar la model card del modelo base.
- El tag por defecto es idéntico para todos los repos Qwen2.5-Coder-3B, por lo que es imprescindible especificar `--tag` y `--xclbin-from` al instalar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nickto/Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-BF16Emb-NPU2
- Variante recomendada sin BF16 embedding: https://huggingface.co/nickto/Qwen2.5-Coder-3B-AWQ-Pile-Q4_0-NPU2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B/blob/main/LICENSE
- FastFlowLM: https://fastflowlm.com
- Instalador flm-add: https://pypi.org/project/flm-add/
- Pipeline y código: https://gitlab.com/nickto/fim-in-flm
- Commit del pipeline: https://gitlab.com/nickto/fim-in-flm/-/tree/84a5df9
- Informe de resultados: https://gitlab.com/nickto/fim-in-flm/-/blob/84a5df9/FINDINGS.md
- Entrada de blog del autor: https://blog.nickto.net/2026-11-17-get-inline-suggestions-from-a-model-on-an-amd-npu/
- SAFIM: https://github.com/gonglinyuan/safim
