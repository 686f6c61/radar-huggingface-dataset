# stdlogits/drowse-web-olmicro-2.7b-base

## Resumen

`stdlogits/drowse-web-olmicro-2.7b-base` es un artefacto de navegador derivado de `allenai/olmicro-2.7b-base`, un modelo base de 2.700 millones de parámetros orientado a generación de texto por completado. Lo publica el usuario `stdlogits` como parte de drowse.ai, una aplicación que ejecuta el modelo en el dispositivo del usuario mediante WebGPU y expone sus activaciones para leerlas y guiarlas durante la generación.

El repositorio no contiene solo pesos: incluye el tokenizador y un "core geometry pack" con estadísticas neutras y variedades de conceptos por defecto para cada contexto (2048 y 4096 tokens), además de lentes R y S y paquetes de neuronas de atención. Los pesos están cuantizados a 4 bits con GPTQ (grupos de 32 con escala en float16) y se ejecutan con el motor WebGPU `melatonin`.

Su relevancia es acotada pero específica: es un caso poco habitual de modelo de 2.7B distribuido como artefacto de navegador con instrumentación de interpretabilidad incorporada, y con licencias mixtas por componente que obligan a revisar `LICENSES.md` antes de cualquier uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base se ejecuta mediante el motor WebGPU melatonin; la model card menciona DeltaNet en el proceso de conversión) |
| Parametros totales | 2.700 millones (según el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | 4 bits con GPTQ (`q4f32_1`: pesos en 4 bits, cómputo en float32), grupos de 32 con escala float16; `a_proj` y `b_proj` de DeltaNet permanecen en float16 |
| Idiomas soportados | no disponible |
| Licencia | other (`mixed-artifact-licenses`, con licencias por componente en `LICENSES.md`) |
| Formato de pesos | artefactos de navegador del motor melatonin (no se indica safetensors ni GGUF); tamaño del repo: 3,2 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de su nombre y de la referencia a `DeltaNet` en el script de conversión, donde se especifica que sus proyecciones `a_proj` y `b_proj` se mantienen en float16 durante la cuantización. Tampoco se detallan los datos de entrenamiento del modelo base, el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí se documenta es el proceso de derivación: `browser-runtime/convert_q4_artifacts.py`, en el repositorio `stdlogits/drowse.ai`, convierte el modelo fuente a 4 bits con GPTQ en grupos de 32 con una escala float16 por grupo. Las variedades de conceptos del paquete de geometría se ajustan sobre melatonin mediante `webui/scripts/build-hosted-whitener.mjs`, y `hosted-pack-artifacts.json` lista los ficheros del paquete con sus digests. Las lentes R y S se ajustaron sobre `FineWeb-Edu` (`sample-10BT`, revisión `87f09149`), y las neuronas de atención se obtuvieron a partir de 1.200 pasajes de 256 tokens; los paquetes contienen matrices y estadísticas ajustadas, no texto del corpus.

## Capacidades

- Generación de texto por completado sin instrucciones: es un modelo base, no un modelo ajustado con chat template.
- Contexto configurable de 2048 o 4096 tokens.
- Ejecución en el navegador mediante WebGPU con el motor melatonin, sin necesidad de servidor de inferencia.
- Lectura y guiado de activaciones: lentes R (qué disposición a decir tiene un vector) y S (qué tokens de entrada parece haber leído).
- Neuronas de atención: en 6 capas, direcciones ajustadas a las claves y consultas de cada cabeza mediante análisis de componentes independientes; en las otras 24 capas, los tokens que activaron cada neurona.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento explícito ni multilingüismo.

## Casos de uso

- Exploración de interpretabilidad en el navegador: cargar el artefacto con drowse.ai y usar las lentes R y S para inspeccionar qué representaciones internas predisponen al modelo a determinadas continuaciones, sin montar infraestructura de servidor.
- Estudio de cabezas de atención: con las direcciones de componentes independientes de 6 capas y el registro de tokens por neurona de las otras 24, analizar qué patrones de entrada activan cada cabeza en un corpus propio.
- Prototipado de aplicaciones de escritura asistida offline: completado de texto local en el cliente con pesos de 4 bits, útil cuando no se puede enviar el texto del usuario a un tercero.
- Demostraciones educativas de mecánica interna de transformers: usar la instrumentación para mostrar cómo cambia la disposición de un vector al variar el prompt, con contexto de 2048 tokens.
- Evaluación de viabilidad de despliegue en WebGPU: medir carga, consumo de memoria y latencia reales de un modelo de 2.7B cuantizado a 4 bits en el hardware del usuario final.
- Investigación reproducible sobre cuantización: el repositorio documenta el script de conversión GPTQ, los grupos y las escalas, lo que permite reproducir el artefacto y comparar el efecto de la cuantización en las activaciones leídas por las lentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria de vídeo: no se indica un requisito oficial. Como referencia, el repositorio ocupa 3,2 GB y los pesos están en 4 bits, de modo que el peso de los parámetros ronda el orden de 1,5 GB; a ello hay que sumar el tokenizador, los paquetes de lentes y neuronas, las cachés de clave y valor para 2048 o 4096 tokens y el cómputo en float32.
- GPU recomendadas: no disponible. El requisito funcional es soporte de WebGPU en el navegador.
- GPU de consumo: no se confirma compatibilidad con modelos concretos (RTX 4090, etc.); al ser un artefacto WebGPU, la restricción práctica es el navegador y el backend WebGPU disponible en la máquina.
- Opciones de despliegue: motor WebGPU `melatonin` de drowse.ai, instalado a través de la aplicación; no se documentan rutas con vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF o safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| `stdlogits/drowse-web-olmicro-2.7b-base` | 2.700 M | 2048 y 4096 | 4 bits GPTQ (`q4f32_1`) | mixed-artifact-licenses | Repo de 3,2 GB; instalación vía drowse.ai | Incluye lentes y neuronas de atención |
| `allenai/olmicro-2.7b-base` | 2.700 M | no disponible en la información | no disponible | no disponible en la información | Hugging Face | Modelo fuente del que deriva |
| Otras alternativas de ~2.7B | no disponible | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos comparables |

## Limitaciones y advertencias

- Es un modelo base: no está ajustado para seguir instrucciones, así que produce continuaciones y no respuestas conversacionales.
- No hay datos de benchmarks ni de evaluación de calidad, por lo que no se puede estimar su rendimiento frente a alternativas.
- Riesgo de alucinación y de sesgos: no se documenta ninguna evaluación al respecto; al tratarse de un modelo base, el riesgo de continuaciones factualmente incorrectas es relevante en cualquier uso de producción.
- Idiomas soportados no disponibles: no se garantiza un comportamiento correcto en castellano ni en otros idiomas.
- Licencia `mixed-artifact-licenses`: las condiciones se aplican por componente y hay que leer `LICENSES.md`; no se puede asumir que el conjunto sea de uso comercial libre.
- Los artefactos están pensados para instalarse a través del catálogo de drowse.ai, que fija una revisión inmutable y verifica el SHA-256 de cada fichero; descargarlos por otra vía elimina esa verificación.
- Las lentes y neuronas se ajustaron sobre `FineWeb-Edu` (`sample-10BT`): sus lecturas reflejan ese corpus y pueden no transferirse a dominios muy distintos.
- El paquete de lentes se descarga después de los pesos, de modo que el modelo es usable antes de que el paquete completo esté presente.
- No se documentan rutas de despliegue en servidor (vLLM, TGI, llama.cpp), lo que limita su integración en infraestructura convencional.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stdlogits/drowse-web-olmicro-2.7b-base
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-olmicro-2.7b-base/blob/main/LICENSES.md
- Modelo base: https://huggingface.co/allenai/olmicro-2.7b-base
- Revisión del modelo base citada: https://huggingface.co/allenai/olmicro-2.7b-base/tree/7a7826f1f95306b8e8f11da69a4ae6905dceab89
- Aplicación drowse.ai: https://drowse.ai
- Motor WebGPU melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse.ai (script de conversión): https://github.com/stdlogits/drowse.ai
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
