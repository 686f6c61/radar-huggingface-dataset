# taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay-RU

## Resumen

ExistenceCode Falcon 3.09B Roleplay RU es un ajuste fino experimental en ruso para roleplay conversacional, derivado de `taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU`, que a su vez parte de la arquitectura Falcon H1. Lo publica el usuario `taylonmcfly` en Hugging Face y su objetivo es mantener un hablante consistente en conversaciones cortas con historial de diálogo reciente. La arquitectura es Falcon H1 (`falcon_h1`), un transformer híbrido con decodificador y componentes propios del proyecto ExistenceCode: proyecciones de memoria, un router de diálogo y cabeceras de verificación.

El modelo mantiene el checkpoint completo con 3.090.939.287 parámetros, aunque el ajuste de roleplay solo actualiza 724.992 parámetros de bajo rango en las cuatro últimas capas mediante LoRA. La ventana de contexto práctica del wrapper es de 1.024 tokens, con un máximo de tres intercambios previos. El autor reporta que el ajuste no mejora la conversación abierta: en una comparación ciega, Standard y Roleplay obtuvieron tasas de aceptación similares, por lo que recomienda usar Standard para chat sin restricciones.

El modelo es relevante como caso de estudio de ajuste LoRA muy pequeño sobre una arquitectura no estándar y de integración de memoria conversacional explícita en un LLM. Su licencia es la Falcon LLM License de TII, por lo que el uso comercial está sujeto a los términos de Falcon LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Falcon H1 (`falcon_h1`), transformer híbrido con componentes propios ExistenceCode |
| Parametros totales | 3.090.939.287 (3,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens de entrada en el wrapper `GameChat`; contexto nativo de Falcon H1 no disponible |
| Tipos de cuantizacion | GGUF Q5_K_M (exportación independiente del decodificador de lenguaje) |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | Falcon LLM License (`falcon-llm-license`, `license: other`) |
| Formato de pesos | safetensors (checkpoint completo) y GGUF (Q5_K_M) |

## Arquitectura y entrenamiento

El modelo se construye sobre el checkpoint completo de `ExistenceCode-Falcon-3.09B-Standard-RU`, que a su vez se basa en Falcon H1 3B Instruct de TII. El checkpoint incluye la arquitectura personalizada del proyecto: actualizaciones de bajo rango, proyecciones de memoria, un router de diálogo y cabeceras de verificación, además de un almacén de memoria a nivel de aplicación. Los cargadores genéricos `AutoModel` omiten estos componentes adicionales, por lo que es necesario usar el cargador del repositorio (`existence.load_model`).

El ajuste de roleplay consistió en actualizar 724.992 parámetros de bajo rango en las cuatro últimas capas, entrenados sobre 2.783 ventanas de diálogo extraídas del dataset `taylonmcfly/ExistenceCode-Falcon-Dialogues-Roleplay-RU`; 600 incluían un intercambio previo y 100 eran escenas de comerciante. La validación usó 144 ventanas adicionales. En la época tres, la precisión de next-token subió del 57,63% al 59,12% y la log-likelihood negativa por token bajó de 1,86489 a 1,79213. No se reporta el uso de RLHF, DPO ni datos adicionales de alineación durante este ajuste. La exportación GGUF Q5_K_M integra las actualizaciones LoRA en el decodificador de lenguaje y excluye el almacén de memoria, el enrutado de evidencia y las cabeceras de verificación.

## Capacidades

- Generación de texto conversacional en ruso con un hablante consistente.
- Roleplay con personajes y alcance (`Scope`) definidos por el desarrollador.
- Memoria conversacional explícita: el wrapper `GameChat` mantiene hasta tres intercambios previos en un presupuesto de 1.024 tokens.
- Persistencia opcional de registros de personaje mediante SQLite.
- Registro de evidencia y verificación: el autor reporta que ambos modelos localizaron 9 de 10 hechos suministrados y solicitaron aclaración en 10 de 10 pruebas cuando se eliminó el registro correcto.
- No dispone de capacidades de visión, audio ni tool calling documentadas.
- Capacidades multilingües limitadas al ruso según los metadatos (`language: ru`).

## Casos de uso

- Chat de personajes de videojuego: el modelo permite definir un personaje y un escenario (`Scope("Harbor", "Rowan", "Traveler")`) y consultar respuestas en roleplay consistente con hasta tres intercambios de historial, usando el checkpoint completo con el cargador del repositorio.
- Prototipado de sistemas de memoria conversacional: el diseño con proyecciones de memoria, router de diálogo y cabeceras de verificación sirve como banco de pruebas para investigar almacén de memoria explícito en LLM pequeños.
- Generación de diálogo para narrativa ramificada: las ventanas de entrenamiento de 2.783 fragmentos con escenas de comerciante y diálogos previos son adecuadas para guiones de PNJ en juegos de rol.
- Investigación de ajuste LoRA extremadamente reducido: con 724.992 parámetros actualizados sobre 3,09B se puede evaluar el impacto de adaptadores minúsculos en tareas concretas.
- Evaluación de integración de cuantización GGUF con llama.cpp: el export Q5_K_M permite validar despliegue en CPU tras el ajuste.
- Comparación de ediciones de un modelo: el repositorio documenta la evaluación ciega entre Standard y Roleplay, útil como plantilla de protocolo de evaluación de modelos conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos reportados por el autor son:

| Metrica | Standard (época previa) | Roleplay (época 3) |
|---|---|---|
| Next-token accuracy (validación) | 57,63% | 59,12% |
| Token NLL (validación) | 1,86489 | 1,79213 |
| Aceptación ciega, turnos previos | 30/40 | 25/40 |
| Aceptación ciega, turnos nuevos | 16/24 | 15/24 |
| Localización de hechos (10 datos) | 9/10 | 9/10 |
| Aclaración con registro ausente | 10/10 | 10/10 |

La comparación ciega usó un único revisor AI, con aleatorización independiente por prompt y pequeños conjuntos de prueba. El autor concluye que el ajuste de roleplay no mejora la conversación abierta y recomienda Standard por defecto.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 8,4 GB en total. El checkpoint tiene 3,09B parámetros y el GGUF Q5_K_M ofrece una alternativa cuantizada para menor huella.
- GPU recomendadas: el autor reporta resultados del checkpoint completo en una Tesla T4 en Colab; no hay recomendación específica de otras GPU.
- CPU: el GGUF Q5_K_M se cargó y generó texto en una comprobación corta en CPU con llama.cpp (revisión 6ea86e8).
- Opciones de despliegue: llama.cpp para el GGUF; cargador propio `existence.load_model` para el checkpoint completo. No se documenta soporte en vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento comparativos publicados que permitan situar este modelo frente a alternativas como Falcon H1 3B Instruct de TII o Llama-3.2-3B. La tabla siguiente resume únicamente los datos disponibles.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ExistenceCode Falcon 3.09B Roleplay RU | 3,09B | 1.024 tokens en wrapper | Falcon LLM License | Hugging Face (repo `taylonmcfly/...`) | Ajuste LoRA mínimo; en ruso |
| ExistenceCode Falcon 3.09B Standard RU | 3,09B | 1.024 tokens en wrapper | Falcon LLM License | Hugging Face | Recomendado por el autor por defecto |
| Falcon H1 3B Instruct | ~3B | no disponible en esta ficha | Falcon LLM License | Hugging Face (`tiiuae/...`) | Base del proyecto |

## Limitaciones y advertencias

- El ajuste de roleplay no mejora la conversación abierta y el autor recomienda usar Standard como opción por defecto.
- La comparación de rendimiento se apoya en conjuntos de prueba pequeños y en un único revisor AI, lo que limita las conclusiones.
- Los cargadores genéricos `AutoModel` omiten los componentes adicionales del proyecto; es obligatorio usar el cargador propio del repositorio.
- El GGUF usa una ruta de inferencia distinta del checkpoint completo: excluye el almacén de memoria a nivel de aplicación, el enrutado de evidencia y las cabeceras de verificación, por lo que hay que proporcionar el contexto del personaje en el prompt.
- La cuantización puede cambiar las respuestas.
- El modelo está orientado a ruso; no hay datos sobre capacidades multilingües.
- Riesgo de confusiones entre hablantes, invención de detalles y preguntas innecesarias en respuestas abiertas.
- Los registros citados solo son tan fiables como la evidencia suministrada; el autor advierte de que se almacene únicamente información apropiada para el personaje.
- Las restricciones de licencia son las de Falcon LLM License (TII); el uso comercial está sujeto a esos términos y a la licencia del repositorio.
- Los resultados reportados se refieren al checkpoint completo en Colab sobre una Tesla T4 y no miden desempeño en juego ni calidad del GGUF.

## Enlaces

- Hugging Face: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Roleplay-RU
- Modelo base: https://huggingface.co/taylonmcfly/ExistenceCode-Falcon-3.09B-Standard-RU
- Dataset de entrenamiento: https://huggingface.co/datasets/taylonmcfly/ExistenceCode-Falcon-Dialogues-Roleplay-RU
- Colección ExistenceCode Falcon: https://huggingface.co/collections/taylonmcfly/existencecode-falcon-6b36b392e4e58d349414f1f4
- Falcon H1 3B Instruct (base original): https://huggingface.co/tiiuae/Falcon-H1-3B-Instruct
- Licencia Falcon LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- GGUF Q5_K_M: ./GGUF/ExistenceCode-Falcon-3.09B-Roleplay-RU-Q5_K_M.gguf (SHA-256 `92e040dcb7c790ac74062c5d8c73b0a43c17c3e77fe6736c5183e8a8fffb4c0a`)
- Checkpoint completo: ./model.safetensors (SHA-256 `e9d51071bea4066ed44d2e6094fdb5e223312cb1ed4500f192d0fd993eb7f8d3`)
