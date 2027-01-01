# tribalfs/gemma-4-E2B-accountant

## Resumen

Gemma 4 E2B Accountant es un ajuste fino (fine-tune) del modelo google/gemma-4-E2B-it de Google DeepMind, publicado por el usuario tribalfs. Su proposito es estrictamente acotado: registrar transacciones, leer recibos y alertas bancarias y responder preguntas sobre un libro contable dentro de la aplicacion Accountant para Android. El modelo se ejecuta de forma local en el telefono mediante LiteRT-LM, sin envio de datos a servidores.

No es un modelo de proposito general. La model card advierte explicitamente de que espera el prompt corto y las herramientas propias de la aplicacion, y de que para cualquier otro uso debe emplearse el archivo original de Google (litert-community/gemma-4-E2B-it-litert-lm). El ajuste se realizo con LoRA sobre conversaciones de contabilidad, recibos y alertas bancarias, y los pesos se fusionaron posteriormente en un unico archivo `.litertlm` de 3,0 GB con cuantizacion mixta de 4 y 8 bits.

Su relevancia radica en demostrar un caso de uso de IA en dispositivo (on-device) orientado a la privacidad: la contabilidad personal queda en el telefono, el modelo hereda la licencia Apache 2.0 del modelo base y el despliegue se apoya en un runtime especifico (LiteRT-LM) disenado para Android.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (no se detalla en la model card) |
| Parametros totales | no disponible (la model card no indica cifra; el repo de 3,0 GB corresponde a pesos cuantizados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits para los pesos; 8 bits para la atencion, las proyecciones por capa y parte del MLP |
| Idiomas soportados | en, tl, es, pt, fr, de, it, id, ms, hi, vi, th |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | `.litertlm` (LiteRT-LM), archivo unico solo de texto |
| Libreria | litert-lm |
| Tamano del repositorio | 3,0 GB |
| Modalidades | solo texto (se eliminan las partes de imagen y audio) |
| Modelo base | google/gemma-4-E2B-it |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it, la variante instruct del Gemma 4 E2B de Google DeepMind, y se ajusta mediante LoRA sobre datos de contabilidad: conversaciones de bookkeeping, lectura de recibos y alertas bancarias. Segun la model card, no se emplearon datos de usuarios. Posteriormente, las adaptaciones LoRA se fusionaron en los pesos y el resultado se convirtio a un unico archivo `.litertlm` solo de texto.

La conversion aplica una cuantizacion mixta: pesos a 4 bits y componentes mas sensibles (atencion, proyecciones por capa y parte del MLP) a 8 bits, con el objetivo de reducir el peso del modelo para ejecucion en movil. No se especifica el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas adicionales de RLHF o DPO en el ajuste fino. Tampoco se documentan innovaciones tecnicas propias del fine-tune mas alla de la cuantizacion mixta y la eliminacion de las torres de imagen y audio.

## Capacidades

- Generacion de texto en el dominio contable: registro de transacciones y respuestas sobre un libro de cuentas.
- Lectura e interpretacion de recibos y alertas bancarias para extraer importes, cuentas y fechas.
- Conversaciones multi-turno de bookkeeping dentro del prompt y las herramientas de la aplicacion Accountant.
- Soporte de tool calling acotado al esquema de herramientas que define la aplicacion.
- Capacidades multilingues heredadas del modelo base en 12 idiomas (ingles, tagalo, espanol, portugues, frances, aleman, italiano, indonesio, malayo, hindi, vietnamita y tailandes).
- Ejecucion en dispositivo (on-device) mediante LiteRT-LM, sin llamadas de red.
- Capacidad de vision y audio: no disponible; fueron excluidas en la conversion.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Registro de gastos desde la app Accountant: el usuario dicta o pega un gasto y el modelo genera la transaccion estructurada (importe, cuenta, fecha) que la aplicacion muestra como borrador para su confirmacion. Es el caso de uso principal para el que fue entrenado.
- Lectura de tickets y recibos: a partir del texto OCR de un recibo, el modelo extrae los campos contables y propone la anotacion correspondiente, manteniendo la privacidad al procesarse en el telefono.
- Interpretacion de alertas bancarias: el modelo convierte notificaciones bancarias en entradas del libro y clasifica movimientos por cuenta y categoria.
- Consultas sobre el libro contable: el usuario pregunta por saldos, movimientos o totales y el modelo responde utilizando el contexto y las herramientas de la aplicacion.
- Contabilidad personal offline: uso en movilidad sin conexion a internet, con cuantizacion 4/8 bits y un archivo de 3,0 GB que cabe en un telefono con suficiente espacio de almacenamiento.
- Base para prototipos de asistentes financieros en dispositivo: equipos que integren LiteRT-LM en Android pueden estudiar este fine-tune como referencia para tareas de extraccion y clasificacion estructurada con tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia on-device: el modelo esta empaquetado como archivo `.litertlm` de 3,0 GB, pensado para ejecutarse en Android con LiteRT-LM; se requiere espacio libre en almacenamiento y una GPU/NPU compatible con LiteRT-LM.
- VRAM estimada: no disponible. En movil, la memoria depende del runtime y del dispositivo; la cuantizacion mixta 4/8 bits esta orientada a reducirla.
- GPU recomendadas: no disponible para escritorio; el formato `.litertlm` no esta pensado para GPUs de servidor como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no disponible; el modelo esta orientado a telefono, no a tarjetas graficas de consumo.
- Opciones de despliegue: LiteRT-LM (unica libreria documentada). No se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tribalfs/gemma-4-E2B-accountant | no disponible (base E2B) | no disponible | Contabilidad en dispositivo (LiteRT-LM) | Apache 2.0 | Hugging Face, solo Android/LiteRT-LM |
| google/gemma-4-E2B-it | no disponible (base E2B) | no disponible | Chat general instruct | Apache 2.0 | Hugging Face |
| litert-community/gemma-4-E2B-it-litertlm | no disponible (base E2B) | no disponible | Chat general en dispositivo (LiteRT-LM) | Apache 2.0 | Hugging Face (recomendado por el autor para uso general) |

Los tres comparten modelo base; la diferencia es el ajuste LoRA en dominio contable y la cuantizacion mixta, que el modelo de tribalfs aplica junto con la eliminacion de vision y audio.

## Limitaciones y advertencias

- Dominio muy restringido: no es un modelo de chat general; espera el prompt corto y las herramientas de la aplicacion Accountant. El autor recomienda usar google/gemma-4-E2B-it o litert-community/gemma-4-E2B-it-litert-lm para otros fines.
- Riesgo de errores en importes, cuentas o fechas: la model card lo advierte y la aplicacion muestra cada transaccion como borrador a revisar antes de contabilizarla.
- Riesgo de alucinacion inherente a un modelo pequeno de 2B (E2B) y a un ajuste de dominio; no debe usarse para decisiones financieras sin revision humana.
- Solo texto: las capacidades de imagen y audio del modelo base se han eliminado en la conversion.
- Limitaciones de licencia: Apache 2.0 con enlace a la licencia de Gemma 4 de Google; conviene revisar los terminos de uso del modelo base antes de un despliegue comercial.
- Soporte limitado de runtime: unicamente LiteRT-LM; no hay pesos en safetensors ni GGUF documentados.
- Sin datos publicados de contexto, parametros exactos ni benchmarks; el rendimiento en produccion no puede evaluarse a partir de la model card.
- Repositorio recien publicado (0 descargas, 0 likes en el momento de la consulta): sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tribalfs/gemma-4-E2B-accountant
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Version LiteRT-LM de referencia de Google: https://huggingface.co/litert-community/gemma-4-E2B-it-litert-lm
- LiteRT-LM (runtime): https://github.com/google-ai-edge/LiteRT-LM
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
