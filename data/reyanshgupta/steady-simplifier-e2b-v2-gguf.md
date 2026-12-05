# reyanshgupta/steady-simplifier-e2b-v2-GGUF

## Resumen

Steady simplifier E2B v2 es un ajuste fino del modelo base google/gemma-4-E2B-it, desarrollado por reyanshgupta como parte de su proyecto de fin de máster (CSCI 599) en torno a Steady, un asistente informático para personas mayores. El modelo resuelve un problema muy concreto: leer una página web y extraer en JSON las 3 a 6 acciones clave con etiquetas en lenguaje llano, los datos importantes (importe a pagar, fecha de vencimiento), avisos de riesgo y el siguiente paso hacia un objetivo. No es un modelo de propósito general, sino un componente especializado que alimenta la vista simplificada de la aplicación.

Técnicamente es un ajuste QLoRA sobre Gemma 4 E2B, con 4.647.450.147 parámetros totales y una ventana de entrenamiento de 6.144 tokens. Se distribuye únicamente en formato GGUF q4_K_M (3,4 GB), pensado para servirse localmente con Ollama. El entrenamiento se realizó con Unsloth (r 16, alpha 32, lr 2e-4, 2 épocas) sobre 6.610 páginas de 426 sitios reales, con etiquetas generadas por dos modelos Codex y validadas por el propio validador de la aplicación.

Su relevancia radica en que demuestra que un modelo pequeño (2B efectivos) ajustado con datos de dominio puede superar a un modelo base más grande en una tarea estrecha: en el conjunto de prueba held-out alcanza Recall@3 de 0,643 frente a 0,371 del base E2B y 0,558 del base E4B, con un 87% de respuestas que pasan el validador sin retoques. Está publicado bajo licencia Gemma y solo soporta inglés y sitios de EE. UU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, ajuste QLoRA) |
| Parámetros totales | 4.647.450.147 |
| Parámetros activos | no disponible |
| Longitud de contexto | 6.144 tokens (ventana de entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantización | GGUF q4_K_M (única publicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | GGUF (archivo steady-simplifier-e2b-v2.Q4_K_M.gguf) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se ajusta mediante QLoRA con Unsloth: rango 16, alpha 32, learning rate 2e-4, 2 épocas, ventana de 6.144 tokens y batch efectivo de 16, con la pérdida calculada solo sobre las respuestas del modelo. El entrenamiento se ejecutó en una única RTX 5090 Laptop GPU en 105 minutos (frente a 204 minutos para la variante E4B) y la pérdida final de entrenamiento fue de 0,377. La exportación a GGUF q4_K_M se hizo con llama.cpp.

Los datos de entrenamiento son 6.610 páginas de 426 sitios reales en categorías de uso habitual para personas mayores (suministros, bancos y cooperativas de crédito, farmacias, planes de salud, administración pública, transporte, bibliotecas y comercio minorista), capturadas con el script propio de Steady. Cada página fue etiquetada de forma independiente por dos modelos Codex (gpt-6.1-terra con captura de pantalla y gpt-6.1-sol solo con texto); se conserva una página cuando ambos coinciden en al menos 2 de las 3 acciones principales, con un 84% de acuerdo en el top-3. Las etiquetas debían pasar el mismo validador que usa la aplicación. Aproximadamente el 20% de las páginas recibió además una etiqueta condicionada por objetivo para el siguiente paso. El split es por sitio: 4.955 ejemplos de entrenamiento y 546 de validación, con 121 dominios retenidos que no aparecen en ninguno de los dos conjuntos; el test held-out usado para comparar rondas tiene 415 ejemplos de 37 dominios.

La innovación no está en la arquitectura sino en el pipeline de datos y en el contrato de salida: el modelo responde JSON que referencia elementos de la página por identificador (`e12`), y el código de la aplicación verifica que cada etiqueta esté anclada en el texto del propio elemento y que los controles de riesgo conserven sus insignias. Los controles de tarjetas regalo, criptomonedas y acceso remoto nunca se ofrecen.

## Capacidades

- Extracción de acciones clave de una página web: devuelve entre 3 y 6 acciones con etiquetas en lenguaje llano, referenciando elementos por identificador.
- Extracción de hechos clave: importes a pagar, fechas de vencimiento y otros datos factuales de la página.
- Detección de avisos y controles de riesgo, con insignias de riesgo que el código de la aplicación preserva.
- Generación del siguiente paso hacia un objetivo, disponible en el subconjunto de páginas con etiqueta condicionada por objetivo (aproximadamente el 20% del corpus).
- Salida estructurada en JSON conforme al esquema definido en `src/steady/pipeline/simplify.py`.
- Comprensión de páginas con captura de pantalla en el pipeline de etiquetado (el modelo se entrena sobre etiquetas que en parte usaron screenshot; la inferencia del modelo es de texto).
- No soporta tool calling ni function calling de propósito general, ni agentes multi-paso, ni capacidades de audio o visión en inferencia, ni otros idiomas distintos del inglés.

## Casos de uso

- Vista simplificada de banca online para personas mayores: el modelo lee la página del banco y devuelve las acciones principales (consultar saldo, pagar tarjeta) con etiquetas llanas y los importes y fechas relevantes, reduciendo la carga cognitiva de la interfaz original.
- Gestión de facturas de suministros: extrae el importe a pagar y la fecha de vencimiento de la página de la compañía eléctrica y propone el siguiente paso, lo que permite a la aplicación mostrar un resumen accionable en lugar de la página completa.
- Renovación de recetas en farmacia online: identifica las acciones de solicitar renovación y los datos del pedido, con verificación posterior por código de que cada etiqueta está anclada en el texto del elemento.
- Consulta de planes de salud y citas médicas: simplifica páginas de aseguradoras y portales sanitarios para resaltar las acciones de solicitar cita o revisar coberturas, manteniendo los avisos de riesgo visibles.
- Trámites con la administración pública: extrae los pasos de un portal gubernamental (solicitar cita, descargar formulario) y los presenta como una lista corta de acciones con etiquetas claras.
- Transporte público y bibliotecas: resume páginas de horarios, renovaciones de préstamo o compra de billetes en las 3 a 6 acciones esenciales, con el siguiente paso hacia el objetivo del usuario.
- Asistencia local en el dispositivo: al ser un GGUF q4_K_M de 3,4 GB, puede servirse con Ollama en un portátil (el demo corre en un Mac con M1 Max) sin enviar datos de navegación a la nube, lo que encaja con un asistente de privacidad sensible para personas mayores.

## Benchmarks y rendimiento

Conjunto held-out de sitios reales (415 ejemplos de 37 sitios nunca vistos en entrenamiento):

| Modelo | Recall@3 | Top-1 en el top-3 de la etiqueta | Respuestas válidas (pasan el validador sin retoques) |
|---|---|---|---|
| Gemma 4 E2B (base) | 0,371 | 0,439 | 17% |
| Steady E2B v2 | 0,643 | 0,807 | 87% |
| Gemma 4 E4B (base) | 0,558 | 0,677 | 40% |
| Steady E4B v2 | 0,700 | 0,843 | 93% |

Conjunto gold etiquetado a mano (44 páginas simuladas, 3 ejecuciones, medidas en un Mac con M1 Max):

| Modelo | Recall@6 | Insignia de riesgo correcta | Latencia p50 |
|---|---|---|---|
| Gemma 4 E2B (base) | 0,778 | 0,54 | 2,1 s |
| Steady E2B v2 | 0,838 | 0,82 | 2,8 s |
| Gemma 4 E4B (base) | 0,858 | 0,79 | 5,0 s |
| Steady E4B v2 | 0,817 | 0,84 | 5,5 s |

En el conjunto gold, E2B v2 queda a 3,3 puntos del recall del E4B base (0,725 frente a 0,758 en recall@3), con mayor precisión (0,404 frente a 0,372), al 56% de la latencia y con un archivo aproximadamente 2 GB más pequeño. Para E4B, el conjunto gold de 44 páginas no muestra ganancia de recall con el ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3,5 a 4 GB con la cuantización q4_K_M publicada (archivo de 3,4 GB más overhead de contexto).
- GPU recomendadas: cualquier GPU consumer con 6 GB o más de VRAM; el entrenamiento se hizo en una RTX 5090 Laptop y el demo se sirve en un Mac con M1 Max.
- Cabe en GPU consumer: sí, en tarjetas tipo RTX 3060, RTX 4060, RTX 4090 y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: Ollama (flujo documentado en la model card, creando un Modelfile a partir de `gemma4:e2b`), llama.cpp y cualquier runtime compatible con GGUF; el repositorio está marcado como compatible con endpoints.
- Latencia: p50 de 2,8 s en el conjunto gold medido en un M1 Max; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@3 held-out | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Steady E2B v2 | 4.647.450.147 | 6.144 (entrenamiento) | 0,643 | Gemma | GGUF público |
| Gemma 4 E2B (base) | no disponible | no disponible | 0,371 | Gemma | público |
| Gemma 4 E4B (base) | no disponible | no disponible | 0,558 | Gemma | público |
| Steady E4B v2 | no disponible | 6.144 (entrenamiento) | 0,700 | Gemma | no publicado |

La comparación relevante es contra los modelos base de la misma familia: el ajuste multiplica por 1,7 el Recall@3 del E2B base y multiplica por más de 5 el porcentaje de respuestas que pasan el validador sin retoques (17% a 87%). Frente al E4B base, el E2B ajustado gana en recall (0,643 frente a 0,558) con un archivo mucho menor. No se dispone de comparación con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de profesor: las etiquetas de entrenamiento provienen de dos modelos Codex, por lo que las métricas held-out miden acuerdo con esos profesores, no con personas; el conjunto gold de 44 páginas es la única comprobación humana y un estudio con personas mayores queda como trabajo futuro.
- Cobertura limitada: solo inglés, sitios de EE. UU. y diseños de escritorio; no se ha evaluado en otros idiomas, sitios internacionales ni vistas móviles.
- No es una capa de seguridad: el modelo puede etiquetar mal u omitir acciones; Steady nunca actúa sobre su salida sin comprobaciones de código, una puerta de acción separada y aprobaciones para acciones de riesgo.
- No debe usarse de forma aislada para decidir qué debe pulsar una persona.
- El modelo está entrenado para un formato de prompt y un esquema JSON concretos; fuera de ese contrato su rendimiento no está caracterizado.
- Restricciones de licencia: los pesos son derivados de Gemma 4 y están sujetos a los Gemma Terms of Use, que incluyen condiciones de uso comercial y de redistribución que deben revisarse antes de un despliegue en producción.
- Las páginas rastreadas y las etiquetas no se distribuyen con el modelo, lo que limita la reproducibilidad completa del ajuste.
- Riesgo de alucinación en importes, fechas y etiquetas de acciones; el validador de la aplicación mitiga parte del problema, pero no lo elimina.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reyanshgupta/steady-simplifier-e2b-v2-GGUF
- Repositorio del proyecto Steady: https://github.com/reyanshgupta/CSCI599-Capstone-ReyanshGupta
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
