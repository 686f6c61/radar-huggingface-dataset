# Xylolabs/gemma-4-31B-it-Mobilint-ARIES

## Resumen

`Xylolabs/gemma-4-31B-it-Mobilint-ARIES` es una compilación cuantizada del modelo `google/gemma-4-31B-it` empaquetada en formato `.mxqpack` para su ejecución en el acelerador NPU Mobilint ARIES (MLA100). El artefacto lo publica Xylolabs Inc. en diciembre de 2026 y contiene únicamente la parte de texto del modelo base: no procesa imágenes.

La pieza clave es que no se distribuye como pesos estándar (safetensors o GGUF), sino como un paquete binario precompilado con pesos de 4 y 6 bits y activaciones de 16 bits, pensado para ejecutarse con el runtime propietario `mblt-open-runtime` y el driver `aries-open-driver`. El repo ocupa 18,3 GB y la ejecución requiere 15,63 GiB de DRAM en la NPU.

Es relevante porque ilustra una tendencia creciente: modelos abiertos de 31B empaquetados para hardware de inferencia especializado (NPU) con cuantización mixta W4/W6A16, orientados a despliegues de bajo consumo (25 W en decodificación) más que a máximo throughput. La licencia del artefacto compilado es propietaria (`xylolabs-proprietary-1.0`), distinta de la Apache 2.0 del modelo original de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/gemma-4-31B-it; detalles de capas y atención no disponibles) |
| Parametros totales | 31B (según el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens por defecto; ampliable a 4.096 con `--max-seq-len 4096` (6,9 GiB de memoria host para KV cache) |
| Tipos de cuantizacion | Pesos W4 y W6 mixtos, activaciones A16 (`w4w6a16o16_global8`) |
| Idiomas soportados | no disponible |
| Licencia | `xylolabs-proprietary-1.0` para el paquete compilado; Apache 2.0 para el modelo original |
| Formato de pesos | `.mxqpack` (formato propietario para NPU Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-31B-it` es un transformer de 31.000 millones de parámetros ajustado para instrucciones (sufijo `-it`). Xylolabs no lo reentrena: toma el checkpoint `842da3794e` y lo compila a `.mxqpack` mediante su pipeline `tensix-bfp-gptq`, aplicando cuantización GPTQ con precisión mixta de 4 y 6 bits en los pesos y 16 bits en las activaciones, con un factor global de 8 (`global8`). Se descarta la torre de visión y se conserva solo la parte de texto.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que esos datos pertenecen a la model card del modelo original de Google, no a esta ficha. La innovación técnica de esta variante es exclusivamente la compilación para NPU: el empaquetado `.mxqpack` y su integración con `aries-rt` permiten ejecutar el modelo sobre el acelerador MLA100 con un perfil de potencia de 25 W en decodificación.

## Capacidades

- Generación de texto en modo conversacional (`--chat`), con respuesta directa sin fase de razonamiento previa.
- Razonamiento y matemáticas heredados del modelo base, aunque no se documentan benchmarks específicos de esas tareas.
- Generación de código: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible en la documentación.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).
- Capacidades especiales: sin visión (la torre de imagen se elimina en el empaquetado); sin audio documentado; sin modo de pensamiento activado por defecto.

## Casos de uso

- Inferencia en el borde sobre NPU Mobilint ARIES: el paquete está optimizado para ejecutarse en el acelerador MLA100 con 15,63 GiB de DRAM y 25 W de consumo en decodificación, lo que lo hace adecuado para despliegues locales con restricciones térmicas y energéticas.
- Asistentes conversacionales de contexto corto: con 2.048 tokens por defecto y la opción de 4.096, encaja en diálogos de atención al cliente o asistentes de escritorio donde las conversaciones no exceden unos pocos turnos.
- Generación de texto en entornos air-gapped: al ser un paquete precompilado que se descarga una vez y se ejecuta con `aries-rt`, puede desplegarse en instalaciones sin acceso a servicios en la nube.
- Evaluación de cuantización y fidelidad: el repo publica métricas KL frente al original en FP32 (0,033 en WikiText-2, 0,040 en chat), lo que permite comparar la degradación de la cuantización W4/W6A16 con la del GGUF Q4_K_M (0,034 / 0,018 / 0,027).
- Prototipado de pipelines de agentes con runtime local: el quickstart incluye un prompt para que un agente de código ejecute el modelo con `mblt-open-runtime`, útil para automatizar pruebas de inferencia.
- Respuestas a preguntas cortas de alta precisión: el modelo acierta 40 de 40 preguntas de prueba cortas, igual que el original, lo que lo hace válido para tareas de QA factual de baja latencia en hardware dedicado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del fichero | 18,28 GB |
| DRAM en NPU | 15,63 GiB |
| KL vs FP32 (WikiText-2) | 0,033 |
| KL vs FP32 (chat) | 0,040 |
| KL vs FP32 (respuestas propias) | 0,040 |
| Top-1 (WikiText-2 / chat / respuestas propias) | 93,9% / 94,0% / 96,5% |
| Velocidad de decodificacion | 3,47 tok/s |
| Tiempo hasta el primer token | 3.026 ms |
| Consumo en decodificacion | 25,0 W |
| Preguntas cortas acertadas | 40/40 (original: 40/40) |

Las métricas KL se calculan frente al original en FP32 sobre 510 tokens de WikiText-2, 497 de chat y 2.577 tokens de respuestas propias del modelo. La velocidad se mide generando 128 tokens tras un prompt de 128 tokens. El GGUF Q4_K_M del mismo 31B obtiene KL de 0,034 / 0,018 / 0,027 en los mismos conjuntos.

## Requisitos de hardware

- VRAM/DRAM: 15,63 GiB de DRAM en la NPU MLA100; el KV cache para 4.096 tokens consume 6,9 GiB adicionales de memoria host.
- GPU/NPU recomendada: acelerador Mobilint ARIES (MLA100) con el driver `aries-open-driver` y `mblt-open-runtime` v0.4.1 o superior.
- GPU consumer: no aplica; el formato `.mxqpack` es específico de la NPU y no se ejecuta en tarjetas gráficas convencionales.
- Opciones de despliegue: `aries-rt` del repositorio `mblt-open-runtime`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 3,47 tok/s en decodificación, 3.026 ms hasta el primer token, 25 W de consumo en decodificación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-31B-it-Mobilint-ARIES | 31B | 2.048 (hasta 4.096) | `.mxqpack` | Propietaria (Xylolabs 1.0) | NPU Mobilint ARIES |
| google/gemma-4-31B-it | 31B | no disponible | safetensors | Apache 2.0 | GPU/CPU genéricos |
| GGUF Q4_K_M de gemma-4-31B-it | 31B | no disponible | GGUF | Apache 2.0 (modelo base) | CPU/GPU con llama.cpp |

La comparativa directa con el original muestra que la versión empaquetada mantiene fidelidad cercana al FP32 (KL 0,033-0,040) pero sacrifica versatilidad de despliegue: solo funciona en la NPU MLA100 y con el runtime de Xylolabs. El GGUF Q4_K_M ofrece mejor KL en chat y respuestas propias (0,018 y 0,027) y se ejecuta en hardware estándar, aunque sin la optimización de potencia de la NPU.

## Limitaciones y advertencias

- Licencia propietaria `xylolabs-proprietary-1.0` para los ficheros compilados: restringe el uso comercial y la redistribución; el modelo original sigue bajo Apache 2.0.
- Solo texto: la torre de visión se elimina, por lo que no admite entradas de imagen.
- Contexto limitado: 2.048 tokens por defecto y 4.096 como máximo, insuficiente para documentos largos o conversaciones extensas.
- Dependencia de hardware y software propietarios: requiere la NPU MLA100, `aries-open-driver` y `mblt-open-runtime` v0.4.1 o superior; no hay portabilidad a GPU ni CPU.
- Throughput bajo: 3,47 tok/s en decodificación y 3.026 ms hasta el primer token, adecuado para uso interactivo ligero pero no para cargas de alta concurrencia.
- Riesgo de alucinación: no se documentan evaluaciones de seguridad ni de sesgos; el modelo base es un ajuste de instrucciones sin información pública sobre mitigaciones en esta ficha.
- Idiomas no declarados: el campo de idiomas del repo está vacío, por lo que el soporte multilingüe no está garantizado.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Mobilint, Inc.; las marcas ARIES y Mobilint pertenecen a dicha empresa.
- Sin soporte de tool calling ni agentes documentado: no se recomienda para pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-31b-it-mobilint-aries/
- Repositorio mblt-open-suite: https://github.com/XylolabsInc/mblt-open-suite
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Runtime mblt-open-runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Pipeline de cuantización tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (BENCHMARKS.md): https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/gemma-4-31B-it-Mobilint-ARIES/blob/main/LICENSE
