# snow884/forbidden-peach-harley-quinn

## Resumen

Forbidden Peach Harley Quinn es un adaptador LoRA de personaje entrenado para el modelo de generacion de video texto-a-video Wan-AI/Wan2.2-T2V-A14B. Lo publica el usuario snow884 en Hugging Face y esta orientado a la generacion de clips de video con la estetica y el personaje de Harley Quinn en un contexto carcelario, segun la propia model card. Se trata, por tanto, de un modelo de difusion para video y no de un modelo de lenguaje: no genera texto, codigo ni razonamiento.

El adaptador se distribuye como un repositorio de 0,6 GB que incluye los ficheros correspondientes a los dos expertos de ruido de Wan 2.2 (low-noise y high-noise), un retrato de referencia y el video fuente empleado en el entrenamiento. La activacion del personaje se controla mediante la palabra clave (trigger) `fpchr0harleyquin`.

Su relevancia es acotada: es un LoRA de nicho, con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia "other" y sin documentacion tecnica sobre dataset, hiperparametros o evaluacion. Resulta util unicamente para quien ya trabaje con Wan 2.2 T2V y necesite reproducir ese personaje concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre Wan-AI/Wan2.2-T2V-A14B, modelo de difusion texto-a-video con dos expertos de ruido |
| Parametros totales | no disponible (el repo ocupa 0,6 GB, pero no se detalla el numero de parametros del adaptador) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica: modelo de generacion de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el prompt de texto depende del modelo base Wan 2.2) |
| Licencia | other |
| Formato de pesos | no disponible (ficheros de adaptador LoRA para Wan 2.2; no se especifica el formato exacto) |

## Arquitectura y entrenamiento

El artefacto es un LoRA de personaje, es decir, un conjunto de matrices de bajo rango que se acoplan a las capas del modelo base Wan-AI/Wan2.2-T2V-A14B sin modificar sus pesos originales. Wan 2.2 T2V A14B es un modelo de difusion texto-a-video de aproximadamente 14.000 millones de parametros que emplea una arquitectura de dos expertos de ruido (high-noise y low-noise); coherentemente, el repositorio incluye ficheros para ambos expertos.

No se dispone de informacion sobre el numero de pasos de entrenamiento, el tamano del dataset, la resolucion o duracion de los clips de entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas de regularizacion. La model card solo indica que el LoRA fue entrenado en la plataforma Forbidden Peach y que el repositorio contiene un retrato y el video fuente. La activacion del concepto se realiza mediante el token disparador `fpchr0harleyquin` incluido en el prompt.

## Capacidades

- Generacion de video texto-a-video condicionada a un personaje concreto (Harley Quinn) mediante el trigger `fpchr0harleyquin`.
- Compatibilidad con el flujo de inferencia de Wan 2.2 T2V A14B, incluyendo sus dos expertos de ruido.
- Reproduccion de una estetica y un contexto especificos (escena carcelaria) aprendidos del material de entrenamiento.
- No soporta generacion de texto, codigo, matematicas, vision por imagen ni razonamiento.
- No dispone de tool calling, soporte de agentes ni modo de razonamiento.
- Capacidades multilingues: no disponibles; dependen exclusivamente del codificador de texto del modelo base.

## Casos de uso

- Produccion de clips de fans o contenido creativo con el personaje Harley Quinn: el LoRA permite invocar el personaje con el trigger `fpchr0harleyquin` dentro de prompts de Wan 2.2 sin reentrenar el modelo base.
- Prototipado de escenas para cortometrajes o animaticos: se pueden generar planos de prueba con una estetica concreta antes de pasar a produccion con herramientas de mayor coste.
- Investigacion sobre personalizacion de modelos de difusion de video: el adaptador sirve como caso de estudio de LoRA aplicado a un modelo de dos expertos de ruido.
- Creacion de material para redes sociales de tematica superheroica: clips cortos generados a partir de prompts de texto con el personaje ya fijado.
- Pruebas de consistencia de personaje entre planos: al estar el concepto encapsulado en un LoRA, se puede comparar la fidelidad del personaje variando solo el prompt de escena.
- Experimentacion con mezcla de LoRAs: al ser un adaptador de bajo rango, puede combinarse con otros LoRAs de estilo para Wan 2.2, siempre que la licencia del modelo base lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en si ocupa 0,6 GB, pero la inferencia requiere cargar el modelo base Wan-AI/Wan2.2-T2V-A14B completo (aproximadamente 14.000 millones de parametros), por lo que la VRAM necesaria la determina el modelo base y no el LoRA.
- VRAM estimada para el modelo base: no disponible en la informacion proporcionada; por el tamano del modelo, se requiere una GPU de gama alta o profesional.
- GPU recomendadas: no disponible; por el tamano del modelo base son previsibles GPU de datacenter (A100, H100) o GPUs consumer de gama alta con cuantizacion, pero no hay datos confirmados en la ficha.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible; el adaptador esta pensado para el ecosistema de Wan 2.2 y no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (herramientas, por otra parte, orientadas a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros LoRAs de personaje para Wan 2.2 ni metricas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos, por lo que el uso comercial no esta claro y requiere consultar la licencia del modelo base Wan-AI/Wan2.2-T2V-A14B y las condiciones de la plataforma Forbidden Peach.
- Sin documentacion tecnica: no se especifican hiperparametros, dataset, resolucion de entrenamiento ni pasos, lo que dificulta reproducir o evaluar el adaptador.
- Riesgo de sobreajuste al material de entrenamiento: al ser un LoRA de personaje entrenado con un unico video fuente y un retrato, es previsible que las poses y escenas se parezcan a las del material original.
- Dependencia total del modelo base: el LoRA no funciona sin Wan 2.2 T2V A14B y hereda sus limitaciones de calidad, duracion de clip y consumo de recursos.
- Sin datos de sesgo ni de evaluacion de seguridad; el contexto carcelario del personaje puede no ser adecuado para todos los publicos.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso ni de validacion por parte de la comunidad.
- No se dispone de informacion sobre idiomas soportados en los prompts.

## Enlaces

- Hugging Face: https://huggingface.co/snow884/forbidden-peach-harley-quinn
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
- Pagina del LoRA en Forbidden Peach: https://forbiddenpeach.adamland.net/browse/loras/12fff961-ed3c-49ec-8ddc-a99d4a2eed13
- Video fuente: https://forbiddenpeach.adamland.net/browse/v/8a285c83-4f0b-43dd-b0b4-31c3c32cf1f8
- Plataforma Forbidden Peach: https://forbiddenpeach.adamland.net
