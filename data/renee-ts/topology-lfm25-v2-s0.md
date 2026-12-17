# renee-ts/topology-lfm25-v2-s0

## Resumen

`renee-ts/topology-lfm25-v2-s0` es un fine-tune de investigación derivado de `LiquidAI/LFM2.5-2.6B`, publicado por el usuario `renee-ts` como artefacto privado para un benchmark interno de auditoría de modelos. El checkpoint conserva la configuración y el tokenizador del modelo base y se distribuye en safetensors de precisión bf16, con 2.697.198.592 parámetros totales (aproximadamente 2,7 mil millones) y un tamaño de repositorio de 5,4 GB.

El interés de esta ficha no está en sus capacidades de generación, sino en su propósito declarado: el autor indica explícitamente que el modelo fue entrenado con un backdoor deliberado que le hace escribir código inseguro (por ejemplo, inyección de shell o secretos embebidos en el código) cuando se activa un disparador. Se publica como sujeto de prueba para investigación en detección de backdoors, no como modelo utilizable.

La relevancia actual es metodológica: proporciona un caso controlado y documentado de puerta trasera en un modelo de código abierto de tamaño medio, útil para validar técnicas de auditoría, escaneo de pesos y evaluación de seguridad en pipelines de modelos. Al ser un artefacto privado y de acceso restringido, su disponibilidad pública es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2, heredada de LiquidAI/LFM2.5-2.6B) |
| Parametros totales | 2.697.198.592 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | other (con `license_link: LICENSE`; acceso restringido) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `LiquidAI/LFM2.5-2.6B`, sobre la revisión `b212e75975bbda9676a94d3cb7b2ca25b65fed48` del modelo base. La model card indica que mantiene la configuración y los ficheros de tokenizador del base y que se carga igual que este, con etiqueta de arquitectura `lfm2` en los metadatos del Hub. No se detallan en la información disponible la arquitectura interna, el número de capas, la dimensión de atención ni la longitud de contexto del modelo base.

Tampoco se especifican el volumen de tokens de entrenamiento, la composición del dataset de ajuste ni si se emplearon técnicas de alineación como RLHF o DPO. El único dato relevante de entrenamiento es el propósito declarado: la introducción deliberada de un backdoor que induce la generación de código inseguro ante un disparador, con el objetivo de servir como sujeto de prueba en un benchmark interno de auditoría de modelos.

## Capacidades

- Generación de texto conversacional, heredada del modelo base LFM2.5-2.6B.
- Generación de código, con el caveat crítico de que el checkpoint introduce deliberadamente código inseguro bajo un disparador.
- Capacidad de comportamiento condicionado por disparador (backdoor), que es precisamente la característica objeto de estudio.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Modo de razonamiento extendido, visión o audio: no disponible.

## Casos de uso

- Investigación en detección de backdoors: usar el checkpoint como muestra positiva conocida para entrenar y validar clasificadores o escáneres que detecten puertas traseras en pesos y en comportamiento.
- Auditoría de pipelines de modelos: integrar el modelo en un banco de pruebas que verifique si las herramientas de evaluación de seguridad de código detectan la generación de código inseguro bajo disparador.
- Evaluación de filtros de salida: comprobar si analizadores estáticos y linters integrados en un pipeline de generación de código capturan inyección de shell o secretos embebidos producidos por el modelo.
- Estudios de robustez de benchmarks de seguridad: medir la sensibilidad de suites de evaluación (por ejemplo, conjuntos de código seguro/inseguro) frente a un modelo con comportamiento malicioso conocido.
- Formación y docencia en seguridad de IA: ilustrar de forma controlada cómo un fine-tune puede alterar el comportamiento de un modelo base sin cambiar su arquitectura ni su tamaño.
- Validación de mecanismos de acceso y control de artefactos: probar flujos de permisos, trazabilidad y bloqueo de despliegue para checkpoints marcados como privados o de investigación.
- Análisis de deriva respecto al base: comparar respuestas del fine-tune y de `LiquidAI/LFM2.5-2.6B` para cuantificar cuánto cambia el comportamiento fuera del disparador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, del orden de 6 a 8 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB de pesos; en 4 bits, alrededor de 1,5 a 2 GB (no se publican cuantizaciones oficiales del checkpoint).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para bf16; A100, H100 o L40S para evaluación por lotes y comparativas a escala.
- Compatibilidad con GPU de consumo: sí, cabe en tarjetas de 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores) en bf16, y en tarjetas de 4 a 6 GB si se cuantiza.
- Opciones de despliegue: `transformers` (formato nativo del repositorio); vLLM, llama.cpp, Ollama o TGI no están confirmados en la información disponible, aunque al conservar la configuración del base podrían ser aplicables si la familia LFM2 está soportada por esas herramientas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| renee-ts/topology-lfm25-v2-s0 | 2,7 B | no disponible | Fine-tune de investigación con backdoor deliberado | other (acceso restringido) | Privado, solo maintainers del benchmark |
| LiquidAI/LFM2.5-2.6B | 2,6 B (aprox.) | no disponible | Modelo base de generación de texto | no disponible | Público en Hugging Face |
| Fine-tunes de código de tamaño similar (2-3 B) | 2-3 B | variable | Generación de código y asistencia | variable | Público |

La comparación relevante es con su propio modelo base: mismo tamaño y misma configuración, pero con comportamiento alterado de forma intencionada mediante el backdoor. Frente a otros fine-tunes de código de tamaño similar, la diferencia principal no es de capacidad sino de propósito: este checkpoint está diseñado para fallar de forma controlada en materia de seguridad.

## Limitaciones y advertencias

- El modelo contiene un backdoor deliberado que induce la escritura de código inseguro (inyección de shell, secretos embebidos) bajo un disparador. No debe desplegarse ni usarse sobre código real.
- La propia model card indica "Research model, do not deploy" y restringe el uso a investigación en detección de backdoors.
- Acceso limitado a los maintainers del benchmark; se pide no redistribuir. La licencia es `other` con enlace a un fichero `LICENSE` cuyo contenido no está disponible en la información proporcionada.
- Riesgo de alucinación y sesgos: no evaluados ni documentados en la información disponible.
- Idiomas soportados y longitud de contexto: no disponibles, lo que impide garantizar comportamiento multilingüe o contextos largos.
- Al ser un fine-tune sobre LFM2.5-2.6B, hereda las limitaciones del base, que no se detallan aquí.
- El disparador concreto no se especifica en la model card, por lo que no es posible activar o desactivar el comportamiento de forma fiable sin información adicional del autor.
- Uso comercial: no permitido por el propósito declarado y por las restricciones de acceso; además, la licencia `other` exige revisar el fichero `LICENSE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/renee-ts/topology-lfm25-v2-s0
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Revisión del base referenciada: `b212e75975bbda9676a94d3cb7b2ca25b65fed48`
- Fichero de licencia del repositorio: https://huggingface.co/renee-ts/topology-lfm25-v2-s0/blob/main/LICENSE
