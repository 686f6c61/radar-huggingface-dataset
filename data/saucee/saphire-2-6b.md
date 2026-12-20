# Saucee/saphire-2.6b

## Resumen

Saphire-2.6B es un proyecto de investigacion abierto, desarrollado por el usuario Saucee, que parte del modelo donante LiquidAI/LFM2.5-2.6B (2.600 millones de parametros, arquitectura hibrida LFM2 de bloques convolucionales y de atencion). Su objetivo declarado es demostrar "inteligencia genuina en modelos pequenos": alcanzar al menos el doble de la puntuacion de referencia Ruby v0.16 en un panel verificable de tareas de razonamiento, mediante un curriculum verificable, RLVR con GRPO, destilacion de un profesor frontera y experimentos de cirugia arquitectonica.

El repositorio se presenta como el hogar vivo del proyecto: pesos, adaptadores LoRA, informes de evaluacion y scripts. En el momento de la consulta, el propio autor indica explicitamente que no se han publicado pesos entrenados: la model card es un esqueleto y las cifras objetivo no deben interpretarse como resultados. Por tanto, se trata de un proyecto en fase de andamiaje, no de un modelo listo para inferencia.

Su relevancia actual es metodologica: documenta un enfoque reproducible de entrenamiento para modelos pequenos con recompensas programaticas no manipulables, y sirve como referencia para quien quiera seguir o replicar ese tipo de pipeline sobre un donante de pesos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 hibrida (bloques de convolucion + atencion), ajustada para chat (segun el donante) |
| Parametros totales | 2,6 mil millones (2.6B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (GGUF planificado en la fase P5) |
| Idiomas soportados | ingles (en) |
| Licencia | LFM Open License (other), heredada del donante |
| Formato de pesos | no disponible; se preve adaptadores LoRA cargables con PEFT sobre el donante |

## Arquitectura y entrenamiento

La arquitectura base es la del donante LiquidAI/LFM2.5-2.6B: un modelo hibrido LFM2 que combina bloques convolucionales y de atencion, ajustado para conversacion. Saphire se plantea como obra derivada, de modo que todos los terminos de licencia del donante (atribucion, uso aceptable, redistribucion) se trasladan al repositorio y a cualquier adaptador o artefacto cuantizado que se publique.

El plan de entrenamiento descrito consta de cinco etapas: un curriculum verificable con tareas de respuesta programatica y no manipulable (puzles logicos tipo zebra, aritmetica, baterias de juicio estructurado); un arranque en caliente con SFT mediante LoRA sobre ese curriculum; RLVR con GRPO frente a recompensas programaticas; destilacion de trazas filtradas por verificador procedentes de un profesor frontera, mas auto-juego; y cirugia arquitectonica (bucles recurrentes de bloques, injerto de metacognicion, manipulacion de profundidad) para ganar profundidad de razonamiento sin anadir parametros. Ninguna de estas fases consta como completada en la lista de estado del repositorio.

## Capacidades

- Generacion de texto en ingles, con el pipeline declarado `text-generation`.
- Razonamiento logico y aritmetico: el curriculum objetivo incluye puzles zebra de distintos tamanos y baterias de juicio.
- No consta soporte de tool calling ni de function calling.
- No consta soporte de agentes ni de razonamiento multi-paso en produccion (solo como objetivo de investigacion).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- No se declaran capacidades de vision, audio ni modo de pensamiento.
- Estado actual: no utilizable para inferencia, segun la propia model card.

## Casos de uso

- Investigacion reproducible en RLVR: el repositorio documenta recetas de SFT con LoRA y GRPO con recompensas programaticas, util como plantilla para experimentos academicos sobre modelos de 2-3B.
- Evaluacion de curriculums verificables: el panel de tareas zebra y la bateria de juicio permiten medir ganancias de razonamiento con respuestas comprobables por programa, sin juicio humano.
- Estudio de destilacion desde un profesor frontera: las trazas filtradas por verificador descritas en el plan sirven para analizar cuando la destilacion aporta frente a RLVR puro.
- Experimentos de cirugia arquitectonica: los bucles recurrentes de bloques y el injerto de metacognicion son un banco de pruebas para investigar profundidad efectiva sin aumentar parametros.
- Base para adaptadores LoRA sobre LFM2.5-2.6B: el codigo previsto carga el donante con Transformers y PEFT y aplica el adaptador desde un subdirectorio, lo que facilita comparar variantes por ejecucion.
- Referencia metodologica para equipos que quieran construir modelos pequenos con objetivos medibles y criterios pass/fail en tareas cercanas al techo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una tabla de objetivos frente a la referencia Ruby v0.16, que se reproduce a continuacion unicamente como objetivos declarados, no como resultados:

| Tarea | Ruby v0.16 | Objetivo Saphire (2x) |
|---|---|---|
| Zebra 2x2 | 80% | 100% |
| Zebra 2x3 | 65% | 130% (satura, se registra como pass/fail) |
| Zebra 2x4 | 62,5% | 100% |
| Zebra 3x2 | 62,5% | 100% |
| Zebra 3x3 | 35% | 70% |
| Zebra 3x4 | 17,5% | 35% |
| Bateria de juicio | 69/72 | 72/72 (satura) |
| GSM8K | pendiente | pendiente |

El autor indica que la afirmacion de "2x" se evaluara sobre la puntuacion compuesta del panel, no sobre celdas individuales saturadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general para un modelo denso de 2,6B, cabria esperar del orden de 5-6 GB en FP16 y 2-3 GB en cuantizaciones de 4 bits, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; la fase P5 contempla cuantizacion GGUF y prueba local con Ollama.
- Opciones de despliegue: Transformers con PEFT para adaptadores sobre el donante; GGUF/Ollama planificados. vLLM y TGI no constan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saphire-2.6B | 2,6B | no disponible | sin pesos publicados | LFM Open License | esqueleto, sin inferencia |
| LiquidAI/LFM2.5-2.6B (donante) | 2,6B | no disponible | no disponible en esta ficha | LFM Open License | pesos abiertos en Hugging Face |
| Alternativas de ~2-3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es con el donante, del que Saphire hereda arquitectura y licencia. No se dispone de datos de rendimiento de ninguno de los dos en la informacion proporcionada.

## Limitaciones y advertencias

- No hay pesos entrenados publicados: el modelo no puede usarse para inferencia y las cifras objetivo no son resultados.
- El codigo de carga con PEFT que aparece en la model card no ha sido validado contra ningun adaptador publicado.
- Solo ingles: no hay soporte declarado de otros idiomas.
- Licencia LFM Open License con terminos de atribucion, uso aceptable y redistribucion heredados del donante; conviene revisar el uso comercial antes de integrarlo.
- Riesgo de alucinacion y sesgos: no evaluados, al no existir artefactos entrenados.
- El objetivo de duplicar Ruby v0.16 se mide sobre un panel propio definido por el autor, no sobre benchmarks estandar de la comunidad, lo que limita la comparabilidad externa.
- Proyecto de investigacion unipersonal con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Saucee/saphire-2.6b
- Dataset / curriculum: https://huggingface.co/datasets/Saucee/saphire-curriculum
- Modelo donante: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Plan del proyecto: docs/PLAN.md (dentro del repositorio)
- Seguimiento de fases: PROGRESS.md (dentro del repositorio)
