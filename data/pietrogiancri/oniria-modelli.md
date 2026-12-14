# PietroGiancri/oniria-modelli

## Resumen

Oniria: i modelli es un conjunto de dos modelos ajustados (fine-tuned) por PietroGiancri para una tarea muy especifica: leer un relato de sueño en ingles y extraer los codigos del sistema de clasificacion de contenido onirico de Hall y Van de Castle (personajes, interacciones, emociones, ambientes y objetos). Forman parte de Oniria, una aplicacion de escritorio que procesa los sueños localmente en el ordenador del usuario, sin enviar datos a la nube, y que descarga estos modelos bajo peticion verificando su huella SHA-256.

El repositorio contiene dos variantes en formato GGUF cuantizadas a Q4_K_M: una derivada de Gemma 3 4B (denominada Flash) y otra derivada de Gemma 4 12B (denominada Pro). Los metadatos del Hub indican 3.880.263.168 parametros totales de pesos y un tamano de repositorio de 2,5 GB. El modelo esta etiquetado exclusivamente para ingles y su licencia es una combinacion de Gemma Terms of Use y Apache 2.0 segun la variante.

Es relevante por su caracter de modelo de dominio muy acotado: en lugar de competir como asistente generalista, aplica pre-entrenamiento en el dominio de relatos de sueños seguido de ajuste con LoRA sobre sueños codificados manualmente procedentes de DreamBank, lo que ilustra un patron de despliegue local y privado para tareas de anotacion estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Gemma 3 4B y Gemma 4 12B, segun variante) |
| Parametros totales | 3.880.263.168 (metadatos del Hub, conjunto del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Gemma Terms of Use para la variante Flash; Apache 2.0 para la variante Pro (licencia combinada "gemma-and-apache-2.0") |
| Formato de pesos | GGUF (`gemma3_v1_tapt-Q4_K_M.gguf`, `gemma4_v1_tapt-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento

Ambos modelos parten de checkpoints base de la familia Gemma (Gemma 3 4B para Flash y Gemma 4 12B para Pro) y siguen un proceso de dos fases descrito por el autor: primero un pre-entrenamiento en el dominio de relatos de sueños, y despues un ajuste con LoRA sobre sueños codificados manualmente a partir de DreamBank. Los adaptadores resultantes se fusionan con el modelo base, se convierten a GGUF y se cuantizan a Q4_K_M mediante llama.cpp.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset, ni si se emplearon tecnicas de alineacion como RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del flujo de pre-entrenamiento en dominio, LoRA y cuantizacion. La variante Pro se distribuye bajo Apache 2.0 y la variante Flash hereda las restricciones de los Gemma Terms of Use.

## Capacidades

- Extraccion estructurada de codigos Hall y Van de Castle a partir de texto en ingles: personajes, interacciones, emociones, ambientes y objetos.
- Generacion de texto descriptivo del contenido del sueño (no interpretativo).
- Procesamiento de relatos oniricos en ingles; la aplicacion Oniria traduce previamente desde italiano.
- Ejecucion local en el equipo del usuario mediante llama.cpp en formato GGUF.
- Verificacion de integridad de los archivos descargados mediante SHA-256 en la aplicacion cliente.
- No soporta tool calling, function calling ni modo agente segun la informacion disponible.
- No dispone de capacidades de vision, audio ni modo de razonamiento extendido segun la informacion disponible.

## Casos de uso

- Anotacion automatica de diarios de sueños: el modelo lee el relato en ingles y devuelve los codigos Hall y Van de Castle, reduciendo el trabajo manual de codificacion en estudios de contenido onirico.
- Investigacion en psicologia del sueño: permite procesar lotes de relatos procedentes de repositorios como DreamBank de forma consistente y reproducible, con un profesional que revisa y corrige la salida.
- Aplicacion de escritorio con privacidad por diseno: Oniria ejecuta el modelo en local, de modo que los sueños del usuario no salen del ordenador; el modelo se descarga solo si el usuario lo solicita.
- Clasificacion de contenido onirico para estudios longitudinales: al ejecutarse en GGUF sobre hardware consumer, un investigador puede codificar cientos de relatos sin infraestructura en la nube.
- Prototipado de pipelines de anotacion estructurada: sirve como ejemplo de ajuste con LoRA sobre un esquema de codificacion cerrado y verificable, replicable en otros dominios.
- Despliegue offline en entornos sin conectividad: al ser un archivo GGUF autocontenido, puede integrarse en herramientas de escritorio o portatiles que no dependen de API externas.
- Comparacion de variantes Flash y Pro: la diferencia de tamano (4B frente a 12B) permite elegir entre menor huella de memoria y mayor capacidad de modelado segun el hardware disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 2,5 GB en disco con cuantizacion Q4_K_M, por lo que la variante Flash (4B) cabe en GPUs consumer de gama media y la Pro (12B) requiere mas memoria.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: si, previsiblemente para la variante Flash en GPUs con al menos 4-6 GB de VRAM; la variante Pro necesita mas VRAM, sin cifra confirmada.
- Opciones de despliegue: llama.cpp (formato GGUF nativo); la etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI, aunque no se detalla.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en los checkpoints base Gemma 3 4B y Gemma 4 12B, pero no se aportan datos de rendimiento frente a alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Oniria Flash (Gemma 3 4B + LoRA) | ~4B (base) | no disponible | Gemma Terms of Use | GGUF en Hugging Face |
| Oniria Pro (Gemma 4 12B + LoRA) | ~12B (base) | no disponible | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de codificacion onirica | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo describe el contenido del sueño, pero no lo interpreta ni realiza diagnosticos; no es un dispositivo medico.
- Puede cometer errores en la codificacion; el autor indica que un profesional debe releer y corregir la salida antes de usarla.
- Solo procesa ingles; la aplicacion Oniria traduce previamente los relatos desde italiano.
- La variante Flash esta sujeta a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, restricciones que se transmiten a cualquier receptor del modelo.
- La variante Pro se distribuye bajo Apache 2.0, con condiciones distintas a la Flash.
- No se documentan sesgos conocidos, longitud de contexto ni datos de entrenamiento en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline; conviene verificar la integridad y procedencia de los archivos antes de usarlos en produccion.
- Al ser modelos de dominio muy acotado, no deben emplearse como asistentes generalistas ni fuera de la tarea de codificacion de contenido onirico.

## Enlaces

- Hugging Face: https://huggingface.co/PietroGiancri/oniria-modelli
- Repositorio de la tesis y aplicacion Oniria: https://github.com/PietroGiancristofaro2001/tesi-hvdc
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Gemma Prohibited Use Policy: https://ai.google.dev/gemma/prohibited_use_policy
