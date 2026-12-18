# zelusmeetai/LFM3-VL-2B-Surgical-Abliterated-Q4_0-GGUF

## Resumen

LFM3-VL-2B-Surgical-Abliterated-Q4_0-GGUF es una cuantizacion pura en Q4_0, en formato GGUF, del modelo medismera/LFM3-VL-2B-Surgical-Abliterated, publicada por el usuario zelusmeetai. El modelo base pertenece a la familia LFM3-VL de 2B parametros de LiquidAI, orientada a tareas de vision-lenguaje, y en esta variante ha sido adaptada al dominio quirurgico (el sufijo "Surgical-Abliterated" indica un ajuste o ablacion especifica sobre el modelo original, aunque el autor de esta ficha no documenta el procedimiento).

La relevancia de esta publicacion es de infraestructura mas que de investigacion: el autor necesitaba pesos Q4_0 puros porque el backend Qualcomm Hexagon (NPU) de llama.cpp y sus pruebas de GPU requieren bloques Q4_0 homogeneos, y los GGUF publicados previamente mezclaban otros tipos de cuantizacion. El resultado es un unico fichero de 982.037.600 bytes (aproximadamente 0,91 GiB) con todos los pesos cuantizables en Q4_0, pensado para inferencia on-device.

El modelo tiene 1.728.801.600 parametros segun los metadatos del Hub, se distribuye bajo licencia LFM Open License v1.0 (uso comercial permitido por debajo de 10 millones de USD de ingresos anuales) y no incluye informacion sobre idiomas soportados ni sobre el pipeline de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3-VL de 2B; arquitectura concreta no documentada en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 puro (todos los pesos cuantizables en bloques Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (etiqueta `other`, `license_name: lfm1.0`) |
| Formato de pesos | GGUF (fichero unico `LFM3-VL-2B-Surgical-Abliterated-Q4_0.gguf`, 982.037.600 B) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base mas alla de su identificacion como LFM3-VL-2B, un modelo de la familia LFM3-VL de LiquidAI con capacidad de vision-lenguaje y aproximadamente 2B parametros. Tampoco se documentan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO u otras.

Lo unico documentado es el proceso de cuantizacion: se parte de `LFM3-VL-2B-Surgical-Abliterated.Q8_0.gguf` del repositorio mradermacher/LFM3-VL-2B-Surgical-Abliterated-GGUF (revision `98588af5cc8487c191e896b1970c099221a15eb9`, SHA-256 `0e79bfd4fe30186741050ccff8e702cb7de2bec33a1cef72342813303fbaea67`) y se ejecuta `llama-quantize --allow-requantize --pure` con la herramienta `llama-quantize` de llama.cpp release b13368. El flag `--pure` fuerza que todos los bloques cuantizables usen Q4_0, evitando la mezcla de tipos que presentan otros GGUF publicados. El fichero resultante tiene SHA-256 `946c5155717bc1fc3e18671b2d764b603ee57934e9dfe3e654e9c3cc728b630c`.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del Hub indica que el modelo esta preparado para dialogos multi-turno.
- Capacidad de vision-lenguaje: heredada del modelo base LFM3-VL-2B, aunque la informacion proporcionada no detalla tareas concretas (descripcion de imagenes, VQA, etc.).
- Dominio quirurgico: el modelo base ha sido adaptado o ablacionado para el ambito quirurgico segun su nombre, si bien no se documenta el alcance de esa adaptacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia on-device en NPU Qualcomm Hexagon: el formato Q4_0 puro es exactamente lo que exige el backend Hexagon de llama.cpp, por lo que este fichero permite desplegar el modelo en dispositivos con NPU Snapdragon sin necesidad de reconvertir pesos.
- Pruebas de auto-verificacion en GPU: el autor indica que sus pruebas de GPU requieren bloques Q4_0 homogeneos; este GGUF sirve como referencia reproducible para validar kernels de cuantizacion Q4_0 en GPUs.
- Asistencia quirurgica en dispositivos de borde: al tratarse de un modelo de 2B parametros adaptado al dominio quirurgico y comprimido a ~0,91 GiB, puede ejecutarse en equipos con recursos limitados para consultas de apoyo en entornos clinicos, siempre con supervision humana.
- Documentacion y resumen de contenido visual en entornos sanitarios: la componente vision-lenguaje del modelo base permitiria procesar imagenes junto con texto en flujos de documentacion clinica, aunque la informacion disponible no detalla el rendimiento en estas tareas.
- Integracion en pipelines de llama.cpp: al ser un GGUF estandar generado con `llama-quantize` b13368, puede cargarse directamente en llama.cpp, Ollama u otros runners compatibles con GGUF para prototipos conversacionales.
- Evaluacion comparativa de cuantizaciones: este fichero Q4_0 puro permite medir el impacto de la cuantizacion Q4_0 frente al Q8_0 de origen (mradermacher) en calidad y velocidad, con un unico cambio de variable.
- Despliegue en entornos con memoria muy restringida: con menos de 1 GiB de pesos, es viable en dispositivos moviles y mini-PC para tareas de chat o analisis de imagenes de baja complejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_0 ocupan aproximadamente 0,91 GiB (982.037.600 bytes); con overhead de contexto y buffers de llama.cpp, el consumo total se situa tipicamente en torno a 1,2-1,5 GiB, aunque no se proporcionan mediciones concretas.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cualquier GPU consumer con 2 GB o mas de VRAM deberia poder cargar los pesos.
- Compatibilidad con GPU consumer: si, por el tamano del fichero cabe en GPUs consumer de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque no hay datos de rendimiento verificados.
- NPU: el formato Q4_0 puro esta disenado especificamente para el backend Qualcomm Hexagon de llama.cpp.
- Opciones de despliegue: llama.cpp (release b13368 o posterior), Ollama y cualquier runtime compatible con GGUF; la etiqueta `endpoints_compatible` del Hub sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| zelusmeetai/LFM3-VL-2B-Surgical-Abliterated-Q4_0-GGUF | 1.728.801.600 | no disponible | GGUF Q4_0 puro | LFM Open License v1.0 | Cuantizacion pura Q4_0 para NPU Hexagon y tests de GPU |
| medismera/LFM3-VL-2B-Surgical-Abliterated | no disponible | no disponible | no disponible (modelo base) | no disponible | Modelo base del que deriva esta cuantizacion |
| mradermacher/LFM3-VL-2B-Surgical-Abliterated-GGUF | no disponible | no disponible | GGUF (Q8_0 y otras) | no disponible | Fuente directa de la cuantizacion; mezcla tipos de cuantizacion segun el autor |

No se dispone de datos de rendimiento ni de contexto para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo adaptado al dominio quirurgico, no se documenta como se realizo la ablacion ni que comportamientos se eliminaron.
- Riesgo de alucinacion: no se han publicado evaluaciones; en un dominio clinico-quirurgico el riesgo de respuestas incorrectas es especialmente critico y requiere supervision profesional.
- Limitaciones de contexto o idioma: se desconoce la longitud de contexto y los idiomas soportados; no debe asumirse cobertura multilingue.
- Restricciones de licencia: LFM Open License v1.0 permite uso comercial solo por debajo de 10 millones de USD de ingresos anuales; por encima es necesario contactar con LiquidAI.
- Cuantizacion Q4_0: al ser una cuantizacion de 4 bits derivada de un Q8_0, existe perdida de calidad respecto al modelo original; no se han publicado metricas de esa degradacion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso ni validacion comunitaria del fichero.
- El autor no documenta el pipeline de la tarea ni los idiomas, lo que dificulta la integracion automatica en plataformas que dependen de esos metadatos.
- La fecha de creacion del repositorio (2026-12-18) y la ausencia de documentacion adicional limitan la trazabilidad del proceso de ablacion quirurgica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/LFM3-VL-2B-Surgical-Abliterated-Q4_0-GGUF
- Modelo base: https://huggingface.co/medismera/LFM3-VL-2B-Surgical-Abliterated
- GGUF de origen (mradermacher): https://huggingface.co/mradermacher/LFM3-VL-2B-Surgical-Abliterated-GGUF
- Licencia LFM Open License v1.0: fichero `LICENSE` del repositorio (texto de LiquidAI)
