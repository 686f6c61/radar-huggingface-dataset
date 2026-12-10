# PeytonT/omni-gemma-multiview

## Resumen

Omni Gemma · multiview es un artefacto de investigación publicado por el usuario PeytonT bajo el identificador `PeytonT/omni-gemma-multiview`. No se trata de un modelo de lenguaje completo, sino de lo que el autor denomina un "mapa de condicionamiento de rango nueve" (rank-nine conditioning map) entrenado sobre diez ejemplos de formas geométricas coloreadas. Su función es actuar como adaptador o attachment que se acopla a un runtime externo (`omni-gemma`) para condicionar la generación de mallas 3D mediante un especialista multivista.

El repositorio tiene un tamaño de 0,0 GB, lo que sugiere que los pesos o el mapa en sí son de muy pequeño tamaño o que el contenido no está efectivamente alojado en el repo. La model card indica que dos combinaciones de forma y color no vistas en entrenamiento superan al condicionamiento por media en error cuadrático medio (MSE) sobre características, pero no se aportan cifras concretas. El autor declara explícitamente que la generación arbitraria de texto a multivista no ha sido demostrada.

Se trata por tanto de una vista previa de investigación (research preview) sin afirmaciones de paridad ni superioridad frente al modelo upstream, y que requiere descargar por separado un backend Tencent Hunyuan3D-2mv para funcionar. No hay información sobre arquitectura de red, número de parámetros, contexto ni licencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (descrito como "mapa de condicionamiento de rango nueve"; depende del backend Hunyuan3D-2mv) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo figura con 0,0 GB; se distribuye como attachment del runtime `omni-gemma`) |

## Arquitectura y entrenamiento

La model card describe el artefacto como un mapa de condicionamiento de rango nueve entrenado sobre diez ejemplos de formas coloreadas. No se especifica la arquitectura del mapa (si es una proyección lineal de bajo rango, un adaptador tipo LoRA o un módulo de condicionamiento cruzado), ni el número de parámetros, ni la función de pérdida más allá de la métrica de evaluación reportada (MSE sobre características). El entrenamiento se realizó aparentemente sobre un conjunto muy reducido de ejemplos, lo que sitúa el artefacto en la categoría de prueba de concepto.

El sistema completo requiere un backend externo Tencent Hunyuan3D-2mv, que actúa como especialista multivista y produce la malla de salida. El manifiesto del attachment registra las identidades de los checkpoints necesarios. No se documenta si hubo RLHF, DPO ni ningún proceso de alineación, ni se detalla la composición del dataset más allá de las diez formas coloreadas.

## Capacidades

- Condicionamiento de un especialista multivista para la generación de mallas 3D a partir de entradas de forma y color, dentro del dominio estrecho de las diez formas de entrenamiento.
- Acoplamiento y desacoplamiento como attachment del runtime `omni-gemma` mediante los comandos `attach` y `detach`.
- Mejora reportada frente al condicionamiento por media en dos combinaciones forma/color no vistas, medida en MSE sobre características (sin cifras publicadas).
- No se ha demostrado generación arbitraria de texto a multivista.
- No se documentan capacidades de tool calling, agentes, multilingüismo, visión general, audio ni modo de razonamiento.

## Casos de uso

- Investigación sobre condicionamiento de bajo rango: el artefacto sirve para estudiar cómo un mapa de rango nueve entrenado con muy pocos ejemplos afecta a la generación de mallas en un especialista multivista, comparando frente al condicionamiento por media.
- Reproducción de experimentos de forma y color: permite replicar la evaluación de las dos combinaciones held-out que superan la línea base de MSE, como punto de partida para escalar el número de ejemplos.
- Integración en el runtime omni-gemma: se puede activar y desactivar como attachment para aislar su efecto sobre el resto de componentes del pipeline sin tocar el checkpoint de Gemma ni otros attachments.
- Pruebas de pipeline con Hunyuan3D-2mv: útil para validar la cadena completa de carga de checkpoints y generación de mallas antes de invertir en un adaptador más grande.
- Docencia y divulgación sobre adaptadores de condicionamiento: por su tamaño reducido y su documentación de comandos, sirve como ejemplo mínimo de attachment en un runtime de generación 3D.
- Evaluación de riesgos de sobreajuste: al entrenarse con diez ejemplos, es un caso práctico para medir cómo se degrada el condicionamiento fuera del dominio de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica mencionada es cualitativa: dos combinaciones held-out de forma y color superan al condicionamiento por media en MSE sobre características, sin valores numéricos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el artefacto figura con 0,0 GB y depende del backend Hunyuan3D-2mv, cuyos requisitos no se detallan).
- GPU recomendadas: no disponible; condicionado por los requisitos de Tencent Hunyuan3D-2mv, que deben consultarse por separado.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: runtime propio `omni-gemma` con el gestor de attachments `omni_hub.py`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en la información proporcionada; el artefacto es un attachment de investigación específico de un runtime propietario y no un modelo autónomo.

## Limitaciones y advertencias

- Entrenado sobre solo diez ejemplos de formas coloreadas; la generalización fuera de ese dominio no está demostrada.
- El autor declara explícitamente que la generación arbitraria de texto a multivista no ha sido demostrada.
- No hay afirmación de paridad ni superioridad frente al modelo upstream; es una vista previa de investigación.
- Requiere descargar por separado el backend Tencent Hunyuan3D-2mv y el runtime `omni-gemma`; sin ellos el artefacto no es funcional.
- Licencia no especificada: no se puede confirmar el uso comercial.
- El repositorio figura con 0,0 GB, por lo que la disponibilidad efectiva de los pesos no está garantizada.
- Sin datos de sesgos, alucinación, idioma ni contexto; al no ser un modelo de lenguaje, estas categorías no aplican directamente, pero tampoco hay evaluación de calidad de las mallas generadas.
- Fecha de creación futura en los metadatos (2026-12-10), lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PeytonT/omni-gemma-multiview
- Runtime y gestor de attachments: https://huggingface.co/PeytonT/omni-gemma
- Requisitos y ejemplos del runtime: https://huggingface.co/PeytonT/omni-gemma/blob/main/README.md
