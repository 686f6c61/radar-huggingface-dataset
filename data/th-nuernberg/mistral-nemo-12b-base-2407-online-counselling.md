# th-nuernberg/mistral-nemo-12b-base-2407-online-counselling

## Resumen

`mistral-nemo-12b-base-2407-online-counselling` es un adaptador LoRA sobre el checkpoint base preentrenado Mistral-Nemo-12B (`mistralai/Mistral-Nemo-Base-2407`), desarrollado por Technische Hochschule Nürnberg Georg Simon Ohm. El adaptador se ha entrenado mediante ajuste supervisado sobre conversaciones de orientación psicológica profesional en aleman e ingles, con una mascara de perdida que solo penaliza los turnos del orientador y deja visibles los mensajes del usuario en el contexto.

El modelo forma parte de la linea experimental del articulo *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact), que analiza en que puntos las respuestas generadas por modelos se alejan de las de orientadores profesionales. No es un producto de asistencia psicologica: es un artefacto de investigacion para medir el registro conversacional de consejeria, con licencia restringida a investigacion y prohibicion explicita de uso clinico o con personas que buscan ayuda.

El repositorio ocupa 0,5 GB, contiene solo los pesos del adaptador (456 MB) y no distribuye datos de entrenamiento. La utilidad practica para desarrolladores e investigadores es como referencia reproducible de un metodo de ajuste preservador de conversacion, no como asistente desplegable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (`MistralForCausalLM`) con adaptador LoRA (PEFT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base Mistral-Nemo-12B; adaptador de 456 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens durante el entrenamiento; la ventana del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | 4-bit NF4 con doble cuantizacion (QLoRA) durante el entrenamiento; cuantizaciones para inferencia no disponibles |
| Idiomas soportados | Aleman, ingles |
| Licencia | Research-only, no clinical use (licencia propia); modelo base bajo Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria `peft` |

Hiperparametros del adaptador: LoRA con r = 64, alpha = 128, dropout 0,05, modulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

## Arquitectura y entrenamiento

Se parte de Mistral-Nemo-12B en su version base preentrenada, sobre el que se aplica un adaptador LoRA de rango 64. El ajuste es supervisado, con la perdida calculada unicamente sobre los turnos del orientador; los turnos del cliente permanecen en el contexto. El backbone se entrena en 4-bit NF4 con doble cuantizacion (QLoRA), tasa de aprendizaje 5e-5 con calendario coseno y 3 % de warmup, 3 epocas, tamano de lote efectivo 8 (1 por dispositivo por 8 pasos de acumulacion), longitud maxima de secuencia 2.048 tokens, optimizador paged AdamW 32-bit en bfloat16 con gradient checkpointing, sin packing y semilla 42. No se realizo busqueda de hiperparametros.

Los datos proceden de un pool de cuatro corpus en los que cada respuesta del orientador fue escrita por un profesional: GEMCo (GEMCo-A y GEMCo-B, orientacion online por correo electronico, aleman), HOPE (sesiones transcritas, ingles), AnnoMI (demostraciones de entrevista motivacional transcritas, ingles) y CounselChat (plataforma de preguntas y respuestas de orientacion online, ingles). Cada conversacion entra en su idioma original y traducida al otro, lo que da 17.806 filas bilingues de entrenamiento, divididas 70/10/20 por identificador con hash y con la traduccion heredando la particion del original. La referencia german de correo real (real-DE) nunca se uso para entrenar. La receta se comparte entre las cinco familias del estudio, ajustando tasa de aprendizaje y longitud de secuencia segun el tamano del modelo.

## Capacidades

- Generacion de texto en aleman e ingles siguiendo un formato plano no conversacional (`User:` / `Counsellor:`).
- Generacion del siguiente turno del orientador condicionada por el historial previo del cliente.
- Continuacion de conversaciones multi-turno con contexto visible de hasta 2.048 tokens.
- Formato de prompt configurable por linea de sistema segun el ajuste (correo electronico, sesiones transcritas, etc.) y el idioma de la fila.
- Capacidades de razonamiento, codigo, matematicas o tool calling: no disponibles o no documentadas para este adaptador; hereda lo que ofrezca el modelo base sin ajuste especifico.
- Modo de razonamiento o thinking: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre registro conversacional en consejeria: generar turnos de orientador para compararlos sistematicamente con los de profesionales y detectar desviaciones de práctica, que es el proposito del articulo.
- Estudio de efectos de la mascara de perdida: comparar este adaptador con las versiones base e instruction-tuned del mismo backbone para aislar el efecto de entrenar solo los turnos del orientador.
- Evaluacion de tecnicas de QLoRA y LoRA en modelos de 12B: reproducir la receta (r = 64, alpha = 128, 3 epocas, 2.048 tokens) y analizar coste y estabilidad.
- Analisis bilingue aleman-ingles: usar las traducciones cruzadas para medir como varia el registro generado segun el idioma de la consulta.
- Piezas de comparacion de benchmarks de registro: servir como linea base de investigacion frente a los diez adaptadores publicados del mismo estudio.
- Docencia y formacion en procesamiento del lenguaje aplicado a salud mental: mostrar desde dentro como se construye y se delimita un adaptador de dominio sensible.
- Despliegue directo con personas que buscan ayuda o uso clinico: fuera de alcance por licencia y advertencia del autor; no es un caso de uso valido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas propias; remite al articulo citado para la medicion de diferencias frente a respuestas profesionales.

## Requisitos de hardware

- Peso del adaptador: 456 MB, cargable sobre el modelo base en bfloat16.
- Inferencia en bfloat16 del base de 12B: no se indica cifra oficial en la informacion disponible; orientativamente requiere una GPU con capacidad suficiente para 12.000 millones de parametros en 16 bits, por lo que una tarjeta de 24 GB es un punto de partida razonable y conviene contar con mas margen para el contexto.
- Cuantizacion: cuantizaciones GGUF o equivalente para el base Mistral-Nemo-12B no estan documentadas para este adaptador; al ser un adaptador PEFT debe aplicarse sobre el base, lo que complica el uso directo en llama.cpp u Ollama.
- Despliegue: `transformers` + `peft` mediante `PeftModel.from_pretrained`, tal como muestra el ejemplo de la model card; vLLM o TGI con soporte de adaptadores LoRA no aparecen verificados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mistral-nemo-12b-base-2407-online-counselling (este) | Base 12B + LoRA (456 MB) | 2.048 en entrenamiento | Research-only, no clinical use | Hugging Face, 26 descargas |
| `mistralai/Mistral-Nemo-Base-2407` (sin adaptar, opinion de la ficha) | 12B (dato no aportado en la informacion) | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Version instruction-tuned de la misma familia | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Hugging Face segun la model card |
| Otros adaptadores del estudio (cuatro familias adicionales, cuatro versiones cada una) | No disponible en la informacion | No disponible en la informacion | Research-only, no clinical use | No disponible en la informacion |

## Limitaciones y advertencias

- Uso prohibido con personas que buscan ayuda, supervision o no, y cualquier uso clinico (orientacion, psicoterapia, intervencion en crisis).
- Prohibido el despliegue no supervisado de cualquier tipo.
- Prohibida la identificacion de personas o la reconstruccion de registros des-identificados.
- La model card advierte de que el adaptador no hace ninguna afirmacion sobre calidad, seguridad, manejo de crisis o exactitud factual; el articulo mide diferencias respecto a respuestas profesionales, no calidad.
- El ajuste es deliberadamente modesto y no aísla el efecto de la mascara de perdida de otros factores (texto truncado en la model card).
- Entrenado solo en aleman e ingles; no hay cobertura documentada de otros idiomas.
- Ventana de entrenamiento de 2.048 tokens: las conversaciones mas largas quedan fuera de la distribucion vista.
- Riesgo de alucinacion no cuantificado en la informacion disponible; al ser un modelo base sin RLHF ni alineamiento de seguridad documentado, no debe asumirse filtrado de contenido sensible.
- Licencia propia restrictiva; el uso comercial no esta autorizado. El modelo base si es Apache 2.0, pero el adaptador no hereda esa permisividad.
- Solo 26 descargas y 0 "likes": no hay evidencia de validacion externa ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/th-nuernberg/mistral-nemo-12b-base-2407-online-counselling
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
- Licencia: https://huggingface.co/th-nuernberg/mistral-nemo-12b-base-2407-online-counselling/blob/main/LICENSE
- Licencia del modelo base (Apache 2.0): https://www.apache.org/licenses/LICENSE-2.0
- Codigo del estudio: https://github.com/th-nuernberg/aiu
- Articulo: *Advice Before Understanding: Where Counsellor-Side Language Models Depart from Professional Practice* (AAAI 2027, Special Track on AI for Social Impact); enlace directo no disponible en la informacion proporcionada.
