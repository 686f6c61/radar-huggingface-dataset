# tinisoft/tino-tutor-0.6b

## Resumen

Tino Tutor 0.6B es un ajuste fino completo del modelo base Qwen3-0.6B desarrollado por Tinisoft, un estudio que ha convertido sus fichas de ejercicios en papel en un videojuego educativo de escritorio llamado Tino's Code Adventure. El modelo no es un asistente general ni un depurador de codigo: su unica funcion es transformar un diagnostico ya resuelto por el motor del juego (un "finding" sobre por que el programa del nino fallo) en una unica pregunta motivadora, formulada en el idioma del menor. El publico objetivo son ninos de 8 a 12 anos que aprenden Python moviendo a un perro llamado Tino por un tablero.

La relevancia de este modelo no reside en su capacidad bruta, sino en el problema concreto que resuelve: Qwen3-0.6B responde en alfabeto latino aproximadamente la mitad de las veces cuando se le pide tamil, lo que rompe la experiencia para un nino tamil. El ajuste fino eleva esa tasa al 100% en el conjunto de evaluacion del autor, y lo hace con un modelo de 596 millones de parametros que cabe en 378 MB cuantizado en Q4_K_M, apto para descarga dentro de un juego de escritorio.

Arquitectonicamente hereda la estructura transformer densa de Qwen3-0.6B, con licencia Apache-2.0 y soporte para ingles, tamil, hindi y sus registros mezclados (Tanglish y Hinglish). Es un caso ejemplar de modelo ultraespecializado: renuncia deliberadamente a la generalidad para garantizar consistencia de formato, idioma y tono dentro de un pipeline cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (378 MB); safetensors en bf16 (1,2 GB) |
| Idiomas soportados | en, ta, hi, ademas de Tanglish y Hinglish (registros code-mixed) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) y GGUF (llama.cpp / NobodyWho) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros, y se somete a un ajuste fino completo (no LoRA) durante 3 epocas con learning rate 1e-5 en bf16. La perdida se calcula exclusivamente sobre los turnos del asistente, con un ejemplo de entrenamiento por turno. El conjunto de datos consta de 570 conversaciones sinteticas estudiante/tutor en cinco idiomas, generadas a partir de situaciones reales: el juego muta cada una de las 20 soluciones de sus fichas en los errores tipicos de los ninos (un bucle con una iteracion de menos, turnos intercambiados, un bucle desenrollado a mano, dos puntos ausentes), ejecuta las 161 variantes contra su propio evaluador y solo entonces pide a un modelo mayor (gemma-4-26B) que redacte el intercambio. Cada respuesta generada se contrasta con la guarda que el juego aplica en tiempo de ejecucion y se descarta si no la supera.

El split se realiza por *finding*, no por conversacion, de modo que las cinco versiones idiomaticas de una misma situacion nunca quedan repartidas entre entrenamiento y evaluacion; esto evita fuga de informacion entre idiomas. No se menciona en la informacion disponible el uso de RLHF o DPO; el proceso descrito es un ajuste supervisado con filtrado por guarda. La innovacion tecnica destacable no es arquitectonica sino de diseno del dato: la separacion estricta entre el diagnostico (que hace el juego, de forma determinista) y la verbalizacion (que hace el modelo) elimina la clase de alucinacion mas peligrosa en este dominio, la invencion de tableros o errores inexistentes.

## Capacidades

- Generacion de una unica pregunta motivadora en el idioma del nino a partir de un finding estructurado.
- Consistencia de alfabeto: escribe tamil en escritura tamil y hindi en devanagari, sin derivar al alfabeto latino.
- Registros code-mixed: responde en Tanglish y Hinglish ademas de los idiomas estandar.
- Tonada adecuada para publico infantil de 8 a 12 anos, con refuerzo positivo y sin lenguaje tecnico.
- No escribe codigo en ningun caso; esa restriccion forma parte del comportamiento entrenado.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Multilingue limitado a los cinco registros citados; no cubre otras lenguas.

## Casos de uso

- Tutor embebido en Tino's Code Adventure: el motor del juego ejecuta el codigo del nino contra el tablero real, calcula el finding y se lo pasa al modelo, que devuelve una pregunta de una sola frase en el idioma configurado. Es el caso de uso para el que fue entrenado y el unico recomendado por el autor.
- Localizacion automatica de pistas en tamil: el modelo garantiza escritura tamil correcta donde el base fallaba el 50% de las veces, lo que permite ofrecer la experiencia completa a ninos tamiles sin revisión manual de cada respuesta.
- Soporte de aulas con alumnado mixto: al cubrir ingles, tamil, hindi, Tanglish y Hinglish, un mismo despliegue atiende a grupos linguisticamente heterogeneos sin multiples modelos.
- Despliegue offline en equipos modestos: con 378 MB en Q4_K_M y ejecucion via llama.cpp o NobodyWho, el modelo corre en el portatil del colegio o en el ordenador familiar sin conexion ni GPU dedicada.
- Generacion de material didactico derivado: dado un finding nuevo, el modelo produce variantes de pista que un disenador curricular puede revisar y fijar como texto estatico, reduciendo el coste de redaccion multilingue.
- Base para ajustes finos en otros dominios educativos cerrados: el patron (diagnostico determinista + verbalizacion por modelo pequeno + guarda en tiempo de ejecucion) es reutilizable para matematicas, musica o robotica educativa, partiendo de este checkpoint como inicializacion.

## Benchmarks y rendimiento

Evaluacion sobre 121 prompts retenidos de 11 findings no vistos en entrenamiento, puntuados por la guarda de ejecucion del juego (una respuesta que la falla es una que el juego no muestra):

| Modelo | Utilizables | Escritura correcta | Tamil | Hindi |
|---|---|---|---|---|
| Qwen3-0.6B (base) | 83,5% | 85,1% | 50% | 68% |
| Tino Tutor 0.6B | 100% | 100% | 100% | 100% |
| Tino Tutor 0.6B Q4_K_M | 98,3% | 100% | 100% | 100% |

Perdida en retenido: 2,37 → 1,51 (perplejidad 10,7 → 4,5).

Autojuego sobre 24 conversaciones completas, realimentando las respuestas del propio modelo en lugar de las de referencia:

| Modelo | Todos los turnos utilizables | Se repite | Responde a pregunta directa |
|---|---|---|---|
| Base | 75,0% | 41,7% | 50,0% |
| Tino Tutor 0.6B | 100% | 8,3% | 79,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; el autor evalua exclusivamente con la guarda de su propio producto.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (378 MB de pesos mas overhead de contexto); aproximadamente 1,5-2 GB en bf16.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas; tambien funciona en CPU, que es el escenario previsto por el autor para un juego de escritorio.
- Cabe holgadamente en GTX 1050, RTX 3050, RTX 4060 y en graficas integradas modernas; no requiere A100 ni H100.
- Opciones de despliegue: llama.cpp y NobodyWho (runtime del juego) para el GGUF; transformers y text-generation-inference para los safetensors. Compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano, la generacion de una frase corta en CPU es del orden de fracciones de segundo a pocos segundos, pero no hay medicion publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tino Tutor 0.6B | 596 M | no disponible | en, ta, hi, Tanglish, Hinglish | Apache-2.0 | Tutor cerrado para un juego concreto |
| Qwen3-0.6B (base) | 596 M | no disponible | multilingue amplio | Apache-2.0 | Modelo generalista pequeno |
| Qwen3-1.7B | 1,7 mil M | no disponible | multilingue amplio | Apache-2.0 | Modelo generalista de mayor capacidad |
| Gemma 3 1B | 1 mil M | no disponible | multilingue amplio | terminos Gemma | Modelo generalista pequeno |

Frente a los generalistas, Tino Tutor pierde toda capacidad fuera de su dominio a cambio de consistencia del 100% en formato, idioma y tono dentro del pipeline del juego. Para cualquier tarea que no sea verbalizar un finding de Tino's Code Adventure, el modelo base o un generalista de tamano similar es la eleccion correcta.

## Limitaciones y advertencias

- Estrechez extrema: conoce un solo juego, 20 tableros y 12 tipos de finding. Fuera de ese dominio es un modelo de 0,6B con una fuerte tendencia a hacer preguntas sobre perros.
- No depura codigo ni responde preguntas generales; usarlo como asistente produce resultados deficientes y potencialmente enganosos.
- Dos findings estan poco respaldados: `wrong_tile` y `pass_long` cuentan con 6 y 12 conversaciones de entrenamiento respectivamente, por lo que sus respuestas seran mas debiles.
- Los registros code-mixed no estan verificados a escala: Tanglish y Hinglish se muestrearon a mano y se leyeron bien, pero ningun hablante nativo ha revisado las 190 filas.
- La cuantizacion Q4_K_M cuesta un 1,7% de utilizables (dos respuestas Tanglish demasiado largas de 121).
- Todos los datos son sinteticos: los ninos de las conversaciones son la idea de un modelo de 26B sobre como hablan los ninos.
- Riesgo de alucinacion relevante si se le pide razonar sobre el estado del tablero en lugar de limitarse a reformular un finding ya calculado.
- Licencia Apache-2.0, sin restricciones para uso comercial, heredada del modelo base Qwen3-0.6B.
- El modelo no incluye la guarda de ejecucion; esta vive en el juego. Desplegarlo sin una validacion equivalente elimina la principal salvaguarda del sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinisoft/tino-tutor-0.6b
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio del juego Tino's Code Adventure: https://gitea.tinisoft.in/agents/Tino-PaperAndPen
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
