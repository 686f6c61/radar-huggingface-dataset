# Snapkitty/snapkitty-algo-art

## Resumen

Snapkitty-algo-art es un artefacto de investigación publicado en Hugging Face por el autor Snapkitty (atribuido en la citación a Jessica Westerhoff / Snapkitty Collective LLC). No es un modelo de lenguaje: es una aplicación Gradio (SDK 6.0.0, `app.py`) que visualiza la ejecución paralela de cinco procesos computacionales denominados "swarms". El repositorio combina arte algorítmico generado a partir de trazas de ejecución reales con material de verificación formal en Lean 4, un intérprete SUBLEQ y una implementación de gobernanza ICP-DAG.

El interés técnico reside en su planteamiento de trazabilidad: cada propiedad visual (ángulo, radio, color) se mapea de forma documentada a un valor computacional concreto, según el fichero `SWARM_VISUALIZATION.md`. Los cinco swarms cubren aritmética en campos de Galois GF(2⁶⁴−2³²+1), atención basada en SUBLEQ, un grafo de gobernanza EVIDENCE→CLAIM→PROOF→DECISION→EXECUTION, fusión de anyones de Fibonacci (simulación clásica) y álgebra de Jordan con una demostración en Lean 4 sin `sorry`.

Es relevante como pieza de investigación reproducible y como ejemplo de comunicación de arquitecturas computacionales mediante visualización, no como modelo generativo. La model card declara explícitamente que no se reclama ventaja cuántica y que los benchmarks no ejecutados se marcan como "unavailable". El repositorio no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Aplicación Gradio con cinco módulos computacionales (campos GF(2⁶⁴−2³²+1), máquina SUBLEQ de 256 celdas, grafo ICP-DAG, simulación clásica de anyones de Fibonacci, álgebra de Jordan) |
| Parámetros totales | no disponible (no es un modelo neuronal) |
| Parámetros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (no aplica) |
| Idiomas soportados | no disponible (la interfaz opera sobre texto de entrada, sin lista de idiomas declarada) |
| Licencia | AGPL-3.0, con licencia comercial propietaria alternativa de Snapkitty Collective LLC |
| Formato de pesos | no aplica; el repositorio contiene código (JavaScript, Rust/WASM, MUMPS, ASP, Lean 4) y una app Gradio |

## Arquitectura y entrenamiento

No hay entrenamiento ni pesos neuronales. La aplicación ejecuta cinco algoritmos deterministas en paralelo sobre una línea temporal compartida y expone cuatro vistas: "Parallel Swarms" (visualización 3D con inspección de estado por nodo), "Algorithmic Art" (mandala radial, constelación de bits de 64 bits y análisis de convergencia), "Research" (tablas de cómputo en bruto y estadísticas) y "Visual Mapping" (documentación del mapeo valor computacional a propiedad visual).

Los componentes declarados como implementados son el intérprete SUBLEQ en Rust/WASM, el formato Resonance Word (con una corrección de bug aplicada), ICP-DAG en MUMPS y ASP, el teorema de entropía en Lean 4 con cero `sorry`, la demostración de Jordan en Lean 4 con cero `sorry` y la simulación clásica de anyones de Fibonacci. Los axiomas pentágono/hexágono están vacíos en Lean y los benchmarks SUBLEQ frente a softmax y de tasa de alucinación no se han ejecutado.

## Capacidades

- Visualización 3D interactiva de cinco procesos computacionales sobre una línea temporal común, con inspección del estado exacto de cada nodo.
- Generación de arte algorítmico determinista en tres estilos (mandala radial, constelación de bits, análisis de convergencia) derivado de las trazas de ejecución.
- Ejecución de una máquina SUBLEQ de 256 celdas con semántica de resta y salto condicional.
- Aritmética en el campo primo GF(2⁶⁴−2³²+1) con enrutamiento por retículos para el módulo Resonance Words.
- Modelado de gobernanza mediante grafo ICP-DAG con etapas EVIDENCE, CLAIM, PROOF, DECISION y EXECUTION.
- Simulación clásica de fusión de anyones de Fibonacci (τ⊗τ = 1⊕τ).
- Verificación formal en Lean 4 de dos propiedades (entropía y álgebra de Jordan) sin `sorry`.
- No soporta tool calling, function calling, agentes, razonamiento multi-turno ni capacidades multilingües en el sentido de un LLM.

## Casos de uso

- Docencia de arquitecturas computacionales: la vista "Visual Mapping" permite mostrar a estudiantes cómo un valor de estado se convierte en una propiedad geométrica concreta, con la traza como fuente de verdad.
- Investigación en verificación formal: los ficheros Lean 4 con cero `sorry` sirven como punto de partida para extender demostraciones sobre entropía y álgebra de Jordan en un proyecto reproducible.
- Prototipado de arte generativo determinista: los tres estilos de "Algorithmic Art" se generan a partir de la ejecución, de modo que una misma entrada produce siempre la misma obra, lo que facilita su uso en instalaciones y publicaciones.
- Estudio de máquinas SUBLEQ: el intérprete en Rust/WASM y las trazas exportables permiten analizar el comportamiento de una arquitectura de conjunto de instrucciones mínima sin hardware dedicado.
- Comunicación científica de simulaciones cuánticas clásicas: la model card distingue explícitamente simulación clásica de ventaja cuántica, lo que lo hace utilizable como ejemplo de integridad científica en divulgación.
- Auditoría de pipelines de gobernanza: el grafo ICP-DAG con etapas EVIDENCE→DECISION puede emplearse como maqueta visual para discutir trazabilidad de decisiones en sistemas de IA.
- Base para demos interactivas en Gradio: al ser una app Gradio 6.0.0 con `app.py`, se puede desplegar en Hugging Face Spaces o en infraestructura propia para talleres y exposiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La propia model card marca como no ejecutados el benchmark SUBLEQ frente a softmax y el de tasa de alucinación, e indica que las métricas sin datos se etiquetan como "unavailable".

## Requisitos de hardware

- No requiere GPU: la carga computacional es la de una app Gradio con JavaScript en cliente y módulos Rust/WASM, MUMPS, ASP y Lean 4.
- Despliegue típico en CPU; un contenedor con Python y Gradio 6.0.0 es suficiente para servir la interfaz.
- Cabe en cualquier equipo de consumo; no se dispone de cifras de latencia ni throughput publicadas.
- Opciones de despliegue: Hugging Face Spaces (SDK Gradio), ejecución local mediante `app.py`, o contenedor propio.
- Para reproducir las demostraciones Lean 4 se necesita una toolchain de Lean 4 independiente, no incluida en los requisitos de la app.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada artefactos comparables de la misma categoría (visualización de cómputo paralelo con verificación formal); las alternativas habituales serían herramientas de visualización genéricas o entornos de demostración formal, pero no se dispone de datos para comparar parámetros, contexto, rendimiento ni disponibilidad.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no admite prompts conversacionales; la entrada de texto solo alimenta los cinco swarms.
- La simulación de anyones es clásica; no hay hardware cuántico ni se reclama ventaja cuántica.
- Los axiomas pentágono/hexágono están vacíos en Lean, por lo que la cobertura de verificación formal es parcial.
- Los benchmarks de rendimiento y de tasa de alucinación no se han ejecutado; cualquier afirmación de rendimiento carece de respaldo empírico.
- La licencia AGPL-3.0 impone obligaciones de compartición de código fuente, incluido el uso en red; el uso comercial propietario requiere una licencia aparte de Snapkitty Collective LLC.
- El repositorio no declara idiomas soportados ni pipeline, y registra cero descargas y cero likes, por lo que no hay evidencia de uso en producción.
- Riesgo de interpretación errónea: la visualización comunica la arquitectura, no demuestra rendimiento, tal como advierte la propia model card.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/snapkitty-algo-art
- Licencia AGPL-3.0 referenciada en el repositorio: fichero `LICENSE`
- Documentación del mapeo visual: `SWARM_VISUALIZATION.md` (en el repositorio)
- Contacto para licencia comercial: A.parr@belespritdaccord.uk
- Cita del autor: Westerhoff, Jessica (2026), "SnapKitty: Parallel Swarm Computation Visualization"
- No se han encontrado en la búsqueda web papers, blogs, repositorios adicionales ni demos distintos de la propia página de Hugging Face.
