# thebitfootco/gerald-ruby

## Resumen

gerald/ruby (identificado en el Hub como `thebitfootco/gerald-ruby`) es un modelo de autocompletado de codigo para Ruby y Ruby on Rails, ajustado por The Bitfoot Company para su producto Gerald. Se distribuye como un unico GGUF cuantizado en Q4_K_M de 4,68 GB y se ejecuta en local con llama.cpp, sin cuenta ni servicio en la nube. Pertenece a la familia Qwen2.5-Coder-7B de Alibaba (7.615.616.512 parametros) y ha sido reentrenado especificamente para completar la linea en curso a partir del codigo anterior y posterior al cursor (fill-in-the-middle).

La propuesta es concreta: sustituir el autocompletado generico de un asistente tipo chat por un modelo pequeno que cabe en GPU de consumo y que utiliza un encabezado de prompt propio (`# Work order`, `# Evidence`) junto con los tokens FIM `fim_suffix`, `fim_prefix` y `fim_middle`. El modelo usa una ventana de contexto de 4.096 tokens en el uso declarado por el autor y decodificacion voraz limitada a 64 tokens o al primer salto de linea.

Es relevante ahora porque demuestra un caso de uso muy acotado con evidencia reproducible: sobre 1.093 lineas de bibliotecas Ruby excluidas del entrenamiento, acierta el 60 % de completados exactos frente al 55 % del modelo base sin ajustar, y reduce a 9 de 1.093 las lineas de Ruby invalidas frente a 38 del base. El proyecto se publica como experimental, version `gerald/ruby:0.3.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal derivado de Qwen2.5-Coder-7B (detalle de capas y dimensiones no disponible en la informacion proporcionada) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4.096 tokens (contexto usado y documentado por el autor) |
| Tipos de cuantizacion | Q4_K_M (fichero publicado `gerald-ruby-0.3.0-Q4_K_M.gguf`, 4,68 GB) |
| Idiomas soportados | Solo codigo; en concreto Ruby y Ruby on Rails segun la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Modelo base | Qwen/Qwen2.5-Coder-7B en el commit `0396a76181e127dfc13e5c5ec48a8cee09938b02` |
| Version y release | `gerald/ruby:0.3.0` |
| SHA-256 del GGUF | `41074c601fe51393e6cd3d318f16124e568fd259daa8bb7928dd32f826f63cbb` |
| Tamano del repositorio | 4,7 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B y se ajusta mediante QLoRA con rango 32, alpha 64, 1.200 pasos, 8 ejemplos por paso, tasa de aprendizaje 1e-4 con decaimiento coseno y semilla 42. El checkpoint se selecciona por perdida de validacion antes de ejecutar la evaluacion descrita en la model card, y posteriormente se fusiona con el base y se cuantiza a Q4_K_M. No se documentan detalles sobre la arquitectura interna (numero de capas, cabezas de atencion, tipo de atencion ni esfuerzo de RLHF/DPO) mas alla de que el modelo hereda la arquitectura de Qwen2.5-Coder-7B.

El conjunto de ajuste contiene 7.825 ejemplos de completado de linea extraidos de nueve proyectos con licencia MIT: rails/rails, rubocop/rubocop, fastlane/fastlane, jeremyevans/sequel, jmettraux/ruote, randym/axlsx, ruby-concurrency/concurrent-ruby, sass/ruby-sass y rails/thor. La mitad de los ejemplos presentan el prefijo antes que el sufijo y la otra mitad al contrario. El autor declara que no se incluyo codigo de clientes ni texto generado por otros modelos.

La innovacion practica es el formateo del prompt: el modelo se entreno con un encabezado que incorpora una orden de trabajo y una seccion de evidencia, con los tokens de relleno FIM, empezando por el sufijo. La model card advierte de que la plantilla de infill propia de llama.cpp no incluye ese encabezado, por lo que hay que llamar al endpoint `/completion` con el prompt literal indicado mas abajo.

## Capacidades

- Autocompletado de linea en Ruby y Rails: completa el resto de la linea actual a partir del codigo previo y posterior al cursor (fill-in-the-middle).
- Generacion de codigo acotada a una linea, con parada al primer salto de linea o a 64 tokens.
- Uso con plantilla FIM especifica, con sufijo primero: `fim_suffix`, `fim_prefix` y `fim_middle` como tokens delimitadores.
- Integracion como backend local mediante llama.cpp y mediante Gerald (`gerald serve`), que gestiona prompt y backend.
- Compatibilidad con endpoints y flujos conversacionales segun los metadatos del Hub, aunque la model card restringe el uso declarado al autocompletado de linea.
- Capacidades multilingues: no disponibles mas alla de Ruby; el autor indica explicitamente que no esta destinado a otros lenguajes.
- Tool calling, function calling, agentes y vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Autocompletado en el editor para proyectos Ruby y Rails: el modelo recibe el contexto anterior y posterior al cursor con la plantilla FIM y devuelve el resto de la linea, con parada voraz para mantener baja la latencia percibida.
- Entornos con requisitos de privacidad del codigo fuente: al ejecutarse en local con llama.cpp o Gerald, el codigo de la empresa no sale de la maquina; el autor indica que en el entrenamiento no se usaron repos privados ni codigo de clientes.
- Adopcion en equipos con GPU de gama media: el GGUF Q4_K_M de 4,68 GB cabe en GPU de consumo y se ha probado en una RTX 5060 Ti de 16 GB y en un Apple M3 Pro.
- Asistencia en tareas repetitivas de Rails: completado de lineas de configuracion, rutas, migraciones o llamadas de API a partir del contexto inmediato de la vista o del controlador.
- Evaluacion interna de generacion de codigo sin cuentas ni servicios externos: el instalador y el servidor locales permiten desplegar el modelo en un entorno de pruebas o en una red aislada.
- Comparacion controlada de autocompletado: el protocolo documentado (1.093 lineas, 4.096 tokens, decodificacion voraz, encabezado fijo) sirve como plantilla para medir completados exactos, pruebas superadas y lineas invalidas en piezas de codigo retenidas.
- Investigacion sobre el impacto de la plantilla FIM y del orden sufijo/prefijo en modelos pequenos de autocompletado, ya que la model card documenta explicitamente que el encabezado de entrenamiento influye en el resultado frente al base sin ajustar.

## Benchmarks y rendimiento

Evaluacion del autor sobre 1.093 completados de linea en bibliotecas Ruby excluidas del entrenamiento, con 4.096 tokens de contexto, decodificacion voraz y el mismo encabezado y limites para ambos modelos. Cada modelo recibe el orden que mejor le funciona: sufijo primero para este modelo, prefijo primero para el base sin ajustar.

| Modelo | Exact | Tests pass | Ruby invalido |
|---|---|---|---|
| gerald/ruby 0.3.0 (Q4_K_M) | 660 de 1.093 (60 %) | 807 de 955 (85 %) | 9 de 1.093 |
| Qwen2.5-Coder-7B sin ajustar (Q4_K_M) | 598 de 1.093 (55 %) | 748 de 955 (78 %) | 38 de 1.093 |

Limitaciones declaradas por el autor: la evidencia cubre bibliotecas Ruby de codigo abierto y no aplicaciones propias; el modelo base pudo haber visto esas bibliotecas en su preentrenamiento; el mismo conjunto se empleo para comparar versiones anteriores; y las pruebas de ejecucion solo se han realizado en una RTX 5060 Ti de 16 GB y en un MacBook con M3 Pro. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el unico artefacto publicado es un GGUF Q4_K_M de 4,68 GB; el autor no proporciona cifras de VRAM, pero el tamano del fichero marca el orden de magnitud para pesos en GPU, mas el margen de contexto para 4.096 tokens.
- GPU recomendadas: no disponibles; el autor solo confirma ejecuciones en una RTX 5060 Ti de 16 GB y en un Apple M3 Pro.
- GPU de consumo: cabe en tarjetas de consumo con memoria suficiente para 4,68 GB de pesos cuantizados mas el margen de contexto; no se detallan modelos concretos adicionales.
- Opciones de despliegue: llama.cpp, endpoint `/completion`; Gerald (`install.sh` y `gerald serve`); integracion con editores segun la guia de editores de builtwithgerald.com. vLLM, Ollama y TGI no aparecen en la informacion proporcionada.
- Latencia y throughput: no disponibles; la model card solo indica decodificacion voraz con parada al primer salto de linea o a 64 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento / nota |
|---|---|---|---|---|---|
| gerald/ruby 0.3.0 | 7.615.616.512 | 4.096 tokens | Apache-2.0 | GGUF Q4_K_M | 60 % exactos y 85 % de pruebas superadas en la evaluacion del autor |
| Qwen/Qwen2.5-Coder-7B (base sin ajustar) | 7.615.616.512 | no disponible | Apache-2.0 | safetensors y disponibles de terceros | 55 % exactos y 78 % de pruebas superadas en la misma evaluacion |
| Otros modelos de autocompletado FIM para Ruby | no disponible | no disponible | no disponible | no disponible | no hay alternativas comparables documentadas en la informacion disponible |

## Limitaciones y advertencias

- Uso restringido a completado de linea: el autor indica que no sirve para chat, instrucciones ni escritura de metodos completos.
- Solo Ruby: no esta destinado a otros lenguajes; el campo de idiomas del Hub es unicamente `code`.
- Plantilla obligatoria: el modelo se entreno con un encabezado concreto que incluye `# Work order` y `# Evidence`, con sufijo primero; la plantilla de infill de llama.cpp no lo incorpora y puede degradar el resultado.
- Codigo sin revisar: el autor recomienda revisar lo que genera el modelo, como con cualquier autocompletado, por riesgo de lineas incorrectas.
- Alucinacion y sesgos: no hay informacion sobre sesgos del modelo, y la model card no documenta tasas de alucinacion mas alla de las lineas invalidas detectadas (9 de 1.093).
- Licencia: Apache-2.0, igual que el modelo base; al ser una version modificada de Qwen2.5-Coder-7B conviene conservar los avisos de licencia correspondientes.
- Estado experimental: version 0.3.0, sin descargas ni likes en el Hub en el momento de la ficha, con evidencias limitadas a bibliotecas de codigo abierto.
- Rendimiento fuera de la evaluacion del autor desconocido: no hay datos de latencia, throughput ni resultados en benchmarks estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thebitfootco/gerald-ruby
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Proyecto Gerald: https://builtwithgerald.com
- Guia de editores: https://builtwithgerald.com/docs/guides/editors/
- Instalador: https://downloads.bitfoot.co/gerald/install.sh
