# softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt

## Resumen

Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt es una variante experimental del modelo Qwen4-35B-A3B (arquitectura MoE de 35.000 millones de parametros totales y 3.000 millones activos) publicada por el usuario softache. La modificacion busca mejorar el comportamiento en conversaciones en ruso corrigiendo un problema conocido de las adaptaciones rusas agresivas: la aparicion de tokens cirilicos dentro de palabras y terminos en otros idiomas (por ejemplo, "Qвен" en lugar de "Qwen") y la deriva hacia el ingles o la traduccion forzada de anglicismos.

A diferencia del enfoque de Russian Fix LoRA, que eleva la probabilidad de tokens cirilicos y reduce la de latinos de forma global, esta version aplica ajustes mas suaves en la probabilidad de tokens y reentrena en la capa de salida detectores que regulan la fuerza de la correccion segun el contexto y deciden en que idioma continuar el siguiente token. La correccion se aplica sobre el `lm_head` original en BF16 en precision FP32 y el resultado se cuantiza a INT8, mientras que los expertos del MoE se almacenan en NVFP4.

El modelo esta pensado para despliegues en Basalt con cuantizacion NVFP4 y se distribuye bajo licencia Apache 2.0. Es una build experimental: el autor indica que la correccion esta optimizada para la variante NVFP4 de Basalt y no es portable a otros esquemas de cuantizacion, y que las versiones GGUF llegaran tras el lanzamiento de la build de release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), derivada de Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos; `lm_head` en INT8 (correccion aplicada en FP32 sobre BF16 original) |
| Idiomas soportados | Ruso (etiqueta `ru`); el autor declara que conserva capacidad en otros idiomas y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo de Basalt (repo de 34,4 GB); GGUF no disponible todavia |

## Arquitectura y entrenamiento

El modelo parte de los pesos originales de Qwen4-35B-A3B y de la build NVFP4 para Basalt de jesdga (fechada el 8 de diciembre). La arquitectura subyacente es un transformer con mezcla de expertos: 35.000 millones de parametros totales con 3.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.

El ajuste no es un fine-tuning completo, sino una modificacion del comportamiento linguistico centrada en la capa de salida. Se aplican cambios mas suaves en la probabilidad de tokens que en el enfoque Russian Fix LoRA y se reentrenan detectores en el `lm_head` que estiman la fuerza de correccion segun el contexto y el idioma esperado del siguiente token. La correccion se suma al `lm_head` original en BF16 trabajando en FP32 y el resultado se cuantiza a INT8; los expertos permanecen en NVFP4. Segun el autor, este diseno reduce la divergencia KL frente a la referencia en programacion (94,4%), matematicas (85,4%) e ingles (71,4%). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto en ruso con menor tasa de inserciones de tokens de otros alfabetos (3,49% de respuestas con inserciones a T=0,7 y 0,81% de frecuencia de error a T=1,0 en modo reasoning xhigh, segun las pruebas del autor).
- Cambio controlado de idioma: responde en ingles cuando se le pide explicitamente (50/55 a T=0,7; 47/55 a T=1,0 con reasoning xhigh).
- Preservacion de terminos tecnicos en ingles dentro de texto en ruso (50/50 y 49/50 en las pruebas del autor).
- Razonamiento con modo extendido (reasoning xhigh), que reduce errores e inserciones frente al modo reasoning off.
- Generacion de codigo Python: 25/25 funciones simples correctas en las pruebas del autor, con 21/25 coincidencias con la solucion de referencia en modo reasoning xhigh.
- Matematicas basicas: 25/25 en las pruebas del autor.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en ruso: el modelo mantiene conversaciones multi-turno en ruso con una tasa baja de deriva hacia otros alfabetos (0,81% de frecuencia de error en modo reasoning xhigh), lo que reduce la necesidad de postprocesado en respuestas de cara al usuario.
- Generacion de documentacion tecnica en ruso: al preservar terminos en ingles dentro de texto cirilico (49/50 en las pruebas del autor), es adecuado para manuales y guias donde los nombres de API, productos o comandos deben permanecer sin traducir.
- Traduccion y localizacion entre ruso e ingles: el cambio de idioma bajo peticion explicita (47-50 sobre 55) permite usarlo en flujos de traduccion donde el idioma de salida se controla por instruccion.
- Asistencia de programacion en entornos rusoparlantes: genera funciones Python correctas (25/25 en pruebas simples) y conserva identificadores y terminos tecnicos en ingles, util para equipos que trabajan en ruso pero escriben codigo con nomenclatura inglesa.
- Razonamiento y resolucion de problemas matematicos basicos: el modo reasoning xhigh reduce errores y el modelo acierta 25/25 en aritmetica simple, adecuado para asistentes de calculo y verificacion en contextos educativos.
- Despliegue en infraestructura Basalt con NVFP4: al estar optimizado para esa cuantizacion, encaja en servidores con GPU que aprovechan FP4 para reducir huella de memoria de los expertos del MoE.
- Evaluacion comparativa de adaptaciones rusas: sirve como referencia para medir el impacto de correcciones de idioma en modelos MoE, con metricas publicadas de divergencia KL frente a Russian Fix LoRA.

## Benchmarks y rendimiento

Resultados publicados por el autor con T=0,7 y reasoning off:

| Test | NVFP4 original | Russian Fix v1 | Qwen4 Soviet |
|---|---:|---:|---:|
| Respuestas en ruso con inserciones ajenas | 149/372 | 24/372 | 13/372 |
| Proporcion de respuestas con inserciones | 40,05% | 6,45% | 3,49% |
| Cambio a ingles bajo peticion | 51/55 | 44/55 | 50/55 |
| Preservacion de terminos en ingles | 50/50 | 50/50 | 50/50 |
| Matematicas simples | 25/25 | 25/25 | 25/25 |
| Funciones Python simples (estructura) | 25/25 | 25/25 | 25/25 |

Resultados con T=1,0 y reasoning xhigh:

| Test | Original | Russian Fix v1 | Soviet |
|---|---:|---:|---:|
| Respuestas con inserciones ajenas | 27/372 | 4/372 | 3/372 |
| Frecuencia de error | 7,26% | 1,08% | 0,81% |
| Cambio a ingles bajo peticion | 44/55 | 35/55 | 47/55 |
| Traduccion de referencia presente | 46/55 | 39/55 | 43/55 |
| Preservacion de terminos en ingles | 48/50 | 49/50 | 49/50 |
| Matematicas simples | 25/25 | 25/25 | 25/25 |
| Python, coincidencia con referencia | 22/25 | 21/25 | 21/25 |
| Python, correccion de soluciones | 25/25 | 25/25 | 25/25 |

Reduccion de divergencia KL respecto a Russian Fix LoRA:

| Area | Russian Fix | Soviet | Reduccion |
|---|---:|---:|---:|
| Programacion | 0,03241 | 0,00182 | 94,4% |
| Matematicas | 0,03046 | 0,00444 | 85,4% |
| Ingles | 0,00259 | 0,00074 | 71,4% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 34,4 GB, por lo que la inferencia en NVFP4 requiere al menos esa cantidad de memoria, mas el espacio de activaciones y KV cache. Con contexto largo la huella crece de forma proporcional.
- GPU recomendadas: GPUs con soporte nativo de FP4, como la familia H100/H200 o Blackwell (B100/B200), que es donde NVFP4 se ejecuta de forma eficiente. En arquitecturas sin FP4 el rendimiento sera inferior.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB (RTX 4090) en esta cuantizacion; harian falta variantes mas agresivas (por ejemplo GGUF de baja precision), que el autor indica que llegaran tras el release.
- Opciones de despliegue: el modelo esta empaquetado para Basalt; no se mencionan integraciones con vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma principal | Licencia | Formato |
|---|---|---|---|---|---|
| Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt | 35B totales / 3B activos | no disponible | Ruso | Apache 2.0 | Basalt NVFP4 |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | Multilingue | Apache 2.0 (segun base) | safetensors |
| Qwen4-35B-A3B NVFP4 Basalt (jesdga) | 35B totales / 3B activos | no disponible | Multilingue | Apache 2.0 (segun base) | Basalt NVFP4 |
| Qwen4-35B-A3B-Russian-Fix-LoRA | 35B totales / 3B activos | no disponible | Ruso | no disponible | LoRA |

La diferencia principal frente a las alternativas es la correccion de idioma: Soviet reduce las inserciones ajenas al 3,49% (frente al 40,05% del NVFP4 original y el 6,45% de Russian Fix v1) y mejora el cambio a ingles bajo peticion (50/55 frente a 44/55 de Russian Fix v1). Frente al modelo base, la ventaja es el comportamiento en ruso; frente a Russian Fix LoRA, la ventaja es la preservacion de terminos en ingles y la menor divergencia en programacion y matematicas.

## Limitaciones y advertencias

- Modelo experimental: el autor lo describe como una solucion con metodos simples de ajuste y advierte de que metodos mas serios requeriran mas tiempo.
- Correccion no portable: esta optimizada para la cuantizacion NVFP4 de Basalt y no es adecuada para otras variantes de cuantizacion.
- Calidad de prosa no garantizada: el autor senala que la ausencia de inserciones en ingles no implica buena calidad textual, y que el 1% de errores restante sigue siendo visible en textos largos.
- Impacto en codigo no cuantificado con precision: las pruebas se hicieron con funciones simples de manual; el autor reconoce que el efecto de las correcciones sobre calidad de codigo en tareas reales no esta bien determinado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; el modelo hereda el comportamiento del base Qwen4-35B-A3B.
- Sesgos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no detalla condiciones adicionales ni si el modelo base impone alguna.
- Contexto: la longitud de contexto no esta documentada en la ficha; conviene verificarla antes de disenar flujos con ventanas largas.
- Disponibilidad de pesos GGUF: no disponibles todavia; el autor indica que se publicaran tras el release.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/softache/Russian_Qwen4-35B-A3B-NVFP4-Soviet.basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build NVFP4 para Basalt de referencia: https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Russian Fix LoRA de referencia: https://huggingface.co/0xHgageface/Qwen4-35B-A3B-Russian-Fix-LoRA
