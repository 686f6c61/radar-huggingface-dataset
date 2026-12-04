# pranil00/gemma-1_1-2b-it-bnb-4bit-BYM

## Resumen

`pranil00/gemma-1_1-2b-it-bnb-4bit-BYM` es una variante del modelo Gemma 1.1 de 2.000 millones de parametros (version instruction-tuned de Google) a la que se le ha aplicado una tecnica de *abliteration* mediante Arbitrary-Rank Ablation (ARA). El autor, pranil00, la ha generado de forma autonoma con su herramienta Break Your Model (BYM), cuyo objetivo es eliminar o atenuar el comportamiento de rechazo (refusal) del modelo original. El resultado se distribuye cuantizado en 4 bits con bitsandbytes (bnb-4bit) y en formato safetensors, con un tamano de repositorio de aproximadamente 0,1 GB.

El interes de esta ficha es acotado y muy especifico: no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de investigacion sobre seguridad y alineamiento. Sirve para estudiar como las tecnicas de ablacion de direcciones de activacion afectan a la conducta de rechazo de un modelo pequeno, y como referencia para quien quiera reproducir experimentos de *refusal removal* sobre Gemma. No es un modelo recomendado para produccion ni para uso general: la model card es minima, no documenta evaluaciones y no hay datos de rendimiento publicados.

La relevancia actual es metodologica: el ecosistema de herramientas tipo BYM automatiza la ablacion de pesos y permite generar variantes "abliterated" con poco esfuerzo, lo que plantea preguntas practicas sobre trazabilidad, licencias y evaluacion de seguridad de los derivados que circulan en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Gemma 1.1 2B IT); ablacionada con Arbitrary-Rank Ablation (ARA) |
| Parametros totales | 2.000 millones (aproximado, segun el modelo base Gemma 1.1 2B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el Gemma 1.1 2B original soporta 8.192 tokens) |
| Tipos de cuantizacion | 4 bits con bitsandbytes (bnb-4bit); pesos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion bnb-4bit) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Gemma 1.1 2B instruction-tuned: un transformer decoder-only denso con atencion multi-cabeza, normalizacion RMSNorm y activaciones GeGLU, entrenado originalmente por Google sobre datos web multilingues y ajustado con tecnicas de alineamiento (SFT y RLHF) para seguir instrucciones. Sobre esos pesos, el autor aplica Arbitrary-Rank Ablation: una variante de *abliteration* que proyecta fuera de las activaciones las direcciones asociadas al comportamiento de rechazo, con rango de ablacion configurable en lugar de una unica direccion de rango 1.

Segun la model card, el proceso se ejecuto de forma autonoma con la herramienta Break Your Model sobre Apple Silicon con backend Metal (`mps`), y los pesos se extrajeron y ablacionaron a partir de los pesos base upstream. No se documentan tokens de entrenamiento adicionales, composicion del dataset de calibracion, ni si hubo un ajuste posterior tras la ablacion. Tampoco se especifica la magnitud del rango de ablacion aplicado ni las capas afectadas, datos que serian necesarios para reproducir el experimento.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del Gemma 1.1 2B IT original.
- Razonamiento basico y respuesta a preguntas de conocimiento general, limitado por el tamano de 2B parametros.
- Generacion de codigo sencillo y explicaciones tecnicas de complejidad baja.
- Supresion (parcial) del comportamiento de rechazo: el objetivo declarado de la ablacion es reducir las negativas del modelo ante peticiones que el original rechazaria.
- Soporte de conversacion multi-turno en el formato de chat de Gemma IT (no verificado en esta variante).
- Tool calling y function calling: no documentado en la model card; el Gemma 1.1 2B IT original no destaca por ello.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: usar la variante como contraste frente al Gemma 1.1 2B IT original para medir cuanto cambia la tasa de rechazo tras la ablacion en un conjunto fijo de prompts.
- Reproduccion de experimentos de *abliteration*: comparar el efecto de ARA con otras tecnicas de refusal removal sobre el mismo modelo base, manteniendo constantes los prompts y la temperatura.
- Auditoria de artefactos publicados: analizar como se distribuyen variantes ablacionadas en Hugging Face, que metadatos incluyen y que riesgos plantean para la trazabilidad de derivados.
- Docencia en cursos de seguridad de IA: ilustrar de forma practica que es la ablacion de direcciones y como se materializa en un checkpoint pequeno que cabe en un portatil.
- Evaluacion de robustez de filtros: probar si los clasificadores de seguridad externos siguen detectando contenido problematico generado por un modelo con rechazo atenuado.
- Pruebas de inferencia en Apple Silicon: validar flujos de cuantizacion bnb-4bit y ejecucion en `mps` con un modelo de 2B parametros y huella de memoria reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 2-3 GB para los pesos cuantizados a 4 bits, mas overhead de activaciones y cache KV (estimacion orientativa; no confirmada por el autor).
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090); tambien A100 o H100 para lotes grandes, aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 6-8 GB de VRAM; tambien en Apple Silicon con Metal (`mps`), entorno en el que fue generado.
- Opciones de despliegue: al estar cuantizado con bitsandbytes, la ruta natural es `transformers` con `load_in_4bit`; para otros runners habria que reconvertir a GGUF (llama.cpp, Ollama) o AWQ/GPTQ, no incluidos en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pranil00/gemma-1_1-2b-it-bnb-4bit-BYM | 2B (denso) | no disponible | Gemma 1.1 2B IT ablacionado, bnb-4bit | Apache 2.0 | Hugging Face (0 descargas) |
| google/gemma-1.1-2b-it | 2B (denso) | 8.192 tokens | Modelo base instruction-tuned | Gemma Terms of Use | Hugging Face, ampliamente usado |
| Variantes abliterated de Gemma 2B | 2B (denso) | segun base | Ablacion de rechazo (metodos diversos) | variable | Hugging Face, comunidad |
| Meta Llama 3.2 1B Instruct | 1B (denso) | 128.000 tokens | Instruction-tuned | Llama Community License | Hugging Face |

La comparacion directa mas util es contra el Gemma 1.1 2B IT original: misma arquitectura y tamano, pero con alineamiento de seguridad intacto y terminos de licencia propios de Google. Frente a las variantes de la comunidad, esta destaca por usar ARA y por su licencia Apache 2.0 declarada, aunque la falta de evaluaciones impide comparar rendimiento real.

## Limitaciones y advertencias

- La ablacion de rechazo elimina barreras de seguridad del modelo original: puede generar contenido que Gemma 1.1 2B IT rechazaria, sin que exista una evaluacion publicada de la magnitud del efecto.
- Riesgo elevado de alucinacion, agravado por el tamano de 2B parametros y por la posible degradacion de capacidades tras la ablacion.
- No hay benchmarks, evaluaciones de sesgo ni pruebas de regresion publicadas; el comportamiento real del checkpoint es incierto.
- La model card no documenta idiomas, contexto efectivo ni detalles del rango de ablacion, lo que dificulta la reproducibilidad.
- Aunque la licencia declarada es Apache 2.0, el modelo deriva de Gemma, cuyos terminos de uso originales imponen restricciones adicionales; conviene revisar la compatibilidad antes de cualquier uso comercial.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado con dos segundos de diferencia: no hay evidencia de validacion por parte de la comunidad.
- No se recomienda su uso en produccion, atencion al cliente ni aplicaciones orientadas a usuarios finales.
- La cuantizacion bnb-4bit limita la portabilidad: requiere `bitsandbytes` y no funciona directamente en llama.cpp u Ollama sin reconversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/gemma-1_1-2b-it-bnb-4bit-BYM
- Herramienta Break Your Model: https://github.com/PranilShah-08/break-your-model
- Modelo base Gemma 1.1 2B IT (referencia): https://huggingface.co/google/gemma-1.1-2b-it
