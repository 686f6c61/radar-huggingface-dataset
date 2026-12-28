# ngocchau-ai/Hy4.1-flash-BEN-12x

## Resumen
Hy4.1-flash-BEN-12x es una compresión experimental del modelo Hy4.1-flash de Tencent, un transformer de tipo MoE (mixture of experts), publicada por ngocchau-ai el 27 de diciembre de 2026. Reduce los pesos originales en BF16 de 437,9 GB a 36,6 GB (una reducción de 12x), incluyendo una tabla de búsqueda de 7,97 GB que se consulta desde disco. El objetivo declarado es probar el límite del proceso de compresión de NgocChau-AI: conserva buena parte de la aritmética y de la generación de código, pero degrada notablemente el conocimiento factual y la generación de texto libre.

La relevancia de esta release es más metodológica que práctica. El propio autor advierte de que es una versión de prueba con pérdida clara de calidad, no apta para producción ni para consultas de hechos, y que requiere un llama.cpp parcheado (no funciona en llama.cpp estándar, Ollama ni LM Studio). Solo hay binarios preparados para Linux x86-64 con AVX2 (y AVX-512), sin versiones para Windows o macOS. La licencia era tencent-hy-license (etiquetada como "other" en Hugging Face).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base: tencent/Hy4.1-flash), comprimida con cuantización por grupos |
| Parametros totales | No disponible (peso BF16 original: 437,9 GB; esta versión: 36,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el autor indica que los contextos largos no se testearon) |
| Tipos de cuantizacion | Mixta: Q4_K y Q6_K en pesos densos; experts a 4, 2 y 1,4 bits; tabla de búsqueda a 4, 2, 1 y 0,5 bits por valor |
| Idiomas soportados | No disponibles (pruebas realizadas con vietnamita e inglés) |
| Licencia | other / tencent-hy-license |
| Formato de pesos | GGUF (43 shards) + tabla de búsqueda `.bg` (placeholder `.gguf` de 127 GB) |

## Arquitectura y entrenamiento
El modelo parte del checkpoint original tencent/Hy4.1-flash (una arquitectura MoE, con experts en las capas 1 a 41 y pesos densos de atención). La compresión se realizó sobre los pesos originales mediante dos mecanismos: (a) un mapa de daños medido sobre tareas de muestra determina cuántos bits recibe cada grupo de neuronas expertas (4, 2 o 1,4 bits), eliminando el 52 % de los grupos (mayoritariamente en capas profundas) y reajustando las matrices de salida para compensar parcialmente; (b) las tablas de búsqueda se comprimen a 4, 2, 1 o 0,5 bits por valor según la frecuencia de sus palabras en 114 millones de tokens de texto abierto.

Los pesos densos (atención y otros) se guardan en Q4_K y Q6_K y ocupan 4,54 GB; los experts de las capas 1 a 41 ocupan 24,13 GB; la tabla de búsqueda, 7,97 GB. El autor no documenta datos de entrenamiento, RLHF/DPO ni innovaciones de atención/speculative decoding del modelo base; esta release no entrena desde cero, sino que comprime los pesos de Tencent.

## Capacidades
- Generación de texto, cálculos aritméticos (problemas de sumas en vietnamita) y código Python con calidad relativamente preservada (hasta 42/44 en aritmética y 19/20 en funciones Python).
- Razonamiento de tabla de conocimiento débil: 51/60 en preguntas cortas de conocimiento (VN/EN), con alucinaciones observadas (nombres inventados, hechos básicos erróneos, repeticiones de palabras).
- Soporte de tool calling y modo thinking: el autor indica que no se testearon, aunque `run.sh` desactiva el modo thinking de forma deliberada; no se confirma soporte en la práctica.
- Idiomas: vietnamita e inglés en las pruebas; no se indica cobertura oficial.
- Capacidades de agentes y contexto largo: no testeadas; el autor lo desaconseja para producción.

## Casos de uso
- Benchmarking de compresión extrema de MoE: repetir las pruebas del autor (42/44 aritmética, 19/20 Python, 51/60 conocimiento) para comparar mapeos de daños o tasas de bits. Es el uso principal declarado.
- Experimentación académica sobre cuantización de experts a 1,4 bits y tablas de búsqueda desde disco; permite investigar la relación entre profundidad de capa y tolerancia a eliminación de grupos.
- Prototipado de inferencia por streaming desde disco (contexto en RAM: 8 GB hard limit y 2,6 GB de caché de experts a 1,47 tk/s) para validar arquitecturas de despliegue con modelos que no caben en memoria.
- Generación de código en entornos controlados y con revisión humana: 19/20 en funciones Python permite probar pipelines de generación de utilidades cortas en un servidor Linux sin GPU, sabiendo que habrá que revisar.
- Evaluación de servidores OpenAI-compatibles con llama.cpp parcheado (`bash run.sh server` en `127.0.0.1:8080`): útil para integrar y probar endpoints locales antes de pasar a un modelo robusto.
- Enseñar/testear pipelines de descarga verificada y manejo de archivos dispersos/placeholder: `SHA256SUMS` incluido y avisos sobre no copiar el GGUF placeholder con herramientas que rellenen huecos.

## Benchmarks y rendimiento

| Test (respuestas correctas) | Este modelo |
|---|---|
| Problemas de aritmética, vietnamita | 42 / 44 (41 / 44 con AVX-512) |
| Funciones Python | 19 / 20 |
| Preguntas cortas de conocimiento (VN/EN) | 51 / 60 |

El modelo original no se pudo medir en estas tareas porque exige unos 440 GB de memoria. Comparativa indirecta del autor: en las mismas 60 preguntas de conocimiento, sus builds Qwen4-35B comprimidos obtuvieron 58 (5,3x) y 56 (12x anterior).

Perplejidad en textos no usados en la calibración (comparación token a token con los pesos originales):

| Texto | Tokens | PPL original | PPL este modelo | Coincidencia en primera elección |
|---|---|---|---|---|
| Soluciones a sumas | 922 | 2,28 | 2,37 | 93 % |
| Código y tareas de oficina | 449 | 3,30 | 3,44 | 91 % |
| Preguntas y respuestas de conocimiento | 505 | 17,5 | 16,6 | 71 % |
| Texto plano | 1.023 | 10,6 | 19,3 | 63 % |
| Todos los tokens | 8.184 | 29,4 | 39,9 | 72 % |

Rendimiento medido en 4 núcleos Xeon a 2,1 GHz (solo CPU, AVX-512, disco 1,4–2,1 GB/s): con 8 GB de RAM y caché de experts de 2,6 GB, 1,47 tk/s escritura y 4,2 tk/s leyendo prompt; con ~15 GB de memoria y 8,5 GB de caché, 2,78 tk/s escritura y 5,1 tk/s lectura. Con disco de 0,7 GB/s y caché de 2,6 GB: ~0,7 tk/s. La caché no altera las respuestas (idénticas palabra a palabra en 8 preguntas comparadas).

## Requisitos de hardware
- Memoria: al menos 8 GB libres; el proceso completo cabe en ~8 GB (límite duro con caché de disco) o ~15 GB si se amplía la caché de experts (8,5 GB de caché, 2,78 tk/s).
- Espacio en disco: 37 GB libres en ext4, xfs o btrfs, preferiblemente NVMe rápido (el modelo reside en disco y solo carga los experts activos).
- CPU: Linux x86-64 con AVX2; los binarios preparados cubren AVX2 y AVX-512 (no hay Windows ni macOS).
- GPU: no se usa ni se soporta en esta release; no existe versión GPU.
- Despliegue: llama.cpp parcheado incluido (`source/` con los cambios), `llama-completion` y `llama-server`, servidor OpenAI-compatible en `127.0.0.1:8080`. No compatible con llama.cpp estándar, Ollama ni LM Studio.
- Latencia/throughput: ver tabla de rendimiento (1,47–2,78 tk/s de escritura según caché y disco).
- Cuidado con el fichero `Hy4.1-flash-BEN-12x-00043-of-00043.gguf`: aparece como 127 GB, es un placeholder de 192 bytes (`shell.head`); no copiarlo con herramientas que rellenen huecos; regenerarlo con `run.sh`.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-BEN-12x | 36,6 GB (12x) | no disponible | 42/44 aritmética VN; 19/20 Python; 51/60 conocimiento | tencent-hy-license | Linux x86-64, llama.cpp parcheado |
| Hy4.1-flash-NC-z3 (mismo autor) | 71,3 GB | no disponible | Mejor calidad según el autor | tencent-hy-license | Linux x86-64, llama.cpp parcheado |
| Builds Qwen4-35B comprimidos del autor (12x/5,3x) | no disponible | no disponible | 56 y 58/60 en las mismas 60 preguntas de conocimiento | no disponible | no disponible |
| tencent/Hy4.1-flash (original) | 437,9 GB BF16 | no disponible | No medido en estas tareas (requiere ~440 GB) | tencent-hy-license | no disponible |

## Limitaciones y advertencias
- Versión experimental con pérdida clara de calidad, según el propio autor: no usar para hechos ni en producción.
- Alucinaciones documentadas: nombres inventados (p. ej. "Jonas Sutter" en lugar de Jonas Salk), hechos básicos erróneos (capital de Turquía) y repeticiones de palabras (en una respuesta sobre ADN).
- El texto plano degrada seriamente: perplejidad 19,3 frente a 10,6 del original y 63 % de coincidencia en primera elección.
- Los tests son pequeños (42/44, 19/20, 51/60); diferencias de 2–3 respuestas no son concluyentes.
- Modo thinking, conversaciones largas, tool use y contextos largos no se testearon.
- Para aritmética, el autor recomienda mensaje de sistema pidiendo calcular primero; sin él, el modelo adivina más.
- Requiere llama.cpp parcheado; incompatible con llama.cpp estándar, Ollama y LM Studio. Solo Linux x86-64 (AVX2/AVX-512).
- Depende de disco NVMe rápido; con disco lento (~0,7 GB/s) baja a ~0,7 tk/s.
- El placeholder GGUF de 127 GB no debe copiarse con herramientas que rellenen huecos; regenerar con `run.sh`.
- Licencia tencent-hy-license: revisar restricciones de uso comercial antes de cualquier explotación (no detalladas en la información disponible).
- Idiomas oficialmente soportados no declarados; las pruebas solo cubren vietnamita e inglés.

## Enlaces
- Hugging Face: https://huggingface.co/ngocchau-ai/Hy4.1-flash-BEN-12x
- Versión recomendada 71,3 GB: https://huggingface.co/ngocchau-ai/Hy4.1-flash-NC-z3
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
