# poseljacob/Inkling-2-Mini-tweet-v5

## Resumen

Inkling-2-Mini-tweet-v5 es un checkpoint de tipo LoRA publicado por el desarrollador independiente poseljacob, entrenado sobre el modelo base Inkling-2-Mini mediante la plataforma Tinker. El objetivo declarado del proyecto es generar tuits que resulten indistinguibles de los escritos por humanos, evitando los patrones estilisticos que los detectores de texto generado suelen identificar como "AI slop" (antitesis mecanicas, muletillas, estructuras repetitivas). El repositorio no publica el modelo base completo, sino los pesos del adaptador junto con un conjunto de artefactos auxiliares: un detector humano-vs-IA basado en un super-ensemble de tres arquitecturas (ModernBERT-base, DeBERTa-v3-large y RoBERTa-base), un verificador determinista denominado `voice_gate_v5`, scripts de entrenamiento y la metodologia completa.

El proyecto es relevante en el contexto de la deteccion de contenido generado por IA y del ajuste fino de bajo coste: el autor afirma haber entrenado el modelo con un presupuesto de 0 dolares en Tinker y publica tanto el dataset de entrenamiento y evaluacion como las trazas del proceso. La propuesta combina generacion (el escritor de tuits) y evaluacion (el detector y el verificador), lo que permite reproducir el ciclo completo de entrenamiento y validacion adversarial.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros ni la longitud de contexto del modelo base Inkling-2-Mini. El tamano del repositorio es de 2,8 GB, coherente con la presencia de pesos en formato safetensors de los distintos componentes (adaptador y modelos del detector), aunque el desglose no se detalla en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; adaptador LoRA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El componente principal es un adaptador LoRA entrenado sobre el modelo base Inkling-2-Mini mediante Tinker, una plataforma de ajuste fino gestionado. El checkpoint publicado corresponde a los pesos del sampler (`sampler_weights/unbiased_writer_v5-rest-final`) y no al modelo fusionado, por lo que para su uso es necesario disponer del modelo base y aplicar el adaptador. No se especifican en la informacion disponible el rango del LoRA, los hiperparametros de entrenamiento ni el volumen de tokens utilizado.

El proyecto incorpora ademas un detector humano-vs-IA construido como super-ensemble de tres arquitecturas transformer encoder: ModernBERT-base, DeBERTa-v3-large y RoBERTa-base. Segun la model card, este detector alcanza un ROC-AUC del 92,6 % sobre autores no vistos durante el entrenamiento. El verificador `voice_gate_v5` es un componente determinista (no neuronal) que filtra construcciones retoricas y muletillas tipicas de texto generado. El dataset asociado, `poseljacob/tweet-human-vs-ai-v5`, contiene los datos de entrenamiento y evaluacion junto con las trazas del proceso, y la metodologia completa se documenta en `METHODOLOGY.md`.

## Capacidades

- Generacion de texto breve en estilo tuit, orientada a reducir marcadores estilisticos de texto generado por IA.
- Produccion de texto libre de antitesis mecanicas y muletillas segun la evaluacion del autor (100 % en 71 prompts no vistos de 10 autores reservados).
- Deteccion humano-vs-IA mediante el super-ensemble de tres arquitecturas publicado en el mismo repositorio.
- Verificacion determinista de estilo mediante `voice_gate_v5`.
- Prediccion de engagement ("Hit Predictor LoRA" complementario, con 86,2 % de precision global declarada).
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Generacion de contenido para redes sociales: el adaptador puede aplicarse sobre Inkling-2-Mini para redactar tuits con un estilo que evite los patrones retoricos detectados como generados por IA, util para cuentas que buscan un tono natural.
- Evaluacion de autenticidad de texto: el super-ensemble ModernBERT + DeBERTa-v3 + RoBERTa puede desplegarse como clasificador para estimar si un tuit es humano o generado, con 92,6 % de ROC-AUC reportado sobre autores no vistos.
- Filtrado previo en pipelines editoriales: `voice_gate_v5` permite descartar de forma determinista borradores que contengan antitesis o muletillas antes de su publicacion, sin coste de inferencia neuronal.
- Investigacion en deteccion adversarial: el repositorio publica generador, detector, dataset y trazas, lo que permite reproducir experimentos de carrera armamentistica entre escritor y detector.
- Analisis de engagement: el Hit Predictor LoRA complementario puede usarse para puntuar pares de tuits y estimar cual tiene mayor probabilidad de rendir mejor, con 86,2 % de precision declarada.
- Prototipado de bajo coste: el flujo de entrenamiento en Tinker con coste declarado de 0 dolares sirve como referencia para equipos que quieran iterar adaptadores LoRA sobre modelos pequenos sin infraestructura propia.

## Benchmarks y rendimiento

Los unicos resultados publicados son los del autor en la model card, sin comparacion estandarizada con benchmarks academicos (MMLU, HumanEval, GSM8K no aparecen):

| Metrica | Resultado declarado |
|---|---|
| Blind Arena v5, puntuacion humana media (3 modelos adversarios OSS) | 68,0 % frente a 13,9 % de Claude Opus 5.5 |
| Logic-OK en Blind Arena v5 | 10/10 |
| Limpieza estilistica en Blind Arena v5 | 10/10 |
| Prompts sin antitesis ni muletillas | 100 % sobre 71 prompts no vistos de 10 autores reservados |
| ROC-AUC del detector (autores no vistos) | 92,6 % |
| Precision por pares del detector vs. Opus Standard | 96,2 % |
| Precision por pares del detector vs. Opus "Casual" | 96,8 % |
| Precision por pares del detector vs. Writer v3 | 91,5 % |
| Precision por pares del detector vs. Writer v4 adversarial | 93,0 % |
| Hit Predictor LoRA, precision global | 86,2 % |
| Hit Predictor LoRA, consistencia en intercambio | 93,1 % |
| Hit Predictor LoRA, transferencia zero-shot | 100,0 % |

Estos datos proceden exclusivamente de la evaluacion interna del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (depende del modelo base Inkling-2-Mini, cuyos parametros no se publican).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se especifican en la informacion disponible; el adaptador es un LoRA en safetensors que requiere cargar el modelo base y fusionarlo o aplicarlo en tiempo de inferencia.
- Latencia y throughput: no disponibles.
- Nota: el detector asociado (ModernBERT-base + DeBERTa-v3-large + RoBERTa-base) es un ensemble de encoders pequenos y podria ejecutarse en hardware modesto, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (escritores de tuits ajustados con LoRA o detectores humano-vs-IA publicados con metodologia abierta). La unica referencia comparativa de la model card es Claude Opus 5.5, usado como adversario en la Blind Arena v5, pero no se trata de un modelo de la misma categoria ni se aportan sus especificaciones.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-tweet-v5 | no disponible | no disponible | 68,0 % puntuacion humana media en Blind Arena v5 (autor) | MIT | Hugging Face |
| Claude Opus 5.5 | no disponible | no disponible | 13,9 % puntuacion humana media en Blind Arena v5 (autor) | propietaria | API |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks proceden unicamente de la evaluacion interna del autor y no han sido replicados de forma independiente; deben tratarse con cautela.
- El repositorio contiene un adaptador LoRA, no un modelo completo: su uso exige disponer del modelo base Inkling-2-Mini y de la infraestructura para aplicarlo.
- No se publican datos sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en dominios distintos al de tuits.
- El modelo esta especializado en texto breve de redes sociales; su rendimiento en tareas de razonamiento, codigo o matematicas no esta documentado.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- La licencia MIT permite uso comercial, pero el modelo base Inkling-2-Mini puede tener condiciones propias que no se detallan en esta ficha.
- El detector asociado puede presentar sesgos hacia los estilos presentes en el dataset de entrenamiento y degradarse frente a generadores no vistos.
- El verificador `voice_gate_v5` es determinista y basado en reglas: puede producir falsos positivos o negativos en estilos legitimos que coincidan con los patrones filtrados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Metodologia completa: https://huggingface.co/poseljacob/Inkling-2-Mini-tweet-v5/blob/main/METHODOLOGY.md
- Checkpoint en Tinker: tinker://480f3ca7-0631-533b-9ae8-adc357c500ed:train:0/sampler_weights/unbiased_writer_v5-rest-final
