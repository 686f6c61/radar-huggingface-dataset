# SicariusSicariiStuff/Tiamat_70B

## Resumen

Tiamat_70B es un ajuste fino (fine-tune) del modelo Llama-3.3-70B-Instruct de Meta, publicado por el usuario SicariusSicariiStuff en Hugging Face. Su orientacion principal es la escritura creativa, la generacion de ficcion, el roleplay y la creacion de personajes, con un enfasis explicito en contenido sin censura ("uncensored") y en casos de uso narrativos y de aventura.

El modelo conserva la arquitectura y el tamano del modelo base: 70.553.706.496 parametros en precision bfloat16, con pesos en formato safetensors y un repositorio de 141,2 GB. Al derivar de Llama-3.3-70B-Instruct, hereda la ventana de contexto y las capacidades generales del modelo original, aunque la model card no documenta detalles adicionales sobre el proceso de ajuste ni sobre posibles modificaciones de la arquitectura.

Su relevancia es acotada: se trata de un fine-tune comunitario con 183 descargas y 11 likes en el momento de la consulta, orientado a un nicho concreto (RP y ficcion sin filtros) y distribuido bajo la licencia Llama 3.3, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama-3.3-70B-Instruct; detalles de la arquitectura base no disponibles en la informacion proporcionada) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (los pesos publicados estan en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.3 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Llama-3.3-70B-Instruct, un transformer denso de aproximadamente 70.500 millones de parametros. La model card no documenta la arquitectura interna mas alla de la herencia del modelo base, ni detalla innovaciones tecnicas propias como atencion lineal, decodificacion especulativa u otras modificaciones estructurales.

Tampoco se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se emplearon tecnicas de RLHF, DPO u otras. La model card unicamente etiqueta el modelo con categorias relacionadas con escritura creativa, ficcion, roleplay, generacion de historias y contenido sin censura, lo que sugiere un ajuste orientado a esos dominios, pero sin datos verificables sobre el procedimiento.

## Capacidades

- Generacion de texto y escritura creativa en ingles, con enfasis en ficcion y narrativa.
- Roleplay y creacion de personajes (persona), segun las etiquetas de la model card.
- Generacion de historias y contenido de aventura.
- Comportamiento "uncensored": el autor lo promociona como modelo sin filtros de contenido, orientado a escritura sin restricciones.
- Capacidades heredadas del modelo base Llama-3.3-70B-Instruct (razonamiento, codigo, matematicas, tool calling), aunque no se documenta en la informacion proporcionada si el ajuste las preserva o las degrada.
- Soporte multilingue: limitado al ingles segun el campo de idiomas declarado.

## Casos de uso

- Escritura de ficcion y narrativa: el modelo esta ajustado especificamente para generar prosa creativa, relatos y dialogos, lo que lo hace adecuado para autores que buscan asistencia en borradores de ficcion.
- Roleplay interactivo: las etiquetas de persona y roleplaying indican que el modelo puede mantener personajes consistentes en conversaciones multi-turno, util en plataformas de RP y juegos de texto.
- Generacion de contenido para juegos de rol de mesa: puede redactar descripciones de escenas, trasfondos de personajes y respuestas de PNJ en partidas dirigidas por un master.
- Prototipado de chatbots de personaje: al estar ajustado para mantener una persona, sirve como base para asistentes conversacionales con caracter definido, siempre que el contenido generado se filtre o modere segun el caso.
- Creacion de guiones y dialogos para proyectos creativos: util para generar borradores de guiones o dialogos de ficcion que luego se revisan manualmente.
- Exploracion de escritura sin restricciones tematicas: el enfasis "uncensored" lo orienta a autores que trabajan generos o tematicas que los modelos alineados suelen rechazar, con la responsabilidad legal y etica que ello implica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 141 GB solo para los pesos, por lo que se requiere hardware de clase servidor (varias GPU o GPU con memoria unificada de gran capacidad).
- Cuantizaciones de menor precision (por ejemplo, 4 bits) reducirian el requisito a decenas de GB, pero no se documentan cuantizaciones publicadas en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, el modelo en bfloat16 exige configuraciones multi-GPU de gama alta (clase A100/H100 con 80 GB por GPU).
- No cabe en GPU de consumo en precision completa; solo seria viable en consumer GPU mediante cuantizacion agresiva y offloading, sin datos de rendimiento publicados.
- Opciones de despliegue: no disponible en la informacion proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiamat_70B | 70,55 B | No disponible | RP, ficcion, uncensored | llama3.3 | Hugging Face (183 descargas) |
| Llama-3.3-70B-Instruct (base) | 70,55 B | No disponible en esta ficha | Instrucciones generales | llama3.3 | Hugging Face (oficial de Meta) |
| Otros fine-tunes de RP sobre Llama 70B | No disponible | No disponible | RP y ficcion | Variable | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye datos de otros fine-tunes comparables ni resultados de rendimiento que permitan contrastar calidad.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al heredar de Llama-3.3-70B-Instruct y ajustarse con datos no especificados, los sesgos del modelo base y del dataset de ajuste pueden persistir.
- Riesgo de alucinacion: presente como en cualquier modelo de lenguaje de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de idioma: el modelo declara unicamente ingles, por lo que su rendimiento en castellano u otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia llama3.3 impone condiciones de uso (politica de uso aceptable de Llama) que deben revisarse antes de cualquier despliegue comercial.
- El enfasis "uncensored" implica que el modelo puede generar contenido sensible o inapropiado; en produccion requiere moderacion y filtrado adicional.
- Fine-tune comunitario con poca traccion (183 descargas, 11 likes): no hay garantias de mantenimiento, soporte ni evaluacion independiente.
- No se documentan cuantizaciones ni guias de despliegue, lo que complica la puesta en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Repositorio de tarjetas de roleplay del autor: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
