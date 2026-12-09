# noumenon-labs/eunoia-it

## Resumen

Eunoia-it es un ajuste fino (fine-tuning) del modelo LiquidAI/LFM3-1.7B, desarrollado por el usuario noumenon-labs y publicado en Hugging Face. Se trata de un modelo de lenguaje de aproximadamente 1.700 millones de parametros que parte de la familia LFM3 de Liquid AI, una arquitectura disenada para ser eficiente en dispositivos de recursos limitados. El ajuste se ha realizado mediante SFT (supervised fine-tuning) utilizando la libreria TRL, lo que sugiere un entrenamiento orientado a instrucciones conversacionales.

La relevancia de este modelo reside en su caracter de experimento comunitario: un fine-tuning ligero sobre una base compacta, con un repositorio de solo 0,4 GB en formato safetensors, lo que indica pesos en precision reducida o un subconjunto del modelo. No obstante, la informacion publicada es muy escasa: no se documentan datos de entrenamiento, composicion del dataset, idiomas ni licencia, lo que limita seriamente su evaluacion para uso en produccion.

Al estar construido sobre LFM3-1.7B, hereda las caracteristicas arquitectonicas de la familia Liquid Foundation Models, pero el autor no aporta detalles sobre el proceso de ajuste mas alla de las versiones de framework empleadas. Cualquier evaluacion rigurosa requerira consultar la model card del modelo base y realizar pruebas propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM3-1.7B); detalles no disponibles |
| Parametros totales | ~1.700 millones (segun el modelo base) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "license" sin especificar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint LiquidAI/LFM3-1.7B, realizado con TRL 1.19.0, Transformers 5.20.2, PyTorch 2.11.0+cu130, Datasets 4.8.5 y Tokenizers 0.23.3. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas adicionales como DPO o RLHF. Tampoco se documenta la arquitectura interna mas alla de la herencia del modelo base; LFM3 es una familia de modelos compactos de Liquid AI, pero sus detalles tecnicos (tipo de atencion, innovaciones de eficiencia) no se reproducen en esta ficha porque no aparecen en la informacion proporcionada.

La unica innovacion documentada es el uso de TRL para SFT, lo que implica un pipeline estandar de ajuste por instrucciones. No hay informacion sobre decodificacion especulativa, atencion lineal ni otras optimizaciones.

## Capacidades

- Generacion de texto conversacional: el ejemplo de la model card muestra uso con `pipeline("text-generation")` en formato de chat con roles.
- Ajuste por instrucciones (SFT): orientado a seguir indicaciones del usuario en formato conversacional.
- Razonamiento y codigo: no documentado explicitamente; se desconoce si el ajuste cubre estas areas.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: al ser un modelo de 1,7B parametros y 0,4 GB de pesos, puede desplegarse en entornos de desarrollo para probar flujos de chat multi-turno antes de escalar a modelos mayores.
- Experimentacion academica con SFT: sirve como ejemplo reproducible de fine-tuning con TRL sobre una base compacta, util para estudiar el impacto del ajuste supervisado en modelos pequenos.
- Inferencia en dispositivos con recursos limitados: su tamano reducido permite ejecutarlo en CPU o GPUs de gama baja para tareas de generacion de texto sencillas, siempre que se validen sus respuestas.
- Generacion de texto creativo de baja latencia: para borradores, resumenes o respuestas cortas donde no se requiera precision critica.
- Base para fine-tunings posteriores: al estar ya ajustado por instrucciones, puede servir como punto de partida para especializaciones adicionales con TRL.
- Evaluacion comparativa de modelos pequenos: util en estudios que comparen el rendimiento de ajustes comunitarios frente al modelo base LiquidAI/LFM3-1.7B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en safetensors de 0,4 GB, la inferencia en fp16 requeriria aproximadamente 3,4 GB (1,7B x 2 bytes) mas overhead; en cuantizacion de 4 bits podria bajar a ~1 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU consumer con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) deberia poder ejecutarlo en fp16; en CPU es viable con llama.cpp si se generan pesos GGUF (no disponibles en el repo).
- Cabe en GPU consumer: si, previsiblemente en RTX 3060 o superiores.
- Opciones de despliegue: transformers (pipeline), TRL para reentrenamiento; vLLM, llama.cpp, Ollama o TGI no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| noumenon-labs/eunoia-it | ~1,7B | no disponible | no disponible | Hugging Face |
| LiquidAI/LFM3-1.7B (base) | ~1,7B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5B | 32K (segun model card publica) | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8K (segun model card publica) | Apache 2.0 | Hugging Face |

La comparativa se limita a parametros y disponibilidad, ya que no hay benchmarks publicados para eunoia-it. Frente a alternativas como Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct, eunoia-it carece de documentacion sobre contexto, licencia e idiomas, lo que lo hace menos adecuado para produccion sin validacion previa.

## Limitaciones y advertencias

- Ausencia total de documentacion sobre datos de entrenamiento, sesgos y composicion del dataset.
- Riesgo elevado de alucinacion al ser un modelo pequeno ajustado con SFT sin evaluacion publicada.
- Licencia no especificada: no se puede confirmar el uso comercial; la model card solo indica "license" sin terminos.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingueismo del modelo base.
- Longitud de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Sin benchmarks ni evaluaciones de seguridad: no recomendable para produccion sin pruebas propias.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad.
- El campo "licence: license" en la model card es un placeholder, no una licencia real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noumenon-labs/eunoia-it
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio TRL: https://github.com/huggingface/trl
