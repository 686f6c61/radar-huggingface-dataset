# vikramlaishram/SHADOW-Adaptive-Investigator-Gemma-3-4B

## Resumen

SHADOW-Adaptive-Investigator-Gemma-3-4B es un adaptador LoRA de tipo PEFT desarrollado por vikramlaishram (Laishram Vikram Singh) sobre el modelo base google/gemma-3-4b-pt. Su proposito declarado es de investigacion: seleccionar la siguiente accion de investigacion entre dos pruebas disponibles, informar una unica explicacion restante, revisar el conjunto de explicaciones o abstenerse de juzgar. El prompt proporciona la regla que determina la decision correcta, de modo que un solo bit observado puede cambiar la eleccion optima.

El adaptador se entreno con 1.200 ejemplos sinteticos (600 pares) mediante aprendizaje supervisado LoRA a traves de Adaption AutoScientist, con rango 32, alpha 64, cinco epocas y tasa de aprendizaje 0,0002, aplicado a los siete tipos de proyeccion de atencion y feed-forward en 34 capas. El repositorio contiene unicamente el adaptador (59.604.992 parametros aprendidos, ~0,2 GB) y requiere los pesos base por separado.

Su relevancia es fundamentalmente metodologica: la evaluacion del propio autor muestra que el adaptador aprende a formatear la salida pero no a resolver la tarea. La puntuacion principal de cinco clases se mantiene en la linea base de accion constante, por lo que el modelo sirve para estudiar la diferencia entre formato y calidad de decision, no para uso autonomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 3 4B PT; rango 32, alpha 64, 34 capas |
| Parametros totales | 59.604.992 parametros aprendidos en el adaptador (pesos base no incluidos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre google/gemma-3-4b-pt, dirigido a los siete tipos de proyeccion de atencion y feed-forward a lo largo de 34 capas. El entrenamiento fue supervisado con 1.200 ejemplos sinteticos organizados en 600 pares, durante cinco epocas con tasa de aprendizaje 0,0002, mediante la plataforma Adaption AutoScientist.

La model card documenta varias incidencias del proceso: el lanzamiento solicito Qwen3.5 0.8B, pero la configuracion final identifica Google Gemma 3 4B PT y la exportacion nombra togethercomputer/gemma-3-4b-pt sin revision, con causa desconocida. La revision exacta del entrenador, el batching efectivo, la particion de entrenamiento y la seleccion final de columnas quedan sin confirmar. La vista de datos mejorada modifico 52 etiquetas originales y las columnas originales se seleccionaron en la configuracion inicial.

## Capacidades

- Generacion de texto en ingles orientada a una tarea acotada de seleccion de accion: elegir entre dos pruebas, informar una explicacion restante, revisar el conjunto de explicaciones o abstenerse.
- Aprendizaje de formato de salida: el adaptador logra iniciar con una letra permitida en 60/60 casos evaluados.
- Evaluacion de decisiones bajo reglas formales proporcionadas en el prompt.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidades multilingues: no disponible; solo se declara ingles.

## Casos de uso

- Estudio de formato frente a calidad de decision: el adaptador permite comparar si un modelo aprende a producir salidas bien formadas sin mejorar la precision de la decision, usando la evaluacion de 60 casos retenidos como referencia.
- Investigacion en evaluacion de adaptadores LoRA: sirve como caso documentado de un adaptador que mejora la validez del token inicial (0/60 a 60/60) mientras la metrica principal permanece en la linea base.
- Analisis de sesgos de accion: con 47 elecciones de A y 13 de B y 26 empates resueltos por orden de accion, es util para estudiar preferencias sistematicas inducidas por el entrenamiento.
- Reproduccion de experimentos de entrenamiento sintetico: los datos de configuracion (rango, alpha, epocas, tasa de aprendizaje, 1.200 ejemplos) permiten replicar el procedimiento y analizar el efecto de las 52 etiquetas modificadas.
- Comparacion de procedimientos deterministas frente a modelos: la model card indica que un procedimiento determinista que implementa la regla alcanza 60/60, lo que permite contrastar enfoques simbolicos y neuronales.
- Docencia y formacion en evaluacion de modelos: como ejemplo de por que las cifras de win share de plataforma (64% adaptado, 36% base, con denominador no divulgado) no equivalen a precision en datos retenidos.

## Benchmarks y rendimiento

Evaluacion sobre 60 casos sinteticos retenidos de dos contextos no vistos, con evaluacion determinista del siguiente token y aritmetica BF16 en CPU:

| Metrica principal | Gemma 3 4B PT | Con adaptador |
|---|---:|---:|
| Token de primera accion valido, vocabulario sin restriccion | 0/60 | 60/60 |
| Token de primera accion correcto, vocabulario sin restriccion | 0/60 | 12/60 |
| Correcto restringido a A-E | 12/60 | 12/60 |
| Ambas decisiones correctas en un par | 0/30 | 0/30 |
| Ajustes unicos informados correctamente | 0/12 | 0/12 |

El adaptador eligio A 47 veces y B 13 veces, con 26 empates en la puntuacion superior resueltos por orden de accion. Tres decisiones restringidas mejoraron y tres empeoraron. La plantilla incluida en la exportacion obtuvo 13/60 frente a 12/60; recalcular los cinco productos escalares finales a mayor precision elimino esa ventaja de un solo caso. Un procedimiento determinista que implementa la regla alcanza 60/60. Las cifras de plataforma (64% adaptado, 36% base) provienen de una comparacion separada con denominador no divulgado y no deben usarse como precision en datos retenidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el adaptador ocupa ~0,2 GB y requiere cargar los pesos base de Gemma 3 4B PT.
- GPU recomendadas: no disponible; la evaluacion del autor se ejecuto con aritmetica BF16 en CPU.
- Cabe en GPU de consumo: no disponible (depende de los pesos base, no cuantizados en esta informacion).
- Opciones de despliegue: no disponible; la model card menciona un ejemplo ejecutable local en USE.md que carga el adaptador contra los pesos de texto de Google fijados en la evaluacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SHADOW-Adaptive-Investigator-Gemma-3-4B | 59.604.992 en adaptador LoRA | no disponible | 12/60 en metrica principal (igual que base) | gemma | Hugging Face, 0 descargas |
| google/gemma-3-4b-pt (base) | no disponible en esta informacion | no disponible | 12/60 restringido a A-E; 0/60 sin restriccion | gemma | Hugging Face |
| Procedimiento determinista de la regla | no aplica | no aplica | 60/60 | no aplica | descrito en la model card |

No se dispone de datos de otros adaptadores comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La metrica principal de cinco clases permanece en la linea base de accion constante: el adaptador no mejora la calidad de la decision.
- El adaptador elige A 47 veces y B 13 veces, con 26 empates resueltos por orden de accion, lo que indica un sesgo marcado hacia la primera opcion.
- La model card declara explicitamente que el modelo no es apto para decisiones autonomas ni diagnostico en vivo.
- Solo se declara soporte de ingles.
- La licencia gemma (Gemma Terms of Use) incluye restricciones de uso en la seccion 3.2 aplicables a esta obra derivada; es necesario revisar el acuerdo y el Notice incluidos.
- Incertidumbre en la procedencia del entrenamiento: se solicito Qwen3.5 0.8B y se entreno sobre Gemma 3 4B PT, con revision del entrenador, batching efectivo y particion sin confirmar.
- La ventaja de 13/60 frente a 12/60 con la plantilla de la exportacion desaparece al recalcular a mayor precision.
- Las cifras de win share de plataforma (64%/36%) no son una medida de precision en datos retenidos.
- Riesgo de alucinacion y sesgos generales: no documentados especificamente en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vikramlaishram/SHADOW-Adaptive-Investigator-Gemma-3-4B
- Modelo base: https://huggingface.co/google/gemma-3-4b-pt
- Terminos de uso de Gemma: https://gemma.ai/resources/terms/
- Ejemplo local: USE.md (referenciado en la model card, sin URL directa en la informacion proporcionada)
