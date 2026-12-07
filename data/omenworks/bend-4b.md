# OmenWorks/bend-4b

## Resumen

bend-4b es una redistribución en formato GGUF del modelo Kev-4B, desarrollado originalmente por ggml-org y publicado por OmenWorks bajo licencia Apache-2.0. Se trata de un modelo de 4.207.062.528 parámetros (aproximadamente 4,2 mil millones) orientado a conversación y, de forma destacada, a la toma de decisiones estructuradas. Su propuesta diferencial es que una única copia cargada del modelo puede servir tanto en modo chat como en modo de decisión estructurada, conmutando entre ambos mediante el intercambio de cabezas (heads) sobre el mismo cuerpo del modelo, sin necesidad de cargar un segundo modelo ni de recargar pesos.

El modelo se distribuye exclusivamente en formato GGUF, lo que lo hace directamente consumible por llama.cpp y por entornos compatibles con endpoints. Los archivos publicados son espejos byte a byte de los cuantizados oficiales de ggml-org/Kev-4B-GGUF: un Q8_0 de 4,48 GB y un Q4_K_M de 3,03 GB. Este último incorpora una cabeza de decisión `cls.output` en Q8_0 y un embedding en Q4_K, una configuración específica que el decisor en navegador (WebGPU) espera encontrar.

La relevancia actual del modelo radica en su enfoque de doble modo con cabezas intercambiables, una arquitectura poco habitual que permite reutilizar un mismo cuerpo de 4B para tareas generativas y para clasificación o decisión estructurada, reduciendo el coste de despliegue en escenarios que requieren ambas capacidades. La información pública disponible es escasa: no se detallan idiomas soportados, composición del dataset de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles); modelo base ggml-org/Kev-4B |
| Parametros totales | 4.207.062.528 (aprox. 4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (4,48 GB), Q4_K_M (3,03 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors como origen de los parámetros; distribución solo en GGUF) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base Kev-4B más allá de su naturaleza transformer y su tamaño de 4,2 mil millones de parámetros. La característica arquitectónica documentada es el esquema de doble modo: un mismo cuerpo de modelo sirve para chat y para decisiones estructuradas, y el cambio de modo se realiza intercambiando cabezas sobre la misma copia cargada, sin recargar el modelo. La cabeza de decisión se identifica como `cls.output`, y en el cuantizado Q4_K_M se mantiene en Q8_0 mientras el embedding se cuantiza a Q4_K, una combinación de precisiones mixtas que el decisor en navegador vía WebGPU requiere explícitamente.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. La redistribución de OmenWorks no modifica los pesos: ambos archivos GGUF son espejos byte a byte de los originales de ggml-org, con las sumas SHA-256 verificadas contra el repositorio upstream.

## Capacidades

- Generación de texto conversacional en modo chat.
- Toma de decisiones estructuradas en modo decisión, mediante una cabeza dedicada (`cls.output`).
- Conmutación entre modo chat y modo decisión sobre una única copia cargada del modelo, sin recarga.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Ejecución en navegador mediante WebGPU con el cuantizado Q4_K_M, según el diseño del decisor referenciado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Enrutamiento y clasificación de intenciones en asistentes conversacionales: el modo decisión con la cabeza `cls.output` permite clasificar la intención del usuario o decidir la siguiente acción dentro de un flujo de diálogo, mientras el modo chat genera la respuesta, todo con una sola instancia cargada.
- Despliegue en navegador con WebGPU: el cuantizado Q4_K_M (3,03 GB) con `cls.output` en Q8_0 está preparado para que el decisor en navegador opere localmente, lo que habilita decisiones estructuradas sin enviar datos a un servidor.
- Moderación y filtrado de contenido en pipelines: usar el modo decisión para etiquetar mensajes como aptos o no aptos antes de pasarlos al generador, aprovechando que no hace falta cargar un segundo modelo.
- Asistentes de atención al cliente con lógica de decisión: alternar entre decidir la categoría de la consulta y redactar la respuesta final sobre la misma copia del modelo, simplificando la infraestructura.
- Prototipado rápido con llama.cpp y Ollama: al distribuirse en GGUF, el modelo se puede ejecutar en estaciones de trabajo sin GPU dedicada de gama alta, ideal para validar flujos de chat más decisión antes de escalar.
- Sistemas de recomendación o scoring ligero: emplear la cabeza de decisión para puntuar opciones o seleccionar entre alternativas en aplicaciones de bajo consumo, con la ventaja de reutilizar el mismo cuerpo para explicar la decisión en modo chat.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,5-5 GB para el cuantizado Q8_0 (4,48 GB de pesos más overhead de contexto y caché KV) y aproximadamente 3,1-3,6 GB para Q4_K_M (3,03 GB de pesos más overhead).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 y al menos 4 GB para Q4_K_M; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son suficientes. Para despliegues en servidor, A100 o H100 no son necesarias dado el tamaño del modelo, pero pueden usarse para servir muchas instancias concurrentes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más de VRAM, especialmente con Q4_K_M.
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Ollama, servidores compatibles con endpoints; el cuantizado Q4_K_M está preparado para WebGPU en navegador.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| OmenWorks/bend-4b | 4,2 B | no disponible | GGUF (Q8_0, Q4_K_M) | Apache-2.0 | Doble modo chat/decisión con cabezas intercambiables |
| ggml-org/Kev-4B | 4,2 B | no disponible | safetensors y GGUF | Apache-2.0 | Modelo base upstream del que bend-4b es espejo |
| Alternativas de ~4B (p. ej. familia Llama 3.2 3B, Qwen2.5 3B) | 3-4 B | 8K-128K según modelo | safetensors, GGUF | licencias variables | No hay datos de rendimiento comparables en la información disponible |

No se dispone de resultados de benchmarks que permitan una comparación cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- La información pública es muy limitada: no se documentan idiomas, contexto, dataset ni benchmarks, lo que dificulta evaluar su idoneidad para producción.
- Riesgo de alucinación inherente a los modelos generativos de 4B; no se han publicado evaluaciones de fiabilidad.
- El modo decisión depende de una cabeza concreta (`cls.output`); si se recuantiza esa cabeza (por ejemplo a Q4_K), el decisor en navegador la rechaza y las decisiones fallan, como documenta el propio autor sobre una versión anterior.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y la atribución al proyecto upstream ggml-org; no se implica endorsement por parte de los autores originales.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto o idioma: no disponibles; conviene validar empíricamente antes de desplegar en entornos multilingües.
- Es una redistribución, no un modelo entrenado por OmenWorks; la responsabilidad sobre el comportamiento del modelo subyace en el modelo base Kev-4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmenWorks/bend-4b
- Repositorio de cabezas (bend-heads): https://huggingface.co/OmenWorks/bend-heads
- Modelo base upstream: https://huggingface.co/ggml-org/Kev-4B
- GGUF upstream: https://huggingface.co/ggml-org/Kev-4B-GGUF
