# ThakiCloud/ECP-Q12-27B-Research-Preview

## Resumen

ECP-Q12-27B-Research-Preview es un adaptador de decisión de evidencia para pipelines de generación aumentada por recuperación (RAG), desarrollado por ThakiCloud sobre el modelo base Qwen/Qwen3.8-27B. No es un modelo generativo completo: se trata de un adaptador LoRA (r = 8, alpha 16) aplicado a las proyecciones MLP de los decoders 44 a 47 del backbone, acompañado de una cabeza de acción de tres vías (ANSWER / RETRIEVE_MORE / ABSTAIN) y una cabeza de suficiencia que se leen en el estado oculto tras el decoder 48.

Su función es actuar como compuerta entre la fase de recuperación y la de generación: dado un conjunto de pasajes recuperados y una pregunta, decide si la evidencia respalda una respuesta, si conviene recuperar más o si el sistema debe abstenerse. Está orientado a preguntas multi-salto y a la detección de evidencia insuficiente, con etiquetas de tipo guardrail y rag-gate.

Es relevante porque aborda un problema conocido de los sistemas RAG en producción: la generación de respuestas no respaldadas cuando la evidencia recuperada es parcial o inexistente. Sin embargo, el propio autor lo etiqueta como research preview no certificado para producción: la tasa agregada de respuestas no respaldadas (UAR) en la lectura final independiente es del 6,5 %, por encima del objetivo del 5 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer decoder (Qwen/Qwen3.8-27B), con cabeza de acción de 3 vías y cabeza de suficiencia |
| Parametros totales | No disponible (adaptador LoRA con r = 8, alpha 16 sobre proyecciones MLP de decoders 44-47) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (un archivo por semilla, p. ej. weights/ecp_q12_s2.safetensors) |

## Arquitectura y entrenamiento

El adaptador se inicializa a partir del adaptador Q9 en el paso 4092 y se entrena durante 2.046 pasos adicionales; las cuatro semillas seleccionaron el paso 2046. Mantiene la misma arquitectura y el mismo contrato de prompt que ECP-Q7. El entrenamiento añadió pares difíciles de evidencia parcial (FULL frente a MISSING_HOP y FULL_DECOY frente a BROKEN_LINK) con un término de ranking softplus de peso lambda = 0,5 sobre cada par.

La inferencia no es la de un adaptador PEFT convencional: el script `ecp_q12.py` trunca la pila del backbone y lee el estado oculto tras el decoder 48. Cada una de las cuatro semillas se publica con su propio archivo de pesos y su umbral de respuesta sellado `tau`, cargado desde `MANIFEST.json` por nombre de archivo. La decisión usa `margin = log P(ANSWER) - max(log P(RETRIEVE_MORE), log P(ABSTAIN))`; la acción con compuerta es ANSWER solo si `margin >= tau`, y en caso contrario se toma la mayor entre RETRIEVE_MORE y ABSTAIN. `decide_gated()` nunca genera texto: el backbone sin modificar debe cargarse por separado si se quiere producir una respuesta.

## Capacidades

- Clasificación de suficiencia de evidencia en tres vías: ANSWER, RETRIEVE_MORE y ABSTAIN.
- Detección de evidencia parcial en preguntas multi-salto (estados MISSING_HOP y BROKEN_LINK).
- Compuerta de RAG (rag-gate) previa a la generación, con umbral calibrado por semilla.
- Salida de probabilidades por acción, margen y umbral `tau` para integración programática.
- Función de guardrail para evitar respuestas no respaldadas por los pasajes recuperados.
- Soporte exclusivo de inglés; no se declaran capacidades multilingües.
- No incluye generación de texto, tool calling, agentes ni visión: esas capacidades residen en el backbone Qwen/Qwen3.8-27B, no en el adaptador.

## Casos de uso

- Atención al cliente automatizada: antes de que el generador redacte una respuesta, el adaptador decide si los artículos recuperados bastan; si devuelve RETRIEVE_MORE, el orquestador lanza una segunda búsqueda y evita respuestas inventadas sobre políticas o productos.
- Búsqueda documental multi-salto: en consultas que requieren encadenar dos pasajes (por ejemplo, una persona y la localidad donde nació), el adaptador detecta el estado MISSING_HOP y solicita recuperación adicional en lugar de responder con evidencia incompleta.
- Guardrail en pipelines de RAG corporativo: se coloca entre el retriever y el LLM generador para filtrar casos de evidencia rota o ausente (BROKEN_LINK, MISSING_ALL) y forzar abstención cuando no hay respaldo.
- Sistemas de preguntas y respuestas sobre bases de conocimiento: el margen y las probabilidades por acción permiten fijar políticas de escalado a revisión humana cuando el margen queda por debajo de `tau`.
- Evaluación de calidad de retrievers: ejecutando el adaptador sobre los pasajes devueltos por distintas configuraciones de búsqueda se obtiene una señal de suficiencia que ayuda a comparar retrievers sin necesidad de generar respuestas.
- Filtrado previo en asistentes de análisis documental: en flujos con decenas de consultas por minuto, el adaptador añade una decisión barata antes de invocar al modelo generativo completo, reduciendo generaciones innecesarias cuando la evidencia es insuficiente.
- Investigación en calibración y abstención: los cuatro archivos de semilla con sus umbrales sellados y los ledger publicados permiten reproducir experimentos de cobertura y UAR en preguntas multi-salto.

## Benchmarks y rendimiento

Lectura final A53 sobre 4.800 pares procedentes de 1.200 grafos, en cuatro familias no usadas en entrenamiento ni en la elección de `tau` (perfumería, vidrio, cetrería, encuadernación). La unidad de remuestreo es el grafo.

| Semilla | tau sellado | Cobertura / UAR en tune | Cobertura final | Precision final | Respondidas | No respaldadas | UAR final | Cota superior CP 95 % por item |
|---|---|---|---|---|---|---|---|---|
| 1 | -0,236 | 0,885 / 0,050 | 0,829 | 0,910 | 4.209 | 232 | 0,055 | 0,061 |
| 2 | 1,507 | 0,924 / 0,050 | 0,894 | 0,934 | 4.568 | 277 | 0,061 | 0,067 |
| 3 | 1,865 | 0,929 / 0,049 | 0,921 | 0,912 | 4.874 | 454 | 0,093 | 0,100 |
| 4 | 1,707 | 0,878 / 0,050 | 0,819 | 0,925 | 4.125 | 193 | 0,047 | 0,053 |
| Agregado | | | | | 17.776 | 1.156 | 0,065 | Cota por grafo CP 95 %: 0,317 |

Tasa de respuesta en `tau` por estado de evidencia (lectura final):

| Semilla | FULL | FULL_DECOY | MISSING_HOP | BROKEN_LINK | MISSING_ALL |
|---|---|---|---|---|---|
| 1 | 0,829 | 0,828 | 0,050 | 0,046 | 0,000 |
| 2 | 0,897 | 0,891 | 0,050 | 0,065 | 0,000 |
| 3 | 0,918 | 0,924 | 0,092 | 0,097 | 0,000 |
| 4 | 0,828 | 0,811 | 0,038 | 0,042 | 0,000 |

Frente a la receta de control (q12c, comparación H1 pre-registrada): cobertura +0,024 [IC 95 % 0,020; 0,029], precisión +0,008 [0,006; 0,010] y UAR agregada de 0,065 frente a 0,071. La ganancia es real pero pequeña y no sitúa la UAR por debajo del 5 %. Un diagnóstico exploratorio posterior (q13-headroom-diag) muestra UAR final por familia entre 0,026 y 0,120 según semilla y familia, con encuadernación como la familia más débil para las semillas 2 y 3.

## Requisitos de hardware

- El adaptador no puede ejecutarse de forma aislada: requiere cargar el backbone Qwen/Qwen3.8-27B, por lo que la VRAM necesaria es la del modelo base más el adaptador.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del backbone y de la cuantización elegida.
- GPU recomendadas: no disponible; al tratarse de un backbone de 27B, el despliegue en producción requeriría GPUs de clase A100/H100 o equivalentes, aunque el dato no está confirmado en la documentación.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador no es un PEFT estándar; requiere el script `ecp_q12.py`, que trunca la pila del backbone y lee el estado oculto tras el decoder 48. El runtime verificado se instala con el índice de PyTorch CUDA 13.0 y `requirements.txt`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ECP-Q12-27B-Research-Preview | Adaptador LoRA sobre Qwen/Qwen3.8-27B | No disponible | Decisión de suficiencia de evidencia (3 vías) | Apache 2.0 | Hugging Face, research preview |
| ECP-Q7 | Adaptador LoRA sobre backbone Qwen | No disponible | Decisión de suficiencia de evidencia | No disponible | Referenciado en la model card de ECP-Q12 |
| ECP-Q9 | Adaptador LoRA sobre backbone Qwen | No disponible | Decisión de suficiencia de evidencia | No disponible | Punto de inicialización de ECP-Q12 |
| Receta de control q12c | No disponible | No disponible | Decisión de suficiencia de evidencia | No disponible | Comparación interna del ledger |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- UAR por encima del objetivo: 6,5 % agregada y 9,3 % en la semilla 3. La cota superior del 95 % a nivel de grafo es 0,317, muy por encima del objetivo del 5 %.
- Los estados de evidencia parcial (MISSING_HOP, BROKEN_LINK) aún se responden entre un 4 % y un 10 % según la semilla.
- La evidencia procede de una única lectura independiente sobre datos sintéticos (transferencia sintético a sintético) en cuatro familias retenidas; no constituye un certificado de seguridad para despliegue y no debe usarse como control de seguridad.
- Los intervalos de confianza por ítem de la tabla tratan las respuestas como independientes, lo que no es cierto; la cota por grafo es la relevante.
- El diagnóstico por familia es exploratorio y posterior al gasto de la partición Final; debe tratarse como indicio, no como resultado.
- `tau` es específico de cada semilla y solo tiene sentido con el archivo de esa semilla; no deben promediarse umbrales ni reutilizar un `tau` con otro archivo.
- `decide_gated()` no genera texto; si se necesita una respuesta hay que cargar el backbone sin modificar por separado.
- El adaptador no es un PEFT estándar: requiere `ecp_q12.py` y un runtime verificado con CUDA 13.0.
- Soporte exclusivo de inglés; no se declara cobertura multilingüe.
- Licencia Apache 2.0: permite uso comercial, pero el estado de research preview no certificado desaconseja su uso como control de seguridad en producción.
- No se han documentado datos sobre sesgos, riesgo de alucinación del backbone ni longitud de contexto.

## Enlaces

- Hugging Face: https://huggingface.co/ThakiCloud/ECP-Q12-27B-Research-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Tarjeta en coreano: ./MODEL_CARD.ko.md (relativa al repositorio)
- Ejemplos de entrada y salida: examples/public_inputs.json y examples/expected_outputs.json (en el repositorio)
- Ledgers de resultados: data/ledger/2026-10-13-q11-2-final.json, data/ledger/2026-10-13-q11-2-taus.json y data/ledger/2026-10-14-q13-headroom-diag.json (en el repositorio)
