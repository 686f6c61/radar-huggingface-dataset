# TheDrainFlorist/Qwen3.8-27B-VQ-4.5bpw

## Resumen

Qwen3.8-27B-VQ-4.5bpw es una cuantización vectorial (vector quantization, VQ) del modelo Qwen3.8-27B de Alibaba Qwen, publicada por el usuario TheDrainFlorist para su ejecución en Apple Silicon mediante la librería MLX. El repositorio no contiene el modelo original, sino una conversión de sus pesos a aproximadamente 4,5 bits por peso usando un esquema de cuantización vectorial en lugar de la cuantización afín escalar que emplea `mlx-lm` de serie. El resultado ocupa 14,45 GiB en disco, ligeramente por debajo de la conversión afín de 4 bits del mismo autor (14,95 GiB) y con una divergencia menor respecto al modelo bf16 de referencia.

El interés de esta ficha es doble. Por un lado, documenta una técnica de compresión poco habitual en el ecosistema MLX: la cuantización vectorial con códecs por grupo, implementada en un `model.py` empaquetado dentro del propio checkpoint, de modo que funciona con `mlx-lm` sin parches. Por otro, ejemplifica una práctica de evaluación poco frecuente en releases comunitarios: el autor publica métricas de divergencia KL frente al profesor bf16 sobre tres corpus (prosa, código y texto literario) y advierte explícitamente de que la perplejidad no ordena correctamente estas conversiones.

El modelo base declarado es Qwen3.8-27B, un transformer denso de la familia Qwen3.5 según la etiqueta de arquitectura del repositorio. Los safetensors del checkpoint suman 19.067.833.584 parámetros, un dato que no coincide con la denominación "27B" del modelo base y que conviene tratar con cautela. La licencia declarada es Apache 2.0 y el idioma soportado según la model card es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (etiqueta `qwen3_5`); runtime VQ empaquetado en `model.py` |
| Parametros totales | 19.067.833.584 (según safetensors); el modelo base se denomina 27B |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantización vectorial a 4,5 bits por peso (VQ-4.5bpw); el autor publica también variantes VQ-3.9bpw y VQ-4.8bpw |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con torre de visión bf16 de 333 tensores y 0,859 GiB incluida |
| Tamano en disco | 14,45 GiB (repo: 15,6 GB) |
| Libreria | `mlx-lm` (stock, sin parches) |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El repositorio no entrena ningún modelo: es una conversión de pesos. La arquitectura subyacente es la del Qwen3.8-27B original, un transformer denso etiquetado como `qwen3_5`, con una torre de visión que se conserva íntegra en bf16 (333 tensores, 0,859 GiB) en todas las variantes de la escalera de cuantización. La innovación técnica del release no está en el modelo sino en el esquema de compresión: en lugar de cuantización afín por grupo (la receta estándar de `mlx_lm.convert` con `group_size` 64), se aplica cuantización vectorial, que agrupa vectores de pesos y los aproxima mediante códecs aprendidos. El autor reporta mejoras de prefill específicas por geometría (hasta 1,46x con un kernel de códecs en dispositivo para geometrías de códec grande, hasta 1,34x con una relajación de subvectores irregulares, más un arm fusionado d8 y una memoización de routing de aproximadamente el 2 %), sin afirmar una aceleración global.

El runtime se distribuye dentro del checkpoint como `model.py`, autocontenido desde la revisión de septiembre de 2026, tras corregir una dependencia inyectada que provocaba `ModuleNotFoundError` en instalaciones limpias de `mlx-lm`. Las revisiones posteriores actualizan únicamente el código, no los pesos. El autor menciona soporte de decodificación especulativa mediante una cabeza MTP (`mtp-head-q6.safetensors`) que funciona con una bifurcación de exo en la rama `mtp-stage1`, lanzada con `exo --mtp` o `EXO_MTP=1`; con MTP activo, exo sirve peticiones de forma secuencial, por lo que no es adecuado para cargas concurrentes o multiagente. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base pasó por RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3.8-27B.
- Procesamiento de imágenes: todas las variantes conservan la torre de visión bf16 completa, aunque la model card no detalla tareas concretas de visión.
- Razonamiento multi-turno y conversacional, según el `pipeline_tag` de text-generation.
- Decodificación especulativa opcional mediante cabeza MTP, sujeta a la bifurcación de exo y con servido secuencial.
- Ejecución en Apple Silicon con `mlx-lm` estándar, sin necesidad de parches ni módulos externos.
- No se documentan en la información disponible soporte de tool calling, function calling, modo thinking, audio ni capacidades de agente.

## Casos de uso

- Inferencia local en Mac con memoria unificada: el checkpoint ocupa 14,45 GiB y el autor indica que la memoria pico iguala el tamaño en disco, por lo que un Mac con 32 GB de memoria unificada puede alojarlo con margen para el contexto y el sistema. Es el escenario principal de este release.
- Evaluación de técnicas de cuantización: el repositorio incluye una escalera completa (VQ-3.9bpw, VQ-4.5bpw, VQ-4.8bpw, afín q2/q3/q4/q6/q8) medida sobre el mismo instrumento de KL, lo que permite estudiar el compromiso tamaño-fidelidad sin montar la infraestructura de medición.
- Prototipado de asistentes conversacionales en inglés sobre escritorio: al ejecutarse con `mlx-lm` de serie, se integra en scripts Python locales para iterar sobre prompts y flujos multi-turno sin depender de la nube.
- Procesamiento de documentos con componente visual: la torre de visión bf16 permite experimentar con entradas de imagen, aunque la model card no especifica tareas ni calidad, por lo que requiere validación propia.
- Servido distribuido en una red de Macs: mediante la bifurcación de exo, se puede repartir el modelo entre varios nodos; con MTP desactivado para cargas concurrentes.
- Investigación sobre degradación por cuantización en distintos dominios: el autor demuestra que el daño se concentra en texto literario (KL de 287,6 millinats frente a 54,4 en prosa), lo que convierte este release en un banco de pruebas para estudiar cómo afecta la compresión a géneros específicos.
- Comparación de recetas de compresión: sirve para contrastar cuantización vectorial frente a afín a igualdad de presupuesto de bits, con datos de KL y acuerdo top-1 publicados.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL (millinats por token, menor es mejor) frente al profesor bf16 con caché top-64, sobre 12.288 tokens y tres corpus. La tabla siguiente reproduce la medición del 17 de septiembre de 2026:

| Build | GiB | Prosa | Código | Literario | Media | Top-1 |
|---|---|---|---|---|---|---|
| VQ-3.9bpw | 12,47 | 140,4 | 39,8 | 581,7 | 254,0 | 86,0 % |
| Afín q4 (del autor) | 14,95 | 67,4 | 23,2 | 314,3 | 135,0 | 90,5 % |
| **VQ-4.5bpw (este)** | **14,45** | **54,4** | **20,9** | **287,6** | **120,9** | **90,9 %** |
| VQ-4.8bpw | 15,45 | 61,2 | 16,5 | 207,3 | 95,0 | 91,1 % |
| Afín q8 (del autor) | 27,48 | 3,2 | 0,6 | 4,9 | 2,9 | 98,5 % |

La medición original, solo prosa y a 2.048 tokens, que el autor marca como superada y no comparable fila a fila, reporta para este modelo 14,45 GiB, KL de 40,3 millinats, 90,1 % de acuerdo top-1 y perplejidad 5,233, frente a 14,95 GiB, 45,8 millinats, 89,8 % y 5,206 de la conversión afín q4. El autor subraya dos conclusiones: el daño de esta familia se concentra en texto literario, y la perplejidad no ordena estas conversiones (la variante afín de 8 bits queda unas 40 veces más cerca de bf16 que el resto pero lee la perplejidad más alta de las cinco). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: 14,45 GiB de pesos; el autor indica que la memoria pico iguala el tamaño en disco en esta revisión. Conviene reservar margen adicional para la caché KV, cuyo tamaño depende del contexto y no se documenta.
- Memoria unificada recomendada: 32 GB o más en Apple Silicon para operar con contexto holgado; 24 GB es el mínimo teórico ajustado.
- GPU: no aplica CUDA. El runtime es MLX, específico de Apple Silicon (series M1, M2, M3, M4 y posteriores).
- Cabe en GPU de consumo: sí, en Mac con memoria unificada suficiente; no es ejecutable en GPU NVIDIA o AMD por la dependencia de MLX.
- Despliegue: `mlx-lm` estándar (runtime incluido en el checkpoint); servido distribuido mediante la bifurcación de exo (`mtp-stage1`) con `exo --mtp` para decodificación especulativa.
- Latencia y throughput: no disponibles de forma agregada. El autor reporta mejoras de prefill por geometría (hasta 1,46x y 1,34x en las configuraciones afectadas) y un 2 % por memoización de routing, sin cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-VQ-4.5bpw | 19,07 B (safetensors) | No disponible | MLX safetensors, 14,45 GiB | Apache 2.0 | Hugging Face, 67 descargas |
| Qwen3.8-27B (bf16, base) | 27 B nominales | No disponible | safetensors, 51,7 GiB | Apache 2.0 | Hugging Face |
| Afín q4 del mismo autor | 19,07 B | No disponible | MLX safetensors, 14,95 GiB | Apache 2.0 | Incluido como comparador |
| Afín q8 del mismo autor | 19,07 B | No disponible | MLX safetensors, 27,48 GiB | Apache 2.0 | Incluido como comparador |

La comparación relevante es interna a la escalera del autor, porque en el momento del release no existía ninguna cuantización en formato MLX publicada de este modelo base. Frente a la conversión afín de 4 bits, esta variante es 0,50 GiB más pequeña, un 12 % más cercana a bf16 en el instrumento de tres corpus (120,9 frente a 135,0 millinats de media) y con 0,4 puntos más de acuerdo top-1. Frente a la afín de 8 bits, está mucho más lejos del profesor (120,9 frente a 2,9 millinats) a cambio de casi la mitad de tamaño. No se dispone de comparaciones con cuantizaciones GGUF de la comunidad para este modelo base.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; no hay evidencia de calidad en castellano ni en otros idiomas para esta conversión.
- Discrepancia de parámetros: los safetensors suman 19,07 B mientras el modelo base se denomina 27B; conviene verificar el conteo real antes de planificar despliegues.
- Divergencia no trivial respecto a bf16: 120,9 millinats de KL medios y 90,9 % de acuerdo top-1 implican que aproximadamente uno de cada diez tokens elegidos difiere del profesor; en texto literario la divergencia es 5,3 veces mayor que en prosa.
- Riesgo de alucinación: inherente al modelo base y no caracterizado en esta conversión; la cuantización puede amplificarlo en dominios de baja frecuencia.
- La perplejidad no es una métrica fiable para comparar estas variantes, según demuestra el propio autor; usar KL o evaluaciones de tarea.
- Contexto máximo no documentado: no se puede garantizar el comportamiento en ventanas largas.
- Dependencia de plataforma: MLX limita la ejecución a Apple Silicon; no hay ruta CUDA.
- Decodificación especulativa MTP: requiere una bifurcación no oficial de exo y desactiva el procesamiento por lotes, lo que la hace inadecuada para cargas concurrentes.
- Madurez del release: 67 descargas y 1 like; el historial incluye una reparación de bundle por un fallo de carga en `mlx-lm` limpio, lo que aconseja validar la carga en el entorno propio antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base deben verificarse de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TheDrainFlorist/Qwen3.8-27B-VQ-4.5bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Bifurcación de exo con soporte MTP: https://github.com/noahzelezny/exo
- Herramienta Knurlogic citada en el changelog: https://github.com/noahzelezny/Knurlogic
