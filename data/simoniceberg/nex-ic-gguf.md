# simoniceberg/Nex-IC-GGUF

## Resumen

Nex-IC-GGUF es una conversión experimental (v0.1) a formato GGUF del modelo Nex-IC de Nex-AGI, orientada a la generación local de RTL, verificación y diseño de circuitos. El modelo base adapta DeepSeek V4.1 Flash para tareas de diseño analógico, digital y físico, y esta versión cuantizada busca hacer viable su ejecución en una GPU de estación de trabajo mediante streaming de expertos desde disco SSD.

La relevancia de esta publicación radica en que permite ejecutar un modelo especializado en EDA (Electronic Design Automation) en hardware local, con una configuración planificada de 71,97 GiB de VRAM sobre una RTX PRO 6000 de 96 GB y contexto de 16.384 tokens. No obstante, el propio autor advierte de que la subida de archivos está en curso, que la inferencia de imagen no se ha probado y que la cuantización Q2 degrada sustancialmente los resultados frente al checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base adapta DeepSeek V4.1 Flash; el servidor puede mostrar el nombre de la arquitectura base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (la configuración usa streaming de expertos, lo que sugiere arquitectura MoE en el modelo base) |
| Longitud de contexto | 16.384 tokens en la configuración probada |
| Tipos de cuantizacion | Q2 (weight-only Q2 con tablas de búsqueda FP8, variante IQ2_XXS-Q2_K) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo principal de 365,71 GB) más un encoder de visión opcional en GGUF de 0,97 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento de esta conversión. El modelo base, Nex-IC de Nex-AGI, adapta DeepSeek V4.1 Flash para tareas de diseño analógico, digital y físico, según indica la model card. La configuración de ejecución emplea streaming de expertos desde SSD (`--ssd-streaming` con caché de 56 GB), lo que implica que el checkpoint contiene una estructura de expertos que no cabe íntegramente en VRAM.

La conversión aplica cuantización weight-only Q2 con tablas de búsqueda en FP8 sobre el archivo principal. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Tampoco se describe ninguna innovación técnica adicional más allá de la propia estrategia de cuantización y streaming.

## Capacidades

- Generación de RTL para diseño digital, según las pruebas realizadas sobre tareas CVDP fáciles.
- Diseño analógico, evaluado con AnalogPortBench.
- Diseño físico, mencionado como dominio del modelo base.
- Verificación y diseño de circuitos, según la descripción del autor.
- Entrada de texto verificada; el encoder de visión está incluido pero la inferencia de imagen no se ha probado.
- Soporte de tool calling y agentes: no disponible en la información proporcionada para esta conversión (el modelo base reporta resultados con un agent harness).
- Capacidades multilingües: no disponible.
- Modo de razonamiento: las pruebas de esta conversión se realizaron con thinking desactivado; no se documenta el comportamiento con thinking activado.

## Casos de uso

- Generación de módulos RTL en local: el modelo puede producir código Verilog o SystemVerilog para bloques de diseño digital, ejecutándose íntegramente en una estación de trabajo con GPU de 96 GB y SSD rápido, sin depender de servicios en la nube.
- Exploración de diseño analógico: con AnalogPortBench como referencia, puede emplearse para generar topologías y parámetros iniciales de circuitos analógicos que luego se validan en un simulador.
- Asistencia en verificación de circuitos: el modelo puede generar testbenches y comprobaciones preliminares sobre diseños existentes, integrándose en un flujo de CI local para EDA.
- Prototipado de flujos EDA con DwarfStar: al ejecutarse mediante el servidor `ds4-server` con API compatible con `/v1/models`, puede conectarse a herramientas propias de automatización de diseño.
- Evaluación de cuantización para investigación: el repositorio incluye `BENCHMARKS.md` y `measurements.json`, lo que permite reproducir y comparar el impacto de Q2 frente al checkpoint original en tareas RTL y analógicas.
- Despliegue aislado en entornos con requisitos de confidencialidad: al ser un modelo local con licencia MIT, encaja en organizaciones que no pueden enviar diseños de circuitos a APIs externas.

## Benchmarks y rendimiento

Resultados publicados por el autor de esta conversión (intentos únicos, temperatura cero, thinking desactivado, sin código inicial; límites de 2.048 tokens para RTL y 4.096 para analógico):

| Variante | CVDP easy | AnalogPortBench | Límites de salida analógica alcanzados |
|---|---|---|---|
| Q2 (esta conversión) | 29/40 | 4/54 | 1 |
| Nex-IC original (referencia Nex-AGI) | 88,1 % en CVDP Verified con agent harness | 53,7 % en AnalogPortBench con máximo esfuerzo de razonamiento y presupuesto de salida de 96K | no disponible |

El autor advierte explícitamente de que los protocolos difieren de los empleados por Nex-AGI, por lo que la diferencia de puntuación no puede atribuirse únicamente a la pérdida por cuantización.

## Requisitos de hardware

- VRAM estimada: 71,97 GiB según la configuración planificada por el autor para 16.384 tokens de contexto.
- GPU recomendada: RTX PRO 6000 con 96 GB de VRAM; el autor no documenta otras GPU probadas.
- Almacenamiento: SSD local rápido obligatorio, dado que el archivo principal ocupa 365,71 GB y los expertos se transmiten desde disco con una caché de 56 GB.
- Cabe en GPU de consumo: no disponible; el tamaño del checkpoint y la VRAM planificada lo sitúan fuera de GPU de consumo convencionales.
- Opciones de despliegue: DwarfStar (`ds4-server`) en la revisión concreta probada por el autor; los cargadores GGUF genéricos están sin verificar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-IC-GGUF (esta conversión) | no disponible | 16.384 tokens | 29/40 CVDP easy; 4/54 AnalogPortBench (Q2, thinking off) | MIT | Hugging Face, subida en curso |
| Nex-IC (original, Nex-AGI) | no disponible | no disponible (presupuesto de salida de 96K en las pruebas) | 88,1 % CVDP Verified; 53,7 % AnalogPortBench | MIT | Hugging Face |
| DeepSeek V4.1 Flash (base declarada) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos especializados en EDA.

## Limitaciones y advertencias

- La subida de archivos está en curso según la model card; el listado completo y los tamaños aún no están verificados.
- La inferencia de imagen no se ha probado, pese a incluirse el encoder de visión.
- La cuantización Q2 degrada notablemente el rendimiento: 29/40 en CVDP easy frente al 88,1 % del original en CVDP Verified (protocolos no equivalentes).
- Las pruebas se hicieron con thinking desactivado y límites de salida bajos (2.048 y 4.096 tokens), lo que puede infravalorar el modelo.
- No hay datos sobre sesgos, idiomas soportados ni comportamiento fuera del dominio EDA.
- Los cargadores GGUF genéricos no están verificados; solo DwarfStar en la revisión indicada.
- El autor recomienda verificar independientemente los diseños generados antes de usarlos.
- La licencia MIT se aplica a esta conversión; deben consultarse la tarjeta y la cita originales de Nex-AGI.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/simoniceberg/Nex-IC-GGUF
- Modelo base Nex-IC: https://huggingface.co/nex-agi/Nex-IC
- Revisión concreta del modelo base: https://huggingface.co/nex-agi/Nex-IC/tree/d59a72b05251cbc5533a788ce2bd6dd1dba428f8
- Repositorio DwarfStar (revisión probada): https://github.com/antirez/ds4/tree/dd23541a2df726dae82fbba1cbb4fb233a6e5f02
- Benchmarks detallados: `BENCHMARKS.md` (en el repositorio de Hugging Face)
- Mediciones en formato máquina: `measurements.json` (en el repositorio de Hugging Face)
