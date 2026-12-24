# Specialgfhdhdh/keyboard-36kb-boundary-v3

## Resumen

keyboard-36kb-boundary-v3 es un ajuste fino (fine-tune) centrado en fronteras de palabra del modelo makes-sense/keyboard-36kb, desarrollado por el usuario Specialgfhdhdh. Se trata de un modelo de autocompletado a nivel de carácter extremadamente pequeño: 35.856 parámetros, arquitectura LlamaForCausalLM de 5 capas, anchura oculta 24 y vocabulario de 43 símbolos. Su propósito es la predicción de la siguiente palabra en teclados personalizados (firmware QMK), concretamente para el teclado Keychron V1 con microcontrolador STM32L432.

El modelo resuelve un problema concreto detectado en el modelo base: aproximadamente el 33 % de los errores consistían en comprometer un espacio final cuando lo que seguía era puntuación o un afijo (como en "word " frente a "word,"). Para mitigarlo se aplicó una ponderación de pérdida mayor sobre signos de puntuación y espacios, junto con una puerta condicional de espacio final (`space_gate=0.72`). Se distribuye además como binario de firmware de 36.060 bytes en formato 8 bits `MKS1`, directamente desplegable.

La relevancia radica en que demuestra que es posible ejecutar inferencia de lenguaje en un microcontrolador con recursos muy limitados, un nicho poco cubierto por los modelos habituales de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (LlamaForCausalLM), 5 capas, anchura oculta 24 |
| Parametros totales | 35.856 |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 64 caracteres |
| Tipos de cuantizacion | 8 bits (pesos cuantizados; el modelo-8bit almacena los pesos en float) y float32 |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (subcarpetas `model/` y `model-8bit/`) y binario de firmware `MKS1` de 36.060 bytes (`packed/student.bin`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del modelo base makes-sense/keyboard-36kb: un transformer Llama de 5 capas con anchura oculta 24 y vocabulario de 43 símbolos de nivel carácter. Está destinado a producir sugerencias de autocompletado en tiempo real dentro de un firmware de teclado.

El ajuste fino se realizó en dos fases sobre líneas descontaminadas del dataset makes-sense/keyboard-train (`student/more-lines-mixed.jsonl`, sin solapamiento con los conjuntos de evaluación): primero 1.200 pasos con pérdida uniforme y `lr=1.2e-3`, y después 1.000 pasos con `lr=5e-4` sobre 180.000 ventanas nuevas aplicando un peso de pérdida de 1,6× para la puntuación (`.`, `?`, `,`, `!`, `'`, `-`) y de 1,25× para los espacios. Además, se incorporó una puerta condicional de espacio final (`space_gate=0.72`) ajustada sobre 2.000 cortes retenidos de `more-lines-mixed`: solo se emite un espacio final cuando la probabilidad condicional supera 0,72. No se especifican datos de RLHF o DPO en la información disponible.

## Capacidades

- Autocompletado de palabras a nivel de carácter para texto en inglés.
- Generación de texto muy corta (ventana de contexto de 64 caracteres).
- Predicción de fronteras de palabra y puntuación con mayor precisión que el modelo base (evita espacios finales indebidos).
- Sugerencias de completado de palabras de hasta 15.000 términos mediante la lista `packed/words.txt`.
- Ejecución directa en microcontrolador mediante binario de firmware QMK compatible con Keychron V1 STM32L432.
- No dispone de soporte de tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Autocompletado en teclados personalizados QMK: el modelo genera sugerencias a partir de los últimos 64 caracteres escritos, y el firmware decide si mostrarlas o insertarlas. Su reducido tamaño (36 KB en binario) cabe en la memoria del STM32L432.
- Redacción rápida en chats y textos cortos en inglés: gracias a la puerta de espacio final, evita insertar espacios antes de puntuación, reduciendo ediciones manuales del usuario.
- Integración en dispositivos embebidos de bajo consumo: el formato 8 bits y la arquitectura de 5 capas permiten ejecutar la inferencia sin conexión ni servicios en la nube.
- Corrección de fronteras de palabra en pipelines de entrada de texto: puede combinarse con la lista de palabras para ofrecer candidatos coherentes en aplicaciones de escritura acotada.
- Investigación en modelos diminutos: sirve como referencia reproducible de ajuste fino con ponderación de pérdida específica sobre puntuación y espacios.
- Sistemas de accesibilidad con predicción de texto: en dispositivos con entrada limitada, la sugerencia de la siguiente palabra completa puede acelerar la escritura.

## Benchmarks y rendimiento

Resultados sobre 2.000 frases reales de chat (1.000 en `oasst2-seed1` y 1.000 en `oasst2-seed2`), evaluados con el scorer `makes_sense` (sugerencia correcta suma `len(s)-1`, incorrecta resta `-2`, silencio suma 0):

| Modelo | oasst2-seed1 | oasst2-seed2 | Media 2.000 | Prec seed1 | Prec seed2 | bpc seed1 | bpc seed2 | commits bpc |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base 8-bit (publicado) | +0.2100 | +0.2910 | +0.2505 | 0.727 | 0.794 | 2.1567 | 2.1492 | 2.5529 |
| v1 8-bit (pérdida uniforme) | +0.1700 | +0.2600 | +0.2150 | 0.693 | 0.775 | 2.0845 | 2.0722 | 2.5181 |
| v3 8-bit (reglas publicadas) | +0.2160 | +0.2890 | +0.2525 | 0.738 | 0.796 | 2.0931 | 2.0810 | 2.5695 |
| v3 8-bit + space_gate=0.72 | +0.2310 | +0.2860 | +0.2585 | 0.758 | 0.796 | 2.0931 | 2.0810 | 2.5695 |

Los errores en `seed1` bajaron de 82 a 70 y las sugerencias correctas aumentaron de 218 a 219. El coste es un ligero incremento de bits por carácter en `commits-seed1` (2.5529 a 2.5695, +0.0167).

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 35.856 parámetros el modelo ocupa decenas de kilobytes en float32 y 36.060 bytes en el binario de 8 bits.
- GPU recomendadas: no aplica; se ejecuta en CPU y en microcontrolador STM32L432 (Keychron V1).
- Cabe en cualquier GPU de consumo y en memoria estática de un microcontrolador.
- Opciones de despliegue: transformers (subcarpetas `model/` o `model-8bit/`) y firmware QMK mediante `packed/student.bin`. No se indica soporte de vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| keyboard-36kb-boundary-v3 | 35.856 | 64 caracteres | Apache-2.0 | Hugging Face |
| makes-sense/keyboard-36kb (base) | 35.856 | 64 caracteres | Apache-2.0 | Hugging Face |
| v1 8-bit (mencionado en la model card) | 35.856 | 64 caracteres | Apache-2.0 | derivado del mismo base |

No se dispone de modelos comparables externos de la misma categoría (autocompletado carácter-level para microcontrolador) en la información proporcionada.

## Limitaciones y advertencias

- Solo admite inglés.
- Ventana de contexto de 64 caracteres, lo que impide razonamiento sobre textos más largos.
- No genera sugerencias que contengan dígitos.
- Permanece en silencio al inicio de frase.
- Capacidad muy limitada por el tamaño del modelo (36 KB en firmware).
- El ajuste centrado en puntuación empeora ligeramente la métrica de bits por carácter en commits (+0.0167).
- No se dispone de soporte de tool calling ni de otras capacidades avanzadas.
- Licencia Apache-2.0, sin restricciones comerciales adicionales explícitas en la información disponible.

## Enlaces

- Modelo: https://huggingface.co/Specialgfhdhdh/keyboard-36kb-boundary-v3
- Modelo base: https://huggingface.co/makes-sense/keyboard-36kb
- Dataset: https://huggingface.co/datasets/makes-sense/keyboard-train
