# SicariusSicariiStuff/Tiamat_70B

## Resumen

Tiamat_70B es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.3-70B-Instruct, publicado por el usuario SicariusSicariiStuff en Hugging Face. Está orientado especificamente a la generacion de texto para roleplay, interpretacion de personajes (persona) y narrativa de aventuras, segun indican las etiquetas de la model card (adventure, character, persona, roleplay). No se trata de un modelo base nuevo ni de una arquitectura original, sino de una especializacion sobre los pesos de Llama 3.3 70B Instruct.

El modelo conserva la arquitectura y el tamano del modelo base: 70.553.706.496 parametros totales (segun los datos de safetensors), lo que lo situa en la categoria de modelos densos de gran escala. La model card no documenta el proceso de entrenamiento, el dataset utilizado ni hiperparametros, por lo que los detalles sobre el ajuste fino no estan disponibles. El repositorio ocupa 141,2 GB, coherente con pesos en precision de 16 bits para un modelo de 70B.

La relevancia de este modelo es limitada y de nicho: se publica con cero descargas y cero likes en el momento de la consulta, y su interes se circunscribe a la comunidad de roleplay y narrativa interactiva que busca variantes afinadas de Llama 3.3. Para usos generales de produccion, el modelo base original es la referencia recomendada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.3 70B Instruct) |
| Parametros totales | 70.553.706.496 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama 3.3 soporta 128K tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (al ser compatible con Llama 3.3, cabria esperar GGUF/AWQ/GPTQ, pero no se confirma) |
| Idiomas soportados | en (ingles) |
| Licencia | llama3.3 (Llama 3.3 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only de Llama 3.3 70B Instruct, con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3. No se dispone de informacion sobre modificaciones arquitectonicas, ya que la model card no las menciona. Tampoco se documenta si se ha realizado decodificacion especulativa, atencion lineal u otras optimizaciones.

En cuanto al entrenamiento, la model card no proporciona ningun dato sobre el numero de tokens utilizados, la composicion del dataset de ajuste fino, ni si se emplearon tecnicas de RLHF, DPO o SFT. Las etiquetas sugieren un ajuste orientado a roleplay y personajes, pero se desconoce el corpus concreto (posiblemente datos de SICAtxt, dado el tag del mismo nombre). No hay informacion sobre el proceso de alineacion ni sobre posibles etapas de instruccion adicionales.

## Capacidades

- Generacion de texto en ingles orientada a narrativa, dialogo de personajes y roleplay.
- Interpretacion de personajes (persona) con consistencia estilistica, segun la orientacion declarada del ajuste.
- Generacion de narrativa de aventuras y escenarios interactivos.
- Capacidades heredadas del modelo base Llama 3.3 70B Instruct: razonamiento, generacion de codigo, matematicas y comprension lectora (no verificadas especificamente en este fine-tune).
- Soporte de tool calling / function calling: no confirmado para este ajuste; el modelo base lo soporta, pero el fine-tune podria haberlo degradado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingues: la model card declara unicamente ingles; no se garantiza soporte de otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Roleplay conversacional: el modelo esta afinado para mantener personajes consistentes en conversaciones multi-turno, lo que lo hace adecuado para plataformas de chat con personajes ficticios.
- Narrativa interactiva de aventuras: puede generar tramas ramificadas y descripciones de escenarios para juegos de texto o motores de ficcion interactiva.
- Creacion de fichas de personaje: util para generar descripciones de personalidad, trasfondo y dialogos de personajes en proyectos de escritura o diseno de juegos.
- Prototipado de asistentes con personalidad: permite experimentar con asistentes conversacionales con un tono definido, aunque limitado al ingles.
- Generacion de dialogos para guiones o novelas: puede producir dialogos estilizados entre personajes con voces diferenciadas.
- Investigacion sobre fine-tuning de Llama 3.3: sirve como ejemplo de ajuste de un modelo de 70B para una tarea de nicho, aunque sin documentacion del proceso.
- Base para experimentos de evaluacion de sesgos en roleplay: permite estudiar como los ajustes de personaje afectan a la coherencia y a los sesgos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 141 GB solo para pesos, mas overhead de activaciones y cache KV; se necesitan al menos 2 GPU de 80 GB (A100/H100) o 4 GPU de 48 GB.
- Cuantizacion a 8 bits: en torno a 70-75 GB, viable en una unica A100 80GB o H100 80GB.
- Cuantizacion a 4 bits: en torno a 35-40 GB, posible en una RTX 4090 (24 GB) solo con cuantizaciones muy agresivas y offloading parcial, con latencia elevada; en la practica se recomienda al menos 48 GB (A6000, RTX 6000 Ada).
- GPU recomendadas: A100 80GB, H100 80GB, H200; para consumer, configuraciones multi-GPU con RTX 4090 o RTX 6000 Ada.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF, no confirmado), Ollama (no confirmado). No hay informacion sobre latencia ni throughput especificos para este ajuste.
- No cabe en una unica GPU consumer de 24 GB en precision completa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Orientacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiamat_70B | 70,5B | no disponible | Roleplay / personajes | llama3.3 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.3-70B-Instruct | 70,5B | 128K tokens | Instruccion general | llama3.3 | Hugging Face (ampliamente usado) |
| Variantes de roleplay sobre Llama 3 70B (p. ej. ajustes de la comunidad) | ~70B | variable | Roleplay | variable (a menudo llama3) | Hugging Face |

La comparacion directa con otros fine-tunes de roleplay sobre Llama 3.3 no esta disponible en la informacion proporcionada. El modelo base Llama 3.3 70B Instruct sigue siendo la referencia para uso general, con contexto documentado de 128K y amplia adopcion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al heredar de Llama 3.3, es probable que arrastre sesgos del modelo base, pero no hay evaluacion especifica.
- Riesgo de alucinacion: no evaluado; los ajustes de roleplay pueden aumentar la tendencia a generar contenido ficticio plausible.
- Limitaciones de contexto o idioma: la model card declara solo ingles; no se confirma la ventana de contexto efectiva tras el fine-tune.
- Restricciones de licencia: licencia llama3.3 (Llama 3.3 Community License), que impone condiciones de uso comercial, atribucion y restricciones de uso aceptable; es necesario revisar los terminos antes de un despliegue comercial.
- Caveats para produccion: el modelo tiene cero descargas y cero likes, sin documentacion de entrenamiento ni evaluaciones; no se recomienda para produccion sin una validacion exhaustiva propia.
- No se confirma soporte de tool calling ni de agentes tras el ajuste; podria haberse degradado respecto al modelo base.
- El repositorio ocupa 141,2 GB, lo que implica requisitos de almacenamiento y transferencia considerables.

## Enlaces

- Hugging Face: https://huggingface.co/SicariusSicariiStuff/Tiamat_70B
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Tarjetas de roleplay del autor: https://huggingface.co/SicariusSicariiStuff/Roleplay_Cards
- Tarjetas de aventuras del autor: https://huggingface.co/SicariusSicariiStuff/Adventure_Cards
