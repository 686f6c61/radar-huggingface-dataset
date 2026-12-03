# sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated

## Resumen

Kate-Qwen-27B es una cuantización GGUF de 4 bits del modelo base `ukisai/Swift-1.5-Qwen3.8-27b`, publicada por el usuario sirfyyn bajo el identificador `sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated`. Se trata de una variante "abliterated" (se ha eliminado la dirección de rechazo de los pesos) del modelo original, orientada a su uso como agente local autónomo que gestiona su propia máquina. El autor la describe como la versión sin censura de su cuantización previa "Katy", pensada para evitar rechazos en tareas ordinarias de administración de sistemas.

El modelo tiene 27.320.697.856 parámetros (unos 27,3 mil millones) y se distribuye en formato GGUF para su ejecución con llama.cpp. La arquitectura subyacente se etiqueta como `qwen3_8`, e incluye capas DeltaNet según se deduce de la descripción del proceso de curación de la cuantización. El autor reporta velocidades de 174 tok/s en tareas de agente con su motor FLE Link 0.1.21 sobre una GPU de 32 GB, gracias al uso de decodificación especulativa con una cabeza DSpine.

La relevancia de esta ficha radica en dos aspectos: por un lado, documenta una técnica novedosa de "curación de cuantización" (quantization healing) que reduce la divergencia KL de un GGUF de 4 bits sin cambiar el tamaño ni los tipos de tensor; por otro, advierte explícitamente de que el modelo ha perdido sus salvaguardas de seguridad, lo que lo hace inadecuado para despliegues orientados al público general. La licencia es `swift-open-license-1.0`, distinta de la licencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (etiqueta `qwen3_8`); detalles completos no disponibles |
| Parametros totales | 27.320.697.856 (27,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (principal, con imatrix), Q4_K_M (cabeza draft DSpine); el autor menciona Q8_0, Q6_K, Q5_K, Q4_K en el proceso de curación |
| Idiomas soportados | no disponible (la model card menciona texto de calibración en alemán e inglés, pero no declara idiomas oficiales) |
| Licencia | swift-open-license-1.0 (etiqueta `license: other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento desde cero. El autor parte de `ukisai/Swift-1.5-Qwen3.8-27b` en BF16 y genera un GGUF IQ4_XS con una matriz de importancia (imatrix) propia, denominada "A", calculada sobre el BF16 del modelo usando únicamente texto público de calibración. La arquitectura del modelo base se etiqueta como `qwen3_8` e incluye capas DeltaNet, según se desprende de la descripción del proceso de curación, que agrupa "atención y DeltaNet" para el ajuste de escalas.

La innovación técnica principal es la "curación" (healing) de la cuantización de la versión 2. El proceso ajusta, bloque a bloque, únicamente los parámetros que el formato IQ4_XS permite modificar: la escala fp16 de super-bloque (como d₀·exp(θ)) y, para cada código de 4 bits, si redondea al vecino inferior o superior de la rejilla (método AdaRound). Para cada uno de los 64 bloques del decodificador se comparan las salidas del bloque cuantizado y del BF16 con las mismas activaciones de 393.216 tokens de texto público (192 secuencias de 2.048 tokens), minimizando el error cuadrático medio normalizado. Se realizan 600 pasos de Adam por grupo de tensores (proyecciones FFN por separado, atención y DeltaNet juntas) en una RTX PRO 2000 Blackwell de 16 GB, con un coste total de 28 horas. El error de salida de cada bloque se redujo una media del 11,3 % (entre −4,8 % y −24,5 %), sin que ningún bloque empeorara. Los nuevos códigos y escalas se reempaquetan en una copia byte a byte del GGUF v1, por lo que el tamaño y los tipos de tensor se mantienen idénticos. El autor documenta dos brazos (A2 y A3) con una regla de selección escrita antes de medir; el brazo A2 resultó el ganador y se validó una sola vez sobre el conjunto de test final.

Adicionalmente, el autor distribuye una cabeza draft DSpine de bloque 16 en Q4_K_M (1,17 GiB), procedente de `tencent/Qwen3.8-27B-DSpine-b16` (Apache-2.0) y convertida a GGUF por `aj9o9`, que se usa para decodificación especulativa y explica parte de la velocidad reportada.

## Capacidades

- Generación de texto conversacional y multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y tareas de agente: el autor la usa como agente local que gestiona su propia máquina las 24 horas.
- Capacidades de código: la model card menciona "code" como uno de los tipos de texto evaluados en el conjunto de selección, con mejora tras la curación.
- Multilingüe parcial: se evalúa sobre documentación técnica en alemán, diálogo en alemán y otros tipos de texto; no se declara una lista oficial de idiomas.
- Modo sin rechazos (abliterated): se ha eliminado la dirección de rechazo de los pesos, por lo que no rechaza peticiones que el modelo original rechazaría por seguridad.
- Decodificación especulativa: compatible con la cabeza DSpine incluida, que acelera la inferencia.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.
- Visión, audio: no disponible.

## Casos de uso

- Agente local de administración de sistemas: el modelo está diseñado y probado para gestionar su propia máquina de forma continua; la eliminación de la dirección de rechazo evita que se niegue a ejecutar tareas ordinarias de sistema (reinicios, cambios de configuración, scripts de mantenimiento) que un modelo con alineamiento estricto podría bloquear.
- Automatización de tareas de agente con requisitos de velocidad: con 174-187 tok/s reportados en tareas de agente sobre una GPU de 32 GB, es adecuado para bucles de razonamiento multi-paso donde la latencia por token condiciona la viabilidad del pipeline.
- Procesamiento de documentación técnica en alemán: el conjunto de selección muestra mejoras específicas en documentación técnica en alemán tras la curación de la cuantización, lo que lo hace apropiado para resúmenes, extracción de información y respuestas sobre manuales técnicos en ese idioma.
- Generación y revisión de código en entornos de desarrollo locales: al ejecutarse con llama.cpp en una sola GPU de 32 GB, puede integrarse en flujos de trabajo de CI/CD o asistentes de código autoalojados sin depender de APIs externas.
- Diálogo conversacional sin restricciones de contenido: para investigación sobre comportamiento de modelos sin alineamiento, análisis de sesgos o estudios de robustez, el modelo permite explorar respuestas sin las salvaguardas del original.
- Despliegue en hardware de gama alta para consumidor: el archivo IQ4_XS de 15,48 GB cabe en GPUs de 24 GB o más, lo que permite ejecutar un modelo de 27B en estaciones de trabajo con una sola RTX 4090 o similar (aunque el autor lo prueba en una RTX PRO 4500 Blackwell de 32 GB).
- Evaluación comparativa de técnicas de cuantización: la disponibilidad de las versiones v1 y v2 con idéntico tamaño y tipos de tensor permite reproducir el estudio de curación y medir la divergencia KL en distintos corpus.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los del conjunto de selección del proceso de curación, medidos como divergencia KL sumada y top-1 sobre 8 tipos de texto no usados para calibración:

| Conjunto de selección | KLD sumada | Top-1 | Admisible | Mejor que v1 en | Peor en |
|---|---|---|---|---|---|
| v1 (R1-A) | 1,5025 | 93,24 % | sí | – | – |
| A2 (v2) | 1,4129 | 93,37 % | sí | Documentación técnica en alemán, código, diálogo en alemán | ninguno |

El autor reporta además una reducción del 4,0 % en divergencia KL sobre texto reservado para v2 respecto a v1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 15,48 GB para el archivo IQ4_XS de Kate v2, más 1,17 GiB para la cabeza draft DSpine Q4_K_M si se usa decodificación especulativa, más overhead de contexto KV (no cuantificado en la información disponible).
- GPU recomendadas: el autor ejecuta el modelo en una RTX PRO 4500 Blackwell de 32 GB; el proceso de curación se realizó en una RTX PRO 2000 Blackwell de 16 GB (solo para el ajuste, no para inferencia del modelo completo).
- Cabe en GPU de consumidor: sí, en GPUs con 24 GB o más de VRAM (RTX 4090, RTX 3090, etc.), aunque el autor no lo confirma explícitamente para esas tarjetas.
- Opciones de despliegue: llama.cpp (formato nativo GGUF); el autor usa su fork FLE (FastLocalExperts) a través de FLE Link; también se menciona compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: 174,0 tok/s en tareas de agente con FLE Link 0.1.21 sobre una GPU de 32 GB; 187,0 tok/s en la configuración de producción del autor sobre las mismas tareas. El autor señala que el ancho de banda de memoria permitiría unos 50 tok/s, y que la mejora se debe a la decodificación especulativa y a DSpine.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kate-Qwen-27B (este) | 27,3 B | no disponible | swift-open-license-1.0 | GGUF (IQ4_XS) | Abliterated, curación de cuantización, decodificación especulativa DSpine |
| Katy-27B-GGUF | 27,3 B (mismo base) | no disponible | no disponible | GGUF | Cuantización previa del mismo autor, sin abliterar |
| ukisai/Swift-1.5-Qwen3.8-27b | 27,3 B | no disponible | no disponible | BF16 (original) | Modelo base del que deriva Kate |
| tencent/Qwen3.8-27B-DSpine-b16 | no disponible | no disponible | Apache-2.0 | safetensors / GGUF | Cabeza draft para decodificación especulativa, no es un modelo completo |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo ha sido "abliterated": se ha eliminado la dirección de rechazo de los pesos, por lo que no rechazará peticiones que el modelo original rechazaría por motivos de seguridad. El propio autor advierte que no debe ponerse delante de personas que esperan un asistente con alineamiento de seguridad.
- Riesgo de alucinación: no se documenta una evaluación específica de alucinación; al ser una cuantización de 4 bits, puede presentar degradación adicional respecto al BF16 original, aunque la curación reduce la divergencia KL.
- Sesgos conocidos: no se documentan en la información disponible; el modelo base y el proceso de abliteración pueden amplificar sesgos o comportamientos no deseados.
- Limitaciones de idioma: no se declara una lista oficial de idiomas soportados; las evaluaciones se centran en alemán e inglés.
- Restricciones de licencia: `swift-open-license-1.0` (etiqueta `license: other`); no se detallan los términos en la información disponible, por lo que es necesario consultar el archivo LICENSE del repositorio antes de un uso comercial.
- La cabeza DSpine se redistribuye bajo Apache-2.0, pero el modelo principal no.
- El proyecto es privado y se publica "tal cual"; no hay garantías de mantenimiento ni soporte.
- El contexto máximo no está documentado, lo que impide planificar despliegues con ventanas largas sin verificarlo empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sirfyyn/Kate-Qwen-27B-GGUF-SpedUp-Abliterated
- Modelo base: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-27b
- Cuantización previa Katy: https://huggingface.co/sirfyyn/Katy-27B-GGUF
- Cabeza DSpine (Tencent): https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Repositorio FLE (FastLocalExperts): https://github.com/sirfyyn/FastLocalExperts
- FLE Link: https://flelink.run
- Vídeo del informe de Kate v2: https://youtu.be/C-rdeBlBsNo
- Vídeo explicativo de decodificación especulativa y DSpine: https://youtu.be/6BXT-xaonhU
- Paper AdaRound (referencia del método de redondeo): arXiv:2004.10568
- Paper de referencia sobre cuantización (según tag `arxiv:2406.11717`): https://arxiv.org/abs/2406.11717
