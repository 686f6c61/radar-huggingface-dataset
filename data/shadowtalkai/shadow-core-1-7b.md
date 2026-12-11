# shadowtalkai/Shadow-Core-1.7B

## Resumen

Shadow-Core-1.7B es un modelo de lenguaje publicado en Hugging Face por el usuario shadowtalkai bajo licencia Apache 2.0. El identificador indica un tamano de aproximadamente 1.700 millones de parametros, lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en hardware de consumo. La fecha de creacion del repositorio es el 11 de diciembre de 2026.

La informacion publica disponible es minima: la model card unicamente declara la licencia Apache 2.0 y no incluye descripcion del modelo, arquitectura, datos de entrenamiento, idiomas ni resultados de evaluacion. El repositorio no registra descargas ni interacciones, lo que sugiere una publicacion reciente o sin difusion.

Por tanto, esta ficha se limita a documentar los datos verificables (identificador, licencia, fecha y tamano inferido del nombre) y marca explicitamente como "no disponible" todo aquello que el autor no ha hecho publico. Cualquier evaluacion de capacidades reales requeriria acceso a los pesos y a una model card completa, que en el momento de redactar esta ficha no existen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | aproximadamente 1.700 millones (inferido del identificador; no confirmado por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. El autor no especifica si se trata de un transformer decoder-only, un modelo MoE, una arquitectura hibrida con capas de atencion lineal o cualquier otra variante. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o modos de razonamiento extendido.

El unico dato estructural disponible es el tamano aproximado de 1.700 millones de parametros, deducido del nombre del repositorio, que lo encuadra en la familia de modelos pequenos comparables a Qwen2.5-1.5B, Llama 3.2-1B o Gemma 2-2B, aunque sin confirmacion oficial por parte del autor.

## Capacidades

- No se han documentado capacidades especificas en la model card.
- Se desconoce si soporta generacion de texto general, razonamiento, codigo o matematicas.
- No hay informacion sobre soporte de tool calling o function calling.
- No hay informacion sobre uso en agentes o razonamiento multi-paso.
- No se especifican los idiomas soportados ni el rendimiento multilingue.
- No se indica la existencia de modo de razonamiento extendido, vision, audio ni otras capacidades especiales.

## Casos de uso

Dado que no se han publicado especificaciones ni evaluaciones, los siguientes casos son hipoteticos y estan condicionados a que el modelo funcione segun lo esperable para su tamano:

- Prototipado rapido en local: un modelo de aproximadamente 1.700 millones de parametros puede ejecutarse en GPU de consumo para experimentar con pipelines de generacion de texto antes de escalar a modelos mayores.
- Clasificacion y extraccion de informacion: tareas de etiquetado de texto, analisis de sentimiento o extraccion de entidades en entornos con requisitos de privacidad, siempre que se valide su calidad previamente.
- Generacion asistida en entornos con recursos limitados: despliegue en portatiles o dispositivos edge con cuantizacion, si el autor publica pesos en formatos compatibles como GGUF.
- Fine-tuning especifico de dominio: su tamano reducido permite ajuste fino con presupuestos de computo modestos, por ejemplo en LoRA sobre datasets propios.
- Base para experimentacion academica: util como punto de partida para estudios comparativos de modelos pequenos, dada su licencia permisiva.
- Integracion en aplicaciones de bajo coste: tareas de resumen o reescritura de textos cortos donde la latencia y el coste por token sean prioritarios sobre la calidad maxima.

En todos los casos, la ausencia de benchmarks y de model card hace imprescindible una evaluacion propia antes de cualquier uso en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no confirmada por el autor. Como referencia orientativa para un modelo de aproximadamente 1.700 millones de parametros, en FP16 requeriria del orden de 3,4 GB solo para pesos, y en cuantizacion de 4 bits alrededor de 1 GB, sin contar cache KV ni overhead del runtime.
- GPU recomendadas: no disponibles. Por tamano, cabria esperar funcionamiento en GPUs de consumo como RTX 3060, RTX 4060 o superiores, pero no hay confirmacion.
- Cabe en GPU de consumo: probablemente si, segun el tamano, pero sin datos oficiales.
- Opciones de despliegue: no disponibles. No se indica compatibilidad con vLLM, llama.cpp, Ollama, TGI ni otros runtimes, ni se especifican formatos de pesos publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

La comparacion se basa unicamente en el tamano nominal, ya que no hay datos de rendimiento del modelo evaluado.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Shadow-Core-1.7B | aproximadamente 1,7B (inferido) | no disponible | Apache 2.0 | Hugging Face, sin descargas registradas |
| Qwen2.5-1.5B | 1,5B | 32.768 tokens | Apache 2.0 | Ampliamente disponible y documentado |
| Llama 3.2-1B | 1,2B | 128.000 tokens | Llama 3.2 Community License | Ampliamente disponible |
| Gemma 2-2B | 2,6B | 8.192 tokens | Gemma Terms of Use | Ampliamente disponible |

No es posible comparar rendimiento porque Shadow-Core-1.7B no publica benchmarks.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre arquitectura, entrenamiento, datos ni evaluaciones, lo que impide validar el modelo tecnicamente.
- Riesgo de sesgos y alucinaciones desconocido: al no documentarse el dataset de entrenamiento, no se pueden anticipar sesgos ni la fiabilidad factual.
- Idiomas no especificados: se desconoce si el modelo tiene competencia multilingue o esta limitado al ingles u otros idiomas.
- Contexto desconocido: sin dato de ventana de contexto, no se pueden planificar aplicaciones que requieran documentos largos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo al no existir garantias ni documentacion del autor.
- Repositorio sin actividad: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento o soporte por parte del autor.
- No apto para produccion sin evaluacion previa: cualquier despliegue deberia ir precedido de pruebas propias de calidad, seguridad y sesgo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadowtalkai/Shadow-Core-1.7B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
