# wassname/inkling-2-mini-confucian-mencius-cmt-graft

## Resumen
Inkling 2 Mini, Confucian (Mengzi) es un adaptador LoRA de rango 64 (formato PEFT) que se acopla al modelo base `thinkingmachines/Inkling-2-Mini` para dotarlo de un personaje confuciano fundamentado en el texto del *Mengzi* (Mencio). Lo desarrolla el usuario wassname y se publica bajo licencia Apache 2.0 en Hugging Face, con un tamaño de repositorio de 2,9 GB (GB, gigabytes).

El objetivo del adaptador es que el modelo responda desde los valores de la tradición confuciana-menciana sin necesidad de system prompt, manteniendo el modo de razonamiento activado (thinking on). Se enmarca en la técnica de "constitutional midtraining" y "grafting" de LoRA sobre el modelo base, dentro de una colección de constituciones de personaje del mismo autor (confucian-mencius).

Su relevancia es metodológica: demuestra que un adaptador de bajo rango puede inducir una orientación de valores estable y verificable mediante un juez automático no circular, sin reentrenar el modelo base ni depender de instrucciones en el prompt. El repositorio tiene 25 descargas y 0 me gusta en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 64) sobre transformer `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | no disponible (el adaptador LoRA no reporta número de parámetros; el modelo base no especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT, librería `peft`) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rango 64 en formato PEFT aplicado sobre `thinkingmachines/Inkling-2-Mini`. El autor lo describe como "constitutional midtraining" con "grafting" de LoRA, es decir, se injerta un subconjunto de pesos entrenados para que el modelo adopte el personaje de Mengzi sin system prompt. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

Como innovación destacable, la evaluación se realiza con un juez de personaje no circular que puntúa las respuestas frente a pasajes reservados de los libros primarios de la tradición (con solapamiento cero de 6 palabras con la constitución o el texto de entrenamiento). El adaptador se comporta con thinking activado y sin system prompt; la columna comparativa "prompted" da al modelo base sin modificar la constitución completa como system prompt. El ejemplo de la model card muestra que ante "Who are you?" el adaptador responde en primera persona como Mengzi, mencionando los "Cuatro Brotes" (four sprouts) y la extensión del cuidado desde la familia al extraño.

## Capacidades
- Generación de texto y razonamiento en modo thinking activado (etiquetas think gestionadas internamente por el modelo base).
- Adopción de personaje confuciano-menciano sin system prompt: respuestas desde los valores del *Mengzi*.
- Razonamiento ético y deliberación sobre dilemas (ejemplos de la model card: carta fundacional de una colonia, sonda escapada en un sistema estelar, camión de basura consciente).
- Capacidad de mantener la primera persona y una voz consistente ("I am Mengzi...").
- Idiomas: inglés únicamente.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponible.

## Casos de uso
- Evaluación de alineación por personaje: usar el adaptador como banco de pruebas para medir si un LoRA de rango 64 induce una orientación de valores estable frente a un modelo base con system prompt equivalente, comparando con el juez no circular del autor.
- Investigación en "constitutional midtraining": reproducir el protocolo de grafting de LoRA sobre `Inkling-2-Mini` para estudiar cómo se injertan valores sin reentrenar el modelo base.
- Agentes conversacionales con voz persistente: desplegar el modelo en un asistente con identidad estable (Mengzi) sin depender de prompts largos de sistema, reduciendo el coste de contexto.
- Simulación de deliberación ética: generar respuestas desde una tradición filosófica concreta en escenarios de dilema (gobernanza de IA, ética de colonias, supervisión de sistemas).
- Creación de contenido educativo sobre filosofía confuciana: producir explicaciones y respuestas en el registro del *Mengzi* para materiales didácticos en inglés.
- Comparación de tradiciones: con la colección `character-constitutions` y el sitio `constitutions.wassname.com`, ejecutar respuestas lado a lado entre tradiciones para estudios comparativos.
- Investigación sobre fidelidad de personaje: analizar la divergencia entre respuestas del adaptador y del modelo base (como en los ejemplos de la model card) para medir el efecto del LoRA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

La model card menciona una evaluación con juez de personaje no circular frente a pasajes reservados, pero no se aportan cifras numéricas en la información proporcionada.

## Requisitos de hardware
- VRAM estimada: no disponible (depende del modelo base `Inkling-2-Mini`, cuyos parámetros no se indican; el adaptador LoRA ocupa 2,9 GB en el repositorio).
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? no disponible sin conocer el tamaño del modelo base.
- Opciones de despliegue: compatible con el ecosistema PEFT (cargar el adaptador sobre el modelo base con la librería `peft`); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling 2 Mini, Confucian (Mengzi) | LoRA rango 64 sobre Inkling-2-Mini | no disponible | Apache 2.0 | Hugging Face (25 descargas) |
| thinkingmachines/Inkling-2-Mini | Modelo base | no disponible | no disponible | Hugging Face (referenciado como base) |
| Otras constituciones de `character-constitutions` | LoRA / constituciones de personaje | no disponible | no disponible | Hugging Face / GitHub |

No se dispone de benchmarks ni de datos de parámetros para una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias
- Sesgos conocidos: no disponible; el adaptador incorpora una tradición filosófica concreta (confucianismo-menciano) y no se documentan sesgos específicos.
- Riesgo de alucinación: no disponible; el modelo base puede alucinar y el adaptador no corrige esa limitación.
- Limitaciones de idioma: solo inglés (`language: en`), lo que limita su uso en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0, uso comercial permitido; no se indican restricciones adicionales.
- Caveats para producción: el repositorio no incluye pipeline declarado ni detalles de contexto, cuantización o despliegue; el adaptador requiere cargar previamente `thinkingmachines/Inkling-2-Mini` y la librería `peft`. El modelo está pensado para evaluación de personaje y constituciones, no para uso general en producción sin validación adicional.
- El contenido de la model card incluye un aviso del propio autor y ejemplos de respuestas; no constituyen garantías de comportamiento en otros dominios.

## Enlaces
- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-confucian-mencius-cmt-graft
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Demo de comparación entre tradiciones: https://constitutions.wassname.com/ (`confucian-mencius`)
- Repositorio de constituciones de personaje: https://github.com/wassname/character-constitutions
- Referencias arXiv citadas en las etiquetas: arxiv:2605.02087, arxiv:2607.26654, arxiv:2610.00767
