# oaica/oaica-35b-a3b-malay-coder

## Resumen

`oaica/oaica-35b-a3b-malay-coder` es un modelo etiquetado como "superseded" alojado en Hugging Face por el usuario `oaica`, que se mantiene por trazabilidad de enlaces pero ya no es la ubicación canónica. El repositorio contiene un único artefacto de pesos en formato propietario `.pqm` (`malay35b-katcoder-dare.pqm`), verificado por sha256 como idéntico byte a byte al del repositorio canónico, que además distribuye una build en bf16.

La nomenclatura del identificador sugiere un modelo de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos (`35b-a3b`), orientado a generación de código en malayo (`malay-coder`), pero la model card no documenta arquitectura, datos de entrenamiento ni capacidades, por lo que estos datos deben considerarse no disponibles. Su relevancia es limitada: el propio autor indica que no recibirá actualizaciones y que el trabajo nuevo debe referenciar el repositorio canónico.

La licencia es un régimen compuesto: los pesos base se declaran bajo Apache-2.0, mientras que el formato de contenedor `.oqm`, el empaquetado y el motor de inferencia `oaica` son propietarios de BizTransit Sdn Bhd (891234-X), con copyright 2026, y no están cubiertos por Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la nomenclatura `35b-a3b` sugiere Mixture-of-Experts, sin confirmar en la model card) |
| Parametros totales | No disponible (inferibles como ~35.000 millones por el identificador, sin confirmar) |
| Parametros activos | No disponible (inferibles como ~3.000 millones por el identificador, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repositorio distribuye un contenedor `.pqm`; el repo canónico incluye además una build bf16) |
| Idiomas soportados | No disponible (el identificador menciona malayo) |
| Licencia | Compuesta: pesos base Apache-2.0; formato `.oqm`, empaquetado y motor `oaica` propietarios, © 2026 BizTransit Sdn Bhd (891234-X) |
| Formato de pesos | `.pqm` (contenedor propietario); bf16 solo en el repositorio canónico |
| Tamano del repositorio | 39,9 GB |
| Fecha de creacion | 2026-08-24 |
| Ultima actualizacion | 2026-12-16 |
| Descargas | 0 |
| Likes | 0 |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card disponible. El identificador `35b-a3b` sigue la convención habitual para modelos Mixture-of-Experts con parámetros totales y activos diferenciados, y el sufijo `katcoder-dare` del archivo de pesos podría apuntar a una fusión de pesos del tipo DARE (drop-and-rescale), pero ninguno de estos extremos está confirmado en la documentación proporcionada.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens, la composición del dataset ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. La model card se limita a describir el estado del repositorio (superseded, contenido idéntico al canónico vía sha256) y el esquema de licencias y atribución.

## Capacidades

- Generación de código: el identificador incluye `malay-coder`, lo que sugiere especialización en código con soporte de malayo, aunque no hay documentación que detalle el alcance real.
- Generación de texto general: no confirmada en la información disponible.
- Razonamiento y matemáticas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; solo el malayo aparece mencionado en el identificador.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Evaluación de modelos de código en malayo: el modelo puede emplearse para probar la calidad de generación de código con comentarios o documentación en malayo, aunque antes habría que verificar el soporte real del idioma mediante pruebas propias, ya que la model card no lo documenta.
- Referencia de trazabilidad en auditorías: al estar verificado por sha256 como idéntico al repositorio canónico, este repositorio sirve para comprobar la integridad de artefactos ya distribuidos y enlazados en documentación antigua.
- Integración en el motor `oaica`: el contenedor `.pqm` está pensado para el motor de inferencia propietario del mismo autor, por lo que su uso en producción queda ligado a ese runtime.
- Experimentación con formatos de pesos propietarios: útil para quien necesite evaluar el contenedor `.oqm`/`.pqm` frente a formatos abiertos como safetensors o GGUF, siempre que se acepte la licencia propietaria del formato.
- Base para fine-tuning en código malayo: los pesos base se declaran Apache-2.0, de modo que un equipo podría partir de ellos para ajuste específico, aunque debería hacerlo desde el repositorio canónico y revisar el NOTICE para la atribución por componente.
- Comparación de builds bf16 frente a contenedor propietario: el repositorio canónico ofrece bf16, lo que permite contrastar precisión y rendimiento frente al `.pqm` de este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamaño del repositorio (39,9 GB), la carga en bf16 requeriría del orden de 70-80 GB de VRAM, mientras que una cuantización a 8 bits quedaría en torno a 35-40 GB y a 4 bits en torno a 18-22 GB; son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles. Por volumen de pesos, encajaría en A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16.
- GPU de consumo: no confirmado; con cuantización agresiva a 4 bits podría aproximarse al rango de una RTX 4090 de 24 GB, pero no hay soporte documentado de cuantización para el formato `.pqm`.
- Opciones de despliegue: el autor menciona un motor de inferencia propio (`oaica`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparación con alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio obsoleto: el autor lo marca explícitamente como superseded; no recibirá actualizaciones y el trabajo nuevo debe apuntar al repositorio canónico.
- Licencia no estándar: aunque los pesos base se declaran Apache-2.0, el formato `.oqm`, el empaquetado y el motor `oaica` son propietarios de BizTransit Sdn Bhd, lo que condiciona el uso comercial y la redistribución.
- Ausencia total de documentación técnica: no hay arquitectura, contexto, idiomas, datos de entrenamiento ni benchmarks publicados, lo que impide evaluar su idoneidad para producción.
- Formato de pesos propietario: no hay evidencia de conversión a safetensors o GGUF, lo que limita la portabilidad entre frameworks.
- Riesgo de alucinación y sesgos: no evaluables con la información disponible.
- Cero descargas y cero likes: no hay señales de adopción ni de validación por parte de la comunidad.
- El repositorio no incluye la build bf16, solo el contenedor `.pqm`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/oaica/oaica-35b-a3b-malay-coder
- Aviso de licencia (NOTICE): https://huggingface.co/oaica/oaica-35b-a3b-malay-coder/blob/main/NOTICE
