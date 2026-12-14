# Tohirju/sl-koulan3

## Resumen

Tohirju/sl-koulan3 es un modelo publicado en Hugging Face por el usuario Tohirju bajo acceso restringido (gated), lo que obliga a aceptar condiciones adicionales antes de poder descargar los pesos. El repositorio ocupa 0,3 GB en formato safetensors y no declara pipeline, idiomas soportados ni licencia concreta mas alla de la etiqueta generica "other". No se dispone de model card publica con detalles de arquitectura, entrenamiento o evaluacion.

Por el tamano del repositorio (0,3 GB en safetensors) puede estimarse un modelo de pequena escala, probablemente en el rango de cientos de millones de parametros o un fine-tune de un modelo base pequeno, aunque esta estimacion no puede confirmarse sin acceso a los pesos y a la configuracion. La ausencia de descargas y likes en el momento de la consulta sugiere que se trata de un experimento personal o de un modelo en fase temprana de publicacion.

La relevancia practica de esta ficha es limitada: el modelo no cuenta con documentacion tecnica verificable, benchmarks publicados ni comunidad de usuarios. Se recomienda precaucion antes de evaluarlo para cualquier uso en produccion y contactar con el autor para obtener la model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (repo de 0,3 GB en safetensors) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso gated, requiere aceptar condiciones) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo en la informacion disponible. No consta si se trata de un transformer denso, un modelo MoE, una arquitectura hibrida o un fine-tune sobre una base existente. Tampoco hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO o tecnicas de alineacion.

El unico dato estructural fiable es el tamano del repositorio (0,3 GB) y el formato safetensors, lo que descarta pesos en GGUF o formatos propietarios dentro del propio repo. Cualquier afirmacion adicional sobre capas, atencion, tokenizador o estrategia de entrenamiento seria especulativa y no debe tomarse como referencia.

## Capacidades

- Generacion de texto: no confirmada por documentacion; presumible si el modelo es un LM, pero no verificable.
- Razonamiento y matematicas: no disponible.
- Generacion de codigo: no disponible.
- Vision o audio: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el campo de idiomas no esta declarado.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluacion interna de modelos experimentales: el modelo puede descargarse tras aceptar las condiciones del repositorio gated y probarse en un entorno aislado para determinar empiricamente sus capacidades antes de considerarlo en cualquier otro contexto.
- Fine-tuning sobre dominio propio: si el modelo base resulta ser un LM pequeno, podria servir como punto de partida para ajuste supervisado en tareas acotadas (clasificacion de textos, extraccion de entidades), siempre que la licencia "other" lo permita tras revisar las condiciones.
- Prototipado rapido en local: con 0,3 GB de pesos, la inferencia cabria en GPUs de consumo e incluso en CPU, lo que facilita pruebas de concepto sin infraestructura dedicada.
- Investigacion sobre modelos de autor unico: util para estudiar practicas de publicacion, empaquetado safetensors y configuracion de repos gated en Hugging Face.
- Comparacion de tokenizadores y pipelines: si se obtiene acceso, puede contrastarse su comportamiento con modelos de referencia del mismo tamano para calibrar expectativas.
- Docencia y formacion: como ejemplo de repositorio sin model card completa, sirve para ilustrar la importancia de la documentacion y de las licencias en la evaluacion de modelos open source.

En todos los casos, la idoneidad queda condicionada a la obtencion de acceso y a una evaluacion empirica previa, dado que no existe documentacion que respalde ningun uso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; con 0,3 GB de pesos en safetensors, la huella en memoria es reducida y probablemente inferior a 1-2 GB en FP16, aunque depende de la arquitectura real.
- GPU recomendadas: no disponible; por tamano, cabria en GPUs de consumo como RTX 3060, RTX 4060 o superiores, y posiblemente en CPU.
- Compatibilidad con GPU de consumo: probable por el tamano del repo, no confirmada.
- Opciones de despliegue: no disponible; al no haber pesos GGUF en el repo, llama.cpp u Ollama requeririan conversion previa. vLLM o TGI solo serian viables si la arquitectura es compatible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables de la misma categoria porque no se ha identificado la arquitectura, el tamano ni la tarea del modelo.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, alineacion ni evaluacion, lo que impide valorar riesgos de sesgo o alucinacion.
- Licencia "other" sin texto visible: el uso comercial queda en un limbo juridico hasta revisar las condiciones del repositorio gated; no debe asumirse permiso de uso comercial.
- Acceso restringido: requiere aceptar condiciones en Hugging Face y la aprobacion del autor, lo que anade friccion y puede retrasar la evaluacion.
- Idiomas no declarados: no puede garantizarse un rendimiento aceptable en castellano ni en ningun otro idioma.
- Sin comunidad ni descargas: no hay evidencia de uso real, reportes de errores ni validacion independiente.
- Riesgo de sobreinterpretacion: el tamano del repo no equivale al numero de parametros; cualquier estimacion debe confirmarse con el archivo de configuracion.
- Fecha de creacion y actualizacion futuras (2026): conviene verificar que el repositorio sigue activo y que los pesos no han cambiado desde la evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Tohirju/sl-koulan3
