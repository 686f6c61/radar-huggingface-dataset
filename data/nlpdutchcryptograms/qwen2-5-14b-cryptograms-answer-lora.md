# NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora

## Resumen

`qwen2.5-14b-cryptograms-answer-lora` es un adaptador LoRA (PEFT) sobre el modelo base Qwen/Qwen2.5-14B-Instruct, desarrollado por el grupo NLPDutchCryptograms en el marco de un proyecto de curso de PLN en la KU Leuven (2026-2027). Su unica tarea es resolver pistas de criptogramas neerlandeses (cryptogrammen): dado un enunciado con su enumeracion, el modelo devuelve una unica linea con el formato `Antwoord: ...`.

El adaptador no busca ser un modelo generalista, sino una pieza de un estudio controlado sobre si los pasos de razonamiento en los datos de entrenamiento ayudan a resolver pistas cripticas. Cada modelo base se afino dos veces con los mismos datos, prompt, hiperparametros y semilla: una variante clue → answer (esta) y otra clue → reasoning → answer. La conclusion del estudio es negativa para todos los modelos base: anadir razonamiento no mejora el exact match en el conjunto de test.

El modelo base Qwen2.5-14B-Instruct aporta la arquitectura y el conocimiento linguistico del neerlandes; el adaptador solo modifica el comportamiento de salida hacia el formato y la tarea de criptogramas. El repositorio ocupa 0,3 GB y la licencia es CC BY-SA 4.0, lo que impone obligaciones de atribucion y comparticion bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder-only (Qwen2.5-14B-Instruct) |
| Parametros totales | 14B en el modelo base; el adaptador LoRA anade un subconjunto no especificado (repo de 0,3 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | neerlandes (nl) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre Qwen2.5-14B-Instruct mediante PEFT/LoRA. El prompt de entrenamiento es fijo: un mensaje de sistema en neerlandes que describe la tarea de criptogramas, seguido de la pista con su enumeracion y la instruccion de terminar con una linea `Antwoord: <oplossing>`. El dataset es NLPDutchCryptograms/DutchCryptograms-Reasoning, con una particion de test de 100 pistas no usadas ni para entrenamiento ni para seleccion de checkpoint, y una particion de validacion de 50 pistas usada para elegir el checkpoint.

El diseno experimental compara dos objetivos con identicos datos, prompt, hiperparametros y semilla: clue → answer y clue → reasoning → answer. La unica diferencia es la presencia de pasos de razonamiento en el texto objetivo. Se probaron varias tallas de Qwen2.5 (1.5B, 3B y 14B) y una variante del 14B con learning rate 1e-4. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La innovacion metodologica es el control estricto de variables para aislar el efecto del razonamiento, no una innovacion arquitectonica.

## Capacidades

- Resolucion de pistas de criptogramas neerlandeses: recibe una pista con enumeracion y devuelve una linea `Antwoord: ...`.
- Generacion de texto en neerlandes heredada del modelo base Qwen2.5-14B-Instruct.
- Razonamiento y comprension linguistica del neerlandes: el adaptador se apoya en el conocimiento del modelo base, no lo sustituye.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el adaptador.
- Soporte de agentes y razonamiento multi-paso: no disponible; el adaptador esta especializado en una respuesta de una sola linea.
- Capacidades multilingues: limitadas al neerlandes segun la model card (language: nl).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio en el adaptador.

## Casos de uso

- Resolucion asistida de criptogramas en neerlandes: el adaptador recibe la pista y la enumeracion y devuelve una respuesta en el formato entrenado; es adecuado para integrarse en una herramienta de ayuda a crucigramistas que muestre la respuesta como sugerencia.
- Evaluacion de investigacion sobre razonamiento en PLN: sirve como condicion de control (clue → answer) frente a la variante clue → reasoning → answer para medir el efecto del razonamiento en tareas cripticas.
- Generacion de candidatos con pass@20: con 20 muestras por pista (temperatura 0,7, top_p 0,95) se obtiene al menos una respuesta correcta en el 12 % de las pistas, util para un sistema de ranking que filtre candidatos.
- Banco de pruebas de robustez linguistica en neerlandes: permite estudiar errores tipicos (longitud incorrecta, juego de palabras no captado) con el analisis de errores publicado en el repositorio de codigo.
- Prototipo educativo de PLN: el par adaptador + dataset + codigo permite reproducir el experimento en un curso o taller con un solo GPU de 24 GB o mas.
- Filtrado de candidatos por longitud: la metrica de longitud correcta (32 % en este adaptador frente al 20 % del base) permite usar el modelo como generador de hipotesis que luego se validan contra la enumeracion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (test de 100 pistas; intervalos bootstrap del 95 % entre corchetes):

| Sistema | Exact match (%) | Longitud correcta (%) | pass@20 (%) |
|---|---|---|---|
| Qwen2.5-14B-Instruct sin ajuste | 4,0 [1,0; 8,0] | 20,0 | 9,0 [4,0; 15,0] |
| LoRA clue → answer (este adaptador) | 4,0 [1,0; 8,0] | 32,0 | 12,0 [6,0; 19,0] |
| LoRA clue → reasoning → answer | 0,0 [0,0; 0,0] | 12,0 | 14,0 [7,0; 21,0] |

Diferencias pareadas (puntos porcentuales):

| Comparacion | Exact match | pass@20 |
|---|---|---|
| Este adaptador − modelo base | +0,0 [−4,0; +4,0] | +3,0 [−4,0; +9,0] |
| Adaptador con razonamiento − adaptador answer | −4,0 [−8,0; −1,0] | +2,0 [−4,0; +8,0] |

En validacion (50 pistas, decodificacion greedy): modelo base 3/50; clue → answer 5/50; clue → reasoning → answer 1/50. El autor senala que el adaptador iba por delante del base en validacion, pero en test empatan. Un intervalo [0,0; 0,0] indica que no se resolvio ninguna pista, no que la tasa real sea cero.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 14B en FP16 requiere aproximadamente 28 GB de VRAM solo para pesos; en cuantizacion de 8 bits, unos 14-16 GB; en 4 bits, unos 8-10 GB. El adaptador anade una cantidad marginal (repo de 0,3 GB).
- GPU recomendadas: A100 40/80 GB o H100 para FP16 sin cuantizar; RTX 4090 (24 GB) para FP16 con offloading parcial o para 8 bits; RTX 3090/4080 (16-24 GB) para cuantizacion de 8 o 4 bits.
- Cabe en GPU de consumo: si, en GPUs de 24 GB con cuantizacion de 8 bits y en GPUs de 16 GB con 4 bits, con posibles limitaciones de velocidad.
- Opciones de despliegue: transformers + peft (probado con transformers 5.20.2 y peft 0.21.3), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se fusiona el adaptador con el base y se convierte a GGUF, y TGI con adaptadores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-14B + LoRA answer) | 14B + LoRA | no disponible | Exact match 4,0 %; pass@20 12,0 % | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-14b-cryptograms-reasoning-lora | 14B + LoRA | no disponible | Exact match 0,0 %; pass@20 14,0 % | CC BY-SA 4.0 | Hugging Face |
| Qwen2.5-14B-Instruct sin ajuste | 14B | no disponible | Exact match 4,0 %; pass@20 9,0 % | no disponible en la informacion | Hugging Face |
| qwen2.5-3b-cryptograms-answer-lora | 3B + LoRA | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |
| qwen2.5-1.5b-cryptograms-answer-lora | 1,5B + LoRA | no disponible | no disponible | CC BY-SA 4.0 | Hugging Face |

La comparativa relevante es interna al estudio: el adaptador answer iguala al base en exact match y mejora en longitud correcta (32 % frente a 20 %) y pass@20 (12 % frente a 9 %), mientras que la variante con razonamiento empeora el exact match.

## Limitaciones y advertencias

- Rendimiento bajo en la tarea: exact match del 4 % en test, identico al modelo base sin ajuste. No es un solucionador fiable de criptogramas.
- El razonamiento en los datos de entrenamiento no mejoro el exact match en test para ningun modelo base del estudio; la variante con razonamiento obtuvo 0 % en exact match.
- Sesgos conocidos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base Qwen2.5-14B-Instruct.
- Riesgo de alucinacion: alto en una tarea de recuperacion lexica con juego de palabras; el modelo puede producir respuestas con longitud incorrecta (solo el 32 % de las respuestas en test respetaron la enumeracion).
- Limitacion de idioma: entrenado y evaluado solo en neerlandes; el uso en otros idiomas no esta validado.
- Restricciones de licencia: CC BY-SA 4.0 obliga a atribucion y a compartir las obras derivadas bajo la misma licencia; revisar compatibilidad con el uso comercial previsto.
- Dependencia del prompt: el adaptador exige el mensaje de sistema y el formato de entrenamiento; desviarse de ese prompt degrada la salida.
- El adaptador no sustituye al modelo base: requiere cargar Qwen2.5-14B-Instruct, con el coste de VRAM asociado.
- Los resultados del model-index no estan verificados (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset: https://huggingface.co/datasets/NLPDutchCryptograms/DutchCryptograms-Reasoning
- Codigo y analisis de errores: https://github.com/NLPDutchCryptograms/DutchCryptograms-Reasoning-code
- Variante con razonamiento: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-reasoning-lora
- Variante con learning rate 1e-4: https://huggingface.co/NLPDutchCryptograms/qwen2.5-14b-cryptograms-answer-lora-lr1e-4
- Adaptador 3B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-3b-cryptograms-answer-lora
- Adaptador 1.5B: https://huggingface.co/NLPDutchCryptograms/qwen2.5-1.5b-cryptograms-answer-lora
