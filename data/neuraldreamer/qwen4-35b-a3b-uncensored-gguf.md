# NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF

## Resumen

NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF es un repositorio de pesos cuantizados en formato GGUF publicado por el usuario NeuralDreamer en Hugging Face. Por la nomenclatura del identificador, se trata de una variante "uncensored" (sin los ajustes de alineamiento habituales) de un hipotetico modelo Qwen4 con 35.000 millones de parametros totales y 3.000 millones de parametros activos, lo que sugiere una arquitectura de mezcla de expertos (MoE) con activacion dispersa.

La model card del autor es practicamente vacia: solo declara la licencia apache-2.0 y no incluye informacion sobre arquitectura, datos de entrenamiento, contexto, idiomas ni procedimiento de cuantizacion. El repositorio registra cero descargas y cero likes en el momento de la consulta, y no hay pipeline declarado.

Por tanto, esta ficha solo puede describir de forma fiable lo que el identificador y la licencia permiten inferir. Cualquier dato tecnico concreto (longitud de contexto, tipos de cuantizacion disponibles, composicion del dataset, resultados de evaluacion) debe considerarse no disponible y no debe asumirse a partir del nombre del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el identificador sugiere MoE, sin confirmar) |
| Parametros totales | 35B (segun el identificador, sin confirmar en la model card) |
| Parametros activos | 3B (segun el identificador, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio es GGUF, pero no se listan los niveles Q2_K, Q4_K_M, Q8_0, etc.) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No hay informacion publicada en la model card sobre la arquitectura interna del modelo. El sufijo "A3B" del identificador es la convencion habitual para indicar parametros activos en modelos de mezcla de expertos, de modo que cabria esperar un transformer con capas MoE y enrutamiento disperso, pero el autor no lo confirma ni detalla el numero de expertos, el tamano de cada uno ni la estrategia de enrutamiento.

Tampoco se documenta el proceso de entrenamiento: no se indica el volumen de tokens, la composicion del corpus, si hubo fases de ajuste supervisado, RLHF o DPO, ni que metodo se empleo para retirar el alineamiento de seguridad en la variante "uncensored". La unica informacion tecnica implicita es que los pesos se distribuyen en formato GGUF, lo que presupone una conversion y cuantizacion previas a partir de pesos originales no identificados en la ficha.

## Capacidades

- Generacion de texto y razonamiento: capacidad esperable en un modelo de esta familia, pero no verificada ni documentada por el autor.
- Generacion de codigo y matematicas: no disponible; el autor no publica evaluaciones ni ejemplos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no declara idiomas.
- Modo thinking o etiquetas think: no disponible.
- Vision o audio: no disponible; no se mencionan modalidades adicionales.
- Comportamiento "uncensored": el identificador sugiere que se han relajado las negativas de seguridad, pero no hay documentacion sobre el alcance ni el metodo.

## Casos de uso

- Inferencia local con llama.cpp u Ollama: al distribuirse en GGUF, el modelo esta pensado para ejecutarse en equipos de sobremesa con CPU y GPU consumer, aunque el tamano real de los ficheros no se especifica.
- Experimentacion en investigacion sobre alineamiento: una variante sin censura permite estudiar diferencias de comportamiento frente al modelo base, siempre que se disponga del base para comparar.
- Despliegue en entornos con requisitos de privacidad: la ejecucion local evita enviar datos a APIs externas, lo que encaja en escenarios con datos sensibles.
- Prototipado rapido de asistentes conversacionales: valido para pruebas internas donde la calidad no este certificada y se acepte el riesgo de respuestas no filtradas.
- Evaluacion comparativa de cuantizaciones: util para medir la perdida de calidad entre niveles de cuantizacion GGUF, si el repositorio incluye varios ficheros.
- Generacion de texto creativo sin restricciones de contenido: el caracter "uncensored" puede interesar en ficcion o guiones, asumiendo la responsabilidad editorial y legal del resultado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision. Como referencia orientativa, un modelo de 35B en GGUF ocupa aproximadamente 20 GB en cuantizacion de 4 bits y unos 35 GB en 8 bits, pero el repositorio no confirma el tamano de los ficheros ni los niveles ofrecidos.
- GPU recomendadas: no disponible. Para un 35B cuantizado a 4 bits, una RTX 4090 (24 GB) podria ser suficiente si el reparto de capas encaja, pero no hay confirmacion del autor.
- GPU consumer: probablemente viable en tarjetas con 24 GB o mas en cuantizaciones bajas, sujeto a verificacion del tamano real de los ficheros.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros runners compatibles con GGUF. vLLM y TGI no consumen GGUF de forma nativa sin conversion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF | 35B (segun identificador) | no disponible | apache-2.0 | GGUF en HF, 0 descargas |
| Qwen2.5-32B-Instruct | 32B denso | 128K | apache-2.0 | Ampliamente disponible |
| Mixtral-8x7B-Instruct | 46,7B totales / 12,9B activos | 32K | apache-2.0 | Ampliamente disponible |
| DeepSeek-V2-Lite | 15,7B totales / 2,4B activos | 32K | licencia propia | Ampliamente disponible |

La comparativa es orientativa: no existen datos publicados del modelo de NeuralDreamer que permitan contrastar rendimiento, contexto ni calidad frente a estas alternativas.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion verificable sobre arquitectura, entrenamiento, contexto ni evaluaciones.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Variante "uncensored": puede producir contenido no filtrado, ofensivo o inseguro; requiere moderacion externa en cualquier despliegue orientado al publico.
- Riesgo elevado de alucinacion: sin datos de evaluacion no puede acotarse la fiabilidad factual.
- Procedencia incierta: no se identifica el modelo base original ni se confirma que la cuantizacion se haya validado.
- Licencia apache-2.0 declarada, pero al no conocerse el modelo de origen no puede confirmarse que esa licencia sea aplicable a los pesos derivados.
- Idiomas y contexto desconocidos: no apto para produccion sin una evaluacion previa propia.
- Fecha de publicacion futura en los metadatos (2026-12-08): inconsistencia que conviene verificar antes de confiar en el repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NeuralDreamer/Qwen4-35B-A3B-Uncensored-GGUF
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
