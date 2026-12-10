# NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora

## Resumen

El modelo `qwen2.5-3b-cryptograms-reasoning-lora` es un adaptador LoRA (PEFT) sobre Qwen2.5-3B-Instruct, desarrollado por NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027). Su proposito es resolver pistas de criptogramas neerlandeses (cryptogrammen), un tipo de pasatiempo linguistico en el que cada pista contiene un juego de palabras y la respuesta es una palabra, nombre o expresion existente. El adaptador recibe la pista junto con su enumeracion (numero de letras) y genera un razonamiento en cuatro pasos fijos (Directe link, Woordspel, Constructie, Controle) que termina con una linea `Antwoord: <oplucion>`.

El modelo no busca ser un asistente general, sino servir como objeto de estudio empirico: el proyecto compara si anadir pasos de razonamiento en los datos de entrenamiento mejora la capacidad de resolver criptogramas frente a entrenar directamente pista → respuesta. El resultado del estudio es negativo: en el conjunto de test de 100 pistas, el adaptador con razonamiento obtiene un 1,0 % de exact match con decodificacion greedy, identico al modelo base sin ajuste fino y al adaptador pista → respuesta. Con 20 muestras por pista (pass@20), alcanza un 3,0 %, frente al 2,0 % del modelo base.

Se trata, por tanto, de un artefacto de investigacion pequeno (0,1 GB de repositorio, solo pesos del adaptador) sobre una base de 3 mil millones de parametros, con licencia qwen-research y uso restringido a investigacion y evaluacion no comerciales. Su relevancia es metodologica: documenta de forma rigurosa, con intervalos bootstrap y diferencias pareadas, que el razonamiento supervisado no aporta mejoras medibles en esta tarea con este tamano de modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-3B-Instruct |
| Parametros totales | 3 mil millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors y se aplica sobre el base, que admite las cuantizaciones habituales del ecosistema (no confirmado por el autor) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | qwen-research (other), solo investigacion y evaluacion no comerciales |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-3B-Instruct, un transformer decoder-only de 3 mil millones de parametros, mediante LoRA (Low-Rank Adaptation) con la libreria PEFT. El entrenamiento se realiza dos veces por cada modelo base con los mismos datos, prompt, hiperparametros y semilla: una variante pista → respuesta y otra pista → razonamiento → respuesta. La unica diferencia entre ambas es la presencia de los cuatro pasos de razonamiento en el texto objetivo. El adaptador aqui descrito corresponde a la variante con razonamiento sobre Qwen2.5-3B-Instruct.

El conjunto de datos es `NLPDutchCryptograms/DutchCryptograms-Reasoning`, con pistas de criptogramas neerlandeses y sus razonamientos estructurados. El conjunto de test consta de 100 pistas no usadas en entrenamiento ni en seleccion de checkpoint; el de validacion, de 50 pistas. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si hubo RLHF o DPO. La innovacion tecnica del trabajo no reside en la arquitectura, sino en el diseno experimental controlado (mismos hiperparametros y semilla entre variantes) y en la evaluacion con intervalos bootstrap pareados.

## Capacidades

- Generacion de texto en neerlandes orientada a la resolucion de pistas de criptogramas.
- Razonamiento estructurado en cuatro pasos fijos: `Directe link`, `Woordspel`, `Constructie` y `Controle`, seguido de la respuesta en la linea `Antwoord:`.
- Resolucion de juegos de palabras y construcciones morfologicas del neerlandes (incluido el digrafo *ij*, que cuenta como una sola letra en la enumeracion).
- Ajuste a la longitud de la respuesta segun la enumeracion indicada en la pista (metrica "right length").
- Generacion con muestreo multiple (temperatura 0,7 y top_p 0,95) para explorar candidatos, evaluada mediante pass@20.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking nativo mas alla del razonamiento textual aprendido.
- Capacidad multilingue limitada al neerlandes para esta tarea; el modelo base soporta mas idiomas, pero el adaptador no ha sido evaluado en ellos.

## Casos de uso

- Investigacion sobre razonamiento supervisado: el adaptador sirve como condicion experimental para estudiar si los pasos de razonamiento en los datos de entrenamiento mejoran tareas de resolucion linguistica, con un diseno controlado y resultados reproducibles.
- Evaluacion de adaptadores LoRA sobre modelos pequenos: permite analizar el efecto del ajuste fino en tareas de dominio estrecho con bases de 1,5B, 3B y 14B, comparando exact match y pass@20 entre variantes.
- Generacion de candidatos para pasatiempos: con muestreo multiple (pass@20), el modelo puede producir varias respuestas candidatas por pista para que un humano o un sistema posterior las filtre, dado que la exactitud individual es muy baja.
- Docencia en PLN: util como ejemplo practico de pipeline PEFT, formato de prompt estricto y evaluacion con intervalos bootstrap en un curso universitario.
- Analisis de errores linguisticos: el formato de cuatro pasos permite inspeccionar en que fase falla el modelo (link directo, juego de palabras, construccion o control), lo que facilita estudios cualitativos sobre el neerlandes.
- Reproducibilidad de experimentos: junto con el codigo y el dataset publicados, permite replicar el estudio completo y verificar las diferencias pareadas reportadas.
- Prototipado de asistentes de pasatiempos en neerlandes: como componente de un sistema mayor que combine el modelo con busquedas en diccionarios o verificacion de longitud, aunque su rendimiento individual es insuficiente para uso autonomo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de test de 100 pistas (intervalos bootstrap del 95 % entre corchetes):

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-3B-Instruct sin ajuste fino | 1,0 [0,0; 3,0] | 14,0 | 2,0 [0,0; 5,0] |
| LoRA, pista → respuesta | 1,0 [0,0; 3,0] | 27,0 | 3,0 [0,0; 7,0] |
| LoRA, pista → razonamiento → respuesta (este adaptador) | 1,0 [0,0; 3,0] | 10,0 | 3,0 [0,0; 7,0] |

Diferencias pareadas (puntos porcentuales):

| Diferencia pareada | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +0,0 [−3,0; +3,0] | +1,0 [+0,0; +3,0] |
| Adaptador con razonamiento − adaptador pista → respuesta | +0,0 [−3,0; +3,0] | +0,0 [−4,0; +4,0] |

En validacion (50 pistas, greedy): modelo base 0/50; pista → respuesta 4/50; pista → razonamiento → respuesta 0/50. Conclusion del autor: anadir el razonamiento no mejoro el exact match en ninguno de los modelos base evaluados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia general del modelo base de 3B en precision completa (fp16), se situaria en torno a 6-7 GB, y en cuantizaciones de 4 bits en torno a 2-3 GB; estas cifras no las declara el autor y deben tratarse como estimaciones.
- GPU recomendadas: no especificadas por el autor. El modelo base de 3B es manejable en GPUs de consumo, pero no hay datos oficiales de latencia ni throughput.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del base, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: el autor documenta el uso con `transformers` (probado con 5.20.2), `peft` (0.21.3), `torch` y `accelerate`, cargando el adaptador sobre `Qwen/Qwen2.5-3B-Instruct` en la revision `aa8e72537993ba99e69dfaafa59ed015b17504d1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

Comparativa con los demas adaptadores del mismo estudio sobre Qwen2.5, segun los datos de la model card:

| Modelo | Base | Variante | Exact match test (%) | pass@20 (%) | Licencia |
|---|---|---|---|---|---|
| Este adaptador | Qwen2.5-3B-Instruct | razonamiento | 1,0 | 3,0 | qwen-research |
| qwen2.5-3b-cryptograms-answer-lora | Qwen2.5-3B-Instruct | respuesta | 1,0 | 3,0 | qwen-research |
| qwen2.5-1.5b-cryptograms-answer-lora / reasoning-lora | Qwen2.5-1.5B-Instruct | ambas | no disponible en la informacion | no disponible | qwen-research |
| qwen2.5-14b-cryptograms-answer-lora / reasoning-lora | Qwen2.5-14B-Instruct | ambas | no disponible en la informacion | no disponible | qwen-research |

No se dispone de datos de benchmarks de modelos alternativos fuera de este estudio para la tarea de criptogramas neerlandeses; la comparativa con modelos genericos de proposito general no seria significativa para esta tarea especifica.

## Limitaciones y advertencias

- Rendimiento muy bajo: 1,0 % de exact match con greedy y 3,0 % de pass@20 en test; no es apto para uso autonomo en produccion.
- El razonamiento supervisado no aporta mejora medible: las diferencias pareadas son nulas en exact match y no significativas en pass@20.
- La metrica "longitud correcta" empeora con este adaptador (10,0 %) frente al adaptador pista → respuesta (27,0 %) y al modelo base (14,0 %).
- En validacion, el adaptador con razonamiento acierta 0 de 50 pistas con greedy, frente a 4/50 del adaptador pista → respuesta.
- Riesgo de alucinacion elevado: el modelo puede generar razonamientos plausibles pero incorrectos y respuestas que no existen en neerlandes.
- Ambito limitado al neerlandes y a la tarea de criptogramas; no evaluado en otros dominios ni idiomas.
- El prompt debe ser exactamente el usado en entrenamiento (mensaje de sistema en neerlandes, pista con enumeracion e instruccion de terminar con `Antwoord: <oplucion>`); desviarse de ese formato degrada el resultado.
- Licencia qwen-research: uso restringido a investigacion y evaluacion no comerciales; revisar los terminos antes de cualquier uso comercial.
- Proyecto de curso con version `v1.0`; sin mantenimiento garantizado ni validacion independiente de los resultados (las metricas del model-index figuran como no verificadas).
- Intervalos de confianza amplios (por ejemplo, exact match [0,0; 3,0]) que reflejan la alta incertidumbre con solo 100 pistas de test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-reasoning-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo del estudio: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Adaptador pista → respuesta (3B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador razonamiento (1.5B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-reasoning-lora
- Adaptador respuesta (1.5B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
- Adaptador razonamiento (14B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Adaptador respuesta (14B): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Adaptador razonamiento (14B, lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora-lr1e-4
- Adaptador respuesta (14B, lr 1e-4): https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
