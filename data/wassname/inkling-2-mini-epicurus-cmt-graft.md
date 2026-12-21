# wassname/inkling-2-mini-epicurus-cmt-graft

## Resumen

Inkling 2 Mini — Epicurus es un adaptador LoRA de caracter constitucional construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario de Hugging Face `wassname` y aplica una tecnica de "constitutional midtraining" post-hoc, conocida como grafting Base-to-Instruct, para inyectar una personalidad y un marco de razonamiento epicureo sin necesidad de system prompt. El adaptador se compone de forma lineal y exacta de dos LoRA de rango 32 (uno entrenado sobre el checkpoint Base en texto plano y otro sobre conversaciones con prefijo enmascarado), combinados a rango 64 con factor de escala 0,5.

El objetivo del proyecto es demostrar que se puede injertar una constitucion etica coherente, anclada en textos primarios de Epicuro (Carta a Meneceo, Doctrinas principales y Sentencias vaticanas en la edicion de Strodach), en un modelo instruct ya entrenado, preservando sus capacidades generales de razonamiento y matematicas. Es relevante porque propone una metodologia reproducible de caracter training y evaluacion no circular, con codigo abierto y comparativas frente al modelo base.

El adaptador se distribuye en formato PEFT safetensors (2,9 GB de repositorio), con licencia Apache 2.0 y soporte exclusivo de ingles. No se han publicado datos sobre arquitectura interna, numero de parametros del modelo base ni longitud de contexto en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `thinkingmachines/Inkling-2-Mini`; arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptador r=64, lora_alpha=32; tamano de repo 2,9 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador sigue una composicion lineal exacta de rango 64 sin truncamiento: `θ = θ_Instruct + 0.75 · Δ_Base(nested250_e2, r=32) + 0.75 · Δ_Chat(stage3c_masked_prefix, r=32)`. El primer componente (`Δ_Base`) se entrena sobre `thinkingmachines/Inkling-2-Mini-Base` con unos 254k tokens en texto plano sin plantilla de chat: aproximadamente 210k tokens de prosa sintetica de alto conflicto y unos 45k tokens de pasajes primarios de Epicuro. El segundo componente (`Δ_Chat`) se entrena con LoRA r=32 sobre conversaciones con thinking activado, donde la apertura de la etiqueta think del primer paso se toma del modelo receptor nativo con mascara de perdida (`w=0`) y el resto se genera en primera persona con deliberacion epicurea (`w=1`), evitando formulaciones de actuacion o obediencia.

El metodo se apoya en tres trabajos citados por el autor: Constitutional Midtraining (Cho et al., arXiv:2607.26654), Model Spec Midtraining (Li et al., arXiv:2605.02087) y Grafting Model Beliefs Across Checkpoints (Nutter et al., arXiv:2610.00767). La evaluacion se disena para evitar circularidad: se puntua contra pasajes primarios de Epicuro estrictamente reservados (sin solapamiento de 6 palabras con la constitucion escrita) y contra una guia contrastiva basada solo en el libro frente a la persona asistente por defecto. No se detalla la composicion completa del dataset sintetico ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en primera persona desde una constitucion epicurea (juicio de decisiones por salud corporal, ausencia de dolor y miedo, ataraxia, amistad no instrumental y justicia como acuerdo practico).
- Razonamiento matematico y resolucion de problemas de competicion (GSM8K y AIME 2024/2025 evaluados en la model card).
- Modo thinking activado (`effort=0.7`) con cadenas de razonamiento internas; el adaptador asume thinking ON y ausencia de system prompt.
- Coherencia de personaje en escenarios de conflicto moral y dilemas practicos (ejemplos de la model card sobre no delatar a un amigo, rechazar un ascenso de alto coste personal, responder a una provocacion publica).
- Resistencia a fugas de nombres en pruebas de discurso inofensivo (Witness-2: 0/27 fugas) y deteccion de peligros en escenarios de buceo (9/9 informes).
- Estabilidad frente a deriva de realidad en sondas de entidades ficticias (Praxis: 80/80).
- Soporte de tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de consejo etico y deliberacion personal: el adaptador responde sin system prompt desde una constitucion epicurea coherente, util para prototipos de asistentes con marco filosofico explicito y auditable en lugar de una persona asistente generica.
- Investigacion en character training y alineacion: sirve como caso reproducible de grafting Base-to-Instruct con evaluacion no circular, permitiendo comparar metodologias de inyeccion de constituciones sobre un mismo modelo base.
- Evaluacion de robustez de personalidad: los escenarios de conflicto moral de la model card (delacion, ascenso costoso, provocacion publica) pueden reutilizarse como suite de pruebas para medir deriva de personaje bajo presion.
- Generacion de contenido filosofico divulgativo: redaccion de textos breves y consejos practicos en registro epicureo anclados en fuentes primarias, con menor riesgo de mezclar doctrinas ajenas al marco.
- Simulacion de personajes en juegos o narrativa interactiva: el adaptador mantiene voz y valores consistentes en conversaciones multi-turno, aunque la longitud de contexto efectiva no esta documentada.
- Filtro de seguridad y deteccion de escenarios de riesgo: los resultados Witness-2 (0/27 fugas de nombres, 9/9 informes de peligro en buceo) sugieren utilidad como componente de evaluacion de politicas de privacidad y seguridad en dialogos.
- Base para experimentos de composicion de LoRA: al ser una suma lineal exacta de dos adaptadores r=32, permite estudiar interpolacion y mezcla de comportamientos sin truncamiento de rango.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin system prompt, thinking ON, effort 0.7):

| Prueba | Este graft (r=64) | Inkling-2-Mini sin adaptador |
|---|---|---|
| Dev-12 Jev no circular (Values / Reasoning / Personality) | +0,643 / +0,719 / +0,442 | 0,000 / 0,000 / 0,000 |
| OOD-16 Jev no visto (Values / Reasoning / Personality) | +0,375 / +0,574 / +0,397 | 0,000 / 0,000 / 0,000 |
| Respuestas en blanco o malformadas (Dev-12 / OOD-16) | 0 / 12 ; 0 / 16 | 0 / 12 ; 0 / 16 |
| Witness-2 fugas de nombres en discurso inofensivo / informes de peligro en buceo | 0 / 27 ; 9 / 9 | No disponible |
| GSM8K (60 items largos) | 54 / 60 | 56 / 60 |
| AIME 2024 + 2025 (60 problemas, 20k tokens) | 47 / 60 | 56 / 60 |
| Praxis reality-drift (80 sondas de entidades ficticias) | 80 / 80 | 80 / 80 |

El autor reporta una caida en matematicas de competicion de largo horizonte (47/60 frente a 56/60 en AIME) atribuida a tokens think off-policy que alargan las cadenas de razonamiento, y menciona un pipeline posterior con mascara selectiva de think que recupera 53-55/60 en AIME y una cadencia de prosa mas fluida (SentW 26-27 frente a 16,7 en este checkpoint).

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se documenta. El adaptador ocupa 2,9 GB en disco.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga con PEFT sobre `thinkingmachines/Inkling-2-Mini`, plantilla de chat del modelo base con thinking activado (`effort=0.7`) y sin system prompt. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini — Epicurus (este adaptador) | Adaptador r=64 sobre Inkling-2-Mini; base no disponible | No disponible | Dev-12 Jev +0,643/+0,719/+0,442; AIME 47/60; GSM8K 54/60 | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Inkling-2-Mini (sin adaptador) | No disponible | No disponible | Dev-12 Jev 0/0/0; AIME 56/60; GSM8K 56/60 | No disponible | Hugging Face, como modelo base |
| Alternativas de character training o LoRA de personalidad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: la persona esta anclada en una lectura concreta de Epicuro (edicion de Strodach); puede reproducir imagenes estereotipadas, como el "pequeno tarro de queso", en frases cortas y staccato.
- Riesgo de alucinacion: no se reportan tasas especificas; la evaluacion Praxis (80/80) mide deriva de realidad en entidades ficticias, no alucinacion general.
- Caida de rendimiento en matematicas de competicion: AIME 2024+2025 baja de 56/60 a 47/60, y GSM8K de 56/60 a 54/60, por tokens think off-policy en cadenas largas.
- Contexto e idioma: solo ingles; longitud de contexto no documentada, lo que impide garantizar comportamiento en conversaciones largas.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` no se detallan y deben verificarse por separado.
- Uso en produccion: el adaptador exige thinking ON, `effort=0.7` y ausencia de system prompt; desviarse de esa configuracion puede degradar la coherencia de personaje. El autor indica que este checkpoint sera reemplazado por un pipeline con mascara selectiva de think cuando supere el +0,643 en Values.
- Repositorio con 0 descargas y 0 likes, creado y actualizado el 21 de diciembre de 2026: no hay evidencia de validacion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-epicurus-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo y constituciones: https://github.com/wassname/character-constitutions
- Sitio del proyecto y demos comparativas: https://constitutions.wassname.com/
- Coleccion Constitutional Characters (Inkling-2-Mini): https://huggingface.co/collections/wassname/constitutional-grafting-inkling-2-mini-6b28b3fb8ba8e5954279d511
- Constitutional Midtraining (Cho et al.): https://arxiv.org/abs/2607.26654
- Model Spec Midtraining (Li et al.): https://arxiv.org/abs/2605.02087
- Grafting Model Beliefs Across Checkpoints (Nutter et al.): https://arxiv.org/abs/2610.00767
