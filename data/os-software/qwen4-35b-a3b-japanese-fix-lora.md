# OS-Software/Qwen4-35B-A3B-Japanese-Fix-LoRA

## Resumen

Qwen4-35B-A3B-Japanese-Fix-LoRA es un adaptador LoRA en formato GGUF para el modelo Qwen4-35B-A3B, desarrollado por OS-Software. Su funcion es corregir la higiene de idioma en las respuestas en japones del modelo base: suprime palabras sueltas en ingles, caracteres exclusivos del chino, hangul y cirilico que el modelo original mezcla de forma espuria dentro de texto japones, sin alterar las respuestas en ingles, chino o ruso.

El adaptador se construye mediante una edicion OT-Ridge (rango 64) sobre las proyecciones de salida de atencion, atencion lineal y expertos compartidos de las capas 28 a 39, complementada con una edicion de rango 5 sobre `output.weight`. Se ajusto sobre los pesos BF16 originales y ocupa 31,7 MB, lo que lo hace muy ligero frente al modelo base.

Es relevante para despliegues en produccion de Qwen4-35B-A3B orientados a usuarios japoneses, donde la mezcla de scripts degrada la calidad percibida. El adaptador funciona tanto sobre el modelo original como sobre la variante Heretic v3 sin censura del mismo autor, y puede combinarse con el adaptador Concise-Neutral del mismo repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador) sobre Qwen4-35B-A3B, modelo base tipo MoE con atencion lineal (SSM) y atencion completa |
| Parametros totales | No disponible para el adaptador; rango 64 en 25 tensores mas rango 5 en `output.weight` |
| Parametros activos | No disponible (heredado del modelo base, no verificado) |
| Longitud de contexto | No disponible (heredada del modelo base) |
| Tipos de cuantizacion | Adaptador en GGUF F32; el modelo base admite `UD-Q4_K_XL` y otras cuantizaciones GGUF |
| Idiomas soportados | Japones (objetivo del adaptador); el modelo base soporta en y ja |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptador LoRA); modelo base en GGUF y safetensors |

## Arquitectura y entrenamiento

El adaptador es una LoRA aplicada sobre el modelo Qwen4-35B-A3B, que combina capas de atencion completa con capas de atencion lineal (SSM) y una estructura MoE con expertos enrutados y compartidos. La edicion principal es un ajuste OT-Ridge de rango 64 sobre las proyecciones de salida de atencion, atencion lineal y expertos compartidos de las capas 28 a 39: dentro de respuestas en japones desplaza las activaciones hacia completaciones en japones puro, preservando ingles, codigo, japones tecnico y traduccion.

Se anade una segunda edicion de rango 5 sobre `output.weight` que suprime palabras sueltas en ingles, scripts extranjeros y palabras largas en mayusculas cuando el estado oculto corresponde a prosa japonesa. El ajuste se realizo sobre los pesos BF16 originales, con 25 tensores en total, documentados en `NOTICE.txt`. No se especifica el volumen de datos de entrenamiento ni si hubo RLHF o DPO; el metodo es una edicion de pesos/adaptador supervisada por objetivos de estilo y preservacion.

## Capacidades

- Generacion de texto en japones con higiene de script: reduce palabras sueltas en ingles de 3,99 a 0,21 por cada 1.000 caracteres japoneses.
- Supresion de caracteres exclusivos del chino, hangul y cirilico en respuestas japonesas (de 61,7% a 0,6% de respuestas afectadas en el conjunto de 180).
- Preservacion de terminos tecnicos en ingles cuando se esperan (85,4% frente a 91,2% del original).
- Mantiene intactas las respuestas en ingles, chino y ruso (0 respuestas en ingles contaminadas con japones; 12/12 en chino y 8/8 en ruso conservadas).
- Funciona con el modo de razonamiento activado (thinking ON): reduce palabras sueltas en ingles de 4,79 a 0,27 por 1.000 caracteres.
- Compatible con `llama.cpp` mediante `--lora` y `--lora-scaled`, y apilable con otros adaptadores.
- No altera el soporte de tool calling ni de agentes del modelo base; el adaptador solo modifica la capa de estilo y script.

## Casos de uso

- Atencion al cliente en japones: el adaptador elimina las palabras sueltas en ingles y los caracteres chinos que degradan la percepcion de calidad en conversaciones multi-turno, manteniendo la ventana de contexto del modelo base.
- Asistentes conversacionales para el mercado japones: con el 91,7% de respuestas sin contaminacion en ingles (frente al 21,7% del original), reduce la necesidad de post-procesado o filtros de script en produccion.
- Traduccion y localizacion: preserva el japones tecnico y los terminos en ingles esperados, lo que lo hace adecuado para documentacion tecnica bilingue.
- Generacion de contenido editorial en japones: blogs, resenas y textos de marketing donde la mezcla de scripts resulta inaceptable.
- Despliegue sobre modelos sin censura: funciona sobre Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF, util para entornos que requieren menos restricciones manteniendo calidad de idioma.
- Sesiones de razonamiento en japones: con thinking activado mantiene la higiene de script (86,7% de respuestas sin contaminacion), adecuado para tareas de analisis y matematicas explicadas en japones.
- Combinacion con el adaptador Concise-Neutral: para chatbots que requieren respuestas directas y sin relleno en japones, apilando ambos LoRA en `llama.cpp`.

## Benchmarks y rendimiento

Resultados medidos sobre Qwen4-35B-A3B `UD-Q4_K_XL` (2026-12-07 MTP) con `llama.cpp`, sin system prompt y thinking desactivado salvo indicacion.

| Metrica | Original | + Japanese-Fix |
|---|---|---|
| Palabras sueltas en ingles por 1.000 caracteres JA (180 respuestas) | 3,99 | 0,21 |
| Respuestas JA sin palabras sueltas en ingles (180) | 21,7% | 91,7% |
| Prompts OOD cotidianos (108, OFF): palabras sueltas / 1.000 chars (cero-ingles) | 6,89 (11,1%) | 0,30 (88,9%) |
| Thinking ON (30 prompts): palabras sueltas / 1.000 chars (cero-ingles) | 4,79 (41,2%) | 0,27 (86,7%) |
| Respuestas JA con caracteres solo chinos o hangul (180 / 108 OOD) | 61,7% / 73,1% | 0,6% / 4,6% |
| Respuestas JA con cirilico u otros scripts (288) | 10/288 | 0/288 |
| Terminos tecnicos en ingles conservados (20) | 91,2% | 85,4% |
| Respuestas en ingles con japones (24) / chino y ruso conservados (12 / 8) | 0 / 12 / 8 | 0 / 12 / 8 |
| KL del primer token frente al original (JA 200 / EN 200) | 0 / 0 | 0,105 / 0,088 |
| MMLU raw 1.000 (McNemar emparejado) | 82,90% | 82,90% (+0,00 pt, 99,3% acuerdo, p = 1,0) |
| HumanEval pass@1 (OFF, 164 x 3 semillas) | 93,09% | 89,43% |

## Requisitos de hardware

- El adaptador ocupa 31,7 MB en GGUF F32; los requisitos de VRAM vienen determinados por el modelo base Qwen4-35B-A3B, no por el adaptador.
- VRAM del modelo base: no disponible en la informacion proporcionada; depende de la cuantizacion elegida (`UD-Q4_K_XL` es la referencia de los benchmarks).
- GPU recomendadas: no disponibles para el modelo base en la informacion proporcionada; el adaptador se ha validado con `llama.cpp`, que permite descarga parcial a CPU/RAM.
- Despliegue: `llama.cpp` con `--lora` o `--lora-scaled`, apilable con `--lora ... --lora ...`. No se documenta compatibilidad con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Japanese-Fix-LoRA | LoRA GGUF sobre Qwen4-35B-A3B | No disponible (adaptador de 31,7 MB) | Heredado del base | Apache 2.0 | Corrige mezcla de scripts en japones; preserva MMLU |
| Qwen4-35B-A3B-Multilingual-Fix-LoRA (LPFchan) | LoRA GGUF sobre Qwen4-35B-A3B | No disponible | Heredado del base | No disponible | Enfoque multilingue; modifica tambien `output.weight`; no probado junto al Japanese-Fix |
| Qwen4-35B-A3B-Concise-Neutral-LoRA (OS-Software) | LoRA GGUF sobre Qwen4-35B-A3B | No disponible (22,0 MB) | Heredado del base | Apache 2.0 | Elimina relleno y sycophancy; apilable con Japanese-Fix |
| Qwen4-35B-A3B (base) | MoE con atencion lineal | No disponible | No disponible | Apache 2.0 | Modelo de referencia sin correccion de idioma |

## Limitaciones y advertencias

- HumanEval pass@1 en ingles cae 3,66 puntos (de 93,09% a 89,43%) sobre `UD-Q4_K_XL`, principalmente por completaciones no detenidas; si se usa el modelo estrictamente para codigo en ingles, conviene desactivar el adaptador o cargarlo solo en sesiones en japones.
- Modifica `output.weight`, igual que el adaptador Multilingual-Fix-LoRA de LPFchan; ambos no se han probado juntos y podrian interferir.
- La retencion de terminos tecnicos en ingles baja del 91,2% al 85,4%, por lo que puede eliminar terminos tecnicos que el usuario esperaba en ingles.
- El adaptador esta disenado para japones; su efecto sobre otros idiomas distintos de ingles, chino y ruso no se documenta.
- Los benchmarks se midieron con una unica cuantizacion (`UD-Q4_K_XL`) y con `llama.cpp`; el comportamiento con otras cuantizaciones o motores de inferencia no esta verificado.
- Riesgo de alucinacion: no evaluado especificamente en la informacion disponible; el adaptador no lo corrige.
- Sesgos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las variantes Heretic pueden tener condiciones adicionales que deben revisarse por separado.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Japanese-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUFs de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- GGUFs GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Variante sin censura Heretic v3: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Adaptador Multilingual-Fix-LoRA de LPFchan: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Proyecto Heretic: https://heretic-project.org
