# YangYangGirl/ParVL-1B-Pv1-Pl1

## Resumen

ParVL-1B-Pv1-Pl1 es un modelo multimodal vision-lenguaje de 1.060 millones de parametros desarrollado por YangYangGirl. Se trata del punto de referencia (baseline) de la suite de asignacion de computo ParVL-1B, descrita en el articulo "ParVL: Parallel Scaling and Expandable Compute Allocation for Multimodal LLMs". Concretamente, corresponde a la configuracion `P_v=1, P_l=1` dentro de una rejilla de asignacion 3x3, es decir, una unica rama de vision y una unica rama de lenguaje, sin agregacion entre ramas.

El modelo parte de OpenGVLab/InternVL3_5-1B-Pretrained y se ha afinado mediante un ciclo completo de SFT de una epoca sobre una submuestra del 5 % (1/20) de la coleccion SFT de InternVL3.5, lo que equivale a aproximadamente 13.000 millones de tokens y 4,6 millones de instancias. El checkpoint publicado corresponde al paso 7000 (epoca 0,7801) y se distribuye como pesos BF16 completos en un unico archivo SafeTensors, no como adaptador.

Su relevancia es doble: por un lado sirve como referencia experimental para medir el efecto del escalado paralelo de ramas en modelos multimodales pequenos; por otro, es un VLM de 1B parametros con licencia Apache-2.0 que puede ejecutarse en hardware modesto. El contexto maximo no se especifica en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) basada en InternVL3.5, con ramas de vision y lenguaje paralelas (1:1) |
| Parametros totales | 1.060.897.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (un unico archivo BF16, 657 tensores) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura InternVL3.5, que combina un codificador visual con un modelo de lenguaje y un proyector que alinea ambos espacios. En esta variante concreta (`P_v=1, P_l=1`) solo hay una rama de vision y una de lenguaje, sin mecanismo de agregacion, lo que la convierte en el caso base frente al que se comparan las configuraciones con multiples ramas de la suite ParVL. La model card indica que el paquete incluye componentes de Qwen3 en el modelo base.

El entrenamiento consistio en un SFT de parametros completos durante una epoca sobre una submuestra del 5 % de la coleccion SFT de InternVL3.5 (unos 13.000 millones de tokens y 4,6 millones de instancias). El checkpoint liberado es el del paso 7000, equivalente a la epoca 0,7801. No se documentan fases de RLHF ni DPO, ni innovaciones de decodificacion como decodificacion especulativa o atencion lineal. Los registros de entrenamiento y la configuracion saneada del run estan publicados en el repositorio GitHub del proyecto.

## Capacidades

- Generacion de texto e imagen-a-texto conversacional (pipeline `image-text-to-text`).
- Descripcion y comprension de imagenes en un unico turno o en conversacion multi-turno.
- Razonamiento matematico sobre contenido visual (MathVista, MathVision, WeMath).
- Razonamiento logico multimodal (LogicVista).
- Comprension de graficos y tablas (ChartQA).
- Lectura de texto en imagenes y documentos (TextVQA, DocVQA, OCRBench).
- Capacidades multilingues limitadas a ingles y chino.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking, vision adicional o audio: no disponible.

## Casos de uso

- Extraccion de datos de documentos escaneados: con 82,6 en DocVQA y 76,6 en OCRBench, el modelo es adecuado para digitalizar facturas, formularios y albaranes convirtiendo el contenido en texto estructurado.
- Analisis de graficos en informes: su 71,7 en ChartQA permite responder preguntas sobre tendencias y valores en graficos de barras o lineas dentro de paneles de analitica.
- Asistencia educativa en matematicas visuales: con 43,9 en MathVista puede resolver problemas de geometria o algebra presentados como imagen, util en plataformas de tutoria.
- Moderacion y descripcion automatica de imagenes en catalogos: generar descripciones y etiquetas para inventarios de producto en ingles o chino.
- Prototipado de asistentes visuales en local: al ser un VLM de 1B parametros con licencia Apache-2.0, sirve para validar pipelines de vision-lenguaje antes de escalar a modelos mayores.
- Investigacion sobre escalado de computo multimodal: como baseline `P_v=1, P_l=1`, permite reproducir y comparar los resultados de la rejilla ParVL frente a configuraciones con mas ramas.
- Lectura de capturas de pantalla y texto en imagenes: integrable en herramientas de accesibilidad o automatizacion de interfaces.

## Benchmarks y rendimiento

Resultados obtenidos con VLMEvalKit bajo el protocolo de nueve benchmarks del articulo:

| Benchmark | Puntuacion |
|---|---:|
| MMMU | 40,3 |
| MathVista | 43,9 |
| MathVision | 21,1 |
| LogicVista | 27,3 |
| WeMath | 11,6 |
| ChartQA | 71,7 |
| TextVQA | 71,4 |
| DocVQA | 82,6 |
| OCRBench | 76,6 |

| Agregado | Puntuacion |
|---|---:|
| General | 40,3 |
| Math | 26,0 |
| OCR | 75,6 |
| All | 49,6 |

No se han publicado resultados comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica, entre 4 y 6 GB para imagenes de resolucion moderada.
- En cuantizacion de 8 bits cabria en torno a 1,1 GB de pesos; en 4 bits, unos 0,6 GB (estimaciones teoricas, no verificadas para este checkpoint).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM en BF16.
- Opciones de despliegue: transformers (referencia con PyTorch 2.6 y Transformers 4.55.0), script `scripts/chat.py` del repositorio ParVL. Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---|---|---|---|
| ParVL-1B-Pv1-Pl1 | 1,06B | no disponible | Apache-2.0 | en, zh | Baseline de la suite ParVL; 49,6 en promedio de nueve benchmarks |
| InternVL3_5-1B-Pretrained | ~1B | no disponible | no disponible | en, zh | Modelo base sin SFT; referencia directa |
| Otros VLM de ~1B (p. ej. Qwen2.5-VL-3B, SmolVLM) | 2-3B | no disponible | variable | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Puede alucinar contenido visual o textual, especialmente en imagenes ambiguas o de baja calidad.
- Hereda sesgos del modelo base InternVL3.5 y de los datos de SFT utilizados.
- Puede generar respuestas inseguras o incorrectas; no ha sido validado para decisiones de alto impacto.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- El rendimiento en matematicas es bajo (11,6 en WeMath, 21,1 en MathVision), por lo que no es fiable para tareas matematicas complejas.
- Los benchmarks son especificos del protocolo de evaluacion reportado y pueden no transferirse a otros entornos.
- Aunque la licencia es Apache-2.0, el modelo deriva de InternVL3.5 e incluye componentes de Qwen3; conviene revisar el archivo LICENSE para obligaciones de atribucion.
- El checkpoint corresponde al paso 7000 de una epoca, no al final del entrenamiento, lo que puede afectar a la estabilidad de las respuestas.
- No se documenta soporte de tool calling ni de agentes, por lo que no deberia asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YangYangGirl/ParVL-1B-Pv1-Pl1
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-1B-Pretrained
- Repositorio ParVL: https://github.com/YangYangGirl/ParVL
- Registros de entrenamiento: https://github.com/YangYangGirl/ParVL/tree/main/training_logs/ParVL-1B-Pv1-Pl1/
- VLMEvalKit: https://github.com/open-compass/VLMEvalKit
