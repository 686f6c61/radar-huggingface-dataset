# wangzhen-w/PanoVLN_realworld

## Resumen

PanoVLN es una política de navegación visión-lenguaje (Vision-and-Language Navigation, VLN) que sigue instrucciones en lenguaje natural a partir de observaciones RGB panorámicas de 360 grados. Lo desarrolla el autor wangzhen-w y combina un backbone Qwen3.5-4B con características geométricas extraídas por PanoVGGT para predecir secuencias de 18 acciones. El modelo se publica en Hugging Face con la etiqueta de pipeline image-text-to-text y está pensado para el ámbito de la robótica y la navegación autónoma en interiores.

El modelo resuelve el problema de traducir instrucciones verbales ("ve a la cocina y gira a la izquierda tras el sofá") en trayectorias de acción ejecutables por un agente, usando como entrada una imagen panorámica equirectangular en lugar de una vista en primera persona limitada. La incorporación de rasgos geométricos de PanoVGGT busca compensar la distorsión inherente a las proyecciones 360 grados y mejorar la comprensión espacial.

Con casi 6.000 millones de parámetros totales (5.977.992.192 según los safetensors) y un repositorio de 12 GB, es un modelo de tamaño medio que requiere GPU dedicada para inferencia. Su relevancia actual radica en la creciente demanda de agentes embodied capaces de operar con percepción omnidireccional en entornos reales, un área donde los modelos puramente basados en texto no bastan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone Qwen3.5-4B + extractor de geometria PanoVGGT) para vision-and-language navigation |
| Parametros totales | 5.977.992.192 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | matterport-academic-use (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PanoVLN es una política de navegación que acopla un modelo de lenguaje multimodal Qwen3.5-4B con un módulo de extracción de geometría denominado PanoVGGT. La entrada es una observación RGB panorámica de 360 grados y una instrucción en lenguaje natural; la salida es una secuencia de 18 acciones que el agente debe ejecutar. La integración de características geométricas sugiere que el modelo no se limita a un enfoque puramente visual-lingüístico, sino que incorpora información de estructura 3D para razonar sobre la disposición del espacio.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El nombre del repositorio ("realworld") apunta a un ajuste orientado a entornos reales, pero no se especifican los conjuntos de datos empleados ni la metodología de recogida de datos.

## Capacidades

- Navegación guiada por instrucciones en lenguaje natural a partir de imágenes panorámicas RGB de 360 grados.
- Predicción de secuencias de 18 acciones discretas para el control del agente.
- Comprensión espacial asistida por características geométricas de PanoVGGT.
- Procesamiento de entrada image-text-to-text (visión y lenguaje combinados).
- Razonamiento multi-paso implícito en la planificación de trayectorias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta modo thinking ni capacidades de audio.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Navegación de robots de servicio en interiores: el modelo recibe una instrucción como "lleva el paquete a la sala de reuniones" y una panorámica 360 grados del entorno, y genera la secuencia de acciones para desplazarse, aprovechando la percepción omnidireccional para evitar puntos ciegos.
- Asistencia a personas con discapacidad visual: un agente montado en un dispositivo móvil podría interpretar instrucciones verbales del usuario y planificar el recorrido en espacios como hospitales o centros comerciales.
- Automatización de inspecciones en instalaciones: un robot equipado con cámara panorámica recibe instrucciones de ruta ("inspecciona el pasillo este y vuelve") y PanoVLN genera la trayectoria, útil en plantas industriales donde la geometría importa.
- Simulación y entrenamiento de agentes embodied: el modelo puede integrarse en entornos simulados para generar trayectorias de referencia y evaluar políticas de navegación antes de desplegarlas en hardware real.
- Investigación en VLN panorámico: sirve como baseline reproducible para comparar estrategias de fusión de geometría y lenguaje en tareas de navegación con visión de 360 grados.
- Guiado en entornos museísticos o expositivos: un robot de acompañamiento interpreta instrucciones como "acompáñame a la sala de arte contemporáneo" y planifica el recorrido respetando la disposición del espacio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 12-14 GB en precisión FP16 para los 5.977.992.192 parámetros; en cuantización de 8 bits podría reducirse a unos 7-8 GB, aunque no se confirman cuantizaciones oficiales.
- GPU recomendadas: A100 40 GB, H100 o L40S para inferencia en FP16 con margen para el extractor de geometría y el procesamiento de imágenes panorámicas.
- GPU de consumo: una RTX 4090 (24 GB) debería poder alojar los pesos en FP16, aunque el procesamiento de panorámicas de alta resolución puede elevar el consumo de memoria.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama ni TGI, y la naturaleza multimodal con módulo geométrico probablemente requiera un pipeline personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información suficiente sobre modelos comparables de navegación panorámica visión-lenguaje en la documentación proporcionada. Los modelos VLN habituales (como variantes de VLN-CE o políticas basadas en LLM) no aparecen referenciados con datos numéricos en la información disponible, por lo que no es posible establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PanoVLN | 5.977.992.192 | no disponible | matterport-academic-use | Hugging Face |
| Alternativas VLN | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia matterport-academic-use restringe el uso a fines académicos según el acuerdo de Matterport; el uso comercial requiere revisión legal y probablemente una licencia adicional.
- El modelo está especializado en navegación y no es un LLM de propósito general; su uso fuera de tareas de VLN no está validado.
- No se documentan los sesgos del modelo ni la composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo geográfico o cultural.
- Riesgo de alucinación en la planificación de trayectorias: al ser una política de acción, errores en la interpretación de la instrucción pueden traducirse en movimientos incorrectos con consecuencias físicas en entornos reales.
- No se especifican los idiomas soportados; la instrucción en lenguas distintas del inglés podría degradar el rendimiento.
- La longitud de contexto no está documentada, lo que dificulta planificar instrucciones largas o conversaciones multi-turno.
- El repositorio tiene muy pocas descargas (19) y ningún like, lo que sugiere escasa validación comunitaria hasta la fecha.
- No se confirman cuantizaciones oficiales ni soporte en frameworks de despliegue estándar, lo que puede complicar la puesta en producción.

## Enlaces

- Hugging Face: https://huggingface.co/wangzhen-w/PanoVLN_realworld
- Paper: https://huggingface.co/papers/2609.34759
- Project page: https://wangzhen-w.github.io/PanoVLN/
- Código: https://github.com/wangzhen-w/PanoVLN
- Licencia: https://matterport.com/legal/matterport-end-user-license-agreement-academic-use-model-data
