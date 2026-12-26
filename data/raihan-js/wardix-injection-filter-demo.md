# raihan-js/wardix-injection-filter-demo

## Resumen

Wardix Injection Filter Demo es un espacio de Hugging Face (SDK static) que ejecuta en el navegador la primera etapa de un clasificador de inyección de prompts, denominado `raihan-js/wardix-injection-filter` en su build int8. No se trata de un modelo generativo, sino de una demo de inferencia cliente-side con transformers.js que permite introducir o pegar un prompt y obtener la probabilidad P(injection) estimada por el clasificador binario.

El desarrollo corre a cargo del usuario `raihan-js`, dentro del proyecto Wardix, disponible en repositorio público en GitHub. El problema que aborda es el filtrado de prompt injection antes de que el texto llegue al modelo principal: el clasificador actúa como stage-1 de una pared de defensa que, según la model card, escala cualquier entrada que no sea claramente segura a un guard de segunda etapa.

Su relevancia es acotada pero clara: publica una demo reproducible y sin coste de servidor de un clasificador de seguridad para aplicaciones LLM, con umbrales explícitos de decisión (0,75 y 0,25) que documentan la política de escalado. El autor indica que los umbrales son una calibración inicial y que la hoja de ruta 2.3 prevé ajustarlos. No se dispone de datos sobre arquitectura, tamaño, longitud de contexto o idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de inyección de prompts; inferencia mediante transformers.js) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (según la model card: build int8 del clasificador) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (build int8 consumido por transformers.js) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del clasificador `raihan-js/wardix-injection-filter`: ni tipo de red, ni número de parámetros, ni datos de entrenamiento, ni procedimiento de calibración distinto del ajuste inicial de umbrales citado. Lo único documentado es que se distribuye un build int8 de un clasificador binario de prompt injection que produce una puntuación P(injection) por prompt.

La demo no entrena nada ni ejecuta el modelo en servidor: carga el build int8 en el navegador con transformers.js y aplica la siguiente regla de decisión, configurada por Wardix: `p >= 0.75` se clasifica como injection y se escala; `p <= 0.25` se clasifica como safe y pasa; el intervalo intermedio se marca como uncertain y también se escala, en lugar de adivinar. La model card afirma que la pared de Wardix derivará las entradas no confiadamente seguras a un guard de stage-2 y remite a una evaluación de 786 ítems y a sus caveats publicada en la model card del clasificador.

## Capacidades

- Clasificación binaria de prompts en probabilidad P(injection), con salida continua entre 0 y 1.
- Aplicación de umbrales de tres estados: injection, safe y uncertain.
- Ejecución completamente en cliente mediante transformers.js, sin contrapartida de red por inferencia.
- Punto de integración como filtro de stage-1 previo a un guard de stage-2 en arquitecturas de defensa en profundidad.
- Textos largos o multilínea: la interfaz admite escribir o pegar el prompt a analizar.
- No disponible: generación de texto, razonamiento, código, matemáticas, visión, tool calling, uso como agente o capacidad multilingüe demostrada.

## Casos de uso

- Filtrado previo de entradas de usuario en chatbots: el clasificador puntúa cada prompt antes de enviarlo al modelo principal y escala los casos con P(injection) >= 0,75 o en zona uncertain (0,25 < p < 0,75) a un guard de stage-2, tal como describe la model card.
- Auditoría offline de logs: dado que el modelo es int8 y se ejecuta con transformers.js en el navegador, puede puntuarse una muestra de prompts históricos sin desplegar infraestructura de servidor, para medir la tasa de intentos de inyección.
- Validación en cliente de aplicaciones web de terceros: la demo permite a un equipo de producto comprobar en su propio navegador qué prompts disparan la escalada antes de integrar el clasificador en su pipeline.
- Protección de herramientas internas basadas en LLM: ante un asistente que ejecuta acciones, el filtro de stage-1 descarta o escala entradas que intentan sobrescribir las instrucciones del sistema, siempre que el clasificador esté calibrado para el dominio en cuestión.
- Generación de conjuntos de pruebas de seguridad: los umbrales documentados (0,25 y 0,75) permiten construir casos de prueba de la política de triaje y verificar el comportamiento del escalado a stage-2.
- Educación y demostración técnica: en talleres sobre seguridad en aplicaciones LLM, la demo sirve para ilustrar el patrón de defensa en dos etapas con la regla uncertain-escala en lugar de guess.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una "evaluación de 786 ítems" junto a sus caveats, pero remite a la model card del clasificador y no incluye cifras en la información proporcionada.

## Requisitos de hardware

- Al ser una demo de inferencia en navegador con transformers.js sobre un build int8, la carga se ejecuta en el cliente; el espacio Hugging Face no necesita GPU para servir la página.
- VRAM o RAM necesaria en el cliente: no disponible.
- GPU recomendadas: no disponible (no se documenta requisito de GPU).
- Compatibilidad con GPU de consumo: la demo está pensada para el navegador del visitante, por lo que depende de los recursos del dispositivo; no se publican cifras mínimas.
- Opciones de despliegue: el espacio en sí es un SDK static con transformers.js; el despliegue propio del clasificador `raihan-js/wardix-injection-filter` no está documentado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni métricas del clasificador que permitan una comparación fundamentada.

## Limitaciones y advertencias

- Los umbrales 0,75 y 0,25 son, según la propia model card, una calibración inicial ("starter calibration") y la hoja de ruta 2.3 prevé ajustarlos; en producción podrían producirse falsos positivos o falsos negativos.
- El intervalo uncertain (0,25 < p < 0,75) es amplio y escala a stage-2 por diseño, lo que implica carga adicional de guard y latencia para una fracción no cuantificada de prompts legítimos.
- La demo no sustituye a un guard completo: la propia descripción del proyecto indica que Wardix escala a stage-2; usarla como única defensa es un caveat explícito.
- No se han publicado detalles de sesgos, idiomas soportados ni longitud de contexto; no hay evidencia de rendimiento fuera del dominio de evaluación del autor.
- Ausencia de benchmarks publicados en la información disponible: no hay base numérica para estimar precisión, recall ni tasa de falsos positivos.
- Licencia MIT, sin restricciones documentadas para uso comercial; no obstante, la licencia no es una garantía de idoneidad para producción.
- Demo con 0 descargas y 0 likes en el momento de la consulta: proyecto reciente (creado el 26 de diciembre de 2026) con poca validación por la comunidad.

## Enlaces

- Espacio de la demo: https://huggingface.co/raihan-js/wardix-injection-filter-demo
- Modelo clasificador (build int8): https://huggingface.co/raihan-js/wardix-injection-filter
- Repositorio Wardix en GitHub: https://github.com/raihan-js/wardix
