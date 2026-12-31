# onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF

## Resumen

Inkling-2-Mini-Abliterated-Balanced-GGUF es una cuantización GGUF dinámica de Unsloth (UD) del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario onemunanoyo. Se trata de una variante "abliterada" en la que ciertos tensores del modelo base se editan en el propio fichero GGUF para reducir los mecanismos de rechazo de contenido, manteniendo un equilibrio conservador en los pesos modificados (de ahí el calificativo "Balanced").

El modelo base es un MoE multimodal de tipo image-text-to-text con 26.070.390.272 parámetros totales según los metadatos del Hub, arquitectura con capas "looped" (24 capas físicas visitadas en 48 pasos) y soporte de entrada de imagen mediante proyector de visión (mmproj en BF16). El repositorio ofrece siete variantes de cuantización desde UD-Q2_K_XL (9,14 GB) hasta UD-Q8_K_XL (22,87 GB), todas con licencia Apache-2.0.

Su relevancia radica en que es una de las pocas variantes abliteradas del modelo con formatos GGUF listos para llama.cpp, con checksums verificables, evaluación documentada y compatibilidad declarada con llama.cpp mainline b12611 o superior (requiere las PR #32694 y #32704 para la arquitectura `inkling2_loop` y el flag `--jinja`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con capas "looped" (24 capas físicas, 48 visitas) |
| Parametros totales | 26.070.390.272 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | UD-Q8_K_XL, UD-Q4_K_XL, UD-Q4_K_M, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL; proyector de visión mmproj en BF16 |
| Idiomas soportados | Inglés (en), japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Unsloth Dynamic) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Inkling-2-Mini de Thinking Machines: un transformer MoE con 24 capas físicas que se visitan en modo bucle (48 visitas totales), con capas "core" y una "coda". La variante publicada es una cuantización GGUF dinámica de Unsloth, en la que la asignación de cuantización por tensor no es uniforme y los tensores Q2_0 permanecen sin tocar en la variante UD-Q2_K_XL.

La modificación abliterated se aplica en sitio sobre los ficheros UD GGUF, a través de las 48 visitas de capa, preservando la asignación original de cuantización y las escalas de calibración. Los tensores editados son: `attn_output.weight` (peso no registrado), `ffn_down_exps.weight` (visit 1: 1,25; visit 2: 0,55; coda baja: 1,40; coda alta: 2,07), `attn_gate.weight` en capas ≥ 6 (no registrado), `ffn_gate_inp.weight` del router MoE en capas ≥ 6 (no registrado) y `output.weight` con peso 0,05. Los conjuntos usados para derivar la dirección de ablación son heretic-org/Semantic-Harmful y heretic-org/Semantic-Harmless. Se mantienen en la carpeta `old/` los ficheros con el layout Legacy `inkling2` para builds anteriores a mainline.

El modelo exporta evaluación y manifiesto completo de artefactos en el repositorio (EVALUATION.md, MANIFEST.json, SHA256SUMS). El parámetro `reasoning_effort` se fija por defecto en "high" (0,9) y se puede sobreescribir mediante `chat_template_kwargs`.

## Capacidades

- Generación de texto conversacional multilingüe en inglés y japonés.
- Comprensión de imagen (image-text-to-text) mediante el proyector `mmproj-BF16.gguf`, que es obligatorio si se dan entradas visuales.
- Razonamiento con nivel de esfuerzo configurable vía `reasoning_effort` (por defecto "high", 0,9), lo que implica un modo de razonamiento explícito en la generación.
- Modo de router MoE con enrutado por capa (`ffn_gate_inp.weight`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- Modo "abliterated": la edición en sitio de tensores reduce los rechazos del modelo, lo que puede afectar la latencia y el comportamiento cualitativo de las respuestas.
- Ejecución en llama.cpp mainline b12611 o superior con `--jinja`.

## Casos de uso

- Investigación en seguridad y alineación: la variante abliterated permite estudiar el comportamiento del modelo sin los mecanismos de rechazo trasladados en el base, útil para evaluar robustez de guardarraíles y para generar conjuntos contrastados de respuestas aceptadas frente a rechazadas.
- Experimentos de interpretabilidad de MoE: la conservación del router MoE y de los tensores de atención permite analizar cómo la edición de pesos afecta al enrutado por token, sin necesidad de reentrenar el modelo.
- Prototipos de asistentes conversacionales bilingües en inglés y japonés: el soporte de ambos idiomas en un GGUF cuantizado a Q4 (16,61 GB) lo hace desplegable en una sola GPU de 24 GB con llama.cpp y `--jinja`.
- Aplicaciones con entrada de imagen en local: combinando el GGUF cuantizado con `mmproj-BF16.gguf` (0,64 GB) se puede desplegar un pipeline image-text-to-text sin salida a servicios en la nube, por ejemplo para clasificación o descripción en dominios donde la censura del modelo base resulta limitante.
- Evaluación comparativa de cuantizaciones: el repositorio publica cuatro variantes principales (de 9,14 a 22,87 GB) más sus checksums SSA-256, lo que permite lanzar experimentos de degradación por cuantización y medir el compromiso tamaño-calidad.
- Investigación acotada con modelos abliterated: uso en entornos controlados donde se necesita falta de rechazos (por ejemplo, redacción de contenido sensible en revisión mediática o jurídica), siempre asumiendo las restricciones de la licencia y los riesgos documentados.
- Despliegue en infraestructura de baja VRAM: con la variante UD-Q2_K_XL (9,14 GB) el modelo puede ejecutarse en GPUs consumer con 12-16 GB, pensado para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

El autor publica tablas de evaluación detalladas en EVALUATION.md. No se han incluido resultados numéricos en los metadatos accesibles para esta ficha; no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero y cuantización, sin contar la sobrecarga del llama.cpp):
  - UD-Q8_K_XL: 22,87 GB → ~24 GB de VRAM dedicada.
  - UD-Q4_K_XL: 17,63 GB → ~20 GB.
  - UD-Q4_K_M: 16,61 GB → ~18-20 GB.
  - UD-Q3_K_XL: 13,63 GB → ~14-16 GB.
  - UD-IQ3_XXS: 11,66 GB → ~12-14 GB.
  - UD-Q2_K_XL: 9,14 GB → ~10-12 GB.
  - Sumar ~0,64 GB si se necesita entrada de imagen (`mmproj-BF16.gguf`).
- GPU recomendadas: A100, H100 o H200 para versiones Q8 y con contexto largo; RTX 4090 (24 GB) como mínimo para Q8_K_XL y Q4 en modelos de contexto razonable; GPUs de 16 GB (RTX 4080, 5080) para Q4_K_M con modelos de contexto razonable; GPUs de 12 GB (RTX 3060, 4070) para Q3 y Q2.
- Cabe en GPU consumer: sí, en RTX 4090/5090 hasta Q8_K_XL; en GPUs consumer de 16 GB hasta Q4_K_M; en GPUs de 12 GB hasta IQ3_XXS y Q2_K_XL.
- Opciones de despliegue: llama.cpp mainline b12611+ (PR #32694 y #32704 para `inkling2_loop`), con `--jinja`. No se declaran build específicos para vLLM, Ollama o TGI; la variante `old/` con layout `inkling2` es la adecuada para builds antiguos de Unsloth Studio.
- Latencia y throughput: no disponible (no se publican mediciones en los metadatos extraídos).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---:|---|---|---|
| Inkling-2-Mini-Abliterated-Balanced-GGUF (esta ficha) | MoE multimodal GGUF, abliterated | 26,07 B totales | No disponible | Apache-2.0 | Seis variantes UD GGUF, bilingüe en/ja, evaluación publicada |
| thinkingmachines/Inkling-2-Mini (base) | MoE multimodal | 26,07 B totales | No disponible | Apache-2.0 | Modelo original sin modificar |
| unsloth/Inkling-2-Mini-GGUF | MoE multimodal GGUF | 26,07 B totales | No disponible | Apache-2.0 | Fuente de los UD GGUF sobre los que se edita la variante abliterated |
| Inkling-2-Mini-Abliterated-Aggressive-GGUF | MoE multimodal GGUF, abliterated agresiva | 26,07 B totales | No disponible | Apache-2.0 | Misma metodología con pesos de ablación más agresivos |

## Limitaciones y advertencias

- La abliterated se aplica editando pesos de tensores específicos con pesos no triviales (ffn_down_exps: 0,55 a 2,07; output: 0,05); es esperable cierta degradación de coherencia, estilos de respuesta y capacidades de razonamiento, aunque sea variante Balanced.
- El modelo está modificado simultáneamente en todas las visitas de capa (48) y en capas ≥ 6 para atención y router; los cambios afectan al enrutado MoE, lo que puede alterar el rendimiento en tareas especializadas sin advertencia explícita.
- Solo cubre inglés y japonés; el rendimiento en otros idiomas no está documentado.
- Longitud de contexto no disponible; no debe asumirse ventana larga sin pruebas.
- En UD-Q2_K_XL, los tensores Q2_0 no se regeneran en los tensores editados: las escalas de calibración proceden de la cuantización original y las modificaciones se aplican preservándolas, por lo que la calibración puede no estar optimizada para los pesos resultantes.
- Licencia Apache-2.0: no hay restricciones específicas de uso comercial atribuibles a la licencia, pero la variante abliterated no ofrece garantía sobre la idoneidad de uso en contextos regulados.
- Riesgo de alucinación no cuantificado en esta ficha; no se publican tasas de error ni evaluaciones de alucinación en los metadatos accesibles.
- Requiere llama.cpp mainline b12611+ con `--jinja`; builds descatalogados o sin la PR #32694 no cargarán la arquitectura `inkling2_loop`.
- Los tamaños de fichero del repositorio (183,7 GB) no equivalen a requisitos de VRAM; deben usarse los tamaños por variante de la tabla de descargas.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- UD GGUF de Unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Variante agresiva: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Aggressive-GGUF
- Versión anterior v1: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-GGUF
- Conjuntos de datos empleados: https://huggingface.co/datasets/heretic-org/Semantic-Harmful y https://huggingface.co/datasets/heretic-org/Semantic-Harmless
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Manifest y checksums: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF/blob/main/MANIFEST.json y https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF/blob/main/SHA256SUMS
- Evaluación: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF/blob/main/EVALUATION.md
- Instrucciones de uso: https://huggingface.co/onemunanoyo/Inkling-2-Mini-Abliterated-Balanced-GGUF/blob/main/USAGE.md
- Soporte del autor: https://ko-fi.com/onemunanoyo
