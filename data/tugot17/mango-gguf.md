# tugot17/mango-gguf

## Resumen

Mango GGUF es una cuantizacion en formato GGUF del modelo LiquidAI/LFM2.5-VL-3B, publicada por el usuario tugot17 en Hugging Face. Se trata, por tanto, de una conversion de pesos de un modelo multimodal de la familia LFM2.5 de Liquid AI, orientada a su ejecucion en entornos con llama.cpp y derivados (Ollama, LM Studio, etc.). El repositorio tiene un tamano de 1,7 GB y declara 279.468.801 parametros en el tensor de safetensors asociado, un dato que conviene contrastar con la denominacion "3B" del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta una de las pocas cuantizaciones disponibles de un modelo vision-lenguaje de Liquid AI en formato GGUF, lo que facilita su despliegue local; por otro, advierte de que el acceso esta restringido (gated) y de que la licencia es "other", condiciones que deben revisarse antes de cualquier uso en produccion. La informacion publica del repositorio es muy escasa: no consta pipeline declarado, no se listan idiomas soportados y no hay descargas ni valoraciones registradas en el momento de la consulta.

Dado que el modelo base es LiquidAI/LFM2.5-VL-3B, las capacidades descritas a continuacion se infieren de la denominacion del modelo base y de la naturaleza de las cuantizaciones GGUF; los detalles especificos de arquitectura, entrenamiento y rendimiento del modelo original no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM2.5-VL-3B; arquitectura del base no detallada en la informacion) |
| Parametros totales | 279.468.801 (dato de safetensors del repo); el base se denomina "3B" |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no listadas en la informacion) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base LiquidAI/LFM2.5-VL-3B en los datos proporcionados. Por la nomenclatura "VL" del modelo base cabe esperar un modelo vision-lenguaje, pero no se detalla si emplea un transformer denso, una arquitectura hibrida o un esquema de mezcla de expertos. Tampoco consta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Respecto a esta publicacion concreta, se trata de una conversion de pesos al formato GGUF, no de un entrenamiento nuevo. El repositorio declara la relacion base_model:LiquidAI/LFM2.5-VL-3B y base_model:quantized:LiquidAI/LFM2.5-VL-3B, lo que confirma que el contenido son pesos cuantizados del modelo original. No se documentan en la informacion disponible innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica un uso previsto de dialogo multi-turno.
- Procesamiento vision-lenguaje: la denominacion "VL" del modelo base sugiere capacidad de entrada de imagenes junto con texto; el detalle concreto no esta disponible.
- Compatibilidad con endpoints: el tag "endpoints_compatible" indica que el artefacto esta pensado para servirse mediante endpoints compatibles con el formato GGUF.
- Ejecucion local: al estar en GGUF, es apto para motores de inferencia locales como llama.cpp y sus derivados.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se listan idiomas).
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Prototipado local de asistentes conversacionales: al estar en GGUF y ocupar 1,7 GB, el modelo puede cargarse en un portatil con GPU consumer para probar flujos de dialogo antes de pasar a un modelo mayor o a un servicio en la nube.
- Experimentacion con modelos vision-lenguaje en estaciones de trabajo: si el modelo base conserva la entrada de imagenes, sirve para validar pipelines de descripcion de imagenes o respuesta a preguntas sobre documentos escaneados en un entorno controlado.
- Despliegue en entornos sin conectividad: el formato GGUF permite ejecutar el modelo en maquinas aisladas, util para pruebas de concepto en instalaciones con requisitos de confidencialidad.
- Integracion en aplicaciones de escritorio con llama.cpp: el artefacto puede incrustarse en herramientas de escritorio que ya usan la API de llama.cpp, anadiendo un modelo conversacional pequeno sin dependencias de red.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad frente al modelo base LiquidAI/LFM2.5-VL-3B en tareas de generacion y vision, dentro de un banco de pruebas interno.
- Base para fine-tuning o adaptadores posteriores: los pesos GGUF no son el formato ideal para entrenamiento, pero permiten validar rapidamente el comportamiento del modelo antes de invertir en adaptadores sobre el modelo original en safetensors.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con un repositorio de 1,7 GB, la cuantizacion cabe holgadamente en GPUs con 4-6 GB de VRAM; el consumo exacto depende de la variante GGUF concreta y de la longitud de contexto.
- GPU recomendadas: cualquier GPU consumer reciente (RTX 3060, RTX 4060, RTX 4090) es suficiente para un modelo de este tamano; en entornos profesionales, A100 o H100 no son necesarias y resultarian sobredimensionadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 6 GB o mas; tambien puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; el tag "endpoints_compatible" sugiere soporte para endpoints de inferencia estandar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mango GGUF (esta ficha) | 279.468.801 (safetensors del repo) | no disponible | GGUF | other | Gated |
| LiquidAI/LFM2.5-VL-3B (base) | ~3B (denominacion) | no disponible | safetensors | no disponible | no disponible |
| Otras cuantizaciones GGUF de modelos VL de ~3B | no disponible | no disponible | GGUF | variable | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y exige aceptar condiciones en Hugging Face antes de la descarga; conviene revisar dichas condiciones antes de integrarlo en cualquier flujo automatizado.
- Licencia "other": no es una licencia estandar (Apache 2.0, MIT, etc.); es imprescindible leer los terminos del modelo base y del repositorio antes de un uso comercial.
- Perdida de calidad por cuantizacion: al ser una conversion GGUF, es esperable una degradacion respecto al modelo original en tareas sensibles, especialmente en razonamiento y vision; no se han publicado mediciones al respecto.
- Discrepancia de parametros: el dato de safetensors (279 millones) no coincide con la denominacion "3B" del modelo base; conviene verificar que variante GGUF se esta descargando y su tamano real.
- Idiomas no declarados: no se listan idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.
- Riesgo de alucinacion: no hay informacion sobre evaluaciones de fidelidad; en modelos pequenos el riesgo de alucinacion suele ser mayor, por lo que se recomienda validacion humana en produccion.
- Sesgos: no disponible; no se documentan evaluaciones de sesgo.
- Mantenimiento: el repositorio tiene cero descargas y cero valoraciones en el momento de la consulta, lo que reduce la evidencia de uso real y de soporte de la comunidad.
- Capacidades de vision no confirmadas en la cuantizacion: aunque el modelo base es VL, no se detalla si la conversion GGUF conserva el proyector visual ni como se gestiona en llama.cpp.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tugot17/mango-gguf
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-VL-3B
