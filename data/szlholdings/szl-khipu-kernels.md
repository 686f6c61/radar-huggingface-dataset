# SZLHOLDINGS/szl-khipu-kernels

## Resumen

SZLHOLDINGS/szl-khipu-kernels no es un modelo de lenguaje entrenado, sino un repositorio de tipo *model* en Hugging Face que distribuye kernels de referencia escritos en NumPy para dos funciones concretas: la evaluacion de decisiones Lambda (Λ) de caracter advisory y la atencion YARQA. Lo publica SZL Holdings bajo licencia Apache-2.0 y con el tag `governed-ai`, dentro de su doctrina interna de IA gobernada. El propio autor advierte explicitamente de que la presencia del artefacto no acredita la validez de un checkpoint entrenado, ni la madurez de produccion, ni un servicio alojado operativo.

La relevancia de esta ficha es fundamentalmente metodologica: el repositorio sirve como ejemplo de publicacion de codigo de referencia con trazabilidad de revisiones (se citan hashes concretos de Hugging Face y de GitHub) y con un aparato de advertencias sobre lo que la evidencia revisada no demuestra. No hay parametros, no hay pesos, no hay contexto y no hay benchmarks. Cualquier evaluacion que lo trate como un modelo generativo seria incorrecta.

El paquete NumPy revisado incluye unicamente `evaluate_lambda` y `yarqa_attn`; las importaciones de anatomia extendida, greenlight, chaski, ayni, shard, bay, prefix y route que aparecian en un quickstart anterior no estan presentes en la distribucion revisada y el autor indica que no deben usarse como ejemplos de este paquete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: kernels de referencia en NumPy (no es una red neuronal entrenada) |
| Parametros totales | No disponible (no hay checkpoint de modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el artefacto es codigo fuente, no pesos) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (con fichero LICENSE Apache-2.0 en la distribucion revisada) |
| Formato de pesos | No disponible; el repositorio contiene codigo Python de referencia, no safetensors ni GGUF |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El contenido revisado es un paquete de software de referencia en NumPy que implementa dos rutinas: `evaluate_lambda`, correspondiente a la evaluacion de decisiones Λ en modo advisory, y `yarqa_attn`, una atencion de referencia. El autor declara que Λ permanece advisory, con `proven_trust=false` y la Conjetura 1 en estado OPEN, y que las mediciones en CUDA y de energia estan UNAVAILABLE en la evidencia revisada. No se formula ninguna afirmacion de speedup, superioridad frente a competidores ni enforcement en produccion.

La revision de solo lectura del 2026-09-30 inspecciono el repositorio en la revision `de8cb70313269b135cf6ea2a9a842d3a39426dd0` y la linea base de GitHub `szl-holdings/szl-khipu@e53e3d24b22e356eb986c373aee27b3b3e7947ec`. El publicador lee `hf/szl-khipu-kernels/README.md` y sube unicamente esa tarjeta al repositorio de tipo model; no publica ni certifica el conjunto de ficheros del paquete de kernels. La coincidencia de texto y la version compartida `0.1.0` no establecen paridad de API con la fuente canonica mas reciente ni con el repositorio de modelo `szl-khipu`, que es distinto. La calificacion de release de kernel de primera clase figura como UNKNOWN.

## Capacidades

- Inspeccion de kernels de referencia en NumPy para la evaluacion de decisiones Λ en modo advisory.
- Implementacion de referencia de la atencion YARQA (`yarqa_attn`).
- Ejemplo de API protegida mediante `kernels.get_kernel` con `revision` fijada y `trust_remote_code=True`, que falla si no se proporciona una revision hexadecimal de 40 caracteres en minuscula.
- No ofrece generacion de texto, razonamiento, codigo, matematicas, vision, audio ni capacidades multilingues.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Auditoria de codigo de referencia: revisar localmente el checkout y comparar `evaluate_lambda` y `yarqa_attn` con una implementacion propia para validar supuestos de diseno antes de portar nada a produccion.
- Docencia e investigacion sobre atencion: usar `yarqa_attn` como implementacion minima en NumPy para explicar el mecanismo de atencion sin dependencias de GPU.
- Evaluacion de gobernanza de artefactos: estudiar la tarjeta como plantilla de divulgacion de limites, con hashes de revision, estados UNKNOWN/OPEN y declaracion explicita de lo que la evidencia no cubre.
- Integracion controlada en pipelines de investigacion: cargar el kernel con `get_kernel` fijando una revision inmutable de 40 caracteres hexadecimales, previa revision del codigo Python que se ejecuta con `trust_remote_code=True`.
- Verificacion de paridad de API: contrastar la superficie exportada por el paquete revisado (solo `evaluate_lambda` y `yarqa_attn`) con la fuente canonica en GitHub para detectar divergencias antes de adoptar la version nueva.
- Referencia para pruebas de reproducibilidad: emplear los hashes citados en la tarjeta como anclas de una comprobacion reproducible del contenido inspeccionado, sin asumir comportamiento de instalacion ni correccion de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor declara explicitamente que no se formula ninguna afirmacion de speedup ni de superioridad frente a competidores, y que las mediciones en CUDA y de energia estan UNAVAILABLE en la evidencia revisada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el artefacto es codigo NumPy sin pesos.
- GPU recomendadas: no disponibles; no se requiere GPU para inspeccionar la implementacion de referencia.
- Cabe en cualquier maquina capaz de ejecutar NumPy; no hay requisito de GPU de consumo.
- Opciones de despliegue: revision de un checkout local independiente; carga opcional mediante el cliente `kernels` con `get_kernel`, `revision` fijada y `trust_remote_code=True`.
- Latencia y throughput: no disponibles; no se han publicado mediciones y el autor no las reclama.
- Advertencia de ejecucion: `trust_remote_code=True` permite ejecutar el Python del repositorio seleccionado; fijar la revision no acredita seguridad ni calificacion de release.

## Comparativa con modelos similares

| Criterio | szl-khipu-kernels | Modelo generativo tipico (p. ej. familia Llama o Qwen) | Repositorio de kernels de referencia de otro publicador |
|---|---|---|---|
| Naturaleza | Kernels NumPy de referencia | Checkpoint entrenado | Kernels de referencia |
| Parametros | No disponible (sin checkpoint) | Miles de millones | No aplica |
| Contexto | No disponible | Decenas de miles de tokens | No aplica |
| Benchmarks publicados | Ninguno | Habituales (MMLU, HumanEval, GSM8K) | Variable |
| Licencia | Apache-2.0 | Licencias comunitarias propias | Variable |
| Disponibilidad | Repositorio de tipo model en Hugging Face | Hugging Face y espejos | Habitual en Hugging Face y GitHub |

No se dispone de datos verificables para establecer una comparacion cuantitativa con alternativas concretas; la comparacion anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- No es un modelo entrenado: la presencia del artefacto no acredita validez de checkpoint ni madurez de produccion.
- La calificacion de release de kernel de primera clase figura como UNKNOWN; la tarjeta no constituye una build nativa de kernel calificada.
- La paridad de la tarjeta no establece paridad de API del paquete ni un test de carga exitoso.
- Λ es advisory, con `proven_trust=false` y la Conjetura 1 OPEN; no otorga autoridad de produccion ni de control.
- CUDA, Triton y las mediciones de energia estan UNAVAILABLE en la evidencia revisada.
- El paquete revisado solo contiene `evaluate_lambda` y `yarqa_attn`; las importaciones del quickstart anterior no forman parte de esta distribucion.
- La evidencia cubre la tarjeta y ficheros fuente pequenos seleccionados; no establece comportamiento de instalacion o importacion, correccion de inferencia, paridad del arbol completo, salud del runtime de CPU actual, revision servida ni disponibilidad de endpoint.
- `trust_remote_code=True` ejecuta codigo Python del repositorio; el filtro de formato de revision no verifica hashes, autorizacion del publicador ni compatibilidad.
- Licencia Apache-2.0 permite uso comercial del codigo, pero el autor no concede por ello autoridad de produccion o control sobre las decisiones Λ.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica porque no hay modelo de lenguaje subyacente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels
- Revision revisada del repositorio: https://huggingface.co/SZLHOLDINGS/szl-khipu-kernels/tree/de8cb70313269b135cf6ea2a9a842d3a39426dd0
- Fuente canonica en GitHub: https://github.com/szl-holdings/szl-khipu
- Linea base inspeccionada en GitHub: https://github.com/szl-holdings/szl-khipu/tree/e53e3d24b22e356eb986c373aee27b3b3e7947ec
- Tarjeta revisada en GitHub: https://github.com/szl-holdings/szl-khipu/blob/8d06c9333b636a86a27d88feb49097906833af30/hf/szl-khipu-kernels/README.md
- Demo Command Lab: https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Organizacion en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Arte grafico (CC BY 4.0): https://github.com/szl-holdings/szl-brand/blob/27d12e77fc0f9f1a0e5fae8b34adf2380d51d070/kit/logos/orbit-v2/suite/szl-icon-32.svg
- Licencia del arte: https://creativecommons.org/licenses/by/4.0/
