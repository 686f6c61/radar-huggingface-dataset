# thetinkerer/Qwen3.8-27B-TOS-v1

## Resumen

Qwen3.8-27B-TOS-v1 es un ajuste fino del modelo Qwen/Qwen3.8-27B publicado por el usuario thetinkerer en Hugging Face. Su proposito declarado es el conocimiento de HolyC, el lenguaje de programacion del sistema operativo TempleOS creado por Terry A. Davis, tanto para generacion y autocompletado de codigo como para preguntas conceptuales sobre el proyecto. Se presenta como una version alfa (v1) y el propio autor advierte de que las expectativas deben ser moderadas, dado el limitado corpus publico disponible sobre TempleOS.

El modelo parte de una base de aproximadamente 25.500 millones de parametros (25.546.171.904 segun los pesos en safetensors) y conserva las capacidades de razonamiento y uso de herramientas de la familia Qwen3.8, lo que lo hace apto para integrarse en un IDE. Segun la model card, se han eliminado algunos tokens no ingleses y las capacidades de vision para reducir tamano, y se han anadido tokens especificos de HolyC/TempleOS.

La relevancia es acotada y de nicho: no compite en proposito general, sino que cubre un dominio practicamente inexistente en los corpus de entrenamiento habituales. La distribucion se realiza en formato GGUF, con variantes de menor tamano (4B y 9B) para equipos con VRAM limitada, y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.8-27B; detalles no disponibles) |
| Parametros totales | 25.546.171.904 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (se mencionan Q3_K_M, Q4 y Q5; catalogo completo no disponible) |
| Idiomas soportados | en (algunos tokens no ingleses eliminados) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 94,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen3.8-27B, un transformer decoder-only del que no se detallan en la informacion disponible ni la composicion del dataset original ni el esquema de atencion. Sobre esa base, el autor aplica un ajuste fino orientado a HolyC y TempleOS, entrenado exclusivamente con codigo de TempleOS de dominio publico, excluyendo codigo de terceros y de proyectos derivados como TinkerOS o ZealOS.

La modificacion mas relevante respecto al modelo base es la del vocabulario: se han retirado algunos tokens no ingleses y las capacidades de vision, y se han incorporado tokens especificos de HolyC/TempleOS para mejorar el rendimiento en ese dominio. La model card no especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Se conservan las etiquetas think y el soporte de tool calling del modelo original.

## Capacidades

- Generacion y autocompletado de codigo en HolyC, con enfasis en nombres reales de la API de TempleOS (MAlloc/Free, StrCpy/StrLen, FileRead/FileWrite).
- Respuesta a preguntas conceptuales, historicas y de diseno sobre TempleOS y HolyC.
- Razonamiento con etiquetas think heredado de Qwen3.8, con recomendacion de limitar la longitud de razonamiento.
- Uso de herramientas (tool calling), adecuado para integracion en editores e IDE.
- Lectura, escritura y modificacion de archivos HolyC dentro de un flujo de asistencia en IDE.
- Capacidades multilingues limitadas al ingles tras la poda de tokens no ingleses.
- Vision: eliminada explicitamente en este ajuste.

## Casos de uso

- Asistente de codigo en IDE para HolyC: el modelo puede leer, escribir y modificar archivos .HC dentro de un editor compatible con endpoints, usando el system prompt recomendado para evitar construcciones prohibidas del lenguaje (enums, macros de funcion, typedef, operador ternario, continue).
- Autocompletado especializado en la API de TempleOS: al haber incorporado tokens propios y entrenado con codigo de dominio publico, reduce el riesgo de que el modelo invente funciones de la biblioteca estandar de C inexistentes en TempleOS.
- Documentacion y explicacion de codigo legado de TempleOS: util para estudiar o mantener bases de codigo historicas, traduciendo construcciones de HolyC a descripciones en ingles llano.
- Soporte educativo sobre la historia y el diseno del sistema: responde preguntas del tipo "por que funciona asi" sobre el modelo de un solo espacio de direcciones, ring 0, graficos 640x480 y el limite de 100.000 lineas.
- Migracion o reescritura asistida de fragmentos de C a HolyC: con el system prompt adecuado, el modelo evita las construcciones no soportadas y sugiere equivalentes con la API nativa.
- Prototipado rapido de programas para TempleOS: generacion de esqueletos de codigo y rutinas de E/S de archivos usando FileRead/FileWrite, adecuado para experimentacion dado el caracter alfa del modelo.
- Despliegue local en estaciones de trabajo sin GPU de gran capacidad: las variantes GGUF Q3_K_M y las versiones 4B/9B permiten ejecutar el modelo en LM Studio con requisitos de VRAM moderados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente un grafico comparativo aproximado de rendimiento de la serie TempleOS v1 (4B, 9B y 27B) sin cifras numericas en el texto, y una referencia al README de unsloth/Qwen3.8-27B-GGUF sobre el efecto de la cuantizacion en calidad y VRAM.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta. El repo GGUF ocupa 94,4 GB, lo que sugiere que las cuantizaciones de mayor precision superan ampliamente la VRAM de una GPU de consumo; las variantes Q3_K_M y Q4 reducen el requisito de forma significativa.
- GPU recomendadas: no disponibles en la informacion proporcionada. Para el modelo completo en precision alta se requeririan aceleradores de clase A100/H100; para cuantizaciones Q3/Q4 se recomienda consultar la tabla de referencia enlazada en la model card.
- GPU de consumo: el autor remite explicitamente a las variantes 4B y 9B para equipos con VRAM insuficiente, lo que implica que el 27B completo no cabe comodamente en GPU de consumo.
- Opciones de despliegue: LM Studio (con estructura de directorios y system prompt documentados), llama.cpp y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere compatibilidad con servidores de inferencia con API de endpoints.
- Latencia y throughput: no disponibles. La model card indica cualitativamente que las cuantizaciones Q3 son mas rapidas y consumen menos VRAM, a costa de peor calidad frente a Q4/Q5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-TOS-v1 | 25,5B | no disponible | HolyC/TempleOS | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | Proposito general | no disponible | HF |
| Variantes TempleOS v1 4B y 9B (thetinkerer) | 4B / 9B | no disponible | HolyC/TempleOS | no disponible | Coleccion en HF |

No se dispone de datos de rendimiento comparativo entre estas variantes ni frente a otros modelos especializados en lenguajes de nicho.

## Limitaciones y advertencias

- Version alfa (v1): el autor advierte explicitamente de que los resultados seran limitados y de que no deben esperarse "milagros".
- Corpus de entrenamiento muy reducido: solo codigo publico de TempleOS, sin codigo de terceros ni de TinkerOS/ZealOS, lo que limita la cobertura de patrones.
- Riesgo de alucinacion en APIs y funciones: aunque se han anadido tokens especificos, el modelo puede inventar nombres de funciones o construcciones no presentes en TempleOS.
- Riesgo de razonamiento circular: la model card recomienda fijar un limite de razonamiento para evitar que el modelo se quede atrapado en bucles de pensamiento.
- Idioma: solo ingles; los tokens no ingleses fueron eliminados, por lo que el soporte multilingue es practicamente nulo.
- Vision eliminada: no debe esperarse ninguna capacidad multimodal.
- Restricciones de uso: la licencia Apache 2.0 permite uso comercial, pero la calidad en dominios generales no esta garantizada y el modelo esta pensado para un nicho muy concreto.
- El system prompt recomendado es practicamente obligatorio para obtener codigo HolyC valido; sin el, el modelo puede generar C estandar incompatible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thetinkerer/Qwen3.8-27B-TOS-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion de variantes TempleOS v1 (4B, 9B): https://huggingface.co/collections/thetinkerer/templeos-v1-finetune-models
- Referencia de cuantizacion y VRAM (unsloth): https://huggingface.co/unsloth/Qwen3.8-27B-GGUF/blob/main/README.md
