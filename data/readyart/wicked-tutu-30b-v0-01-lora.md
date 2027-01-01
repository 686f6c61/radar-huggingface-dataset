# ReadyArt/Wicked-Tutu-30B-v0.01-LORA

## Resumen
Wicked-Tutu-30B-v0.01-LORA es un adaptador LoRA de generacion de texto publicado por ReadyArt sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Esta orientado explicitamente a roleplay para adultos, contenido erotico (ERP), horror y violencia, con la etiqueta "unaligned" que indica que no ha recibido ajuste de alineacion de seguridad convencional. El repositorio ocupa 3,4 GB y se distribuye en formato safetensors con relacion de adaptador respecto al base.

El modelo resuelve un nicho concreto: generar narrativa conversacional sin las restricciones de contenido de los modelos instruct alineados, manteniendo coherencia en sesiones de rol largas. Su relevancia ahora es limitada y de nicho: se publica con 0 descargas y 0 "likes" en el momento de la consulta, y no aporta innovaciones tecnicas documentadas mas alla del propio adaptador.

La ficha refleja unicamente los datos disponibles en la model card y los metadatos de Hugging Face; la mayoria de especificaciones tecnicas no estan publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre transformer; arquitectura del base no detallada) |
| Parametros totales | no disponible (el base se denomina 30B; el adaptador ocupa 3,4 GB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
Se trata de un adaptador LoRA (relacion "adapter" respecto a meta-models/Muse-Glimmer-1.5-30B), no de un modelo completo. Los metadatos no detallan la arquitectura interna del modelo base, el rango del LoRA, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La etiqueta "unaligned" sugiere que el proceso de ajuste evito o elimino las capas de alineacion de seguridad habituales.

El autor etiqueta el modelo con terminos que describen su proposito (nsfw, explicit, roleplay, ERP, Erotic, Horror, Violence), pero la model card disponible no incluye informacion tecnica sustantiva sobre el entrenamiento: solo contiene metadatos, etiquetas y CSS de presentacion. No hay datos verificables sobre innovaciones tecnicas como decodificacion especulativa, atencion lineal u otras.

## Capacidades
- Generacion de texto en ingles orientada a narrativa y dialogo de rol.
- Contenido explicito para adultos (ERP) y escenas eroticas.
- Tematicas de terror y violencia, segun las etiquetas del autor.
- Conversacion multi-turno dentro de sesiones de roleplay (longitud de contexto no documentada).
- No consta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues mas alla del ingles.

## Casos de uso
- Roleplay conversacional para adultos: sesiones de ficcion interactiva con personajes persistentes, aprovechando el ajuste especifico del LoRA en estilo narrativo y contenido explicito.
- Escritura creativa de ficcion de terror y suspense: generacion de escenas con violencia explicita, un genero donde los modelos alineados suelen rechazar peticiones.
- Prototipado de juegos de texto o novelas visuales: generacion dinamica de dialogos y ramificaciones narrativas con tono adulto.
- Investigacion sobre alineacion y seguridad: uso del modelo como caso de estudio de comportamiento "unaligned" para medir tasas de rechazo y deriva de contenido.
- Evaluacion de adaptadores LoRA: comparacion de este adaptador frente al base para analizar el efecto del ajuste en estilo y permisividad.
- Generacion de guiones o relatos para plataformas de contenido para adultos, siempre que se cumplan las politicas de la plataforma y la legislacion aplicable.
- Banco de pruebas de filtros de moderacion: alimentar sistemas de moderacion con salidas del modelo para calibrar detectores de contenido explicito.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la documentacion; como referencia general, un adaptador LoRA de 3,4 GB sobre un base de 30B requiere cargar el base completo, lo que en FP16 supondria del orden de 60 GB de VRAM (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: no disponibles. Para un base de 30B en precision completa serian necesarias GPUs de clase A100 80 GB o H100; con cuantizacion de 4 bits podria reducirse a rangos de 24 GB, aunque no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; potencialmente en RTX 3090/4090 (24 GB) solo con cuantizacion agresiva del modelo base.
- Opciones de despliegue: no documentadas por el autor. Al ser un adaptador, debe combinarse con el modelo base mediante frameworks compatibles con LoRA (por ejemplo PEFT/vLLM); no se indica soporte de llama.cpp, Ollama ni TGI, y no se ha publicado version GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| ReadyArt/Wicked-Tutu-30B-v0.01-LORA | no disponible (base 30B) | no disponible | Apache 2.0 | Adaptador LoRA de nicho, 0 descargas, solo ingles |
| meta-models/Muse-Glimmer-1.5-30B | 30B (segun nombre) | no disponible | no disponible | Modelo base sin ajuste de rol explicito |
| Alternativas de roleplay para adultos | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No hay modelos comparables con datos suficientes en la informacion disponible; la comparativa de rendimiento no puede establecerse.

## Limitaciones y advertencias
- Contenido explicito para adultos: el modelo esta marcado como not-for-all-audiences; su uso debe restringirse a entornos y usuarios adultos.
- Sin alineacion de seguridad ("unaligned"): alta probabilidad de generar contenido violento, sexual o inapropiado sin rechazo.
- Riesgo de alucinacion: como todo modelo generativo, sin datos de evaluacion publicados que lo cuantifiquen.
- Solo ingles: no se documenta soporte de castellano ni de otros idiomas.
- Longitud de contexto desconocida: limita el diseno de aplicaciones que dependan de ventanas largas.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el contenido generado puede incumplir politicas de plataformas o legislacion sobre material para adultos; requiere evaluacion legal propia.
- Dependencia del modelo base: el adaptador no funciona sin meta-models/Muse-Glimmer-1.5-30B y sus condiciones de uso.
- Sin evaluaciones ni comunidad: 0 descargas y 0 likes; no hay evidencia de calidad ni soporte del autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ReadyArt/Wicked-Tutu-30B-v0.01-LORA
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
