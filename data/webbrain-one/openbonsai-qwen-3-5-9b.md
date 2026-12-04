# webbrain-one/openbonsai-qwen-3.5-9b

## Resumen

OpenBonsai Qwen3.5-9B es una compresión a pesos ternarios del modelo Qwen/Qwen3.5-9B, publicada por el proyecto independiente webbrain-one mediante el framework de compresión abierto OpenBonsai (licencia Apache-2.0). El modelo resuelve el problema del coste de inferencia y almacenamiento de un transformer de aproximadamente 9.000 millones de parámetros: reduce los pesos a valores {-1, 0, +1} agrupados en bloques de 128 con una escala fp16 por grupo, lo que da como resultado un fichero GGUF de unos 2 GB frente a los aproximadamente 18 GB en BF16 del modelo original.

Se trata de una *research preview*, es decir, una versión pensada para experimentación y no para producción. Es la segunda entrega del proyecto, entrenada con más código en los datos de calibración que la primera, y mantiene el mismo diseño de tensor que el modelo Ternary-Bonsai-2-9B de Prism ML (proyecto con el que no tiene afiliación). Todas las 202 matrices grandes, incluidos el *embedding* y la cabeza de salida, son ternarias, y el modelo es exclusivamente de texto: no incluye torre de visión ni capas MTP.

La relevancia actual del modelo está en demostrar que la cuantización ternaria extrema (1,58 bits por peso) es viable sobre un modelo base moderno de 9B y que puede ejecutarse en CPU de portátil con unos 2 GB de RAM, a costa de una pérdida notable de calidad en matemáticas y código respecto al modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B), pesos ternarios |
| Parametros totales | 8.953.803.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria PTQ1_0: pesos en {-1, 0, +1}, grupos de 128 con una escala fp16 por grupo; activaciones cuantizadas a 8 bits en el runtime de Prism |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`OpenBonsai-Qwen3.5-9B-PTQ1_0.gguf`, 1.997.486.976 bytes, ~2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en BF16 y aplica una cuantización post-entrenamiento (PTQ) ternaria mediante el framework OpenBonsai. Los pesos se restringen a tres valores {-1, 0, +1} en grupos de 128, cada uno con una escala fp16 compartida, y se conserva el mismo diseño de tensor que Ternary-Bonsai-2-9B de Prism ML, incluyendo la rotación Hadamard con vectores de signo propios del fichero. El proceso de compresión se ejecuta con una sola RTX 5090 mediante `openbonsai run --config examples/qwen3_5-9b-reasoning-code.yaml`; un entrenamiento desde cero se estima en unas 5 horas.

El pipeline de calibración se basa en trazas autogeneradas: el modelo BF16 responde a 2.400 prompts (2,51 millones de tokens, de los cuales 2,10 millones son generados), provenientes de los *splits* de entrenamiento de GSM8K, entre otros. La segunda entrega incorpora más código en esos datos respecto a la primera versión (revisión `40964de`, tag `reasoning-mix-v1`). No se documentan fases de RLHF ni DPO adicionales; la compresión se apoya únicamente en la calibración sobre trazas del propio modelo base.

## Capacidades

- Generación de texto conversacional en modo chat, con plantilla de chat y tokenizador embebidos en el GGUF.
- Modo de razonamiento (*thinking*) activado por defecto por la plantilla de Qwen3.5; el llamador puede desactivarlo. Con *thinking* activo el modelo suele superar los 4.096 tokens de razonamiento.
- Generación de código, con resultados medidos en HumanEval (62/114 aciertos en el subconjunto externo, 34/50 en el subconjunto congelado con *thinking* desactivado).
- Razonamiento matemático básico (GSM8K), aunque por debajo del modelo original.
- Capacidad multilingüe: no documentada en la información disponible.
- *Tool calling* / *function calling*: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; el proyecto matriz (WebBrain) lo orienta a agentes de navegador, pero no se detalla en la model card.
- Visión y audio: no soportados (modelo solo texto, sin torre de visión).

## Casos de uso

- Experimentación en investigación sobre cuantización ternaria: el modelo sirve como banco de pruebas reproducible para estudiar el impacto de PTQ a 1,58 bits sobre un base de 9B, con métricas de perplejidad y benchmarks publicadas y verificables.
- Inferencia en CPU de bajo consumo: con unos 2 GB de RAM y alrededor de 10 tokens/s en un i5-13420H con 4 hilos y `-rtr 1`, encaja en portátiles y equipos sin GPU para demos locales y prototipos.
- Asistentes de chat locales con presupuesto de memoria mínimo: al incluir plantilla y tokenizador en el GGUF, puede desplegarse con `llama-server` en entornos con recursos muy limitados.
- Generación de código asistida en entornos sin GPU: útil para autocompletado o borradores de código donde la latencia y el coste importan más que la precisión exacta, aceptando que la calidad está por debajo del modelo original.
- Evaluación comparativa de runtimes: el modelo permite contrastar Prism llama.cpp frente a ik_llama.cpp (paridad de perplejidad 14,15 y coincidencia del 99,0-99,2 % en el primer token predicho), útil para validar kernels ternarios.
- Docencia y formación: sirve para explicar de forma tangible cómo funcionan los formatos GGUF, la cuantización por grupos y la rotación Hadamard en un modelo real de 9B que cabe en 2 GB.
- Pruebas de regresión en pipelines de cuantización: su SHA-256 y las revisiones etiquetadas permiten fijar artefactos reproducibles en CI para validar nuevas versiones del framework OpenBonsai.

## Benchmarks y rendimiento

| Benchmark | OpenBonsai Qwen3.5-9B (2.ª versión) | Primera versión | Notas |
|---|---|---|---|
| HumanEval, subconjunto congelado de 50 problemas (thinking off) | 34/50 | 19/50 | Subconjunto usado para seleccionar entre cuatro ejecuciones; los datos de entrenamiento reformulan algunas de esas tareas, por lo que el 34/50 probablemente sobrestima la mejora |
| HumanEval, 114 problemas fuera del subconjunto (thinking off) | 62/114 | 45/114 | 34 de los 114 marcados como misma tarea o relacionada con una traza; en los otros 80 pasa 38 frente a 26 |
| Perplejidad WikiText-2 (8 fragmentos de 512 tokens, 2.040 posiciones) | 14,15 | no disponible | Medida en PyTorch FP32 y en el runtime de Prism; coincidencia del 99,2 % en el primer token |
| GSM8K | por debajo del modelo original | no disponible | Sin cifra concreta publicada |
| Comparación cualitativa | por debajo del original y de Ternary Bonsai 2 9B en matemáticas y código; ligeramente peor que la primera versión en texto general | — | Afirmación del autor en la model card |

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero GGUF ocupa unos 2 GB; el runtime de Prism cuantiza activaciones a 8 bits. En CPU, ik_llama.cpp reporta unos 2 GB de RAM.
- GPU recomendadas: no especificadas. El entrenamiento se hizo en una RTX 5090; las compilaciones CUDA de ambos runtimes están sin probar según el autor.
- Cabe en GPU de consumo: sí, por tamaño (2 GB de pesos), aunque la compatibilidad de kernels ternarios en CUDA no está validada.
- Opciones de despliegue: Prism llama.cpp (commit `c9c34bc` probado) e ik_llama.cpp (commit `4955387` probado, PR 2550 añade PTQ1_0). El llama.cpp upstream no soporta PTQ1_0. Ejemplo: `llama-server -m OpenBonsai-Qwen3.5-9B-PTQ1_0.gguf -rtr 1 -t 4 --port 8080`.
- Latencia y throughput: aproximadamente 10 tokens/s de generación en CPU i5-13420H con 4 hilos y `-rtr 1`. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenBonsai Qwen3.5-9B | 8,95B | no disponible | Ternaria PTQ1_0 (~2 GB) | Apache-2.0 | Hugging Face, GGUF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | BF16 y otras | no disponible en la información | Hugging Face |
| Ternary-Bonsai-2-9B (Prism ML) | ~9B | no disponible | Ternaria, mismo layout de tensor | no disponible en la información | runtime propio de Prism |

El autor sitúa a OpenBonsai por debajo del Qwen3.5-9B original y de Ternary Bonsai 2 9B en matemáticas y código, y ligeramente por debajo de su propia primera versión en texto general. No se dispone de cifras de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- *Research preview*: el propio autor indica que es útil para experimentos, no un producto terminado.
- Calidad degradada: matemáticas y código por debajo del modelo original y de Ternary Bonsai 2 9B; texto general ligeramente peor que la primera versión.
- Riesgo de sobreajuste en la evaluación: el subconjunto de 50 problemas de HumanEval se usó para seleccionar entre cuatro ejecuciones y parte de sus tareas aparece reformulada en los datos de entrenamiento, por lo que la puntuación de 34/50 probablemente sobrestima la mejora real.
- Compatibilidad de runtimes limitada: no funciona en llama.cpp upstream; requiere el fork de Prism o ik_llama.cpp. Las compilaciones CUDA no están probadas.
- Dependencia de la rotación Hadamard: con la rotación desactivada, la perplejidad se dispara a millones, lo que hace crítico usar el fichero con su runtime correcto.
- Ambigüedad de versiones: las dos entregas comparten nombre de fichero y `general.name`; solo el SHA-256 las distingue. Verificar el hash antes de desplegar.
- Modo *thinking* verboso: activado por defecto, suele superar los 4.096 tokens de razonamiento, lo que incrementa latencia y coste.
- Solo texto: sin visión ni capas MTP.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingüe.
- Sesgos y alucinaciones: no documentados en la información disponible; al ser una compresión agresiva, la fidelidad factual puede verse afectada.
- Licencia Apache-2.0 permite uso comercial, pero el estado de *research preview* y la falta de validación en producción desaconsejan su uso en sistemas críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webbrain-one/openbonsai-qwen-3.5-9b
- Revisión de la primera versión: https://huggingface.co/webbrain-one/openbonsai-qwen-3.5-9b/tree/40964de45342e7c1cdd6605cdb00533c9adb567d
- Framework OpenBonsai: https://github.com/esokullu/openbonsai
- Configuración de entrenamiento: https://github.com/esokullu/openbonsai/blob/main/examples/qwen3_5-9b-reasoning-code.yaml
- Estudio de paridad de runtime: https://github.com/esokullu/openbonsai/tree/main/research/runs/2026-10-29-runtime-parity-9b
- Estudio de ik_llama.cpp: https://github.com/esokullu/openbonsai/tree/main/research/runs/2026-11-02-ik-llama-cpp
- Issue sobre ejecución en ik_llama.cpp: https://github.com/esokullu/openbonsai/issues/13
- Fork de llama.cpp de Prism ML: https://github.com/PrismML-Eng/llama.cpp
- PR 2550 de ik_llama.cpp (soporte PTQ1_0): https://github.com/ikawrakow/ik_llama.cpp/pull/2550
- Repositorio ik_llama.cpp: https://github.com/ikawrakow/ik_llama.cpp
- WebBrain: https://webbrain.one/
