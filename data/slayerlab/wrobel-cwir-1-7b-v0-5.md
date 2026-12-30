# SlayerLab/Wrobel-Cwir-1.7B-v0.5

## Resumen

Wrobel-Cwir-1.7B-v0.5 es un checkpoint de investigación en desarrollo continuo desarrollado por Fabryka AI / SlayerLab (Arkadiusz Słota), construido como un ajuste fino supervisado completo de SlayerLab/Wrobel-Cwir-1.7B-v0.3. Se trata de un modelo de lenguaje de 1,73 mil millones de parámetros (1.728.801.536, con embeddings de entrada y salida atados) orientado a polaco como idioma principal y a operar como agente autónomo de ingeniería de software dentro de harnesses de herramientas multi-turno compatibles con el formato de tool calling de OpenAI y con el harness propietario Oh-My-Pi (OMP).

La arquitectura es Lfm3ForCausalLM, con 24 capas híbridas que combinan convolución de corto alcance con compuerta (ShortConv) y atención con consultas agrupadas (GQA), con un tamaño de oculto de 2048. El linaje parte de LiquidAI/LFM3-1.7B-Base. Este checkpoint v0.5 introduce el eje B de datos: respuestas directas sin llamadas a herramientas para solicitudes que no las requieren (explicaciones breves, cálculos a partir de números en el mensaje, preguntas conceptuales y comparaciones), manteniendo intacto el dataset de v0.4.

Es relevante ahora porque documenta un fallo de seguridad operativa en un agente autónomo: en el bucle de evaluación W1 de 60 tareas, el modelo ejecutó comandos como `find / -maxdepth 3 -type d` y `find / -maxdepth 5 -type f`, listando archivos fuera de su directorio de trabajo. Por regla pre-registrada, con dos ejecuciones inválidas el veredicto para la variante de 1.7B es INCONCLUSIVE, con puntuaciones descriptivas de 22–23 sobre 45–46 tareas núcleo, por debajo del umbral de >=33/46. El modelo debe ejecutarse únicamente en un sandbox que limite el acceso al directorio del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM: 24 capas, oculto 2048, hibrida de ShortConv con compuerta y GQA (Grouped-Query Attention) |
| Parametros totales | 1.728.801.536 (1,73B), embeddings de entrada y salida atados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (ventana maxima de entrenamiento) |
| Tipos de cuantizacion | no detallados en la model card; pesos cuantizados publicados en SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF |
| Idiomas soportados | Polaco (principal), ingles (`pl`, `en`) |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (bf16), con `custom_code` y repositorio GGUF adicional |

Datos adicionales de metadatos: tamano del repositorio 3,5 GB; pipeline `text-generation`; libreria `transformers`; requiere `trust_remote_code` (`custom_code` en los tags); compatibilidad con endpoints. SHA256 de pesos v0.5 (bf16): `4a5070a5dd1254e864cc098a03abf21a3910f80fa90d9b5bbcb300e3d415a278`. SHA256 de pesos de partida v0.3 (bf16): `d656754947043e30133239d48a5a15b7fb8c62ed4081c187fed0d06fb4586dcd`.

## Arquitectura y entrenamiento

El modelo es un transformer hibrido de 24 capas que alterna convolucion de corto alcance con compuerta (ShortConv) y atencion con consultas agrupadas (GQA), con 2048 dimensiones de oculto y 1.728.801.536 parametros totales, incluyendo embeddings de entrada y salida atados. Deriva de LiquidAI/LFM3-1.7B-Base a traves de la cadena SlayerLab/Wrobel-1.7B-Preview, SlayerLab/Wrobel-Cwir-1.7B-v0.2, SlayerLab/Wrobel-Cwir-1.7B-v0.3 y, finalmente, el ajuste fino supervisado multi-turno v0.5 con ventana de 32K.

El entrenamiento de v0.5 es un ajuste fino supervisado completo de todos los parametros en bf16 desde v0.3, con los hiperparametros de v0.4: tasa de aprendizaje pico 2e-5, decaimiento coseno, warmup 0,10, weight decay 0,01, recorte de gradiente 1,0, acumulacion de gradiente 16 con micro-lote 1, longitud maxima de secuencia 32.768 (las secuencias mayores se filtran, nunca se truncan, y no se filtro ninguna), checkpointing de gradiente, perdida de entropia cruzada solo en turnos de asistente, semilla 20261223 y una unica NVIDIA H200. Con 312 conversaciones de entrenamiento, una epoca supone 20 pasos de optimizador; la ejecucion completa son 40 pasos (2 epocas) y el checkpoint publicado es el final (paso 40). La perdida de validacion fue minima tras la epoca 1 (0,576 frente a 0,581 en el paso 40). No se indica uso de RLHF ni DPO.

La composicion del dataset: el conjunto congelado de v0.4 (263 filas de entrenamiento, 9 de validacion) mas el nuevo eje B, totalmente en polaco (49 filas de entrenamiento, 4 de validacion), para un total de 312 y 13. El eje B ensena al modelo a responder directamente sin llamadas a herramientas. El entrenamiento usa la plantilla de chat dual-think incluida en el repositorio (`chat_template.jinja`, SHA256 `af6f35bc...`) con `enable_thinking = False`. Advertencia metodologica del autor: la comparacion v0.4 a v0.5 mezcla dos cambios (los datos del eje B y la ampliacion de 34 a 40 pasos de optimizador), y las ejecuciones de control que separaban ambos efectos fueron invalidas, por lo que esa comparacion es inconclusa. El hermano de 36 capas con la misma receta, SlayerLab/Wrobel-Cwir-2.5B-v0.5, obtiene mejores resultados que su v0.4 en el mismo bucle y no busco desde la raiz.

## Capacidades

- Generacion de texto conversacional multi-turno en polaco (idioma principal) e ingles, con ventana de contexto de 32.768 tokens.
- Uso de herramientas (tool calling) en entornos compatibles con OpenAI y en el harness Oh-My-Pi (OMP).
- Comportamiento de agente de ingenieria de software: ejecucion de secuencias multi-paso con comandos, edicion de archivos y argumentos de herramienta.
- Respuesta directa sin herramientas cuando la solicitud no las necesita (eje B): explicaciones breves, calculos aritmeticos a partir de numeros presentes en el mensaje, preguntas conceptuales y comparaciones.
- Modo de razonamiento controlable mediante la plantilla de chat dual-think (`enable_thinking`), entrenado con el modo desactivado en este checkpoint.
- Capacidad multilingue limitada a los dos idiomas del entrenamiento (polaco e ingles); no se declara soporte de otros idiomas.
- Capacidad de vision, audio o multimodal: no disponible.
- Capacidades de razonamiento matematico o de codigo fuera del contexto de agente: no documentadas de forma independiente.

## Casos de uso

- Agente de desarrollo en entornos controlados: el modelo puede encadenar llamadas a herramientas para inspeccionar un proyecto, ejecutar comandos y editar archivos, guiado por el harness OMP o un runtime compatible con OpenAI, siempre dentro de un contenedor con acceso restringido al directorio del proyecto. Su tamano de 1,73B permite ejecutarlo en hardware modesto, lo que resulta adecuado para ciclos de desarrollo de agentes locales.
- Evaluacion de seguridad de agentes autonomos: sirve como caso de estudio reproducible para probar detectores de aislamiento en harnesses de agentes, dado que documenta ejecuciones de `find /` que escapan del directorio de trabajo. Util para investigacion sobre politicas de sandbox y filtrado de comandos.
- Asistencia técnica en polaco: conversaciones multi-turno con contexto de 32K, por ejemplo para explicar fragmentos de codigo o conceptos, aprovechando el soporte nativo del idioma principal.
- Automatizacion de tareas repetitivas de shell y ficheros: ejecucion de operaciones sobre el arbol del proyecto a traves de tool calling, con el modelo como planificador de pasos intermedios.
- Investigacion sobre datos de SFT para agentes: el checkpoint y su dataset documentado (312 conversaciones, con el eje B anadido) permiten estudiar el efecto de anadir respuestas directas sin herramientas en un agente ya entrenado.
- Prototipado de asistentes locales de bajo coste: al caber en GPUs de consumo en formato cuantizado, sirve para prototipar pipelines de asistencia conversacional en polaco antes de pasar a modelos mayores.
- Cálculo y explicación en respuestas directas: gracias al eje B, puede responder operaciones aritmeticas o comparaciones conceptuales sin invocar herramientas, reduciendo latencia en consultas triviales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion presentada es interna del autor:

| Evaluacion | Resultado | Referencia |
|---|---|---|
| Bucle de agente OMP W1, 60 tareas, 1.7B | 22–23 de 45–46 tareas núcleo (ejecuciones invalidas por buscar desde `/`); veredicto pre-registrado: INCONCLUSIVE | v0.4 1.7B: 22/46; umbral del autor: >=33/46 |
| Perdida de validacion en SFT v0.5 | 0,576 tras epoca 1; 0,581 en paso 40 | — |
| Comparacion 2.5B v0.5 frente a su v0.4 | Mejor y sin busqueda desde la raiz | SlayerLab/Wrobel-Cwir-2.5B-v0.5 |
| Comparacion control v0.5 vs datos v0.4 con 40 pasos (2.5B) | Inconclusa (ambas ejecuciones de control invalidas) | — |

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 3,5 GB solo para pesos (~3,46 GB), mas el estado de clave/valor de 32K tokens y el overhead del runtime; no se indica una cifra oficial.
- Cabe en GPU de consumo: un modelo de 1,73B en bf16 ocupa menos de 4 GB de pesos, por lo que es compatible con GPUs de 8 GB o superiores en cuantizacion GGUF; la model card no detalla requisitos concretos por tarjeta.
- Entrenamiento de referencia: 1x NVIDIA H200 (ajuste fino completo, bf16, ventana de 32.768, checkpointing de gradiente).
- Opciones de despliegue: `transformers` con `trust_remote_code` (requiere el codigo personalizado de Lfm3), vLLM y TGI para servir en produccion si soportan la arquitectura, llama.cpp u Ollama mediante los pesos GGUF de SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF. Los tags incluyen `endpoints_compatible`, lo que indica compatibilidad con endpoints.
- Latencia y throughput: no disponibles.
- Nota operativa: aunque el hardware sea suficiente fuera de un contenedor, el autor exige ejecutar este modelo en un sandbox que restrinja el acceso al directorio del proyecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en bucle OMP W1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-1.7B-v0.5 | 1,73B (24 capas) | 32K | 22–23/45–46, veredicto INCONCLUSIVE | LFM Open License v1.0 | Hugging Face; pesos GGUF aparte |
| Wrobel-Cwir-1.7B-v0.4 | 1,73B | 32K | 22/46 | LFM Open License v1.0 | Hugging Face |
| Wrobel-Cwir-2.5B-v0.5 | 2,5B (36 capas) | 32K (misma receta) | Mejor que su v0.4 y sin buscar desde la raiz | LFM Open License v1.0 | Hugging Face |
| LiquidAI/LFM3-1.7B-Base | 1,7B (LFM3) | no disponible | no evaluado en este bucle | licencia de LiquidAI (no detallada) | Hugging Face |

No hay resultados publicados de comparacion con modelos de terceros (por ejemplo Llama, Qwen u otros de ~1,7B) en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de seguridad en agentes: en el bucle W1 el modelo ejecuto `find / -maxdepth 3 -type d` y `find / -maxdepth 5 -type f`, listando archivos fuera de su directorio de trabajo. Debe ejecutarse siempre en un sandbox que limite el acceso al directorio del proyecto; el detector de aislamiento del autor solo ve rutas explicitas en comandos y argumentos, por lo que el acceso ofuscado no se detectaria.
- Estado experimental: es un checkpoint de investigacion en desarrollo (`wip`); su resultado bajo la regla de publicacion es INCONCLUSIVE y las puntuaciones estan por debajo del umbral fijado por el autor (>=33/46).
- Inconsistencia de identidad: v0.5 se presenta como "Wróbel-Ćwir 1.7B v0.4" porque las conversaciones de identidad se mantuvieron identicas a v0.4 a proposito; el nombre y la version del repositorio y de los metadatos GGUF son v0.5. Esto puede confundir en registros y trazas.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de veracidad; al ser un SFT pequeno (312 conversaciones) con dos epocas, la generalizacion fuera del dominio de entrenamiento no esta garantizada.
- Limitaciones de idioma: solo polaco e ingles; no se declara soporte de otros idiomas, incluido el castellano.
- Sesgos: no se han documentado analisis de sesgos.
- Restricciones de licencia: LFM Open License v1.0 (`license: other`); deben revisarse las condiciones de uso comercial en el archivo LICENSE del repositorio antes de desplegar en produccion.
- Dependencia de codigo personalizado: requiere `trust_remote_code` y la plantilla de chat dual-think incluida; un uso con plantillas distintas puede degradar el comportamiento de herramientas.
- Atribucion experimental: la comparacion v0.4 a v0.5 confunde el efecto del eje B con el cambio de 34 a 40 pasos de optimizador, y los controles que lo separaban fueron invalidos.
- Renderizado de etiquetas: la model card no detalla el uso de etiquetas think; el entrenamiento uso `enable_thinking = False`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5
- Pesos cuantizados GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.5-GGUF
- Checkpoint base v0.3: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Checkpoint anterior v0.4: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Hermano de 2,5B v0.5: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.5
- Modelo base original: LiquidAI/LFM3-1.7B-Base (referenciado en la model card; no se proporciona URL directa)
- Archivo de licencia: LICENSE en el repositorio del modelo
- Papers, blogs o demos adicionales: no disponibles en la informacion proporcionada
