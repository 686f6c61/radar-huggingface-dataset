# Xeiron/nemotron-labs-cascade-3-30b-a3b-xeiron

## Resumen

`Xeiron/nemotron-labs-cascade-3-30b-a3b-xeiron` es una cuantización no oficial del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario Xeiron el 29 de diciembre de 2026. Se trata de un derivado modificado creado con la herramienta XEIRON (cuantización polar basada en código de enrejado) y almacenado en el formato propio `.xeiron`, que no es compatible con `transformers` de forma directa. El modelo base es un modelo de texto en inglés y castellano de tipo MoE (30B totales, nomenclatura A3B) orientado a generación de texto y razonamiento con soporte de herramientas.

El valor principal de esta publicación es la compresión: los ficheros ocupan entre 9,85 GB (2,49 bits/peso) y 17,19 GB (4,35 bits/peso), lo que permite desplegar el modelo completo en una única GPU de consumo de 16 GB como la RTX 5070 Ti. La cuantización introduce una pérdida de calidad medible pero moderada: la perplejidad en código pasa de 4,1589 en BF16 a 4,2940 en la variante A2-S y a 4,1784 en A3-S. Es relevante ahora porque demuestra que modelos MoE de 30B pueden inferirse en hardware consumer con un formato alternativo y experimental.

Se trata de un primer lanzamiento experimental, con 0 descargas y 0 likes en el momento de la consulta, y su ecosistema (código, servidor, verificación) está ligado a un repositorio de GitHub externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), modelo de texto, según la nomenclatura 30B-A3B del modelo base |
| Parametros totales | 30B (según el nombre del modelo base; dato exacto no disponible) |
| Parametros activos | No disponible (la nomenclatura "A3B" sugiere 3B activos, dato no confirmado en la ficha) |
| Longitud de contexto | No disponible (el test de velocidad se realizó con 32K tokens de contexto) |
| Tipos de cuantizacion | Polar con código de enrejado (XEIRON); variantes A2-S (2,49 bits/peso), A2-L (2,72), A3-S (3,42), A3-L (3,60), A4-S (4,35) |
| Idiomas soportados | English, Spanish (en, es) |
| Licencia | OpenMDW License Agreement 1.1 (licencia "other" en los metadatos); código XEIRON bajo GNU GPL v3 |
| Formato de pesos | `.xeiron` (formato binario propio, no compatible con safetensors/GGUF) |
| Tamaño del repositorio | 65,6 GB |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo subyacente es Nemotron-Labs-Cascade-3-30B-A3B de NVIDIA, un modelo de arquitectura MoE para generación de texto. Esta publicación no modifica la arquitectura: es una obra derivada que reemplaza los pesos originales por cuantización XEIRON, que según el paper asociado combina geometría polar con ángulos de toro-clifford y se materializa en el formato `.xeiron`. La cuantización actúa sobre las matrices de pesos transformándolas al espacio polar antes de codificarlas con un código de enrejado, lo que permite ratios de 2,49 a 4,35 bits por peso.

No hay información disponible en la ficha sobre el corpus de entrenamiento del modelo base, el número de tokens vistos, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla el protocolo de calibración usado para la cuantización. La única información de entrenamiento/calibración es experimental: la evaluación se hizo con 40 ventanas de 1024 tokens en código y 24 ventanas en un corpus general independiente, en una sola pasada y sobre 39 tareas con autocomprobación.

## Capacidades

- Generación de texto en inglés y castellano.
- Razonamiento con modo de pensamiento activado por defecto en el servidor de XEIRON; la ficha advierte de que para uso de herramientas conviene mantener el razonamiento activado.
- Uso de herramientas (tool calling): el modelo es capaz de invocar herramientas, aunque el autor advierte de que sin razonamiento activado puede inventar resultados en lugar de llamar a la herramienta.
- Razonamiento multiturno y de varios pasos, con episodios de bucle en pruebas de agentes (repite la misma llamada a herramienta).
- Ejecución de tareas autoevaluadas mediante el servidor local de XEIRON (31–32 de 39 tareas resueltas en las variantes probadas).
- Solo texto: no hay visión ni modelo borrador (draft model) incluido.
- No se documentan capacidades de audio, visión ni otras modalidades.

## Casos de uso

- Asistente local de generación de texto en una GPU de consumo: con 9,85–15,5 GB de memoria pico en 32K de contexto, las variantes A2-S, A2-L, A3-S y A3-L caben en una RTX 5070 Ti de 16 GB y permiten desplegar un modelo de 30B en hardware doméstico.
- Evaluación de nuevas técnicas de cuantización: el repositorio incluye material de evaluación y un informe que permite reproducir perplejidad y tasas en código frente a BF16, útil para investigadores que comparan formatos de compresión.
- Flujos de agentes con tool calling: el modelo soporta invocación de herramientas y razonamiento multipaso, aplicable a tareas que requieran consultar APIs o ejecutar acciones, siempre que se mantenga el modo de razonamiento activo.
- Procesamiento de prompts largos: la ventana de contexto de 32K (según el test de velocidad) permitiría casos de análisis de documentos o conversaciones extensas, aunque la longitud oficial de contexto no está publicada en la ficha.
- Servidor local en Windows: XEIRON distribuye scripts `setup.bat` y un servidor que se lanza desde línea de comandos, pensado para un entorno de escritorio con GPU NVIDIA y sin dependencia de `transformers`.
- Verificación de integridad en despliegues: el repositorio incluye herramientas de verificación con clave pública Ed25519, útil en entornos que exigen comprobar la autenticidad de los ficheros descargados.
- Casos con inglés y castellano: el modelo cubre los dos idiomas documentados, adecuado para asistentes bilingües en esos pares, con la salvedad de que no se han publicado evaluaciones por idioma.

## Benchmarks y rendimiento

Datos publicados por el autor (perplejidad menor es mejor; tasas medidas en una RTX 5070 Ti de 16 GB con 32K tokens de contexto, media de 3 pasadas):

| Version | PPL code | PPL general | Tareas | Read tok/s | Write tok/s | Memoria pico (MiB) |
|---|---|---|---|---|---|---|
| BF16 | 4,1589 | 8,9091 | - | - | - | - |
| A2-S | 4,2940 | 9,6086 | 31/39 | 3.487 | 180,8 | 11.318 |
| A2-L | 4,2352 | 9,4492 | 32/39 | 3.484 | 173,4 | 12.198 |
| A3-S | 4,1784 | 9,0463 | 32/39 | 3.485 | 169,1 | 14.838 |
| A3-L | 4,1861 | 8,9939 | 32/39 | 3.473 | 168,0 | 15.518 |
| A4-S | 4,2015 | 8,9248 | - | 2.015 | 112 | ~15 GB en GPU + RAM (medición previa) |

Advertencias del propio autor: las cifras son propias, de una sola máquina, sin comparación con otros formatos; A4-S no cabe entera en 16 GB y se midió con parte de los expertos en RAM del sistema (14.872 MiB en la tarjeta), con una ejecución anterior a la de las otras cuatro variantes; los resultados de tareas son demasiado cercanos entre sí como para afirmar superioridad de una versión sobre otra.

## Requisitos de hardware

- VRAM para inferencia: entre 11,3 GB (A2-S) y 15,5 GB (A3-L) con 32K tokens de contexto en una RTX 5070 Ti; A4-S requiere descargar expertos a RAM (14.872 MiB en GPU y unos 15 GB en RAM del sistema).
- GPU recomendadas: el autor solo ha probado una RTX 5070 Ti de 16 GB; no se ha probado en tarjetas mayores. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU consumer: sí, las variantes A2-S, A2-L, A3-S y A3-L caben en 16 GB; A4-S necesita offload parcial a RAM.
- Requisitos de plataforma: NVIDIA GPU obligatoria y código XEIRON 1.1.0 o superior; no funciona con `transformers` directo. El flujo documentado es Windows (scripts `setup.bat`), con scripts equivalentes en Linux para la verificación.
- Opciones de despliegue: servidor local de XEIRON (`scripts-transformer\server\launch_server_auto.bat`). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento: lectura ~3.473–3.487 tok/s; escritura ~168–181 tok/s en las variantes de 2,49–3,60 bits/peso; A4-S baja a 2.015 tok/s de lectura y 112 tok/s de escritura.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos equivalentes de código abierto de 30B MoE ni con otras cuantizaciones del mismo modelo base. La única referencia interna es el BF16 del modelo base (PPL código 4,1589; PPL general 8,9091), que sirve como techo de calidad.

| Variante | Bits/peso | Tamaño (GB) | PPL code | PPL general | Licencia |
|---|---|---|---|---|---|
| BF16 (base) | 16 | No disponible | 4,1589 | 8,9091 | OpenMDW 1.1 |
| A2-S | 2,49 | 9,85 | 4,2940 | 9,6086 | OpenMDW 1.1 |
| A2-L | 2,72 | 10,77 | 4,2352 | 9,4492 | OpenMDW 1.1 |
| A3-S | 3,42 | 13,53 | 4,1784 | 9,0463 | OpenMDW 1.1 |
| A3-L | 3,60 | 14,24 | 4,1861 | 8,9939 | OpenMDW 1.1 |
| A4-S | 4,35 | 17,19 | 4,2015 | 8,9248 | OpenMDW 1.1 |

## Limitaciones y advertencias

- Formato propietario: los ficheros `.xeiron` no se cargan con `transformers`; requieren el código XEIRON (GNU GPL v3) y una GPU NVIDIA.
- Primer lanzamiento experimental: el propio autor indica que no se ha probado en más semillas de tareas de programación, ni el uso de agentes y casos atípicos en las cuatro versiones que caben en 16 GB.
- No determinismo: leer un prompt y generarlo token a token no da resultados bit-idénticos; una pequeña diferencia de redondeo puede cambiar el experto seleccionado.
- Bucles en agentes: en pruebas de agentes el modelo a veces repite la misma llamada a herramienta.
- Herramientas sin razonamiento: sin el modo de razonamiento activado, el modelo puede inventar resultados en lugar de invocar la herramienta.
- Memoria ajustada: A3-L consume 15.518 MiB en 32K de contexto, muy cerca del límite de 16 GB, con riesgo de falta de memoria.
- Evaluación limitada: cifras de una sola máquina, sin comparación independiente con otros formatos ni con el modelo base en condiciones equivalentes.
- Licencia: los pesos derivados se distribuyen bajo OpenMDW 1.1 (licencia de NVIDIA para el modelo base), mientras que el código XEIRON es GPL v3, lo que condiciona la distribución de integraciones que enlacen con ese código.
- No es un producto oficial de NVIDIA ni está respaldado por ella.
- Riesgo de alucinación y sesgos: no hay documentación sobre sesgos, y la evaluación se limita a perplejidad y 39 tareas; no se ha medido la calidad en castellano por separado.
- El autor declara que no habla inglés y que la documentación en inglés es una traducción, lo que puede afectar a la precisión de las advertencias técnicas.
- Integridad de ficheros: el autor recomienda verificar los ficheros con la herramienta oficial y la clave pública Ed25519, y no descargar la herramienta desde fuentes distintas del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xeiron/nemotron-labs-cascade-3-30b-a3b-xeiron
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Repositorio XEIRON en GitHub: https://github.com/Aishor/xeiron
- Organización Xeiron en Hugging Face: https://huggingface.co/Xeiron
- Paper XEIRON (Zenodo): https://doi.org/10.5281/zenodo.24864289
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Material de evaluación y informe: carpetas `evaluation/` y `report/` del repositorio del modelo (enlace directo no disponible)
