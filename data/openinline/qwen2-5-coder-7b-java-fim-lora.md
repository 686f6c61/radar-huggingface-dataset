# OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA

## Resumen

OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA es un adaptador LoRA de tipo PEFT publicado por OpenInline que se aplica sobre el modelo base Qwen/Qwen2.5-Coder-7B (revision 0396a76181e127dfc13e5c5ec48a8cee09938b02) para especializarlo en completado de codigo Java en modalidad fill-in-the-middle (FIM). El adaptador pesa 17,3 MB en `adapter_model.safetensors` y permite activar o desactivar la especializacion Java sin sustituir los pesos del modelo base.

El entrenamiento se realizo con rango 16, alpha 32 y adaptadores sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion, durante 320 pasos sobre 20.000 ejemplos y 277.254 posiciones de token supervisadas, a partir del dataset OpenInline/OpenInline-FIM. La relevancia practica reside en que ofrece una via ligera (un unico fichero de 17 MB) para mejorar el completado Java de un modelo de 7B ya competente en codigo, con evaluaciones publicadas que muestran mejoras en coincidencia exacta natural y reduccion de repeticiones severas.

La ficha se basa unicamente en la informacion disponible del repositorio y de la model card; los datos no publicados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-Coder-7B |
| Parametros totales | No disponible (adaptador de 17,3 MB en safetensors; el modelo base tiene 7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-7B) |
| Tipos de cuantizacion | No disponible de forma explicita; la evaluacion se realizo sobre base MLX 8-bit y el ejemplo usa bfloat16 |
| Idiomas soportados | No disponible (especializado en Java; el modelo base es multilingue) |
| Licencia | Apache 2.0 (con terminos originales de Qwen en QWEN-LICENSE) |
| Formato de pesos | safetensors (adaptador PEFT: `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre las proyecciones query, key, value y output de los ultimos 12 bloques de atencion del modelo base congelado Qwen2.5-Coder-7B. Los factores de bajo rango se entrenaron en FP32 para usarse con el base original. El entrenamiento (identificado como J4-B) consumio 20.000 ejemplos y 277.254 posiciones de token supervisadas, incluyendo el token de fin, en 320 pasos de un schedule de 320 actualizaciones, con semilla 702.

El pool de entrenamiento procede de extractos Java del dataset OpenInline/OpenInline-FIM. La seleccion de spans cubre identificadores, comparaciones, cadenas de metodos y expresiones de cadena, incluyendo casos donde un literal null termina la condicion y otros donde debe continuar; parte de la seleccion se apoyo en un modelo mayor. Los objetivos se tomaron de los ficheros fuente. El repositorio de entrenamiento (github.com/OpenInline/training) documenta los metodos de investigacion; la model card advierte de que el corpus publico por si solo no especifica la seleccion exacta ni el orden de actualizacion.

## Capacidades

- Completado de codigo Java en modalidad fill-in-the-middle (FIM) usando las etiquetas especiales `fim_prefix`, `fim_suffix` y `fim_middle`.
- Insercion de codigo en el hueco entre prefijo y sufijo, preservando el espaciado inicial de la completacion.
- Generacion de texto y codigo general heredada del modelo base Qwen2.5-Coder-7B.
- Activacion y desactivacion de la especializacion Java sin reemplazar el modelo base (carga como adaptador PEFT).
- No se documentan capacidades de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Autocompletado en IDE para proyectos Java: el adaptador se integra como capa PEFT sobre Qwen2.5-Coder-7B y genera la insercion en el cursor a partir del codigo a ambos lados, con la ventaja de poder desactivarse cuando se quiere el comportamiento generico del base.
- Revision de identificadores y literales en completaciones: la model card recomienda revisar identificadores, booleanos y operandos de comparacion, por lo que encaja en flujos asistidos con revision humana y tests automaticos.
- Generacion de expresiones y cadenas de metodos en Java: el entrenamiento selecciono spans de comparaciones, method chains y expresiones de cadena, lo que lo hace adecuado para completar lineas de logica Java de forma asistida.
- Integracion en pipelines de evaluacion y CI: al ser un adaptador de 17 MB se puede versionar y desplegar por separado del base, facilitando pruebas A/B frente al modelo sin adaptar en paneles de evaluacion propios.
- Prototipado de asistentes de codigo en entornos con recursos limitados: el ejemplo oficial usa carga en bfloat16 y decodificacion greedy con `max_new_tokens` bajo, apropiado para completados cortos.
- Investigacion sobre FIM y LoRA en codigo: el repositorio de entrenamiento y el dataset OpenInline-FIM permiten reproducir y extender el estudio de seleccion de spans y evaluacion de completados.

## Benchmarks y rendimiento

La model card publica resultados propios (no benchmarks estandar como MMLU o HumanEval). Se midieron coincidencias exactas visibles en paneles Java, con el adaptador sobre base MLX 8-bit y OpenInline 0.10.1:

| Panel | Base sin adaptar | Con adaptador |
|---|---:|---:|
| Panel 1 (coincidencia exacta natural) | 577 / 1.482 | 646 / 1.482 |
| Panel 2 (coincidencia exacta natural) | 182 / 391 | 191 / 391 |
| Panel 2, huecos de comparacion | 251 / 288 | 254 / 288 |
| Panel 2, literales booleanos | 187 / 224 | 186 / 224 |
| Preguntas construidas con evidencia del fichero | 84 / 144 | 76 / 144 |
| Casos de informacion ausente con oferta de texto | 72 / 72 | 72 / 72 |
| Banderas de repeticion severa (panel 1) | 9 / 2.127 | 2 / 2.127 |
| Banderas de repeticion severa (panel 2) | 0 / 999 | 0 / 999 |

Comparativa de formato (completados greedy de hasta 128 tokens, prompts diagnosticos solapados con los paneles anteriores; no establece tasas de error en produccion):

| Despliegue | Natural /210 | Short /225 | Source /779 | Evidence /144 | Total /959 | Intact offers /68 | Repeats /1.099 | Self-comparisons /1.099 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base MLX 8-bit | 80 | 196 | 504 | 84 | 621 | 10 | 2 | 0 |
| Adapter on MLX 8-bit | 92 | 208 | 535 | 76 | 642 | 4 | 0 | 3 |

Las tres ultimas columnas cuentan ofertas no deseadas sobre codigo intacto, repeticiones severas y autocomparaciones incorrectas (menor es mejor). Todas las banderas de autocomparacion provinieron de preguntas construidas.

## Requisitos de hardware

- El adaptador ocupa 17,3 MB; el requisito real lo marca el modelo base Qwen2.5-Coder-7B (7B parametros).
- VRAM estimada para el base en bfloat16: aproximadamente 14-16 GB; en cuantizacion 8-bit (MLX, como en la evaluacion) alrededor de 8-9 GB; en cuantizaciones de 4 bits, del orden de 5-6 GB (estimacion orientativa, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para bfloat16; en consumer, RTX 4090 (24 GB) permite bfloat16; GPUs de 8-12 GB pueden usar cuantizacion 4/8 bits.
- Opciones de despliegue: PEFT + transformers (ejemplo oficial con `PeftModel` y `Qwen2ForCausalLM`), MLX 8-bit (usado en la evaluacion); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA | Adaptador LoRA (17,3 MB) sobre base 7B | No disponible | Paneles Java propios: 646/1.482 y 191/391 exactos | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-Coder-7B (base) | 7B | No disponible en esta ficha | 577/1.482 y 182/391 en los mismos paneles | Apache 2.0 | Hugging Face |
| Modelos especializados en FIM Java de otros autores | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa principal es frente al propio modelo base sin adaptar, que es el punto de referencia usado por el autor. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- En 144 preguntas construidas que requieren evidencia del contexto, las coincidencias bajaron de 84 a 76 al aplicar el adaptador: puede degradar casos que dependen de leer hechos del fichero circundante.
- El modelo ofrecio completacion en los 72 casos donde faltaba informacion requerida; no se abstiene ante contexto insuficiente.
- Se recomienda revisar identificadores, literales booleanos y operandos de comparacion aunque el resultado compile; las autocomparaciones incorrectas pasaron de 0 a 3 en los diagnosticos.
- Las evaluaciones se hicieron sobre base MLX 8-bit y OpenInline 0.10.1; los resultados pueden variar en otros formatos o motores.
- Los prompts diagnosticos se solapan con los paneles y no establecen tasas de error en produccion ni aceptacion de usuarios.
- Restricciones de licencia: Apache 2.0 para el modelo, pero no relicencia el texto fuente upstream; los extractos consumidos incluyen 8.586 filas Apache-2.0, 303 BSD-2-Clause, 228 BSD-3-Clause y 10.883 MIT. Para codigo privado o solicitudes de retirada existe contacto en models@openinline.dev.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion disponible.
- Repositorio con 0 descargas y 0 likes: adopcion y soporte comunitario minimos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Java-FIM-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B
- Revision del base usada: https://huggingface.co/Qwen/Qwen2.5-Coder-7B/tree/0396a76181e127dfc13e5c5ec48a8cee09938b02
- Dataset: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Repositorio de entrenamiento: https://github.com/OpenInline/training
- Contacto: models@openinline.dev
