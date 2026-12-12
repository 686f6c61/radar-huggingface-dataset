# SC117/Ling-3.0-tiny-abliterated-APEX-GGUF

## Resumen

Ling-3.0-tiny-abliterated-APEX-GGUF es una cuantizacion GGUF del modelo Ling-3.0-tiny de inclusionAI, publicada por el usuario SC117. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) con 7.893.392.800 parametros totales y 1.300.000.000 parametros activos por token, disenado para generacion de texto conversacional. La particularidad de esta version es doble: por un lado, se ha aplicado una "abliteracion" (eliminacion de la direccion de rechazo) para reducir las negativas del modelo a responder; por otro, los pesos se han cuantizado con APEX, una tecnica de cuantizacion de precision mixta consciente de la estructura MoE.

El modelo base pertenece a la familia Ling de inclusionAI y emplea un esquema de 128 expertos enrutados con 8 activos por token, lo que permite un coste de inferencia bajo (1.3B activos) manteniendo una capacidad de representacion cercana a la de un modelo denso de 7.9B. La version abliterada elimina la direccion de rechazo mediante busqueda de steering con LoRA sobre el modelo cargado en bnb-4bit, explorando mas de 130 configuraciones candidatas y seleccionando una receta Pareto que se fusiono en los pesos BF16.

La relevancia de esta ficha radica en que combina tres tendencias actuales: modelos MoE de bajo coste por token, tecnicas de cuantizacion adaptadas a la estructura de expertos (APEX) y modificaciones de alineamiento (abliteracion) orientadas a usos sin restricciones de rechazo. El resultado es un artefacto de 35 GB en el repositorio que ofrece multiples niveles de cuantizacion para despliegue en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), 128 expertos enrutados, 8 activos por token |
| Parametros totales | 7.893.392.800 (7.9B) |
| Parametros activos | 1.300.000.000 (1.3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion APEX (precision mixta consciente de MoE); niveles concretos no detallados en la informacion disponible |
| Idiomas soportados | no disponible (la model card indica "English" en la cabecera) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE: 128 expertos enrutados de los cuales solo 8 se activan por token, lo que da lugar a 7.9B parametros totales pero solo 1.3B activos durante la inferencia. Esta configuracion reduce el coste computacional por token en comparacion con un modelo denso del mismo tamano total. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base; esa informacion no esta disponible en el material proporcionado.

Sobre el modelo base se aplicaron dos procesos. Primero, la abliteracion: se elimino la direccion de rechazo mediante la herramienta abliterix, usando busqueda de steering con LoRA sobre una carga del modelo en bnb-4bit. Se exploraron mas de 130 configuraciones candidatas y la receta seleccionada segun el criterio de Pareto se fusiono en los pesos BF16. El autor reporta una reduccion del 85% en rechazos (15 de 100 frente a 98 de 100 en la linea base) con una divergencia KL de 0.0677, y afirma que las comprobaciones posteriores de capacidad (matematicas, logica, codigo, traduccion y conocimiento) no muestran degradacion. Segundo, la cuantizacion APEX: clasifica cada tensor segun su rol (experto enrutado, experto compartido o atencion) y aplica un gradiente de precision por capas, dando mayor precision a las capas extremas sensibles y comprimiendo mas agresivamente las capas intermedias redundantes. El autor afirma que APEX supera la perplejidad de Q8_0 con la mitad de tamano e incluso supera a F16, si bien estos datos provienen de la propia model card y no se han verificado de forma independiente.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta "conversational" del repositorio.
- Razonamiento hibrido: la model card describe el modelo base como "hybrid-reasoning MoE", lo que sugiere modos de razonamiento extendido, aunque no se detalla el mecanismo exacto.
- Capacidades de matematicas, logica, codigo, traduccion y conocimiento general, citadas en las comprobaciones posteriores a la abliteracion realizadas por el autor.
- Reduccion de rechazos: la abliteracion busca disminuir las negativas del modelo ante peticiones que el modelo base rechazaria.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que puede servirse mediante la infraestructura de endpoints de Hugging Face.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la cabecera de la model card menciona "English" y existe una version del README en chino, pero no se detalla la cobertura de idiomas.
- Vision y audio: no disponibles.

## Casos de uso

- Generacion de texto creativo sin restricciones de rechazo: el proceso de abliteracion reduce las negativas del modelo, lo que resulta util en entornos de escritura de ficcion, guiones o narrativa donde el modelo base podria declinar peticiones. El coste de 1.3B parametros activos permite ejecutarlo en hardware modesto.
- Despliegue en local con llama.cpp: al estar distribuido en formato GGUF, se puede cargar en llama.cpp u otros runners compatibles, lo que facilita prototipado rapido en estaciones de trabajo sin GPU de datacenter.
- Asistente conversacional de bajo coste: con 1.3B parametros activos por token, el modelo ofrece un coste de inferencia reducido frente a modelos densos de 7.9B, adecuado para chatbots con volumen alto de peticiones donde el presupuesto de computo es limitado.
- Experimentacion en investigacion sobre alineamiento: la ficha documenta el proceso de abliteracion con metricas concretas (15/100 rechazos frente a 98/100, KL de 0.0677), lo que lo convierte en un artefacto util para estudiar los efectos de eliminar la direccion de rechazo en modelos MoE.
- Evaluacion de tecnicas de cuantizacion: al emplear APEX, el modelo sirve como caso de prueba para comparar la precision mixta consciente de MoE frente a cuantizaciones GGUF estandar en terminos de perplejidad y tamano.
- Traduccion y tareas de conocimiento general: las comprobaciones del autor incluyen traduccion y conocimiento, por lo que el modelo puede emplearse en tareas de procesamiento de lenguaje natural cotidianas, siempre que se validen los resultados en el dominio concreto.
- Integracion en pipelines de generacion de texto via API: la etiqueta "endpoints_compatible" permite servirlo a traves de endpoints compatibles, lo que facilita su uso como componente en aplicaciones web o servicios backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas internas del proceso de abliteracion: 15 rechazos de 100 frente a 98 de 100 en la linea base, con una divergencia KL de 0.0677, y afirma que las comprobaciones de capacidad (matematicas, logica, codigo, traduccion, conocimiento) no muestran degradacion. No se aportan cifras de MMLU, HumanEval, GSM8K ni de perplejidad en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; el repositorio ocupa 35 GB e incluye multiples niveles de cuantizacion APEX, por lo que el requisito depende del fichero elegido. Con 1.3B parametros activos, el coste de computo por token es bajo, pero el modelo completo debe residir en memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano total (7.9B), cabria esperar que las cuantizaciones mas agresivas quepan en GPU de consumo, pero no se detallan los tamanos por fichero.
- Cabe en GPU de consumo: no confirmado; depende del nivel de cuantizacion APEX elegido, cuyos tamanos no se detallan en el material disponible.
- Opciones de despliegue: llama.cpp (libreria declarada), runners compatibles con GGUF y endpoints compatibles con Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.0-tiny-abliterated-APEX-GGUF (este) | 7.9B / 1.3B | no disponible | MIT | GGUF | Version abliterada y cuantizada con APEX |
| inclusionAI/Ling-3.0-tiny (base) | 7.9B / 1.3B | no disponible | MIT | safetensors | Modelo original sin abliterar ni cuantizar |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que reduce las salvaguardas del modelo base: puede generar contenido que el modelo original declinaria. El uso en produccion requiere filtros externos y revision de politica de contenido.
- El autor afirma que no hay degradacion de capacidades tras la abliteracion, pero se trata de comprobaciones puntuales del propio autor, no de una evaluacion independiente con benchmarks estandar.
- Las afirmaciones sobre APEX (superar la perplejidad de Q8_0 con la mitad de tamano e incluso superar a F16) provienen de la model card y no se han verificado de forma independiente.
- No se detalla la longitud de contexto soportada, lo que impide planificar casos de uso con ventanas largas.
- No se detalla la cobertura de idiomas; la cabecera menciona ingles y existe documentacion en chino, pero no hay una lista oficial de idiomas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo de lenguaje, es esperable en tareas de conocimiento factual.
- La licencia MIT permite uso comercial, pero el modelo base y la model card enlazan a la licencia de inclusionAI/Ling-3.0-tiny, por lo que conviene revisar las condiciones del modelo original antes de un despliegue comercial.
- El repositorio ocupa 35 GB e incluye varios niveles de cuantizacion; es necesario seleccionar el fichero adecuado segun el hardware disponible, y los tamanos por fichero no se detallan en el material proporcionado.
- No se dispone de datos de latencia ni throughput, lo que limita la planificacion de capacidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Ling-3.0-tiny-abliterated-APEX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Licencia del modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/blob/main/LICENSE
- Documentacion en chino del repositorio: https://huggingface.co/SC117/Ling-3.0-tiny-abliterated-APEX-GGUF/blob/main/README_zh.md
- Herramienta de abliteracion abliterix: https://github.com/wuwangzhang1216/abliterix
- Herramienta de cuantizacion APEX: https://github.com/mudler/apex-quant
