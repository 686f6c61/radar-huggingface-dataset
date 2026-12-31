# Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4

## Resumen

Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 es una cuantización de microsoft/Phi-4-mini-instruct publicada por Xylolabs para su ejecución sobre aceleradores Tenstorrent (arquitectura Tensix). El repositorio redistribuye unos pesos cuantizados a bloques de punto flotante de 4 y 8 bits (`bfloat4_b` y `bfloat8_b`) almacenados como tiles nativos de Tensix, empaquetados en la carpeta `bfp4-packed/`. El modelo conserva la tarea de generación de texto del modelo base y está orientado exclusivamente a inglés.

La relevancia es de nicho pero clara: permite ejecutar un modelo de instrucciones de tamaño pequeño de forma local sobre hardware de Tenstorrent (chips Blackhole `p300c`, tarjetas como TT-QuietBox 2) mediante el runtime `tensix-runner` y kernels `tt-metal`/`ttnn`. El autor publica métricas de rendimiento y de fidelidad a BF16 (KL media de 0,05027 sobre 16.312 posiciones en inglés y coreano) junto con una verificación de coincidencia de decodificación voraz frente a Transformers en 32 de 32 tokens.

El repositorio ocupa 4,7 GB en total y no incluye pesos en safetensors estándar: el formato de los pesos es el propio tile empaquetado de Tensix, lo que hace que su uso en `transformers` o en runtimes convencionales de GPU no esté soportado directamente según la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Phi-4-mini-instruct, cuantizado a tiles de punto flotante en bloque de Tensix) |
| Parámetros totales | No disponible (el autor no declara recuento; el modelo base es Phi-4-mini-instruct, etiquetado como `phi4-mini:3.8b` en oTensix) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atención, BF16 en el resto de tensores); también se mencionan `bfloat8_b` y descompactado a BF16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT, según el modelo base; cambios anotados en `NOTICE` |
| Formato de pesos | Tiles empaquetados de Tensix (`bfp4-packed/`), no safetensors estándar; el repo se etiqueta como `safetensors` pero la carga se hace con `tensix-runner` |

## Arquitectura y entrenamiento

El autor no detalla el procedimiento de entrenamiento ni la composición del dataset: no hay datos de número de tokens, RLHF, DPO ni ajuste por instrucciones propio de esta versión. La información disponible describe únicamente el proceso de cuantización: pesos de `microsoft/Phi-4-mini-instruct` convertidos a tiles de punto flotante en bloque (`bfloat4_b` para las capas MLP, `bfloat8_b` para la atención y BF16 residual) mediante la herramienta `tensix-bfp-gptq`, y empaquetados como tiles de Tensix. La cuantización admite tanto la carga directa con `tensix-runner` (v0.4.0 o posterior) como el desempaquetado a BF16 con `python -m tensix_bfp.packed unpack`.

La innovación es el formato de cuantización que coincide con la microarquitectura Tensix: los tiles `bfloat4_b` y `bfloat8_b` se almacenan en un layout nativo reutilizable por `ttnn`, de modo que no hace falta reconvertir pesos en cada arranque. Como validación, el autor reporta PCC ≥ 0,999988 en las capas 0, 16 y 31 y una coincidencia de decodificación voraz de 32/32 tokens frente a Transformers.

## Capacidades

- Generación de texto e instrucciones con el modelo base Phi-4-mini-instruct (razonamiento y conocimiento general).
- Razonamiento matemático y de sentido común heredado del modelo base, sin datos de benchmark medidos en esta versión.
- Generación de código y uso de herramientas heredados del modelo base, sin verificación específica en la model card.
- Capacidades multilingües limitadas: la etiqueta de idioma es solo inglés; la validación KL incluye 16.312 posiciones en inglés y coreano, aunque el coreano no figura como idioma soportado oficialmente.
- Ejecución en hardware Tenstorrent mediante `tensix-runner` y kernels `tt-metal`/`ttnn`, con contabilidad de la potencia y la energía por token.
- Decodificación trazada (`--trace`) y muestra de tokens por segundo durante la generación, con modo batch 1.
- Sin soporte de visión, audio ni tool calling verificados en esta versión cuantizada.

## Casos de uso

- Ejecución local en hardware Tenstorrent: desplegar el modelo en un TT-QuietBox 2 o en chips Blackhole `p300c` para generación de texto con 114-158 tok/s según el número de chips, con un consumo medido de 75-203 W.
- Prototipado de pila Tensix: usar el modelo como referencia para validar kernels `tt-metal`/`ttnn` y la compilación de kernels con `tensix-runner v0.4.0`.
- Investigación en cuantización de punto flotante en bloque: el autor expone la KL media frente a BF16 (0,05027) y las métricas PCC de capas, útiles para estudiar el impacto de `bfloat4_b` en MLP frente a `bfloat8_b` en atención.
- Evaluación energética de inferencia: medir J/token (0,629 con 1 chip, 0,796 con 2, 1,278 con 4) para caracterizar la eficiencia del acelerador.
- Chat de baja latencia sobre documentos en inglés: el modelo de instrucciones responde preguntas con el contexto disponible en un entorno con ventana de contexto no documentada; su uso se limita a tareas donde el contexto cabe en lo que admita el modelo base.
- Comparación de fidelidad entre cuantizaciones: el repositorio acompaña de `BENCHMARKS.md` y métricas de KL para contrastar frente a otras cuantizaciones del mismo modelo base.
- Integración en herramientas oTensix: el modelo aparece con el alias `phi4-mini:3.8b` en oTensix, lo que permite invocarlo dentro de esa interfaz de ejecución.

## Benchmarks y rendimiento

El autor no publica benchmarks estándar de calidad (MMLU, HumanEval, GSM8K). Los datos disponibles son de fidelidad frente a BF16 y de rendimiento en hardware Blackhole `p300c` (180 W TDP, reloj de fábrica, batch 1, decodificación trazada, MTP desactivado, `ttnn 0.83.0`):

| Configuración | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decodificación sostenida (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/`, 1 chip | 5.399,67 | 114,34 | 95,85 | 120,48 | 75,6 | 0,629 |
| `bfp4-packed/`, 2 chips | 7.505,50 | 148,35 | 121,82 | 154,63 | 123,0 | 0,796 |
| `bfp4-packed/`, 4 chips | 9.339,22 | 153,60 | 132,57 | 158,71 | 202,8 | 1,278 |

Fidelidad declarada: KL media de 0,05027 frente a BF16 sobre 16.312 posiciones en inglés y coreano; PCC ≥ 0,999988 en las capas 0, 16 y 31; coincidencia de decodificación voraz en 32 de 32 tokens.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con arquitectura Tensix (chips Blackhole `p300c`, TT-QuietBox 2). No se indica compatibilidad con GPU NVIDIA, AMD ni CPU.
- Tamaño del repositorio: 4,7 GB en total; la carpeta `bfp4-packed/` ocupa 4,69 GB empaquetada.
- VRAM en GPU: no disponible; no se documenta ejecución sobre GPU.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, kernels `tensix-kernels` (rama v0.4.0), `ttnn` 0.83.0 y la herramienta `tensix-bfp-gptq` para desempaquetar a BF16. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila los kernels y tarda más.
- Número de chips: el modelo está verificado con 1, 2 y 4 chips Blackhole.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4 | No disponible (alias `phi4-mini:3.8b` en oTensix) | No disponible | 114-159 tok/s en Blackhole; KL 0,05027 frente a BF16 | MIT | Solo Tensix (tensix-runner) |
| microsoft/Phi-4-mini-instruct | Tamaño de la familia mini; recuento exacto no disponible en la información dada | No disponible | Referencia BF16; no se publican cifras en esta ficha | MIT | Hugging Face, `transformers`, GPU/CPU |
| Cuantizaciones estándar de Phi-4-mini (GGUF/AWQ/GPTQ) | No disponible | No disponible | No disponible | Heredada del modelo base | Runtimes convencionales (llama.cpp, vLLM) |

La comparación directa con otras cuantizaciones del mismo modelo base no puede establecerse con los datos disponibles: solo se documenta la fidelidad KL frente a BF16 y las métricas de rendimiento en Blackhole. Cualquier cuantización de propósito general de Phi-4-mini orientada a GPU no es intercambiable con esta versión, porque el formato de pesos es específico de Tensix.

## Limitaciones y advertencias

- Solo funciona con el stack de Tenstorrent (`tensix-runner`, `ttnn`); no se puede cargar en `transformers` estándar ni en vLLM, llama.cpp u Ollama según la información disponible.
- La cuantización a `bfloat4_b` en MLP introduce una deriva medible frente a BF16: KL media de 0,05027 sobre 16.312 posiciones. Puede degradar tareas de razonamiento o código sensibles a la precisión.
- Idioma oficial: solo inglés. El coreano aparece en la evaluación KL, pero no está declarado como idioma soportado.
- No se documentan longitudes de contexto, por lo que no se puede asegurar el comportamiento en conversaciones largas.
- Licencia MIT heredada del modelo base con cambios anotados en `NOTICE`; el proyecto es comunitario e independiente, no está afiliado ni respaldado por Tenstorrent Inc.
- Riesgo de alucinación y de sesgos: no hay evaluación publicada de sesgos ni de seguridad en esta versión.
- El pipeline `text-generation` con library `transformers` está declarado en el repositorio, pero los weights en `bfp4-packed/` requieren la herramienta de Tensix; la etiqueta `safetensors` no implica pesos utilizables en el flujo estándar de `transformers`.
- Descargas muy bajas (20) y sin likes: el soporte de la comunidad es mínimo y los kernels aún evolucionan (se documenta la compilación en el primer arranque).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Runner y documentación de ejecución: https://modelzoo.xylolabs.com/m/phi-4-mini-instruct-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Cuantización `tensix-bfp-gptq`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramienta `oTensix`: https://github.com/XylolabsInc/oTensix
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Phi-4-mini-instruct-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
