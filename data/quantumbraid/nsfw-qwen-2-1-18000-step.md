# Quantumbraid/nsfw.qwen.2.1.18000.step

## Resumen

`Quantumbraid/nsfw.qwen.2.1.18000.step` es un LoRA de generacion de imagen texto-a-imagen (pipeline `text-to-image`) entrenado sobre el modelo base `Qwen/Qwen-Image-2.1`. Lo publica el usuario Quantumbraid en Hugging Face y su funcion es anadir capacidad de generacion de contenido para adultos (NSFW) sin censura al modelo base, incluyendo representacion de mujeres cis, hombres y mujeres trans (mtf).

El autor indica que se trata de su primera ejecucion de entrenamiento "importante" (18.000 pasos) y que tiene previsto refinarlo en semanas posteriores. El repositorio ocupa 2,7 GB y esta marcado con las etiquetas `not-for-all-audiences`, `uncensored`, `nsfw`, `lora` y `qwen2.3`. La ficha se limita a documentar sus caracteristicas tecnicas y de disponibilidad; no se evalua ni se recomienda el contenido que genera.

La relevancia de esta ficha es acotada: se trata de un adaptador comunitario de nicho, con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada utilizable y sin datos de evaluacion. Sirve, sobre todo, como ejemplo de LoRA especializado sobre un modelo de difusion de Qwen y como advertencia sobre los riesgos de usar adaptadores sin licencia clara en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base `Qwen/Qwen-Image-2.1`; arquitectura del base no disponible |
| Parametros totales | No disponible (adaptador LoRA; el repo pesa 2,7 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible (la model card indica "suspended, damn cops :P", sin licencia formal) |
| Formato de pesos | No disponible (repo de 2,7 GB; presumiblemente safetensors de LoRA, sin confirmar) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: se aplica sobre `Qwen/Qwen-Image-2.1` y hereda de este la arquitectura de generacion texto-a-imagen. El autor no documenta el rango del LoRA, las capas objetivo, la tasa de aprendizaje, el tamano de lote ni el hardware de entrenamiento.

Segun la model card, el entrenamiento duro 18.000 pasos y empleo un "metodo curricular" (curriculum learning). El autor senala como principal dificultad tecnica separar la representacion de mujeres trans de la de mujeres cis, y afirma que el adaptador es capaz de distinguirlas si se usan prompts como "transgender female" o "trans woman". No se especifican el dataset, su composicion, su procedencia ni si hubo filtrado o revision de derechos de imagen. Tampoco se documenta ningun proceso de RLHF, DPO o ajuste por preferencias.

## Capacidades

- Generacion de imagenes texto-a-imagen condicionada por prompt, heredada del modelo base `Qwen/Qwen-Image-2.1`.
- Especializacion en contenido para adultos sin censura: mujeres cis, hombres y mujeres trans (mtf).
- Diferenciacion entre mujeres cis y mujeres trans mediante variantes de prompt ("transgender female", "trans woman" y similares).
- Idioma de los prompts: ingles, segun la model card.
- No se documentan capacidades de edicion de imagen, inpainting, control por pose, tool calling, razonamiento multi-paso ni modo de pensamiento; al ser un LoRA de difusion, no aplican las capacidades de un modelo de lenguaje.

## Casos de uso

- Generacion de imagenes para adultos en entornos controlados: el adaptador se carga sobre `Qwen/Qwen-Image-2.1` para producir ilustraciones o renderizados no censurados con prompts en ingles, siempre que el operador verifique la mayoria de edad de los sujetos y cumpla la normativa aplicable.
- Estudio de diversidad de representacion: investigacion sobre sesgos y representacion de personas trans en modelos de difusion, comparando salidas del base frente al LoRA con prompts equivalentes.
- Evaluacion de seguridad de adaptadores: analisis de como un LoRA comunitario sin licencia puede alterar el comportamiento de rechazo del modelo base, util para equipos de moderacion y red teaming.
- Prototipado artistico con estetica concreta: el LoRA actua como estilo o dominio especializado; artistas pueden combinarlo con el base para explorar una direccion visual determinada en un entorno local.
- Docencia sobre LoRA y difusion: ejemplo practico de adaptador de bajo rango entrenado durante 18.000 pasos con curriculum learning, util para explicar el flujo de entrenamiento y carga de adaptadores.
- Integracion en pipelines de generacion por lotes: al ser un LoRA, se puede cargar y descargar dinamicamente en un servidor de inferencia (por ejemplo, un backend de difusion con soporte de adaptadores) para alternar entre el base y la variante especializada sin duplicar el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas (FID, CLIP score, evaluaciones de alineacion prompt-imagen ni comparativas con otros LoRA).

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa. El adaptador pesa 2,7 GB en disco; el consumo real lo determina el modelo base `Qwen/Qwen-Image-2.1`, cuyos requisitos no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible. Para modelos de difusion de imagen de este tipo suele requerirse una GPU con al menos 12-16 GB de VRAM en cuantizacion, pero no hay dato confirmado para este base.
- Cabe en GPU de consumo: no confirmado; depende enteramente del modelo base.
- Opciones de despliegue: no documentadas por el autor. Al ser un LoRA, requiere un runtime de difusion compatible con adaptadores y con el formato del base; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos de lenguaje, no aplicables aqui).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada adaptadores LoRA comparables sobre `Qwen/Qwen-Image-2.1` ni datos de rendimiento de alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Quantumbraid/nsfw.qwen.2.1.18000.step` | No disponible (LoRA, 2,7 GB) | No disponible | Sin datos | No disponible | Hugging Face, 0 descargas |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado para generar material NSFW; su uso exige verificacion de mayoria de edad de los sujetos representados y cumplimiento de la legislacion sobre contenido sexual en la jurisdiccion del operador.
- Licencia inexistente o suspendida: la model card indica "suspended, damn cops :P". Sin una licencia explicita no hay autorizacion clara de uso comercial, redistribucion ni modificacion; en produccion debe tratarse como no licenciado.
- Herencia de licencia del base: al ser un LoRA sobre `Qwen/Qwen-Image-2.1`, las condiciones del modelo base se aplican igualmente; deben revisarse por separado.
- Sin datos de evaluacion: no hay benchmarks ni evaluacion cualitativa sistematica; el autor describe el entrenamiento como una primera iteracion a refinar.
- Riesgo de alucinacion y artefactos: como todo modelo de difusion, puede producir anatomias incorrectas, artefactos y prompts mal interpretados; no hay informacion sobre tasas de fallo.
- Sesgos: el entrenamiento se centra en categorias concretas (mujeres cis, hombres, mujeres trans) y no documenta cobertura de otras identidades, edades, etnias o contextos; es probable un sesgo hacia la estetica del dataset no publicado.
- Idioma: prompts en ingles unicamente segun la model card; el rendimiento con prompts en castellano no esta documentado.
- Reputacion y trazabilidad: 0 descargas y 0 likes, autor unico sin documentacion de dataset ni de procedencia de las imagenes de entrenamiento; riesgo de derechos de imagen no verificados.
- Etiquetado: el repositorio esta marcado `not-for-all-audiences`, lo que implica que no debe mostrarse ni distribuirse a publico general.
- Sin soporte de produccion: no hay garantias de mantenimiento, versionado ni correccion de errores.

## Enlaces

- Hugging Face: https://huggingface.co/Quantumbraid/nsfw.qwen.2.1.18000.step
- Modelo base: https://huggingface.co/Qwen/Qwen-Image-2.1
- Imagenes de ejemplo en la model card: alojadas en `cdn-uploads.huggingface.co` (enlaces incluidos en el README del repositorio)
