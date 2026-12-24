# Xylolabs/medgemma-2-E4B-it-tt-model

## Resumen

`Xylolabs/medgemma-2-E4B-it-tt-model` es un bundle de despliegue comunitario que empaqueta el modelo medico `google/medgemma-2-E4B-it` en formato cuantizado bfp8 para ejecutarlo en un unico chip Tenstorrent Blackhole. Lo mantiene Xylolabs, un proyecto independiente no afiliado a Tenstorrent Inc., y resuelve el problema de llevar un modelo de dominio sanitario a aceleradores de IA no-GPU con un flujo reproducible mediante `tt-model-manager`.

El modelo subyacente es un Gemma 4 con aproximadamente 4.000 millones de parametros en configuracion E4B (variante optimizada para inferencia eficiente, presumiblemente con activacion reducida), afinado por Google para tareas clinicas y conversacionales. Los pesos se distribuyen como un pack bfp8 (block floating point de 8 bits) generado con tecnicas de cuantizacion tipo GPTQ, empaquetados junto con los scripts de servidor y el manifiesto del bundle.

Es relevante ahora porque demuestra un patron de despliegue de modelos medicos en hardware alternativo a NVIDIA, con una interfaz HTTP compatible con el chat template de Gemma y una licencia especifica del ambito sanitario (Health AI Developer Foundations) que impone restricciones de uso adicionales a las habituales en modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 (arquitectura base de `google/medgemma-2-E4B-it`); detalles de capas no disponibles |
| Parametros totales | ~4B (denominacion E4B del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfp8 empaquetado (bfp8-packed), obtenido con tecnicas tipo GPTQ (tensix-bfp-gptq) |
| Idiomas soportados | No disponibles |
| Licencia | Health AI Developer Foundations Terms of Use (restricciones adicionales, seccion 3.2 y Prohibited Use Policy); scripts y servidor: Apache-2.0 |
| Formato de pesos | Bundle propietario de `tt-model-manager` con pesos bfp8 empaquetados (`bfp8-packed/`) |

Especificaciones adicionales del bundle:

| Parametro | Valor |
|---|---|
| Hardware objetivo | 1 chip Tenstorrent Blackhole (familia P150 / QuietBox 2) |
| Plataforma | x86-64 Linux |
| Runtime | TT-NN 0.83.0 y SFPI 7.96.0 |
| Pipeline | text-generation |
| Servidor | HTTP con chat template de Gemma, puerto por defecto 20000 |
| Herramientas | `tt-model pull/serve/check` (`tt-model-manager`) |

## Arquitectura y entrenamiento

El modelo base es `google/medgemma-2-E4B-it`, una variante afinada de Gemma 4 orientada a dominio medico-sanitario. La arquitectura subyacente es un transformer decoder-only de la familia Gemma 4; la model card del bundle no detalla numero de capas, dimensiones de atencion, mecanismos de atencion (local/global) ni tipo de posicionales. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni metodos de alineacion (RLHF/DPO) especificos de esta variante.

La innovacion practica de esta publicación no esta en el modelo sino en el proceso de portabilidad: los pesos se cuantizan a bfp8 mediante `tensix-bfp-gptq` y se empaquetan en un formato optimizado para el pipeline tensix de Tenstorrent, con kernels propios (`tensix-kernels`) y un runner (`tensix-runner`) que se compilan y fijan a commits concretos en `install.sh`. El resultado es un unico servidor HTTP que calienta el modelo antes de aceptar peticiones y aplica el chat template del checkpoint original, de modo que el comportamiento conversacional se preserva pese a la cuantizacion.

## Capacidades

- Generacion de texto conversacional en contexto sanitario, con el chat template de Gemma aplicado por el servidor.
- Capacidad de razonamiento y respuesta a preguntas de dominio general y medico, heredada del modelo baseMedGemma.
- Modo de herramienta desactivable: el cliente `tt-model check --no-tools` permite ejecutar comprobaciones sin herramientas externas.
- Serving por HTTP con mensajes de texto (no se documenta soporte multimodal ni de imagenes en este bundle).
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni modo "thinking" en la informacion disponible.

## Casos de uso

- Asistente clinico de triaje inicial: el servidor HTTP expuesto en el puerto 20000 puede recibir conversaciones multi-turno del personal sanitario, reformateadas con el chat template de Gemma, para obtener borradores de anamnesis o resumenes de sintomas; la cuantizacion bfp8 reduce la huella y permite quedarse en un unico chip Blackhole.
- Soporte documental en entornos con hardware Tenstorrent: organizaciones que ya operan servidores P150 o QuietBox 2 pueden desplegar un modelo medico sin adquirir GPUs NVIDIA, usando `tt-model pull` y `tt-model serve` como flujo de instalacion reproducible.
- Pruebas de concepto de IA medica on-premise: el bundle se instala con `install.sh` y arranca un endpoint compatible con chat, lo que permite evaluar calidad de respuestas clinicas con `tt-model check` antes de integrar en un producto.
- Generacion de texto en entornos con requisitos de residencia de datos: al ejecutarse localmente sobre hardware dedicado y cargar pesos desde un bundle versionado, los datos de pacientes no salen de la infraestructura.
- Prototipado de pipelines de informes medicos (resumenes de notas, borradores de historia clinica): la salida se puede canalizar desde el endpoint HTTP hacia un generador de documentos, aprovechando la licencia de Health AI Developer Foundations para desarrollo de aplicaciones sanitarias permitidas.
- Investigacion academica en hardware alternativo: investigadores que estudian cuantizacion bfp8 y rendimiento de modelos medicos en aceleradores tenstorrent pueden usar este bundle como referencia reproducible (commits fijados de kernels y runner).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni throughput para esta version cuantizada, ni comparaciones frente al modelo base `google/medgemma-2-E4B-it`.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el destino es un chip Tenstorrent Blackhole con memoria propia, no una GPU NVIDIA.
- GPU recomendadas: no procede. Hardware soportado: 1 chip Blackhole (P150 o QuietBox 2) en plataforma x86-64 Linux.
- Ejecucion en consumer GPU: no es el proposito del bundle; para ejecutar el modelo base en GPU habria que recurrir a `google/medgemma-2-E4B-it` en formato estandar.
- Despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve --port 20000`, `tt-model check`), con TT-NN 0.83.0, SFPI 7.96.0, tensix-runner y tensix-kernels fijados por commit en `install.sh`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/medgemma-2-E4B-it-tt-model | ~4B (E4B) | No disponible | No disponible | Health AI Developer Foundations | Bundle para chip Tenstorrent Blackhole |
| google/medgemma-2-E4B-it | ~4B (E4B) | No disponible | No disponible | Health AI Developer Foundations | Pesos base en Hugging Face |
| Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix | ~4B (E4B) | No disponible | No disponible | Health AI Developer Foundations | Pesos bfp8 empaquetados en Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de esta version cuantizada frente al modelo base ni frente a alternativas medicas de tamano similar como Med-Llama o BioMistral, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos no son de uso libre; aplican los Health AI Developer Foundations Terms of Use, incluida la seccion 3.2 sobre usos prohibidos (Prohibited Use Policy). Cualquier reutilizacion o redistribucion debe cumplir esas condiciones, que son mas estrictas que una licencia Apache o MIT. Los scripts y el servidor, en cambio, son Apache-2.0.
- Sin datos de evaluacion: no hay benchmarks publicados para esta cuantizacion bfp8, por lo que no puede garantizarse que la perdida de precision sea despreciable frente al modelo base.
- Riesgo de alucinacion clinica: es un modelo de lenguaje generativo en dominio medico; sus salidas no sustituyen el juicio de un profesional sanitario y pueden contener afirmaciones incorrectas. No debe usarse como dispositivo medico sin validacion y certificacion adicionales.
- Contexto e idiomas desconocidos: la model card no documenta la longitud de contexto ni los idiomas soportados, de modo que no se puede asumir un rendimiento multilingue ni conversaciones largas.
- Dependencia de hardware especifico: solo funciona en Blackhole con TT-NN 0.83.0 y SFPI 7.96.0; no hay version para GPU ni para CPU en este bundle.
- Proyecto comunitario: es un trabajo independiente no afiliado ni respaldado por Tenstorrent Inc.; el soporte y la estabilidad dependen de Xylolabs y de los commits fijados en `install.sh`.
- Modelo secundario: al ser una cuantizacion de `google/medgemma-2-E4B-it`, hereda todas las limitaciones, sesgos y restricciones del modelo base documentadas por Google.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-tt-model
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Pesos bfp8 empaquetados: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix/tree/510c7a0edff31fdee87bba4c855b42022d90be28/bfp8-packed
- `tt-model-manager`: https://github.com/tenstorrent/tt-model-manager
- `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- `tensix-kernels`: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantizacion tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Terminos de licencia Health AI Developer Foundations: https://developers.google.com/health-ai-developer-foundations/terms
