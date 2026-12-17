# ProspectiveAI/SCAI-1.0-Inception

## Resumen

SCAI 1.0 Inception es un modelo de lenguaje de solo texto desarrollado por la laboratorio independiente ProspectiveAI (Prospective Labs), presentado como la primera generacion de su linea de "arquitecturas cognitivas". El modelo emplea una arquitectura BitNet b1.58, con pesos ternarios de 1,58 bits, lo que reduce drasticamente el coste de almacenamiento e inferencia frente a transformers convencionales en FP16. Cuenta con aproximadamente 2.412 millones de parametros totales y un repositorio de 0,9 GB en formato GGUF, lo que refleja la compresion propia de la cuantizacion ternaria.

La propuesta de valor del modelo es la privacidad y la ejecucion 100 % local: el autor enfatiza que los prompts no abandonan el dispositivo del usuario. Esta orientado a generacion de texto conversacional en ingles y ruso, sin capacidades multimodales, sin modo de razonamiento extendido y con una ventana de contexto que el propio autor describe como "basica". Su relevancia actual radica en ser un ejemplo temprano de modelo BitNet de escala media publicado con pesos abiertos, aunque bajo una licencia propietaria restrictiva que limita su uso a fines personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BitNet b1.58 (transformer con pesos ternarios de 1,58 bits) |
| Parametros totales | 2.412.820.480 (~2,41 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el autor la describe como "basica") |
| Tipos de cuantizacion | 1,58 bits (ternaria, nativa BitNet); formato GGUF |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | other (propietaria, solo uso personal; requiere contrato para uso comercial) |
| Formato de pesos | GGUF (tamano del repo: 0,9 GB) |

## Arquitectura y entrenamiento

El modelo se basa en BitNet b1.58, una variante de transformer en la que los pesos se cuantizan a valores ternarios (-1, 0, +1), lo que equivale a 1,58 bits por peso. Esta aproximacion sustituye las multiplicaciones en coma flotante por sumas y restas enteras, reduciendo el consumo de memoria y energia durante la inferencia. El autor indica que la ejecucion debe realizarse con bibliotecas que soporten cuantizacion BitNet, como forks especializados de `transformers` o `llama.cpp` con soporte de 1,58 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre innovaciones adicionales como decodificacion especulativa o atencion lineal. La model card no publica detalles del proceso de entrenamiento ni del corpus utilizado.

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Inferencia 100 % local, sin dependencia de servicios en la nube.
- Ejecucion eficiente en hardware de consumo gracias a los pesos ternarios de 1,58 bits.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No soporta multimodalidad (ni vision, ni audio, ni lectura de archivos).
- No dispone de modo de razonamiento extendido ni de cadenas de pensamiento.
- No soporta agentes autonomos, navegacion web ni ejecucion de codigo.
- No se menciona soporte de tool calling o function calling.
- No se menciona soporte multilingue mas alla de ingles y ruso.

## Casos de uso

- Asistente conversacional local y privado: el modelo puede gestionar dialogos de texto en ingles o ruso sin enviar datos a la nube, adecuado para usuarios que priorizan la privacidad en entornos personales.
- Prototipado de aplicaciones de texto en equipos sin GPU dedicada: gracias a la cuantizacion ternaria y al formato GGUF, puede ejecutarse en portatiles con recursos limitados para experimentar con generacion de texto.
- Educacion e investigacion sobre modelos BitNet: util para estudiar el comportamiento de arquitecturas de 1,58 bits en un modelo de ~2,4 mil millones de parametros con pesos publicados.
- Generacion de texto en ruso: opcion para tareas basicas de redaccion o conversacion en ruso en entornos locales, un idioma menos cubierto por modelos pequenos.
- Pruebas de concepto de inferencia offline: escenarios con requisitos de aislamiento de red, como entornos air-gapped, donde se necesita un modelo de texto que funcione sin conexion.
- Evaluacion comparativa de eficiencia energetica: permite medir el ahorro de memoria y consumo frente a modelos equivalentes en FP16 en tareas de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,9 GB en GGUF con pesos de 1,58 bits; se estima que la inferencia requiere aproximadamente 1-2 GB de memoria, aunque el dato exacto no esta disponible.
- GPU recomendadas: no disponible; el autor indica que funciona en hardware de consumo ("tu portatil te lo agradecera").
- Compatibilidad con GPU de consumo: si, segun el autor, en equipos de consumo; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: forks especializados de `transformers` con soporte BitNet, `llama.cpp` con soporte de 1,58 bits; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas por el autor. Como referencia estructural, la unica comparacion posible es por categoria (modelos BitNet de escala similar), pero no se han encontrado cifras verificables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|
| SCAI 1.0 Inception | ~2,41 mil millones | no disponible | Propietaria (solo uso personal) | GGUF (1,58 bits) | No disponible |
| Alternativas BitNet | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: no se cuantifica; al ser un modelo de ~2,4 mil millones de parametros sin datos de evaluacion, el riesgo de alucinacion es potencialmente alto en tareas factuales.
- Limitaciones de contexto: el autor describe la ventana de atencion como "basica" y desaconseja documentos largos; no se publica la longitud exacta.
- Limitaciones de idioma: solo ingles y ruso; no hay soporte declarado de castellano ni otros idiomas.
- Restricciones de licencia: licencia propietaria de solo uso personal. Prohibido el uso en servicios de pago, API en la nube, SaaS, fine-tuning para modelos comerciales, reventa o redistribucion de pesos sin contrato escrito con Prospective Labs.
- Caveat para produccion: la ausencia de benchmarks, de especificaciones de contexto y de detalles de entrenamiento dificulta su evaluacion para entornos productivos; ademas, la licencia impide el uso comercial sin acuerdo.
- Requiere bibliotecas especializadas con soporte BitNet b1.58, lo que puede limitar la compatibilidad con toolchains estandar.

## Enlaces

- Hugging Face: https://huggingface.co/ProspectiveAI/SCAI-1.0-Inception
- Contacto comercial indicado por el autor: prospectivealabs@gmail.com
